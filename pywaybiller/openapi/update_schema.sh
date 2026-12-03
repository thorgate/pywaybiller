set -euo pipefail

docker-entrypoint.sh generate -i "$1" -g python -o /openapi --skip-validate-spec

# Import generated code from the correct place
find /openapi/openapi_client -type f -exec sed -i 's/openapi_client.models/pywaybiller.openapi_client.models/g' {} +
find /openapi/openapi_client -type f -exec sed -i 's/from openapi_client/from pywaybiller.openapi_client/g' {} +

fail() {
    echo "update_schema.sh: $*" >&2
    exit 1
}

API_CLIENT=/openapi/openapi_client/api_client.py
REST=/openapi/openapi_client/rest.py
[ -f "$API_CLIENT" ] || fail "$API_CLIENT is missing"
[ -f "$REST" ] || fail "$REST is missing"

# Waybiller answers its actions (waybill create/accept/comment/..., orders, transport orders) with 303 See Other and a
# JSON body. A 3xx status that the endpoint declares in its response map is a success, not an ApiException.
DECLARED_3XX='str(response_data.status) in response_types_map'
if grep -qF "$DECLARED_3XX" "$API_CLIENT"; then
    fail "$API_CLIENT already accepts a declared 3xx (patched twice?)"
fi
sed -i 's/^\( *\)if not 200 <= response_data.status <= 299:$/\1# pywaybiller: a 3xx the endpoint declares (Waybiller: 303 See Other) is a success\n\1if not (200 <= response_data.status <= 299 or (300 <= response_data.status <= 399 and str(response_data.status) in response_types_map)):/' "$API_CLIENT"
[ "$(grep -cF "$DECLARED_3XX" "$API_CLIENT")" = 1 ] || fail "could not patch response_deserialize in $API_CLIENT"

# Never follow a redirect, whatever Configuration.retries is: a followed redirect would re-send the API key header to
# the Location and replace the answer with another resource. The 3xx is returned as it is.
if grep -qF 'redirect=False' "$REST"; then
    fail "$REST already passes redirect=False (patched twice, or the generator changed)"
fi
requests="$(grep -cF 'self.pool_manager.request(' "$REST")" || fail "no pool_manager.request call in $REST"
sed -i 's/preload_content=False/preload_content=False, redirect=False/' "$REST"
[ "$(grep -cF 'redirect=False' "$REST")" = "$requests" ] || fail "could not add redirect=False to every request in $REST"
