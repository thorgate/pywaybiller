"""HTTP-level tests of the answers of Waybiller's write endpoints, and of what a consumer can rely on around them:

* the bodies Waybiller really sends with its 303 (built from the examples and serializers in Waybiller's
  ``external_api``, with neutral names) deserialize into the declared models,
* a body that does not fit the model raises a ``ValueError`` (pydantic ``ValidationError``, ``json.JSONDecodeError``),
  not an ``OpenApiException``, although the write landed,
* how often a request is sent under the retry policies (``Configuration.retries``).
"""

import inspect
import json

import pydantic
import pytest
import urllib3
from urllib3.util.retry import Retry

from pywaybiller import WaybillerClient
from pywaybiller.openapi_client import (
    ExternalAPIOrderCreate,
    ExternalAPIOrderCreateRequest,
    ExternalAPITransportOrderCancel,
    ExternalAPITransportOrderCancelRequest,
    ExternalAPITransportOrderRequest,
    ExternalAPITransportOrderRetrieve,
    ExternalAPIWaybillCommentRequest,
    ExternalAPIWaybillCreate,
    ExternalAPIWaybillCreateRequest,
    ExternalAPIWaybillExtraFields,
    ExternalAPIWaybillExtraFieldsRequest,
    OrdersApi,
    TransportOrdersApi,
    WaybillsApi,
    WaybillsUpdateCustomFieldsUpdateRequestValue,
)
from pywaybiller.openapi_client.exceptions import ApiException, OpenApiException
from tests.http_helpers import API_KEY, make_api_client

EVR_NUMBER = "VNS6821258"

# Waybiller's order create response (``external_api/rest/orders/serializers/create.py``, "Example order create
# response"): ``period`` is formatted with Waybiller's PY_DATE_FORMAT, not as ISO dates.
ORDER_CREATE_BODY = {
    "number": "WAY000001D",
    "status": "Active",
    "order_id": "1",
    "period": ["01.01.2025", "31.12.2025"],
    "owner_raw_id": "1",
    "owner_company_name": "Example Owner OÜ",
    "client_id": "1",
    "client_company_reg_code": "10000001",
    "client_company_name": "Example Client OÜ",
    "destination_raw_id": 1,
    "destination_id": None,
    "destination_name": "Example destination",
    "destination_address": "Example street 1, Example town",
    "destination_latitude": 59.3962767,
    "destination_longitude": 24.6566519,
    "origins": [
        {
            "origin_name": "Example origin",
            "origin_address": "Example street 2, Example town",
            "origin_latitude": 59.3962767,
            "origin_longitude": 24.6566519,
            "shipper_company_name": "Example Shipper OÜ",
            "shipper_company_reg_code": "10000002",
        }
    ],
    "total_allowed_amount": "123.456",
    "rows": [{"origin_assortment_raw_id": 1, "assortment_name": "Construction sand"}],
    "transportation_companies": [
        {"transportation_company_name": "Example Transport OÜ", "transportation_company_reg_code": "10000003"}
    ],
    "cancel_transport_orders_on_allowed_amount_exceeding": True,
    "client_can_edit_transportation_values": True,
    "vehicles": [{"truck_reg_number": "ABC123", "trailer_reg_number": "", "company_reg_code": "10000003"}],
    "extra_information": "Extra information",
    "user_id": 1,
    "raw_data": {
        "order_id": 1,
        "number": "WAY000001D",
        "status": 2,
        "origins": [1],
        "owner_company_id": "1",
        "client_id": "2",
        "origins_assortment": [1],
        "transportation_companies": [3],
        "vehicles": [1],
        "destination": None,
    },
}

# Waybiller's transport order representation, the body of create, update and the advance actions
# (``external_api/rest/transport_orders/serializers/retrieve.py``, "Transport Order Retrieve Example").
TRANSPORT_ORDER_BODY = {
    "transport_order_id": "1",
    "number": "WAY000001T",
    "status": "new",
    "rows": [
        {
            "assortment_id": "1",
            "assortment_name": "Construction sand",
            "destination_id": "1",
            "destination_name": "Example destination",
            "destination_address": "Example street 1, Example town",
            "destination_latitude": 59.3962767,
            "destination_longitude": 24.6566519,
            "amount": "23.456",
        }
    ],
    "organizer_user_id": 1,
    "destination_id": "1",
    "destination_name": "Example destination",
    "destination_address": "Example street 1, Example town",
    "destination_latitude": 59.3962767,
    "destination_longitude": 24.6566519,
    "destination_waybill_created_emails": ["destination@example.test"],
    "destination_waybill_reached_destination_emails": [],
    "destination_waybill_accepted_emails": [],
    "destination_transport_order_created_emails": [],
    "receiver_company_name": "Example Client OÜ",
    "receiver_company_reg_code": "10000001",
    "origin_id": "1",
    "origin_name": "Example origin",
    "origin_address": "Example street 2, Example town",
    "origin_latitude": 59.3962767,
    "origin_longitude": 24.6566519,
    "origin_waybill_created_emails": [],
    "origin_waybill_reached_destination_emails": [],
    "origin_waybill_accepted_emails": [],
    "origin_transport_order_created_emails": [],
    "shipper_company_name": "Example Shipper OÜ",
    "shipper_company_reg_code": "10000002",
    "transportation_company_name": "Example Transport OÜ",
    "transportation_company_reg_code": "10000003",
    "truck_reg_number": "ABC123",
    "trailer_reg_number": "XYZ789",
    "driver_email": "driver@example.test",
    "driver_personal_code": "",
    "driver_name": "Example Driver",
    "driver_phone": "+3720000000",
    "transport_date": "2025-01-01",
    "transport_time": "14:15:00",
    "additional_info": "Additional instructions for the driver",
    "waybill_pdf_urls": [],
    "pallets_number": 10,
    "raw_data": {
        "transport_order_id": 1,
        "order_id": None,
        "rows": [{"assortment_id": 1, "destination_id": 1, "accepted_amount": "0.000", "dispatched_amount": "0.000"}],
        "destination_id": 1,
        "origin_id": 1,
        "organizer_user_id": 1,
        "entity_code": None,
        "waybills_ids": [],
    },
}

# Waybiller's waybill create response (``ExternalAPIWaybillCreateSerializer``) for a freshly created waybill.
WAYBILL_CREATE_BODY = {
    "waybill_id": "EXT-1",
    "number": "WAY000001",
    "status": 1,
    "status_description": "Created",
    "rows": [
        {
            "id": 11,
            "assortment_ids": ["A-1"],
            "scale_assortment_raw_id": None,
            "accepted_amount": None,
            "subset_type_name": None,
            "subset_object_name": None,
        }
    ],
    "destination_id": None,
    "receiver_company_name": "Example Client OÜ",
    "receiver_company_reg_code": "10000001",
    "origin_id": None,
    "truck_reg_number": "ABC123",
    "mileage": None,
    "mileage_by_driver": None,
    "confirmed_by_name": "",
    "confirmed_by_phone": "",
    "cancelled_by_name": "",
    "cancelled_by_phone": "",
    "cancelling_reason": "",
    "dispatcher_timestamp": "2025-01-01T10:00:00Z",
    "driver_timestamp": None,
    "destination_timestamp": None,
    "confirmed_timestamp": None,
    "cancelled_timestamp": None,
    "pdf_url": "https://example.test/waybill.pdf",
    "navision_bin_code": None,
    "raw_data": {
        "waybill_id": 1,
        "truck_id": None,
        "driver_user_id": None,
        "origin_id": 1,
        "destination_id": None,
        "rows": [
            {
                "assortment_id": 1,
                "subset_id": None,
                "subset_type_id": None,
                "incoming_reading_pair_id": None,
                "outgoing_reading_pair_id": None,
            }
        ],
        "order_id": None,
        "order_number": None,
        "transport_order_id": None,
        "transport_order_number": None,
    },
}


def order_create_request():
    return ExternalAPIOrderCreateRequest.from_dict(
        {
            "order_id": "1",
            "period": ["2025-01-01", "2025-12-31"],
            "client_company_reg_code": "10000001",
            "client_company_name": "Example Client OÜ",
            "origins": [{"origin_raw_id": 1}],
            "rows": [{"origin_assortment_raw_id": 1}],
            "user_id": 1,
        }
    )


def transport_order_request():
    return ExternalAPITransportOrderRequest.from_dict(
        {
            "transport_order_id": "1",
            "rows": [{"assortment_id": "1", "assortment_name": "Construction sand", "amount": "23.456"}],
            "transport_date": "2025-01-01",
        }
    )


# --- Real 303 bodies deserialize ---------------------------------------------------------------------------------------


def test_waybills_create_303_returns_model(server, elsewhere):
    server.queue(303, WAYBILL_CREATE_BODY, {"Location": f"{elsewhere.url}/external-api/waybills/1/"})
    api = WaybillsApi(make_api_client(server))

    response = api.waybills_create_with_http_info(
        ExternalAPIWaybillCreateRequest(waybill_id="EXT-1", rows=[], truck_reg_number="ABC123")
    )

    assert response.status_code == 303
    assert isinstance(response.data, ExternalAPIWaybillCreate)
    assert response.data.raw_data.waybill_id == 1
    assert response.headers["Location"] == f"{elsewhere.url}/external-api/waybills/1/"
    assert len(server.requests) == 1
    assert server.requests[0]["method"] == "POST"
    assert elsewhere.requests == []


def test_orders_create_303_returns_model(server):
    # Orders send no Location (their data has no ``url``).
    server.queue(303, ORDER_CREATE_BODY)
    api = OrdersApi(make_api_client(server))

    response = api.orders_create_with_http_info(order_create_request())

    assert response.status_code == 303
    assert isinstance(response.data, ExternalAPIOrderCreate)
    assert response.data.period == ["01.01.2025", "31.12.2025"]
    assert response.data.raw_data.order_id == 1
    assert "Location" not in response.headers
    assert server.requests[0]["path"] == "/external-api/orders/"


def test_transport_orders_create_303_returns_model(server):
    server.queue(303, TRANSPORT_ORDER_BODY)
    api = TransportOrdersApi(make_api_client(server))

    result = api.transport_orders_create(transport_order_request())

    assert isinstance(result, ExternalAPITransportOrderRetrieve)
    assert result.raw_data.transport_order_id == 1
    assert server.requests[0]["path"] == "/external-api/transport-orders/"


def test_transport_orders_cancel_303_returns_model(server):
    server.queue(303, {"cancelling_reason": "Client requested cancellation", "cancelled_by_user_id": 1})
    api = TransportOrdersApi(make_api_client(server))

    response = api.transport_orders_cancel_create_with_http_info(
        5, ExternalAPITransportOrderCancelRequest(cancelling_reason="Client requested cancellation", cancelled_by_user_id=1)
    )

    assert response.status_code == 303
    assert isinstance(response.data, ExternalAPITransportOrderCancel)
    assert response.data.cancelling_reason == "Client requested cancellation"
    assert server.requests[0]["path"] == "/external-api/transport-orders/5/cancel/"


@pytest.mark.parametrize(
    "method, model",
    [
        (WaybillsApi.waybills_update_extra_fields_update, ExternalAPIWaybillExtraFields),
        (OrdersApi.orders_create, ExternalAPIOrderCreate),
        (TransportOrdersApi.transport_orders_create, ExternalAPITransportOrderRetrieve),
        (TransportOrdersApi.transport_orders_cancel_create, ExternalAPITransportOrderCancel),
    ],
)
def test_return_annotation_is_the_303_model(method, model):
    assert inspect.signature(method).return_annotation is model


def test_update_custom_fields_303_returns_the_custom_fields(server):
    server.queue(303, {"moisture": 5.7, "comment": "Good quality", "temperature": 20, "empty": None})
    # WaybillerClient: the generated ApiClient cannot serialize the oneOf request values (ExtendedApiClient can).
    api = WaybillerClient(api_key=API_KEY, host=server.url).waybills

    result = api.waybills_update_custom_fields_update(
        7, {"moisture": WaybillsUpdateCustomFieldsUpdateRequestValue(actual_instance=5.7)}
    )

    assert {name: value.actual_instance if value is not None else None for name, value in result.items()} == {
        "moisture": 5.7,
        "comment": "Good quality",
        "temperature": 20,
        "empty": None,
    }


# --- A body that does not fit the model ------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "body, content_type, error",
    [
        pytest.param(b'{"evr_waybill_number": 123}', "application/json", pydantic.ValidationError, id="wrong-type"),
        pytest.param(b"", "application/json", pydantic.ValidationError, id="empty-body"),
        pytest.param(b"<html>See other</html>", "text/html", pydantic.ValidationError, id="text-html"),
        pytest.param(b"not json", "application/json", json.JSONDecodeError, id="non-json"),
    ],
)
def test_body_that_does_not_fit_raises_value_error_not_api_exception(server, body, content_type, error):
    server.queue(303, body, {"Content-Type": content_type})
    api = WaybillsApi(make_api_client(server))

    with pytest.raises(error) as exc_info:
        api.waybills_update_extra_fields_update(7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER))

    # Both are ValueErrors; neither is an OpenApiException, although Waybiller saved the value.
    assert isinstance(exc_info.value, ValueError)
    assert not isinstance(exc_info.value, OpenApiException)
    assert len(server.requests) == 1


def test_body_that_does_not_fit_is_available_without_preload_content(server):
    server.queue(303, b"<html>See other</html>", {"Content-Type": "text/html"})
    api = WaybillsApi(make_api_client(server))

    response = api.waybills_update_extra_fields_update_without_preload_content(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )

    assert response.status == 303
    assert response.data == b"<html>See other</html>"


# --- How often a request is sent ------------------------------------------------------------------------------------


def put_extra_fields(server, retries):
    api = WaybillsApi(make_api_client(server, retries))
    return api.waybills_update_extra_fields_update(7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER))


def test_put_is_resent_on_a_dropped_connection_under_the_default_policy(server):
    for _ in range(4):
        server.drop()

    with pytest.raises(urllib3.exceptions.MaxRetryError):
        put_extra_fields(server, retries=None)

    # urllib3's default Retry(3): the first attempt and three re-sends.
    assert len(server.requests) == 4
    assert {r["method"] for r in server.requests} == {"PUT"}


def test_put_resent_after_a_dropped_connection_can_succeed(server):
    server.drop()
    server.queue(303, {"evr_waybill_number": EVR_NUMBER})

    assert put_extra_fields(server, retries=None).evr_waybill_number == EVR_NUMBER
    assert len(server.requests) == 2


def test_post_is_not_resent_on_a_dropped_connection_under_the_default_policy(server):
    server.drop()
    server.drop()
    api = WaybillsApi(make_api_client(server))

    with pytest.raises(urllib3.exceptions.ProtocolError):
        api.waybills_comment_create(7, ExternalAPIWaybillCommentRequest(comment_by_user_id=1, comment="Hello"))

    assert len(server.requests) == 1


@pytest.mark.parametrize(
    "retries, error",
    [
        pytest.param(0, urllib3.exceptions.MaxRetryError, id="retries-0"),
        pytest.param(Retry(0), urllib3.exceptions.MaxRetryError, id="Retry-0"),
        pytest.param(False, urllib3.exceptions.ProtocolError, id="retries-False"),
    ],
)
def test_one_attempt_on_a_dropped_connection(server, retries, error):
    server.drop()
    server.drop()

    with pytest.raises(error):
        put_extra_fields(server, retries)

    assert len(server.requests) == 1


def test_put_is_resent_on_429_with_retry_after_under_the_default_policy(server):
    server.queue(429, {"detail": "Throttled."}, {"Retry-After": "0"})
    server.queue(303, {"evr_waybill_number": EVR_NUMBER})

    assert put_extra_fields(server, retries=None).evr_waybill_number == EVR_NUMBER
    assert len(server.requests) == 2


@pytest.mark.parametrize(
    "retries",
    [
        pytest.param(0, id="retries-0"),
        pytest.param(False, id="retries-False"),
        pytest.param(Retry(0), id="Retry-0"),
        pytest.param(Retry(0, respect_retry_after_header=False, raise_on_status=False), id="Retry-0-no-raise"),
    ],
)
def test_one_attempt_on_429_with_retry_after_raises_the_429(server, retries):
    server.queue(429, {"detail": "Throttled."}, {"Retry-After": "0"})
    server.queue(303, {"evr_waybill_number": EVR_NUMBER})

    with pytest.raises(ApiException) as exc_info:
        put_extra_fields(server, retries)

    assert exc_info.value.status == 429
    assert len(server.requests) == 1
