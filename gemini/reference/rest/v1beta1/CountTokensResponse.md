---
title: "CountTokensResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CountTokensResponse?hl=zh-cn
---

Response message for `PredictionService.CountTokens`.

Fields

`totalTokens`

`integer`

The total number of tokens counted across all instances from the request.

`totalBillableCharacters`

`integer`

The total number of billable characters counted across all instances from the request.

`promptTokensDetails[]`

`object (ModalityTokenCount)`

Output only. List of modalities that were processed in the request input.

| JSON representation |
| --- |
| ``` ModalityTokenCount ``` |
