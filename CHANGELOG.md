# Changelog

## Unreleased
* **Breaking** Use refactored waybiller external API schema (exported via DRF-spectacular). Drop all previous schema
patches and start from scratch.
* Add `waybills_update_extra_fields_update` (`PUT waybills/{id}/update_extra_fields/`, sets `evr_waybill_number`).
  The endpoint is taken from Waybiller branch `WB-4236-eudr-supporting-changes` and is not in production yet.
* **Behaviour change** A 3xx status that the endpoint declares in its response map is a success: the generated
  methods (`x`, `x_with_http_info`) return the deserialized body instead of raising `ApiException`;
  `ApiResponse.status_code` is the 3xx and `ApiResponse.headers["Location"]` is available. Waybiller answers its actions
  (waybill create/accept/cancel/comment/..., orders, transport orders) with `303 See Other`, which used to raise even
  on success. Any other non-2xx still raises as before: an undeclared 3xx (301, 302, 307, 308, or a 303 on an endpoint
  that does not declare it), 4xx and 5xx. Applied by `pywaybiller/openapi/update_schema.sh` after generation.
* **Behaviour change** Redirects are never followed, whatever `Configuration.retries` is (unset, an int, or a
  `urllib3.Retry` with its own `redirect`): the 3xx is returned as it is. A followed redirect re-sent the API key header
  to the `Location` and replaced the answer with another resource. Status retries (e.g. a `Retry` with
  `status_forcelist=[429]`) work as before. Applied by `pywaybiller/openapi/update_schema.sh` after generation.
* Schema patch: declare the `303 See Other` (with the `Location` header) that Waybiller really answers for these waybill
  endpoints, next to the existing 2xx (kept so the methods' return annotations do not change to `None`):

  | Endpoint | Waybiller answers | Schema declared | Now declared |
  |---|---|---|---|
  | `POST waybills/` (create) | 303 | 201 | 201, 303 |
  | `PUT waybills/{id}/accept/` | 303 | 200 | 200, 303 |
  | `PUT waybills/{id}/cancel/` | 303 | 200 | 200, 303 |
  | `POST waybills/{id}/comment/` | 303 (body `{}`) | 200, no body | 200, 303, no body |
  | `POST waybills/{id}/finish_drive/` | 303 (body `{}`) | 200, no body | 200, 303, no body |
  | `PUT waybills/{id}/refuse/` | 303 | 200 | 200, 303 |
  | `POST waybills/{id}/start_drive/` | 303 | 200 | 200, 303 |
  | `PUT waybills/{id}/update_accepted_amounts/` | 303 | 200 | 200, 303 |
  | `PUT waybills/{id}/update_dispatched_amounts/` | 303 | 200 | 200, 303 |
  | `PUT waybills/{id}/update_custom_fields/` | 303 | 200, 303 | unchanged |
  | `PUT waybills/{id}/update_extra_fields/` | 303 | 303 | unchanged |
  | `POST waybills/{id}/files/` | 201 | 201 | unchanged |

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
