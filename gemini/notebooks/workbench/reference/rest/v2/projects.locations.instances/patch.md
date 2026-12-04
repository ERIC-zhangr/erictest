---
title: "Method: projects.locations.instances.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch?hl=zh-cn
---

instances.patch 会更新实例。

### HTTP 请求

`PATCH https://notebooks.googleapis.com/v2/{instance.name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `instance.name` | `string` 仅限输出。标识符。相应笔记本实例的名称。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `updateMask` | `string (FieldMask format)` 必需。用于更新实例的掩码。可更新的字段： - `labels` - `gceSetup.min_cpu_platform` - `gceSetup.metadata` - `gceSetup.machine_type` - `gceSetup.accelerator_configs` - `gceSetup.accelerator_configs.type` - `gceSetup.accelerator_configs.core_count` - `gceSetup.gpu_driver_config` - `gceSetup.gpu_driver_config.enable_gpu_driver` - `gceSetup.gpu_driver_config.custom_gpu_driver_path` - `gceSetup.shielded_instance_config` - `gceSetup.shielded_instance_config.enable_secure_boot` - `gceSetup.shielded_instance_config.enable_vtpm` - `gceSetup.shielded_instance_config.enable_integrity_monitoring` - `gceSetup.reservation_affinity` - `gceSetup.reservation_affinity.consume_reservation_type` - `gceSetup.reservation_affinity.key` - `gceSetup.reservation_affinity.values` - `gceSetup.tags` - `gceSetup.container_image` - `gceSetup.container_image.repository` - `gceSetup.container_image.tag` - `gceSetup.disable_public_ip` - `disableProxyAccess` 注意：`gceSetup.disable_public_ip` 和 `disableProxyAccess` 在更新时是单向的，只能用于*停用*相应功能（将相应字段设置为 `true`）。如果请求将任一字段重新设置为 `false`（重新启用外部 IP 或代理访问权限），则会遭到拒绝并返回 `INVALID_ARGUMENT`。 这是完全限定字段名称的逗号分隔列表。示例：`"user.displayName,photo"`。 |
| `requestId` | `string` 可选。幂等请求 UUID。 |

### 请求正文

请求正文包含一个 `Instance` 实例。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
