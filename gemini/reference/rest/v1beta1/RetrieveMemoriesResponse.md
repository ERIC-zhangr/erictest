---
title: "RetrieveMemoriesResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse?hl=zh-cn
---

Response message for `MemoryBankService.RetrieveMemories`.

Fields

`retrievedMemories[]`

`object (RetrievedMemory)`

The retrieved memories.

`nextPageToken`

`string`

A token that can be sent as `pageToken` to retrieve the next page. If this field is omitted, there are no subsequent pages. This token is not set if similarity search was used for retrieval.

| JSON representation |
| --- |
| ``` RetrievedMemory ``` |

## RetrievedMemory

A retrieved memory.

Fields

`memory`

`object (Memory)`

The retrieved Memory.

`distance`

`number`

The distance between the query and the retrieved Memory. Smaller values indicate more similar memories. This is only set if similarity search was used for retrieval.

| JSON representation |
| --- |
| ``` Memory ``` |
