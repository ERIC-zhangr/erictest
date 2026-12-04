---
title: "TextExtractionPredictionInstance"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionPredictionInstance?hl=zh-cn
---

Prediction input format for Text Extraction.

Fields

`content`

`string`

The text snippet to make the predictions on.

`mimeType`

`string`

The MIME type of the text snippet. The supported MIME types are listed below. - text/plain

`key`

`string`

This field is only used for batch prediction. If a key is provided, the batch prediction result will by mapped to this key. If omitted, then the batch prediction result will contain the entire input instance. Agent Platform will not check if keys in the request are duplicates, so it is up to the caller to ensure the keys are unique.

| JSON representation |
| --- |
| ``` { "content": string, "mimeType": string, "key": string } ``` |
