---
title: "CodeExecutionCallArguments"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments?hl=zh-cn
---

The arguments to pass to the code execution.

Fields

`language`

`enum (Language)`

Programming language of the `code`.

`code`

`string`

The code to be executed.

| JSON representation |
| --- |
| ``` Language ``` |

## Language

Supported programming languages for the generated code.

| Enums |  |
| --- | --- |
| `LANGUAGE_UNSPECIFIED` | Unspecified language. This value should not be used. |
| `PYTHON` | Python >= 3.10, with numpy and simpy available. |
