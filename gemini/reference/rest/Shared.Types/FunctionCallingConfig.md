---
title: "FunctionCallingConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionCallingConfig?hl=zh-cn
---

Function calling config.

Fields

`mode`

`enum (Mode)`

Optional. Function calling mode.

`allowedFunctionNames[]`

`string`

Optional. Function names to call. Only set when the Mode is ANY. Function names should match `FunctionDeclaration.name`. With mode set to ANY, model will predict a function call from the set of function names provided.

`streamFunctionCallArguments`

`boolean`

Optional. When set to true, arguments of a single function call will be streamed out in multiple parts/contents/responses. Partial parameter results will be returned in the `FunctionCall.partial_args` field.

| JSON representation |
| --- |
| ``` Mode ``` |
