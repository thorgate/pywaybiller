docker-entrypoint.sh generate -i $1 -g python -o /openapi --skip-validate-spec

# Import generated code from the correct place
find /openapi/openapi_client -type f -exec sed -i 's/openapi_client.models/pywaybiller.openapi_client.models/g' {} +
find /openapi/openapi_client -type f -exec sed -i 's/from openapi_client/from pywaybiller.openapi_client/g' {} +

# Waybiller answers its actions (waybill create/accept/comment/..., orders, transport orders) with 303 See Other and a
# JSON body. A 3xx status that the endpoint declares in its response map is a success, not an ApiException.
sed -i 's/^\( *\)if not 200 <= response_data.status <= 299:$/\1# pywaybiller: a 3xx the endpoint declares (Waybiller: 303 See Other) is a success\n\1if not (200 <= response_data.status <= 299 or (300 <= response_data.status <= 399 and str(response_data.status) in response_types_map)):/' /openapi/openapi_client/api_client.py
if [ "$(grep -c 'str(response_data.status) in response_types_map' /openapi/openapi_client/api_client.py)" != 1 ]; then
    echo "update_schema.sh: could not patch response_deserialize in api_client.py" >&2
    exit 1
fi

# Never follow a redirect, whatever Configuration.retries is: a followed redirect would re-send the API key header to
# the Location and replace the answer with another resource. The 3xx is returned as it is.
sed -i 's/preload_content=False/preload_content=False, redirect=False/' /openapi/openapi_client/rest.py
requests="$(grep -c 'self.pool_manager.request(' /openapi/openapi_client/rest.py)"
if [ "$requests" = 0 ] || [ "$(grep -c 'redirect=False' /openapi/openapi_client/rest.py)" != "$requests" ]; then
    echo "update_schema.sh: could not add redirect=False to every request in rest.py" >&2
    exit 1
fi
