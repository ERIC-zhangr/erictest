---
title: "Package google.cloud.location"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location?hl=zh-cn
---

## 索引

- `Locations`（接口）
- `GetLocationRequest`（消息）
- `ListLocationsRequest`（消息）
- `ListLocationsResponse`（消息）
- `Location`（消息）

## 位置

一个抽象接口，提供服务的位置信息。服务专属元数据是通过 `Location.metadata` 字段提供的。

| GetLocation |
| --- |
| `rpc GetLocation(GetLocationRequest) returns (Location)` 获取位置相关信息。 授权范围 需要以下 OAuth 范围之一： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/notebooks` 如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。 |

| ListLocations |
| --- |
| `rpc ListLocations(ListLocationsRequest) returns (ListLocationsResponse)` 列出有关此服务所支持位置的信息。 此方法会根据 `ListLocationsRequest.name` 字段中提供的资源范围列出位置： - **全球位置**：如果 `name` 为空，该方法会列出所有项目可用的公开位置。 - **项目特定的位置**：如果 `name` 采用 `projects/{project}` 格式，该方法会列出对相应特定项目可见的位置。这包括为项目启用的公开、私享或其他项目专用位置。 对于 gRPC 和客户端库实现，资源名称作为 `name` 字段传递。对于直接服务调用，资源名称会根据具体的服务实现和版本纳入请求路径中。 授权范围 需要以下 OAuth 范围之一： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/notebooks` 如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。 |

## GetLocationRequest

`Locations.GetLocation` 的请求消息。

| 字段 |  |
| --- | --- |
| `name` | `string` 位置对应的资源名称。 |

## ListLocationsRequest

`Locations.ListLocations` 的请求消息。

| 字段 |  |
| --- | --- |
| `name` | `string` 包含位置信息集合的资源（如果适用）。 |
| `filter` | `string` 用于将结果范围缩小至所需子集的过滤条件。过滤语言接受 `"displayName=tokyo"` 等字符串，[AIP-160](https://google.aip.dev/160) 中对此进行了更详细的说明。 |
| `page_size` | `int32` 返回的结果数上限。如果未设置，则服务会选择默认值。 |
| `page_token` | `string` 从响应中的 `next_page_token` 字段收到的页面标记。发送该页面令牌以接收后续页面。 |
| `extra_location_types[]` | `string` 可选。除非另有明确说明，否则请勿使用此字段。此字段主要供内部使用。 |

## ListLocationsResponse

`Locations.ListLocations` 的响应消息。

| 字段 |  |
| --- | --- |
| `locations[]` | `Location` 与请求中指定的过滤条件匹配的位置列表。 |
| `next_page_token` | `string` 标准列表下一页令牌。 |

## 位置

代表 Google Cloud 位置的资源。

| 字段 |  |
| --- | --- |
| `name` | `string` 位置对应的资源名称，可能因实现方式而异。例如 `"projects/example-project/locations/us-east1"` |
| `location_id` | `string` 此位置的规范 ID。例如：`"us-east1"`。 |
| `display_name` | `string` 此位置的易记名称，通常是附近城市的名称。例如，“Tokyo”。 |
| `labels` | `map<string, string>` 此位置的跨服务属性。例如， ``` {"cloud.googleapis.com/region": "us-east1"} ``` |
| `metadata` | `Any` 服务专属元数据。例如，指定位置的可用容量。 |
