# ExternalAPIWaybillExtraFieldsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**evr_waybill_number** | **str** | EVR waybill number. | [optional] 

## Example

```python
from openapi_client.models.external_api_waybill_extra_fields_request import ExternalAPIWaybillExtraFieldsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ExternalAPIWaybillExtraFieldsRequest from a JSON string
external_api_waybill_extra_fields_request_instance = ExternalAPIWaybillExtraFieldsRequest.from_json(json)
# print the JSON string representation of the object
print(ExternalAPIWaybillExtraFieldsRequest.to_json())

# convert the object into a dict
external_api_waybill_extra_fields_request_dict = external_api_waybill_extra_fields_request_instance.to_dict()
# create an instance of ExternalAPIWaybillExtraFieldsRequest from a dict
external_api_waybill_extra_fields_request_from_dict = ExternalAPIWaybillExtraFieldsRequest.from_dict(external_api_waybill_extra_fields_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


