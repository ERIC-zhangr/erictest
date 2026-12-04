---
title: "InstanceData"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData?hl=zh-cn
---

Instance data used to populate placeholders in a metric prompt template.

Fields

`data`

`Union type`

Supported formats for instance data. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`text`

`string`

Text data.

`contents`

`object (Contents)`

List of Gemini content data.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Contents ``` |

## Contents

List of standard Content messages from Gemini API.

Fields

`contents[]`

`object (Content)`

Optional. Repeated contents.

| JSON representation |
| --- |
| ``` Content ``` |
