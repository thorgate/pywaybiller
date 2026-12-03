# PyWaybiller

## Installation

```shell
poetry add pywaybiller
```

## Usage

### Get all waybills

```python
import pywaybiller
import datetime

end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=7)


client = pywaybiller.WaybillerClient(
    api_key="xxxxxxxx.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    host="https://staging.app.waybiller.com/external-api",
)

for waybill in client.waybills.all(
    dispatcher_timestamp__gt=start_date.strftime("%Y-%m-%dT%H:%M:%S"),
    dispatcher_timestamp__lt=end_date.strftime("%Y-%m-%dT%H:%M:%S"),
):
    print(waybill)
```

All endpoint uses generator. It will load data page by page, querying later pages only if you need them.

### Actions answer 303 See Other

Waybiller answers a successful action (creating a waybill, order or transport order, accepting, commenting, updating
extra fields, ...) with `303 See Other` and a JSON body. When the endpoint declares that status, the generated method
returns the body as usual. Waybill endpoints also send a `Location` header with the waybill's URL (orders and
transport orders send none); use the `_with_http_info` variant to see the status and the headers:

```python
from pywaybiller.openapi_client import ExternalAPIWaybillExtraFieldsRequest

response = client.waybills.waybills_update_extra_fields_update_with_http_info(
    42, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number="VNS6821258")
)
response.status_code          # 303
response.headers["Location"]  # the waybill's URL; headers is a plain dict, the key is case-sensitive
response.data                 # ExternalAPIWaybillExtraFields
```

Any other non-2xx status raises `ApiException` (or its subclass for the status, e.g. `BadRequestException`), with the
answer in `body`. The client never follows a redirect, whatever `Configuration.retries` is: a 3xx is returned (or
raised) as it is, so the configured host must be the final one (an `http://` to `https://` redirect raises
`ApiException(301)`).

### When the answer does not fit the model

The body is deserialized into the declared model. A body that does not fit it (a wrong type, an empty body, an HTML
page, broken JSON) raises `pydantic.ValidationError` or `json.JSONDecodeError`: both are `ValueError`s, not
`ApiException`s, and for a write they mean that **Waybiller accepted the request** but the answer could not be read.

```python
try:
    result = client.waybills.waybills_update_extra_fields_update(42, request)
except ApiException:
    ...  # Waybiller refused it (4xx/5xx, or an unexpected 3xx)
except ValueError:
    ...  # the write landed; the answer did not fit the model
```

The `_without_preload_content` variant returns the raw urllib3 response (`status`, `headers`, `data`) without
deserializing it.

### Retries and one attempt

Retries are set per client, with `Configuration.retries` (passed to urllib3); there is no per-call setting. Left unset,
urllib3's default applies (`Retry(3)`):

* a connection that cannot be made is retried for every method (nothing was sent);
* a PUT (`update_extra_fields`, accept, cancel, refuse, the amount and custom field updates, order and transport
  order updates) may be **sent again**, up to 4 times in all, after a dropped connection or a read timeout, and after a
  429, 413 or 503 with `Retry-After`;
* a POST (create, comment, finish_drive, start_drive, transport order cancel) is sent once.

To guarantee one attempt, build the client with `retries=0`, `Retry(0)` or `retries=False`:

```python
from pywaybiller.openapi_client import ApiClient, Configuration, WaybillsApi

configuration = Configuration(host="https://app.waybiller.com", api_key={"ApiKeyAuth": api_key}, retries=0)
waybills = WaybillsApi(ApiClient(configuration))
```

A 429 is then raised as `ApiException(status=429)`. Transport errors are not `ApiException`s: they surface as urllib3
exceptions, `MaxRetryError` when the retries are used up (`retries=0` too) and `ProtocolError`, `ReadTimeoutError`,
`NewConnectionError` when urllib3 does not retry (`retries=False`, a POST).

## Saving data for later

```python
import pywaybiller
from pywaybiller.openapi_client import ExternalAPIVehicle
from my_project.models import SomeDjangoModel

instance = SomeDjangoModel()
# Sanitize data for serialization for later use
instance.json_field = pywaybiller.WaybillerClient.sanitize_for_serialization(
    ExternalAPIVehicle(
        id=1,
        reg_number="839PVF",
        trailer_reg_number="042TST",
        inactive=False,
        company_name="Test company",
        company_reg_code="10000042"
    )
)

instance.save()
instance.refresh_from_db()

# Rehydrate the data saved earlier
api_model = pywaybiller.WaybillerClient.deserialize_data(
    instance.json_field, ExternalAPIVehicle
)
```

Deserialize data method calls pydantic from_dict internally, but hides implementation details
that may change in future from the code using the API client.

## Updating schema and testing

To update schema from waybiller, run `make openapi`. It is possible that
this command will fail if waybiller schema changed significantly and the patch
can not be applied anymore. In this case, you will have to follow the steps
below to create a new patch

**Note:** `make openapi` fetches the production schema (`API_HOST`), which does not have
`update_extra_fields` until Waybiller releases it. Until then, regenerate from the committed
`pywaybiller/openapi/waybiller_schema.json.orig` instead of fetching:

```shell
cp pywaybiller/openapi/waybiller_schema.json.orig pywaybiller/openapi/waybiller_schema.json
patch -p0 < pywaybiller/openapi/patches/schema-fixes.patch
make openapi-build
```

`make openapi-build` runs openapi-generator `v7.12.0` with `pywaybiller/openapi/update_schema.sh`, which also changes
two generated files after generation (`sed`), and stops with an error if the generated code no longer matches:

* `api_client.py`: a 3xx status the endpoint declares is a success (`response_deserialize`);
* `rest.py`: every request passes `redirect=False`, so no redirect is followed.

The generated code is formatted with **ruff 0.9.10** (the version in `poetry.lock`) run with `--isolated` (`ruff check --isolated --select I --fix`
and `ruff format --isolated` on `pywaybiller/openapi_client`). Another ruff version, or ruff picking up a config
file, reformats every generated file; check that the diff contains only the changes you expect.

It is possible that Waybiller schema is not actually compliant with the data
that waybiller system sends. This causes problems, as server response will
not validate and exception will be raised. To work around this, we patch the
schema.

### Creating new schema patch

To create a schema patch, get the fresh schema from WB and patch it with the
existing patch:
```shell
make openapi-fetch
# The next may fail, but then you would need to manually port existing
# patch to the new patched schema
make openapi-apply-patch
```

Then, copy over the schema from `pywaybiller/openapi/waybiller_schema.json` to
`pywaybiller/openapi/waybiller_schema-patched.json` and edit it to make it 
consistent with what server sends (usually this involves removing validation
for strings to be non-empty, as the most common issue with schema is that
server actually sends empty strings where schema says it can not).

Finally run
```shell
make openapi-patch
```

This will update schema-fixes.patch, which should be commited to the repository.

### Testing with waybiller data

Waybiller team can make a dump of all entities for particular endpoint into a big
json file, so that we try to deserialize it and see if there are no validation 
errors. As this kind of dump contains sensitive data, it is not possible to include
it in this repository.

To perform the manual test with this data dump, use `manual_test_json_dump.py`:
```shell
# in Waybiller - the management command is not merged to master yet, and may be gone in future
make docker-manage cmd="external_api_export --view waybill --endpoint list" > /tmp/waybills-list.json

# in pywaybiller
poetry run python tests/manual_test_json_dump.py --filename /tmp/waybills-list.json  --skip-lines 1 --model ExternalAPIWaybillList
```

To perform the manual test by direct API calls, use `manual_test_api.py`:
```shell
poetry run python tests/manual_test_api.py --model ExternalAPIWaybillList --api-key 'SECRET'
```

Note that you probably need to separately test list and detail endpoints, as schema is different.

This needs to be repeated for all endpoints you want to check. Currently, only waybill list and retrieve endpoints are
tested thoroughly with both staging and production data in this way. 

## Credits

This project is generated with help of dockerized openapi generator: https://hub.docker.com/r/openapitools/openapi-generator-cli