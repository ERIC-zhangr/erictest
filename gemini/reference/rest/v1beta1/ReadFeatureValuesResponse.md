---
title: "ReadFeatureValuesResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse?hl=zh-cn
---

Response message for `FeaturestoreOnlineServingService.ReadFeatureValues`.

Fields

`header`

`object (Header)`

Response header.

`entityView`

`object (EntityView)`

Entity view with feature values. This may be the entity in the Featurestore if values for all Features were requested, or a projection of the entity in the Featurestore if values for only some Features were requested.

| JSON representation |
| --- |
| ``` Header ``` |

## Header

Response header with metadata for the requested `ReadFeatureValuesRequest.entity_type` and Features.

Fields

`entityType`

`string`

The resource name of the EntityType from the `ReadFeatureValuesRequest`. value format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`.

`featureDescriptors[]`

`object (FeatureDescriptor)`

List of feature metadata corresponding to each piece of `ReadFeatureValuesResponse.EntityView.data`.

| JSON representation |
| --- |
| ``` FeatureDescriptor ``` |

## FeatureDescriptor

metadata for requested Features.

Fields

`id`

`string`

feature id.

| JSON representation |
| --- |
| ``` { "id": string } ``` |

## EntityView

Entity view with feature values.

Fields

`entityId`

`string`

id of the requested entity.

`data[]`

`object (Data)`

Each piece of data holds the k requested values for one requested feature. If no values for the requested feature exist, the corresponding cell will be empty. This has the same size and is in the same order as the features from the header `ReadFeatureValuesResponse.header`.

| JSON representation |
| --- |
| ``` Data ``` |

## Data

Container to hold value(s), successive in time, for one feature from the request.

Fields

`data`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`value`

`object (FeatureValue)`

feature value if a single value is requested.

`values`

`object (FeatureValueList)`

feature values list if values, successive in time, are requested. If the requested number of values is greater than the number of existing feature values, nonexistent values are omitted instead of being returned as empty.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` FeatureValue ``` |

## FeatureValueList

Container for list of values.

Fields

`values[]`

`object (FeatureValue)`

A list of feature values. All of them should be the same data type.

| JSON representation |
| --- |
| ``` FeatureValue ``` |
