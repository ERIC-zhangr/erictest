---
title: "GenerateVideoResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateVideoResponse?hl=zh-cn
---

Generate video response.

Fields

`generatedSamples[](deprecated)`

`string`

> This item is deprecated!

The cloud storage uris of the generated videos.

`raiMediaFilteredReasons[]`

`string`

Returns rai failure reasons if any.

`raiMediaFilteredCount`

`integer`

Returns if any videos were filtered due to RAI policies.

| JSON representation |
| --- |
| ``` { "generatedSamples": [ string ], "raiMediaFilteredReasons": [ string ], "raiMediaFilteredCount": integer } ``` |
