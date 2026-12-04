---
title: "ListMemoriesResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ListMemoriesResponse?hl=zh-cn
---

Response message for `MemoryBankService.ListMemories`.

Fields

`memories[]`

`object (Memory)`

List of Memories in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListMemoriesRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` Memory ``` |
