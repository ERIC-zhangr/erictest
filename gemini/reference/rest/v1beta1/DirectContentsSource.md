---
title: "DirectContentsSource"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectContentsSource?hl=zh-cn
---

Defines a direct source of content from which to generate the memories.

Fields

`events[]`

`object (Event)`

Required. The source content (i.e. chat history) to generate memories from.

| JSON representation |
| --- |
| ``` Event ``` |

## Event

A single piece of conversation from which to generate memories.

Fields

`content`

`object (Content)`

Required. A single piece of content from which to generate memories.

| JSON representation |
| --- |
| ``` Content ``` |
