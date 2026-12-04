---
title: "FeatureViewDataKey"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey?hl=zh-cn
---

Lookup key for a feature view.

Fields

`key_oneof`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`key`

`string`

String key to use for lookup.

`compositeKey`

`object (CompositeKey)`

The actual Entity id will be composed from this struct. This should match with the way id is defined in the FeatureView spec.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` CompositeKey ``` |

## CompositeKey

id that is comprised from several parts (columns).

Fields

`parts[]`

`string`

Parts to construct Entity id. Should match with the same id columns as defined in FeatureView in the same order.

| JSON representation |
| --- |
| ``` { "parts": [ string ] } ``` |
