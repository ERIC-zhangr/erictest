---
title: "GetIamPolicyRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GetIamPolicyRequest?hl=zh-cn
---

Request message for `featurestores.getIamPolicy` method.

Fields

`resource`

`string`

REQUIRED: The resource for which the policy is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

`options`

`object (GetPolicyOptions)`

OPTIONAL: A `GetPolicyOptions` object for specifying options to `featurestores.getIamPolicy`.

| JSON representation |
| --- |
| ``` GetPolicyOptions ``` |

## GetPolicyOptions

Encapsulates settings provided to featurestores.getIamPolicy.

Fields

`requestedPolicyVersion`

`integer`

Optional. The maximum policy version that will be used to format the policy.

Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.

Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.

The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.

To learn which resources support conditions in their IAM policies, see the [IAM documentation](https://cloud.google.com/iam/help/conditions/resource-policies).

| JSON representation |
| --- |
| ``` { "requestedPolicyVersion": integer } ``` |
