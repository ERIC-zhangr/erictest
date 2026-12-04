---
title: "Method: projects.locations.instances.restore"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore?hl=zh-cn
---

instances.restore 从 BackupSource 恢复实例。

### HTTP 请求

`POST https://notebooks.googleapis.com/v2/{name}:restore`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.update` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Snapshot ``` |

| 字段 |  |
| --- | --- |
| 要从中恢复的来源。以下是互斥字段的列表。在响应中，最多只能设置以下字段之一： |  |
| `snapshot` | `object (Snapshot)` 将用于恢复的快照。 |
| 互斥字段的结束。 |  |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

## 快照

快照表示用于恢复 Workbench 实例的数据磁盘的快照。引用：compute/v1/projects/{projectId}/global/snapshots/{snapshotId}

| JSON 表示法 |
| --- |
| ``` { "snapshotId": string, "projectId": string } ``` |

| 字段 |  |
| --- | --- |
| `snapshotId` | `string` 必需。快照的 ID。 |
| `projectId` | `string` 必需。相应快照的项目 ID。 |
