---
title: "CheckTrialEarlyStoppingStateMetatdata"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CheckTrialEarlyStoppingStateMetatdata?hl=zh-cn
---

This message will be placed in the metadata field of a google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.

Fields

`genericMetadata`

`object (GenericOperationMetadata)`

Operation metadata for suggesting Trials.

`study`

`string`

The name of the Study that the Trial belongs to.

`trial`

`string`

The Trial name.

| JSON representation |
| --- |
| ``` GenericOperationMetadata ``` |
