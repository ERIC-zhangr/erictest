---
title: "WaitOperationRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/WaitOperationRequest?hl=zh-cn
---

The request message for `Operations.WaitOperation`.

Fields

`name`

`string`

The name of the operation resource to wait on.

`timeout`

`string (Duration format)`

The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used.

A duration in seconds with up to nine fractional digits, ending with '`s`'. Example: `"3.5s"`.

| JSON representation |
| --- |
| ``` { "name": string, "timeout": string } ``` |
