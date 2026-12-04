---
title: "ExportPublisherModelResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportPublisherModelResponse?hl=zh-cn
---

Response message for `ModelGardenService.ExportPublisherModel`.

Fields

`publisherModel`

`string`

The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisherModel}@{versionId}`

`destinationUri`

`string`

The destination uri of the model weights.

| JSON representation |
| --- |
| ``` { "publisherModel": string, "destinationUri": string } ``` |
