---
title: "FetchFeatureValuesResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse?hl=zh-cn
---

Response message for `FeatureOnlineStoreService.FetchFeatureValues`

Fields

`dataKey`

`object (FeatureViewDataKey)`

The data key associated with this response. Will only be populated for `FeatureOnlineStoreService.StreamingFetchFeatureValues` RPCs.

`format`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`keyValues`

`object (FeatureNameValuePairList)`

feature values in keyvalue format.

`protoStruct`

`object (Struct format)`

feature values in proto Struct format.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` FeatureViewDataKey ``` |

## FeatureNameValuePairList

Response structure in the format of key (feature name) and (feature) value pair.

Fields

`features[]`

`object (FeatureNameValuePair)`

List of feature names and values.

| JSON representation |
| --- |
| ``` FeatureNameValuePair ``` |

## FeatureNameValuePair

feature name & value pair.

Fields

`name`

`string`

feature short name.

`data`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`value`

`object (FeatureValue)`

feature value.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` FeatureValue ``` |
