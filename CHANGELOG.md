# Changelog

## Unreleased
* **Breaking** Use refactored waybiller external API schema (exported via DRF-spectacular). Drop all previous schema
patches and start from scratch.
* Add `waybills_update_extra_fields_update` (`PUT waybills/{id}/update_extra_fields/`, sets `evr_waybill_number`).
  The endpoint is taken from Waybiller branch `WB-4236-eudr-supporting-changes` and is not in production yet.
### Breaking / behaviour changes
* A 3xx status that the endpoint declares in its response map is a success: the generated methods (`x`,
  `x_with_http_info`) return the deserialized body instead of raising `ApiException`; `ApiResponse.status_code` is the
  3xx. Waybiller answers its actions (waybill create/accept/cancel/comment/..., orders, transport orders) with
  `303 See Other`, which used to raise even on success. **Code that caught `ApiException` with status 303 as its
  success path must change**: the call now returns. Any other non-2xx still raises as before: an undeclared 3xx (301,
  302, 307, 308, or a 303 on an endpoint that does not declare it), 4xx and 5xx.
* These endpoints already declared 303, so they change behaviour without a schema change (they raised on every
  success before): `orders_create`, `orders_update`, `orders_transportation_update`, `transport_orders_create`,
  `transport_orders_update`, `waybills_update_custom_fields_update` (and `waybills_update_extra_fields_update`, new in
  this release).
* Redirects are never followed, whatever `Configuration.retries` is (unset, an int, `False`, or a `urllib3.Retry` with
  its own `redirect`): the 3xx is returned as it is (and raised unless declared). A followed redirect re-sent the API
  key header to the `Location` and replaced the answer with another resource. So an `http://` to `https://` or a
  host-alias redirect now raises `ApiException(301/302/...)`: the configured host must be the final one. Status
  retries (e.g. a `Retry` with `status_forcelist=[429]`) work as before.
* Only waybill endpoints send a `Location` header (the waybill's URL); orders and transport orders send none.
  `ApiResponse.headers` (from `x_with_http_info`) is a plain `dict` (pydantic converts urllib3's case-insensitive
  header dict), so the key is case-sensitive: `response.headers["Location"]`. The `_without_preload_content` variant
  returns the urllib3 response, whose `headers` are case-insensitive.
* A body that does not fit the declared model (wrong type, empty, `text/html`, not JSON) raises
  `pydantic.ValidationError` or `json.JSONDecodeError` (both `ValueError`, neither an `OpenApiException`), for a 303 as
  for a 2xx, **although the write landed**. Catch `ValueError` around writes, or use the `_without_preload_content`
  variant, which returns the raw response without deserializing it.
* Return annotations: `waybills_update_extra_fields_update`, `orders_create`, `orders_update`,
  `orders_transportation_update`, `transport_orders_create` and `transport_orders_update` were annotated `None`
  (only a 303 was declared; the generator types methods from 2xx responses) and now name their model;
  `waybills_update_custom_fields_update` was annotated `ExternalAPIWaybillRetrieve` but Waybiller never sends a
  waybill there: it is now `Dict[str, WaybillsUpdateCustomFieldsUpdateRequestValue]`, the custom fields it does send.
* Order `period` (`ExternalAPIOrderCreate`, `ExternalAPIOrderUpdate`, `ExternalAPIOrderList`,
  `ExternalAPIOrderRetrieve`) is `List[str]`, not `List[date]`: Waybiller formats it with its display date format
  (`"01.01.2025"`), which did not validate as a date, so these models never deserialized.
* `urllib3 >= 2.1.0` is required (was `>= 1.25.3`): the generated client passes `ca_cert_data` to the pool manager,
  which urllib3 before 2.1.0 rejects (`PoolKey ... unexpected keyword argument 'key_ca_cert_data'`; checked with
  1.26.20, 2.0.0 and 2.0.7, works with 2.1.0, 2.2.3 and 2.8.0). Only the lock file's content hash changes.

### Schema patch: success statuses
Waybiller's real success status (`external_api/rest/` on branch `WB-4236-eudr-supporting-changes`) against the schema.
Where Waybiller answers 303 the patch declares the 303, plus a 2xx with the same body so that the method's return
annotation is the model. Bodies were checked against Waybiller's serializers.

| Endpoint | Waybiller answers | Schema declared | Now declared |
|---|---|---|---|
| `POST waybills/` (create) | 303 + Location | 201 | 201, 303 |
| `PUT waybills/{id}/accept/` | 303 + Location | 200 | 200, 303 |
| `PUT waybills/{id}/cancel/` | 303 + Location | 200 | 200, 303 |
| `POST waybills/{id}/comment/` | 303 + Location, body `{}` | 200, no body | 200, 303, no body |
| `POST waybills/{id}/finish_drive/` | 303 + Location, body `{}` | 200, no body | 200, 303, no body |
| `PUT waybills/{id}/refuse/` | 303 + Location | 200 | 200, 303 |
| `POST waybills/{id}/start_drive/` | 303 + Location | 200 | 200, 303 |
| `PUT waybills/{id}/update_accepted_amounts/` | 303 + Location | 200 | 200, 303 |
| `PUT waybills/{id}/update_dispatched_amounts/` | 303 + Location | 200 | 200, 303 |
| `PUT waybills/{id}/update_custom_fields/` | 303 + Location, custom fields dict | 200 (waybill), 303 (dict) | 200, 303 (dict) |
| `PUT waybills/{id}/update_extra_fields/` | 303 + Location | 303 | 200, 303 |
| `POST waybills/{id}/files/` | 201 | 201 | unchanged |
| `POST orders/` | 303 | 303 | 201, 303 |
| `PUT orders/{id}/` | 303 | 303 | 200, 303 |
| `PUT orders/{id}/transportation/` | 303 | 303 | 200, 303 |
| `POST transport-orders/` | 303 (transport order) | 303 | 201, 303 |
| `PUT transport-orders/{id}/` | 303 (transport order) | 303 | 200, 303 |
| `POST transport-orders/{id}/cancel/` | 303 | 200 | 200, 303 |
| `POST origins/` | 201 | 201 | unchanged |
| `PUT origins/{id}/` | 200 | 200 | unchanged |
| `POST worklogs/` | 201 | 201 | unchanged |

`POST transport-orders/{id}/start_drive_to_origin/` and `start_drive_to_destination/` (303) exist in Waybiller but not
in the production schema this client is generated from, so the client has no methods for them yet.

### Known issues
* Mapped user ids in answers (`user_id` of an order, `confirmed_by_user_id`, `cancelled_by_user_id`, ...) are typed
  `int`, but Waybiller sends the company's mapping (a string) when one exists for that user; such an answer does not
  validate. Without a user mapping (the usual case) Waybiller sends the user id.
* Integer custom field values come back as `float` in `WaybillsUpdateCustomFieldsUpdateRequestValue` (the schema's
  oneOf is string or number). The plain generated `ApiClient` cannot serialize these values in a request;
  `WaybillerClient` (`ExtendedApiClient`) can.

## Version 0.2.2
* Do not require organizer_user_id for creating transport orders, as it may not bre required if default is configured on the server

## Version 0.2.1
* Update Waybiller schema

## Version 0.2.0

* **Breaking** Use new Waybiller schema - some classes get renamed because of this change
* **Breaking** Drop support for Python 3.8
* Update to use newer openapi generator (pydantic 2)
* Ensure read-only fields are serialized correctly when saving data locally
* Fix set sanitization in sanitize_for_serialization

## Version 0.1.0

* Generate initial version of the client
* Add schema patch to correctly handle waybill list view filters
