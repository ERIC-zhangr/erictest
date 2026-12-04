---
title: "ListLocationsRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsRequest?hl=zh-cn
---

`Locations.ListLocations` 的请求消息。

| JSON 表示法 |
| --- |
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "extraLocationTypes": [ string ] } ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 包含位置信息集合的资源（如果适用）。 |
| `filter` | `string` 用于将结果范围缩小至所需子集的过滤条件。过滤语言接受 `"displayName=tokyo"` 等字符串，[AIP-160](https://google.aip.dev/160) 中对此进行了更详细的说明。 |
| `pageSize` | `integer` 返回的结果数上限。如果未设置，则服务会选择默认值。 |
| `pageToken` | `string` 从响应中的 `nextPageToken` 字段收到的页面标记。发送该页面令牌以接收后续页面。 |
| `extraLocationTypes[]` | `string` 可选。除非另有明确说明，否则请勿使用此字段。此字段主要供内部使用。 |
