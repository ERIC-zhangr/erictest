---
title: "SetIamPolicyRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/SetIamPolicyRequest?hl=zh-cn
---

Request message for `featurestores.setIamPolicy` method.

Fields

`resource`

`string`

REQUIRED: The resource for which the policy is being specified. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

`policy`

`object (Policy)`

REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them.

| JSON representation |
| --- |
| ``` Policy ``` |
