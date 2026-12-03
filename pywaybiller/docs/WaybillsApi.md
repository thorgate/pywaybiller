# openapi_client.WaybillsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**waybills_accept_update**](WaybillsApi.md#waybills_accept_update) | **PUT** /external-api/waybills/{id}/accept/ | Accepting waybill
[**waybills_cancel_update**](WaybillsApi.md#waybills_cancel_update) | **PUT** /external-api/waybills/{id}/cancel/ | Cancelling waybill
[**waybills_comment_create**](WaybillsApi.md#waybills_comment_create) | **POST** /external-api/waybills/{id}/comment/ | Commenting waybill
[**waybills_create**](WaybillsApi.md#waybills_create) | **POST** /external-api/waybills/ | Creation of a waybill
[**waybills_files_create**](WaybillsApi.md#waybills_files_create) | **POST** /external-api/waybills/{id}/files/ | Attaching a file
[**waybills_finish_drive_create**](WaybillsApi.md#waybills_finish_drive_create) | **POST** /external-api/waybills/{id}/finish_drive/ | Completing driving
[**waybills_list**](WaybillsApi.md#waybills_list) | **GET** /external-api/waybills/ | Querying of waybills
[**waybills_refuse_update**](WaybillsApi.md#waybills_refuse_update) | **PUT** /external-api/waybills/{id}/refuse/ | Refusing waybill
[**waybills_retrieve**](WaybillsApi.md#waybills_retrieve) | **GET** /external-api/waybills/{id}/ | Querying of a single waybill
[**waybills_start_drive_create**](WaybillsApi.md#waybills_start_drive_create) | **POST** /external-api/waybills/{id}/start_drive/ | Starting driving
[**waybills_update_accepted_amounts_update**](WaybillsApi.md#waybills_update_accepted_amounts_update) | **PUT** /external-api/waybills/{id}/update_accepted_amounts/ | Updating of accepted amounts
[**waybills_update_custom_fields_update**](WaybillsApi.md#waybills_update_custom_fields_update) | **PUT** /external-api/waybills/{id}/update_custom_fields/ | Updating custom fields
[**waybills_update_dispatched_amounts_update**](WaybillsApi.md#waybills_update_dispatched_amounts_update) | **PUT** /external-api/waybills/{id}/update_dispatched_amounts/ | Updating of dispatched amounts
[**waybills_update_extra_fields_update**](WaybillsApi.md#waybills_update_extra_fields_update) | **PUT** /external-api/waybills/{id}/update_extra_fields/ | Updating extra fields


# **waybills_accept_update**
> ExternalAPIWaybillAccept waybills_accept_update(id, external_api_waybill_accept_request)

Accepting waybill

Sets the status of a waybill to `accepted`.
        Only the receiving company of the waybill is authorized to accept the waybill.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_accept import ExternalAPIWaybillAccept
from openapi_client.models.external_api_waybill_accept_request import ExternalAPIWaybillAcceptRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_accept_request = openapi_client.ExternalAPIWaybillAcceptRequest() # ExternalAPIWaybillAcceptRequest | 

    try:
        # Accepting waybill
        api_response = api_instance.waybills_accept_update(id, external_api_waybill_accept_request)
        print("The response of WaybillsApi->waybills_accept_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_accept_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_accept_request** | [**ExternalAPIWaybillAcceptRequest**](ExternalAPIWaybillAcceptRequest.md)|  | 

### Return type

[**ExternalAPIWaybillAccept**](ExternalAPIWaybillAccept.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_cancel_update**
> ExternalAPIWaybillCancel waybills_cancel_update(id, external_api_waybill_cancel_request)

Cancelling waybill

Marks waybill as `cancelled`.
        Any waybill can be cancelled except waybills with status `accepted`.
        Waybill can be cancelled by origin owner, transportation company or receiver company or its representative."
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_cancel import ExternalAPIWaybillCancel
from openapi_client.models.external_api_waybill_cancel_request import ExternalAPIWaybillCancelRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_cancel_request = openapi_client.ExternalAPIWaybillCancelRequest() # ExternalAPIWaybillCancelRequest | 

    try:
        # Cancelling waybill
        api_response = api_instance.waybills_cancel_update(id, external_api_waybill_cancel_request)
        print("The response of WaybillsApi->waybills_cancel_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_cancel_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_cancel_request** | [**ExternalAPIWaybillCancelRequest**](ExternalAPIWaybillCancelRequest.md)|  | 

### Return type

[**ExternalAPIWaybillCancel**](ExternalAPIWaybillCancel.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_comment_create**
> waybills_comment_create(id, external_api_waybill_comment_request)

Commenting waybill

Adds a comment to the waybill.
        Only companies associated with the waybill can add comments to it.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_comment_request import ExternalAPIWaybillCommentRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_comment_request = openapi_client.ExternalAPIWaybillCommentRequest() # ExternalAPIWaybillCommentRequest | 

    try:
        # Commenting waybill
        api_instance.waybills_comment_create(id, external_api_waybill_comment_request)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_comment_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_comment_request** | [**ExternalAPIWaybillCommentRequest**](ExternalAPIWaybillCommentRequest.md)|  | 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | No response body |  -  |
**303** | No response body |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_create**
> ExternalAPIWaybillCreate waybills_create(external_api_waybill_create_request)

Creation of a waybill

Creates a new waybill.<br><br>
        **NB!** IDs posted this way are IDs in your system and these are used to match objects in
        your system with objects in Waybiller.
        It is also possible to use the origin or destination ID in Waybiller
        (if you have received those via GET Origins or GET Destinations endpoints).
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_create import ExternalAPIWaybillCreate
from openapi_client.models.external_api_waybill_create_request import ExternalAPIWaybillCreateRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    external_api_waybill_create_request = openapi_client.ExternalAPIWaybillCreateRequest() # ExternalAPIWaybillCreateRequest | 

    try:
        # Creation of a waybill
        api_response = api_instance.waybills_create(external_api_waybill_create_request)
        print("The response of WaybillsApi->waybills_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **external_api_waybill_create_request** | [**ExternalAPIWaybillCreateRequest**](ExternalAPIWaybillCreateRequest.md)|  | 

### Return type

[**ExternalAPIWaybillCreate**](ExternalAPIWaybillCreate.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_files_create**
> AttachedFile waybills_files_create(id, file)

Attaching a file

Uploads a single file and attaches it to the waybill in the same way as uploading a file through the Waybiller user interface.<br><br>
The file must be of a permitted type and must not exceed the maximum upload size.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.attached_file import AttachedFile
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 'id_example' # str | The ID of the waybill.
    file = None # bytearray | 

    try:
        # Attaching a file
        api_response = api_instance.waybills_files_create(id, file)
        print("The response of WaybillsApi->waybills_files_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_files_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the waybill. | 
 **file** | **bytearray**|  | 

### Return type

[**AttachedFile**](AttachedFile.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_finish_drive_create**
> waybills_finish_drive_create(id, external_api_waybill_finish_drive_request)

Completing driving

Sets the status of a waybill to `in destination`. Waybill status has to be `in progress` to use this endpoint.
        Only the transportation company or receiving company of the waybill are authorized to move waybill to `in destination`.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_finish_drive_request import ExternalAPIWaybillFinishDriveRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_finish_drive_request = openapi_client.ExternalAPIWaybillFinishDriveRequest() # ExternalAPIWaybillFinishDriveRequest | 

    try:
        # Completing driving
        api_instance.waybills_finish_drive_create(id, external_api_waybill_finish_drive_request)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_finish_drive_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_finish_drive_request** | [**ExternalAPIWaybillFinishDriveRequest**](ExternalAPIWaybillFinishDriveRequest.md)|  | 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | No response body |  -  |
**303** | No response body |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_list**
> PaginatedExternalAPIWaybillListList waybills_list(cancelled_timestamp=cancelled_timestamp, cancelled_timestamp__gt=cancelled_timestamp__gt, cancelled_timestamp__gte=cancelled_timestamp__gte, cancelled_timestamp__isnull=cancelled_timestamp__isnull, cancelled_timestamp__lt=cancelled_timestamp__lt, cancelled_timestamp__lte=cancelled_timestamp__lte, confirmed_timestamp=confirmed_timestamp, confirmed_timestamp__gt=confirmed_timestamp__gt, confirmed_timestamp__gte=confirmed_timestamp__gte, confirmed_timestamp__isnull=confirmed_timestamp__isnull, confirmed_timestamp__lt=confirmed_timestamp__lt, confirmed_timestamp__lte=confirmed_timestamp__lte, destination_ids=destination_ids, destination_name=destination_name, destination_timestamp=destination_timestamp, dispatcher_timestamp__gt=dispatcher_timestamp__gt, dispatcher_timestamp__lt=dispatcher_timestamp__lt, driver_timestamp=driver_timestamp, driver_timestamp__gt=driver_timestamp__gt, driver_timestamp__gte=driver_timestamp__gte, driver_timestamp__isnull=driver_timestamp__isnull, driver_timestamp__lt=driver_timestamp__lt, driver_timestamp__lte=driver_timestamp__lte, limit=limit, number=number, number__contains=number__contains, number__icontains=number__icontains, number__iexact=number__iexact, offset=offset, origin_ids=origin_ids, origin_name=origin_name, origin_name__contains=origin_name__contains, origin_name__icontains=origin_name__icontains, origin_name__iexact=origin_name__iexact, raw_destination_ids=raw_destination_ids, raw_id__gt=raw_id__gt, raw_origin_ids=raw_origin_ids, receiver_company_name=receiver_company_name, shipper_company_name=shipper_company_name, status=status, status__gt=status__gt, status__gte=status__gte, status__in=status__in, status__lt=status__lt, status__lte=status__lte, transportation_company_name=transportation_company_name, transportation_cost_confirmed_at_timestamp__gt=transportation_cost_confirmed_at_timestamp__gt, transportation_cost_confirmed_at_timestamp__lt=transportation_cost_confirmed_at_timestamp__lt, truck_reg_number=truck_reg_number)

Querying of waybills

Returns all waybills associated with your company, according to the specified filters.<br><br>
        **NB!** When no filters are provided, only waybills from the past 30 days (based on the `dispatcher_timestamp`)
        are returned. Providing any filter overrides this default and enables queries of arbitrary periods.<br>
        All timestamp filters must be in ISO 8601 format
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.paginated_external_api_waybill_list_list import PaginatedExternalAPIWaybillListList
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    cancelled_timestamp = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the cancelled timestamp equals the specified value. (optional)
    cancelled_timestamp__gt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the cancelled timestamp is greater than the specified value. (optional)
    cancelled_timestamp__gte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the cancelled timestamp is greater than or equal to the specified value. (optional)
    cancelled_timestamp__isnull = True # bool | When true, returns waybills where the cancelled timestamp is null; when false, only those with a value. (optional)
    cancelled_timestamp__lt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the cancelled timestamp is less than the specified value. (optional)
    cancelled_timestamp__lte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the cancelled timestamp is less than or equal to the specified value. (optional)
    confirmed_timestamp = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the confirmed timestamp equals the specified value. (optional)
    confirmed_timestamp__gt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the confirmed timestamp is greater than the specified value. (optional)
    confirmed_timestamp__gte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the confirmed timestamp is greater than or equal to the specified value. (optional)
    confirmed_timestamp__isnull = True # bool | When true, returns waybills where the confirmed timestamp is null; when false, only those with a value. (optional)
    confirmed_timestamp__lt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the confirmed timestamp is less than the specified value. (optional)
    confirmed_timestamp__lte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the confirmed timestamp is less than or equal to the specified value. (optional)
    destination_ids = 'destination_ids_example' # str | Filters waybills with a specified list of destination IDs from your system. Multiple values may be separated by commas. (optional)
    destination_name = 'destination_name_example' # str | Filters waybills by the final destination name. Multiple values may be separated by commas. (optional)
    destination_timestamp = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the destination timestamp equals the specified value. The value must be in ISO 8601 format. (optional)
    dispatcher_timestamp__gt = 'dispatcher_timestamp__gt_example' # str | Filters waybills where the dispatcher timestamp is greater than the specified value. (optional)
    dispatcher_timestamp__lt = 'dispatcher_timestamp__lt_example' # str | Filters waybills where the dispatcher timestamp is less than the specified value. (optional)
    driver_timestamp = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the driver timestamp equals the specified value. (optional)
    driver_timestamp__gt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the driver timestamp is greater than the specified value. (optional)
    driver_timestamp__gte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the driver timestamp is greater than or equal to the specified value. (optional)
    driver_timestamp__isnull = True # bool | When true, returns waybills where the driver timestamp is null; when false, only those with a value. (optional)
    driver_timestamp__lt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the driver timestamp is less than the specified value. (optional)
    driver_timestamp__lte = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the driver timestamp is less than or equal to the specified value. (optional)
    limit = 30 # int | Maximum number of objects to return per page (optional) (default to 30)
    number = 'number_example' # str | Filters waybills where the waybill number equals the specified value. (optional)
    number__contains = 'number__contains_example' # str | Filters waybills where the waybill number contains the specified substring. (optional)
    number__icontains = 'number__icontains_example' # str | Filters waybills where the waybill number contains the specified substring (case-insensitive). (optional)
    number__iexact = 'number__iexact_example' # str | Filters waybills where the waybill number equals the specified value (case-insensitive). (optional)
    offset = 0 # int | The initial index from which to return the results (optional) (default to 0)
    origin_ids = 'origin_ids_example' # str | Filters waybills with a specified list of origin IDs from your system. Multiple values may be separated by commas. (optional)
    origin_name = 'origin_name_example' # str | Filters waybills where the origin name equals the specified value. (optional)
    origin_name__contains = 'origin_name__contains_example' # str | Filters waybills where the origin name contains the specified substring. (optional)
    origin_name__icontains = 'origin_name__icontains_example' # str | Filters waybills where the origin name contains the specified substring (case-insensitive). (optional)
    origin_name__iexact = 'origin_name__iexact_example' # str | Filters waybills where the origin name equals the specified value (case-insensitive). (optional)
    raw_destination_ids = 'raw_destination_ids_example' # str | Filters waybills with a specified list of raw destination IDs. Multiple values may be separated by commas. (optional)
    raw_id__gt = 56 # int | Filters objects whose Waybiller (raw) ID is greater than the specified value (optional)
    raw_origin_ids = 'raw_origin_ids_example' # str | Filters waybills with a specified list of raw origin IDs. Multiple values may be separated by commas. (optional)
    receiver_company_name = 'receiver_company_name_example' # str | Filters waybills by the receiver (final destination) company name. Multiple values may be separated by commas. (optional)
    shipper_company_name = 'shipper_company_name_example' # str | Filters waybills by the dispatcher (shipper) company name. Multiple values may be separated by commas. (optional)
    status = 56 # int | Filters waybills where the waybill status equals the specified value. (optional)
    status__gt = 56 # int | Filters waybills where the waybill status is greater than the specified value. (optional)
    status__gte = 56 # int | Filters waybills where the waybill status is greater than or equal to the specified value. (optional)
    status__in = 'status__in_example' # str | Filters waybills where the waybill status matches any of the comma-separated values. (optional)
    status__lt = 56 # int | Filters waybills where the waybill status is less than the specified value. (optional)
    status__lte = 56 # int | Filters waybills where the waybill status is less than or equal to the specified value. (optional)
    transportation_company_name = 'transportation_company_name_example' # str | Filters waybills by the transportation (driver) company name. Multiple values may be separated by commas. (optional)
    transportation_cost_confirmed_at_timestamp__gt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the transportation cost confirmed timestamp is greater than the specified value. (optional)
    transportation_cost_confirmed_at_timestamp__lt = '2013-10-20T19:20:30+01:00' # datetime | Filters waybills where the transportation cost confirmed timestamp is less than the specified value. (optional)
    truck_reg_number = 'truck_reg_number_example' # str | Filters waybills by the confirmed truck registration number. Multiple values may be separated by commas. (optional)

    try:
        # Querying of waybills
        api_response = api_instance.waybills_list(cancelled_timestamp=cancelled_timestamp, cancelled_timestamp__gt=cancelled_timestamp__gt, cancelled_timestamp__gte=cancelled_timestamp__gte, cancelled_timestamp__isnull=cancelled_timestamp__isnull, cancelled_timestamp__lt=cancelled_timestamp__lt, cancelled_timestamp__lte=cancelled_timestamp__lte, confirmed_timestamp=confirmed_timestamp, confirmed_timestamp__gt=confirmed_timestamp__gt, confirmed_timestamp__gte=confirmed_timestamp__gte, confirmed_timestamp__isnull=confirmed_timestamp__isnull, confirmed_timestamp__lt=confirmed_timestamp__lt, confirmed_timestamp__lte=confirmed_timestamp__lte, destination_ids=destination_ids, destination_name=destination_name, destination_timestamp=destination_timestamp, dispatcher_timestamp__gt=dispatcher_timestamp__gt, dispatcher_timestamp__lt=dispatcher_timestamp__lt, driver_timestamp=driver_timestamp, driver_timestamp__gt=driver_timestamp__gt, driver_timestamp__gte=driver_timestamp__gte, driver_timestamp__isnull=driver_timestamp__isnull, driver_timestamp__lt=driver_timestamp__lt, driver_timestamp__lte=driver_timestamp__lte, limit=limit, number=number, number__contains=number__contains, number__icontains=number__icontains, number__iexact=number__iexact, offset=offset, origin_ids=origin_ids, origin_name=origin_name, origin_name__contains=origin_name__contains, origin_name__icontains=origin_name__icontains, origin_name__iexact=origin_name__iexact, raw_destination_ids=raw_destination_ids, raw_id__gt=raw_id__gt, raw_origin_ids=raw_origin_ids, receiver_company_name=receiver_company_name, shipper_company_name=shipper_company_name, status=status, status__gt=status__gt, status__gte=status__gte, status__in=status__in, status__lt=status__lt, status__lte=status__lte, transportation_company_name=transportation_company_name, transportation_cost_confirmed_at_timestamp__gt=transportation_cost_confirmed_at_timestamp__gt, transportation_cost_confirmed_at_timestamp__lt=transportation_cost_confirmed_at_timestamp__lt, truck_reg_number=truck_reg_number)
        print("The response of WaybillsApi->waybills_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cancelled_timestamp** | **datetime**| Filters waybills where the cancelled timestamp equals the specified value. | [optional] 
 **cancelled_timestamp__gt** | **datetime**| Filters waybills where the cancelled timestamp is greater than the specified value. | [optional] 
 **cancelled_timestamp__gte** | **datetime**| Filters waybills where the cancelled timestamp is greater than or equal to the specified value. | [optional] 
 **cancelled_timestamp__isnull** | **bool**| When true, returns waybills where the cancelled timestamp is null; when false, only those with a value. | [optional] 
 **cancelled_timestamp__lt** | **datetime**| Filters waybills where the cancelled timestamp is less than the specified value. | [optional] 
 **cancelled_timestamp__lte** | **datetime**| Filters waybills where the cancelled timestamp is less than or equal to the specified value. | [optional] 
 **confirmed_timestamp** | **datetime**| Filters waybills where the confirmed timestamp equals the specified value. | [optional] 
 **confirmed_timestamp__gt** | **datetime**| Filters waybills where the confirmed timestamp is greater than the specified value. | [optional] 
 **confirmed_timestamp__gte** | **datetime**| Filters waybills where the confirmed timestamp is greater than or equal to the specified value. | [optional] 
 **confirmed_timestamp__isnull** | **bool**| When true, returns waybills where the confirmed timestamp is null; when false, only those with a value. | [optional] 
 **confirmed_timestamp__lt** | **datetime**| Filters waybills where the confirmed timestamp is less than the specified value. | [optional] 
 **confirmed_timestamp__lte** | **datetime**| Filters waybills where the confirmed timestamp is less than or equal to the specified value. | [optional] 
 **destination_ids** | **str**| Filters waybills with a specified list of destination IDs from your system. Multiple values may be separated by commas. | [optional] 
 **destination_name** | **str**| Filters waybills by the final destination name. Multiple values may be separated by commas. | [optional] 
 **destination_timestamp** | **datetime**| Filters waybills where the destination timestamp equals the specified value. The value must be in ISO 8601 format. | [optional] 
 **dispatcher_timestamp__gt** | **str**| Filters waybills where the dispatcher timestamp is greater than the specified value. | [optional] 
 **dispatcher_timestamp__lt** | **str**| Filters waybills where the dispatcher timestamp is less than the specified value. | [optional] 
 **driver_timestamp** | **datetime**| Filters waybills where the driver timestamp equals the specified value. | [optional] 
 **driver_timestamp__gt** | **datetime**| Filters waybills where the driver timestamp is greater than the specified value. | [optional] 
 **driver_timestamp__gte** | **datetime**| Filters waybills where the driver timestamp is greater than or equal to the specified value. | [optional] 
 **driver_timestamp__isnull** | **bool**| When true, returns waybills where the driver timestamp is null; when false, only those with a value. | [optional] 
 **driver_timestamp__lt** | **datetime**| Filters waybills where the driver timestamp is less than the specified value. | [optional] 
 **driver_timestamp__lte** | **datetime**| Filters waybills where the driver timestamp is less than or equal to the specified value. | [optional] 
 **limit** | **int**| Maximum number of objects to return per page | [optional] [default to 30]
 **number** | **str**| Filters waybills where the waybill number equals the specified value. | [optional] 
 **number__contains** | **str**| Filters waybills where the waybill number contains the specified substring. | [optional] 
 **number__icontains** | **str**| Filters waybills where the waybill number contains the specified substring (case-insensitive). | [optional] 
 **number__iexact** | **str**| Filters waybills where the waybill number equals the specified value (case-insensitive). | [optional] 
 **offset** | **int**| The initial index from which to return the results | [optional] [default to 0]
 **origin_ids** | **str**| Filters waybills with a specified list of origin IDs from your system. Multiple values may be separated by commas. | [optional] 
 **origin_name** | **str**| Filters waybills where the origin name equals the specified value. | [optional] 
 **origin_name__contains** | **str**| Filters waybills where the origin name contains the specified substring. | [optional] 
 **origin_name__icontains** | **str**| Filters waybills where the origin name contains the specified substring (case-insensitive). | [optional] 
 **origin_name__iexact** | **str**| Filters waybills where the origin name equals the specified value (case-insensitive). | [optional] 
 **raw_destination_ids** | **str**| Filters waybills with a specified list of raw destination IDs. Multiple values may be separated by commas. | [optional] 
 **raw_id__gt** | **int**| Filters objects whose Waybiller (raw) ID is greater than the specified value | [optional] 
 **raw_origin_ids** | **str**| Filters waybills with a specified list of raw origin IDs. Multiple values may be separated by commas. | [optional] 
 **receiver_company_name** | **str**| Filters waybills by the receiver (final destination) company name. Multiple values may be separated by commas. | [optional] 
 **shipper_company_name** | **str**| Filters waybills by the dispatcher (shipper) company name. Multiple values may be separated by commas. | [optional] 
 **status** | **int**| Filters waybills where the waybill status equals the specified value. | [optional] 
 **status__gt** | **int**| Filters waybills where the waybill status is greater than the specified value. | [optional] 
 **status__gte** | **int**| Filters waybills where the waybill status is greater than or equal to the specified value. | [optional] 
 **status__in** | **str**| Filters waybills where the waybill status matches any of the comma-separated values. | [optional] 
 **status__lt** | **int**| Filters waybills where the waybill status is less than the specified value. | [optional] 
 **status__lte** | **int**| Filters waybills where the waybill status is less than or equal to the specified value. | [optional] 
 **transportation_company_name** | **str**| Filters waybills by the transportation (driver) company name. Multiple values may be separated by commas. | [optional] 
 **transportation_cost_confirmed_at_timestamp__gt** | **datetime**| Filters waybills where the transportation cost confirmed timestamp is greater than the specified value. | [optional] 
 **transportation_cost_confirmed_at_timestamp__lt** | **datetime**| Filters waybills where the transportation cost confirmed timestamp is less than the specified value. | [optional] 
 **truck_reg_number** | **str**| Filters waybills by the confirmed truck registration number. Multiple values may be separated by commas. | [optional] 

### Return type

[**PaginatedExternalAPIWaybillListList**](PaginatedExternalAPIWaybillListList.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_refuse_update**
> ExternalAPIWaybillRefuse waybills_refuse_update(id, external_api_waybill_refuse_request)

Refusing waybill

Marks waybill as `refused` in destination and sets the status of waybill to in progress again.
        If new destination is provided, then new destination is set for the waybill.
        Only the transportation company or receiving company of the waybill are authorized to refuse the waybill.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_refuse import ExternalAPIWaybillRefuse
from openapi_client.models.external_api_waybill_refuse_request import ExternalAPIWaybillRefuseRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_refuse_request = openapi_client.ExternalAPIWaybillRefuseRequest() # ExternalAPIWaybillRefuseRequest | 

    try:
        # Refusing waybill
        api_response = api_instance.waybills_refuse_update(id, external_api_waybill_refuse_request)
        print("The response of WaybillsApi->waybills_refuse_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_refuse_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_refuse_request** | [**ExternalAPIWaybillRefuseRequest**](ExternalAPIWaybillRefuseRequest.md)|  | 

### Return type

[**ExternalAPIWaybillRefuse**](ExternalAPIWaybillRefuse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_retrieve**
> ExternalAPIWaybillRetrieve waybills_retrieve(id)

Querying of a single waybill

Returns a waybill with the specified ID. Only companies associated with the waybill can query it.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_retrieve import ExternalAPIWaybillRetrieve
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 'id_example' # str | The ID of the waybill queried.

    try:
        # Querying of a single waybill
        api_response = api_instance.waybills_retrieve(id)
        print("The response of WaybillsApi->waybills_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the waybill queried. | 

### Return type

[**ExternalAPIWaybillRetrieve**](ExternalAPIWaybillRetrieve.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_start_drive_create**
> ExternalAPIWaybillStartDrive waybills_start_drive_create(id, external_api_waybill_start_drive_request)

Starting driving

Sets the status of a waybill to `in progress`. Waybill status has to be `created` to use this endpoint. Only
        the transportation company or receiving company of the waybill are authorized to move waybill to `in
        progress`.<br><br>
        **NB!** Destination needs to belong to the receiving company in case the origin’s
        `feature_waybill_destination_changing_disabled_for_drivers` flag is set to `True`.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_start_drive import ExternalAPIWaybillStartDrive
from openapi_client.models.external_api_waybill_start_drive_request import ExternalAPIWaybillStartDriveRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_start_drive_request = openapi_client.ExternalAPIWaybillStartDriveRequest() # ExternalAPIWaybillStartDriveRequest | 

    try:
        # Starting driving
        api_response = api_instance.waybills_start_drive_create(id, external_api_waybill_start_drive_request)
        print("The response of WaybillsApi->waybills_start_drive_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_start_drive_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_start_drive_request** | [**ExternalAPIWaybillStartDriveRequest**](ExternalAPIWaybillStartDriveRequest.md)|  | 

### Return type

[**ExternalAPIWaybillStartDrive**](ExternalAPIWaybillStartDrive.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_update_accepted_amounts_update**
> ExternalAPIWaybillAcceptedAmounts waybills_update_accepted_amounts_update(id, external_api_waybill_accepted_amounts_request)

Updating of accepted amounts

Sets the accepted amounts for the waybill.
        Optional `accepted_assortment_id` can be used when the accepted assortment differs from the dispatched one.
        In this case, you must still provide `assortment_id` matching the dispatched assortment.
        Authorized only for the receiving company of the waybill.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_accepted_amounts import ExternalAPIWaybillAcceptedAmounts
from openapi_client.models.external_api_waybill_accepted_amounts_request import ExternalAPIWaybillAcceptedAmountsRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_accepted_amounts_request = openapi_client.ExternalAPIWaybillAcceptedAmountsRequest() # ExternalAPIWaybillAcceptedAmountsRequest | 

    try:
        # Updating of accepted amounts
        api_response = api_instance.waybills_update_accepted_amounts_update(id, external_api_waybill_accepted_amounts_request)
        print("The response of WaybillsApi->waybills_update_accepted_amounts_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_update_accepted_amounts_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_accepted_amounts_request** | [**ExternalAPIWaybillAcceptedAmountsRequest**](ExternalAPIWaybillAcceptedAmountsRequest.md)|  | 

### Return type

[**ExternalAPIWaybillAcceptedAmounts**](ExternalAPIWaybillAcceptedAmounts.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_update_custom_fields_update**
> Dict[str, WaybillsUpdateCustomFieldsUpdateRequestValue] waybills_update_custom_fields_update(id, request_body=request_body)

Updating custom fields

Updates custom fields defined by the customer support.<br>
        The values of the fields must match the type assigned to the field. If the field is of type `timestamp`,
        the value must be an integer representing the timestamp in milliseconds.<br>
        Fields your company does not own are ignored: they are skipped and the remaining values are still saved.<br>
        A field your company owns cannot be changed while any of the companies owning it has locked its custom fields
        on the waybill; resending the current value of a locked field is allowed. If any submitted value is locked or
        invalid, the response is `400` with an error per field and none of the submitted values are saved.<br>
        Locking and unlocking custom fields is not currently available through the API and must be done in the main app.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.waybills_update_custom_fields_update_request_value import WaybillsUpdateCustomFieldsUpdateRequestValue
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    request_body = {"moisture":5.7,"comment":"Good quality","temperature":20} # Dict[str, WaybillsUpdateCustomFieldsUpdateRequestValue] |  (optional)

    try:
        # Updating custom fields
        api_response = api_instance.waybills_update_custom_fields_update(id, request_body=request_body)
        print("The response of WaybillsApi->waybills_update_custom_fields_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_update_custom_fields_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **request_body** | [**Dict[str, WaybillsUpdateCustomFieldsUpdateRequestValue]**](WaybillsUpdateCustomFieldsUpdateRequestValue.md)|  | [optional] 

### Return type

[**Dict[str, WaybillsUpdateCustomFieldsUpdateRequestValue]**](WaybillsUpdateCustomFieldsUpdateRequestValue.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_update_dispatched_amounts_update**
> ExternalAPIWaybillDispatchedAmounts waybills_update_dispatched_amounts_update(id, external_api_waybill_dispatched_amounts_request)

Updating of dispatched amounts

Updates dispatched amounts for the waybill.<br>
        Generally only authorized for the origin company of the waybill,
        unless the Waybiller team has given the key a permission to update the dispatched weights as a receiver as well.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_dispatched_amounts import ExternalAPIWaybillDispatchedAmounts
from openapi_client.models.external_api_waybill_dispatched_amounts_request import ExternalAPIWaybillDispatchedAmountsRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_dispatched_amounts_request = openapi_client.ExternalAPIWaybillDispatchedAmountsRequest() # ExternalAPIWaybillDispatchedAmountsRequest | 

    try:
        # Updating of dispatched amounts
        api_response = api_instance.waybills_update_dispatched_amounts_update(id, external_api_waybill_dispatched_amounts_request)
        print("The response of WaybillsApi->waybills_update_dispatched_amounts_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_update_dispatched_amounts_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_dispatched_amounts_request** | [**ExternalAPIWaybillDispatchedAmountsRequest**](ExternalAPIWaybillDispatchedAmountsRequest.md)|  | 

### Return type

[**ExternalAPIWaybillDispatchedAmounts**](ExternalAPIWaybillDispatchedAmounts.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **waybills_update_extra_fields_update**
> ExternalAPIWaybillExtraFields waybills_update_extra_fields_update(id, external_api_waybill_extra_fields_request=external_api_waybill_extra_fields_request)

Updating extra fields

Sets system fields of the waybill that are not editable otherwise.<br>
        Available only to the owner of the waybill's origin, with an API key that is granted setting the waybill extra
        fields; ask the customer support to grant it. Works in any waybill status, including `cancelled` and
        `confirmed`.<br>
        Send only the fields to change: a value overwrites the current one and `null` clears it, and omitted fields
        keep their values. A field that cannot be set or an invalid value fails the whole request with `400` and an
        error per field, and none of the values are saved.<br>
        `evr_waybill_number` is a string of up to 64 characters, which may contain only the letters `A`-`Z` and
        `a`-`z`, the digits `0`-`9` and `-`, and must start with a letter or a digit.<br>
        The response contains the current values of all fields that can be set.
        

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import openapi_client
from openapi_client.models.external_api_waybill_extra_fields import ExternalAPIWaybillExtraFields
from openapi_client.models.external_api_waybill_extra_fields_request import ExternalAPIWaybillExtraFieldsRequest
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.WaybillsApi(api_client)
    id = 56 # int | A unique integer value identifying this waybill.
    external_api_waybill_extra_fields_request = {"evr_waybill_number":"VNS6821258"} # ExternalAPIWaybillExtraFieldsRequest |  (optional)

    try:
        # Updating extra fields
        api_response = api_instance.waybills_update_extra_fields_update(id, external_api_waybill_extra_fields_request=external_api_waybill_extra_fields_request)
        print("The response of WaybillsApi->waybills_update_extra_fields_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WaybillsApi->waybills_update_extra_fields_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this waybill. | 
 **external_api_waybill_extra_fields_request** | [**ExternalAPIWaybillExtraFieldsRequest**](ExternalAPIWaybillExtraFieldsRequest.md)|  | [optional] 

### Return type

[**ExternalAPIWaybillExtraFields**](ExternalAPIWaybillExtraFields.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**303** |  |  * Location - Querying of the updated waybill. <br>  |
**403** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

