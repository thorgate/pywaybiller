"""HTTP-level tests of how the generated client handles 3xx answers.

Waybiller answers its actions (waybill create, accept, cancel, comment, update_extra_fields, ...) with
``303 See Other``, a JSON body and a ``Location`` header. The generated client must:

* treat a 3xx that the endpoint declares in its response map as a success (body deserialized per the map),
* raise for every other non-2xx exactly as before,
* never follow a redirect, whatever ``Configuration.retries`` is, so the API key header goes nowhere but the
  configured host.

The behaviour lives in generated files (``api_client.py``, ``rest.py``) and is applied by
``pywaybiller/openapi/update_schema.sh``; these tests fail if a regeneration drops it.
"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from urllib3.util.retry import Retry

from pywaybiller import WaybillerClient
from pywaybiller.openapi_client import (
    ApiClient,
    Configuration,
    ExternalAPIWaybillAccept,
    ExternalAPIWaybillAcceptRequest,
    ExternalAPIWaybillCancel,
    ExternalAPIWaybillCancelRequest,
    ExternalAPIWaybillCommentRequest,
    ExternalAPIWaybillExtraFields,
    ExternalAPIWaybillExtraFieldsRequest,
    WaybillsApi,
)
from pywaybiller.openapi_client.exceptions import (
    ApiException,
    BadRequestException,
    ForbiddenException,
    NotFoundException,
    ServiceException,
)

API_KEY = "test-prefix.test-secret"
API_KEY_HEADER = "X-Api-Key"
EVR_NUMBER = "VNS6821258"


class RecordingServer:
    """A local HTTP server that answers with queued responses and records every request it gets."""

    def __init__(self):
        self.requests = []
        self.responses = []
        self.default_response = (200, {}, b"{}")
        server = self

        class Handler(BaseHTTPRequestHandler):
            def _handle(self):
                length = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(length) if length else b""
                server.requests.append(
                    {
                        "method": self.command,
                        "path": self.path,
                        "headers": dict(self.headers.items()),
                        "body": body,
                    }
                )
                status, headers, payload = (
                    server.responses.pop(0) if server.responses else server.default_response
                )
                self.send_response(status)
                headers = {"Content-Type": "application/json", **headers}
                for name, value in headers.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = _handle

            def log_message(self, *args):
                pass

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        self.thread = threading.Thread(target=self.httpd.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)

    def queue(self, status, body=None, headers=None):
        payload = b"" if body is None else (body if isinstance(body, bytes) else json.dumps(body).encode())
        self.responses.append((status, headers or {}, payload))

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.httpd.shutdown()
        self.httpd.server_close()


@pytest.fixture
def server():
    s = RecordingServer().start()
    yield s
    s.stop()


@pytest.fixture
def elsewhere():
    """The server a ``Location`` points to. It must never be contacted."""
    s = RecordingServer().start()
    yield s
    s.stop()


def make_api(server, retries=None):
    configuration = Configuration(host=server.url, api_key={"ApiKeyAuth": API_KEY}, retries=retries)
    return WaybillsApi(ApiClient(configuration))


# ``Configuration.retries`` as a consumer may set it: unset (urllib3's default Retry(3), which follows redirects), an
# int, a Retry with a total, a Retry that explicitly follows redirects, a no-retry Retry.
RETRIES = [
    pytest.param(None, id="retries-unset"),
    pytest.param(0, id="retries-0"),
    pytest.param(3, id="retries-3"),
    pytest.param(Retry(total=5), id="Retry-total-5"),
    pytest.param(Retry(total=5, redirect=5, raise_on_redirect=True), id="Retry-redirect-5"),
    pytest.param(
        Retry(total=0, connect=0, read=0, status=0, other=0, redirect=0, raise_on_redirect=False),
        id="Retry-none",
    ),
]


def see_other(server, elsewhere, body, path="/external-api/waybills/7/"):
    server.queue(303, body, {"Location": f"{elsewhere.url}{path}"})


def assert_not_followed(server, elsewhere, count=1):
    assert len(server.requests) == count
    assert all(r["headers"].get(API_KEY_HEADER) == API_KEY for r in server.requests)
    assert elsewhere.requests == []


# --- A declared 303 is a success --------------------------------------------------------------------------------------


@pytest.mark.parametrize("retries", RETRIES)
def test_update_extra_fields_303_returns_model_and_is_not_followed(server, elsewhere, retries):
    see_other(server, elsewhere, {"evr_waybill_number": EVR_NUMBER})
    api = make_api(server, retries)

    result = api.waybills_update_extra_fields_update(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )

    assert isinstance(result, ExternalAPIWaybillExtraFields)
    assert result.evr_waybill_number == EVR_NUMBER
    assert_not_followed(server, elsewhere)
    request = server.requests[0]
    assert request["method"] == "PUT"
    assert request["path"] == "/external-api/waybills/7/update_extra_fields/"
    assert json.loads(request["body"]) == {"evr_waybill_number": EVR_NUMBER}


def test_update_extra_fields_303_with_http_info_has_status_and_location(server, elsewhere):
    see_other(server, elsewhere, {"evr_waybill_number": EVR_NUMBER})
    api = make_api(server)

    response = api.waybills_update_extra_fields_update_with_http_info(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )

    assert response.status_code == 303
    assert response.headers["Location"] == f"{elsewhere.url}/external-api/waybills/7/"
    assert isinstance(response.data, ExternalAPIWaybillExtraFields)
    assert response.data.evr_waybill_number == EVR_NUMBER
    assert json.loads(response.raw_data) == {"evr_waybill_number": EVR_NUMBER}
    assert_not_followed(server, elsewhere)


@pytest.mark.parametrize("retries", RETRIES)
def test_update_extra_fields_303_without_preload_content_is_the_raw_303(server, elsewhere, retries):
    see_other(server, elsewhere, {"evr_waybill_number": EVR_NUMBER})
    api = make_api(server, retries)

    response = api.waybills_update_extra_fields_update_without_preload_content(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )

    assert response.status == 303
    assert response.headers["Location"] == f"{elsewhere.url}/external-api/waybills/7/"
    assert json.loads(response.data) == {"evr_waybill_number": EVR_NUMBER}
    assert_not_followed(server, elsewhere)


@pytest.mark.parametrize("retries", RETRIES)
def test_comment_303_returns_none_and_is_not_followed(server, elsewhere, retries):
    # Waybiller answers a comment with 303 and ``{}`` (all fields of its serializer are write-only).
    see_other(server, elsewhere, {})
    api = make_api(server, retries)

    response = api.waybills_comment_create_with_http_info(
        7, ExternalAPIWaybillCommentRequest(comment_by_user_id=1, comment="Hello")
    )

    assert response.status_code == 303
    assert response.data is None
    assert_not_followed(server, elsewhere)
    assert server.requests[0]["method"] == "POST"
    assert server.requests[0]["path"] == "/external-api/waybills/7/comment/"


def test_comment_303_plain_call_returns(server, elsewhere):
    see_other(server, elsewhere, {})
    api = make_api(server)

    assert api.waybills_comment_create(7, ExternalAPIWaybillCommentRequest(comment_by_user_id=1, comment="Hi")) is None
    assert_not_followed(server, elsewhere)


def test_accept_303_returns_model(server, elsewhere):
    body = {"updated_mileage": None, "confirmed_by_user_id": 1, "accepted_amounts": []}
    see_other(server, elsewhere, body)
    api = make_api(server)

    result = api.waybills_accept_update(7, ExternalAPIWaybillAcceptRequest(confirmed_by_user_id=1, accepted_amounts=[]))

    assert isinstance(result, ExternalAPIWaybillAccept)
    assert result.confirmed_by_user_id == 1
    assert_not_followed(server, elsewhere)


def test_cancel_303_returns_model(server, elsewhere):
    see_other(server, elsewhere, {"cancelled_by_user_id": 1, "reason": "Wrong truck"})
    api = make_api(server)

    result = api.waybills_cancel_update(7, ExternalAPIWaybillCancelRequest(cancelled_by_user_id=1, reason="Wrong truck"))

    assert isinstance(result, ExternalAPIWaybillCancel)
    assert result.reason == "Wrong truck"
    assert_not_followed(server, elsewhere)


def test_waybiller_client_303_returns(server, elsewhere):
    """The hand-written ``WaybillerClient`` goes through the same generated code."""
    see_other(server, elsewhere, {"evr_waybill_number": EVR_NUMBER})
    client = WaybillerClient(api_key=API_KEY, host=server.url)

    result = client.waybills.waybills_update_extra_fields_update(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )

    assert result.evr_waybill_number == EVR_NUMBER
    assert_not_followed(server, elsewhere)


# --- Any other 3xx raises and is not followed ------------------------------------------------------------------------


@pytest.mark.parametrize("status", [301, 302, 307, 308])
@pytest.mark.parametrize("retries", RETRIES)
def test_undeclared_redirect_status_raises_and_is_not_followed(server, elsewhere, status, retries):
    server.queue(status, {"evr_waybill_number": EVR_NUMBER}, {"Location": f"{elsewhere.url}/external-api/waybills/7/"})
    api = make_api(server, retries)

    with pytest.raises(ApiException) as exc_info:
        api.waybills_update_extra_fields_update(7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER))

    assert exc_info.value.status == status
    assert exc_info.value.headers["Location"] == f"{elsewhere.url}/external-api/waybills/7/"
    assert_not_followed(server, elsewhere)


@pytest.mark.parametrize("retries", RETRIES)
def test_303_on_endpoint_that_does_not_declare_it_raises_and_is_not_followed(server, elsewhere, retries):
    # GET waybills/{id}/ declares 200, 403 and 404 only.
    see_other(server, elsewhere, {"anything": 1})
    api = make_api(server, retries)

    with pytest.raises(ApiException) as exc_info:
        api.waybills_retrieve("7")

    assert type(exc_info.value) is ApiException
    assert exc_info.value.status == 303
    assert exc_info.value.body == '{"anything": 1}'
    assert_not_followed(server, elsewhere)


# --- 4xx and 5xx raise as before --------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "status, exception_class",
    [
        (400, BadRequestException),
        (403, ForbiddenException),
        (404, NotFoundException),
        (500, ServiceException),
    ],
)
def test_error_statuses_raise_with_body(server, status, exception_class):
    body = {"evr_waybill_number": ["Invalid."]} if status == 400 else {"detail": "No."}
    server.queue(status, body)
    api = make_api(server)

    with pytest.raises(exception_class) as exc_info:
        api.waybills_update_extra_fields_update(7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER))

    assert exc_info.value.status == status
    assert json.loads(exc_info.value.body) == body
    assert len(server.requests) == 1


# --- 2xx endpoints are unchanged --------------------------------------------------------------------------------------


def test_200_endpoint_unchanged(server):
    server.queue(200, {"evr_waybill_number": EVR_NUMBER})
    api = make_api(server)

    # update_extra_fields declares 303 only; a 2xx is still a success, as before (the generator's rule).
    response = api.waybills_update_extra_fields_update_with_http_info(
        7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER)
    )
    assert response.status_code == 200

    server.queue(200, {"cancelled_by_user_id": 1, "reason": "Wrong truck"})
    result = api.waybills_cancel_update(7, ExternalAPIWaybillCancelRequest(cancelled_by_user_id=1, reason="Wrong truck"))
    assert isinstance(result, ExternalAPIWaybillCancel)


def test_201_files_endpoint_unchanged(server):
    server.queue(
        201,
        {
            "id": 5,
            "file": "https://example.test/f.pdf",
            "display_name": "f.pdf",
            "mime_type": "application/pdf",
            "created_at": "2026-12-01T10:00:00Z",
            "created_by": "Test User",
        },
    )
    api = make_api(server)

    response = api.waybills_files_create_with_http_info("7", file=("f.pdf", b"%PDF-1.4 test"))

    assert response.status_code == 201
    assert response.data.id == 5
    assert server.requests[0]["path"] == "/external-api/waybills/7/files/"


# --- Retries other than redirects keep working ------------------------------------------------------------------------


def test_status_retry_still_works_on_get(server):
    """A throttle policy like a consumer's (retry a 429 on GET, honour Retry-After) still retries."""
    server.queue(429, {"detail": "Throttled."}, {"Retry-After": "0"})
    server.queue(200, {"count": 0, "next": None, "previous": None, "results": []})
    retries = Retry(
        total=3,
        status_forcelist=[429],
        respect_retry_after_header=True,
        backoff_factor=0,
        allowed_methods=["GET"],
        raise_on_status=False,
    )
    api = make_api(server, retries)

    page = api.waybills_list(limit=1)

    assert page.count == 0
    assert len(server.requests) == 2


def test_exhausted_status_retry_raises_the_final_status(server):
    for _ in range(3):
        server.queue(429, {"detail": "Throttled."}, {"Retry-After": "0"})
    retries = Retry(total=2, status_forcelist=[429], backoff_factor=0, allowed_methods=["GET"], raise_on_status=False)
    api = make_api(server, retries)

    with pytest.raises(ApiException) as exc_info:
        api.waybills_list(limit=1)

    assert exc_info.value.status == 429
    assert len(server.requests) == 3


def test_status_retry_is_not_applied_to_put_by_a_get_only_policy(server, elsewhere):
    server.queue(429, {"detail": "Throttled."}, {"Retry-After": "0"})
    retries = Retry(total=3, status_forcelist=[429], backoff_factor=0, allowed_methods=["GET"], raise_on_status=False)
    api = make_api(server, retries)

    with pytest.raises(ApiException) as exc_info:
        api.waybills_update_extra_fields_update(7, ExternalAPIWaybillExtraFieldsRequest(evr_waybill_number=EVR_NUMBER))

    assert exc_info.value.status == 429
    assert len(server.requests) == 1
