---
title: "TestIamPermissionsRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TestIamPermissionsRequest?hl=zh-cn
---

Request message for `featurestores.testIamPermissions` method.

Fields

`resource`

`string`

REQUIRED: The resource for which the policy detail is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

`permissions[]`

`string`

The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see [IAM Overview](https://cloud.google.com/iam/docs/overview#permissions).

| JSON representation |
| --- |
| ``` { "resource": string, "permissions": [ string ] } ``` |
