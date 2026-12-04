---
title: "将灵活启动虚拟机与 Slurm 集群搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/using-flex-start-vms-with-slurm-clusters?hl=zh-cn
---

本指南介绍了如何在 Gemini Enterprise Agent Platform 上配置灵活启动虚拟机并将其与 Slurm 搭配使用。通过此集成，您可以为训练工作负载使用灵活的虚拟机预配模型。

## 配置和集群创建

在创建使用灵活启动虚拟机的集群之前，请确保您的项目有足够的[可抢占配额](https://docs.cloud.google.com/compute/docs/gpus/create-vm-with-gpus?hl=zh-cn#preemptible-quotas)，以满足灵活启动节点池请求的 vCPU、内存和加速器需求。如需了解详情，请参阅[灵活启动型虚拟机配额](https://docs.cloud.google.com/compute/docs/instances/about-flex-start-vms?hl=zh-cn#quota)。

### 验证 Google APIs 服务代理的权限

您无需向预配灵活启动虚拟机的托管式实例组授予额外的 IAM 角色。这些组使用 Google 代管式服务代理，该代理会在您启用所需 API 时自动设置。如需启用所需的 API，请参阅[开始](get-started.md)。

Slurm 登录节点的代管式实例组使用 Google APIs 服务代理 (`PROJECT_NUMBER`@cloudservices.gserviceaccount.com)。此服务代理默认具有 Editor 角色 (`roles/editor`)。如果您的组织移除了此角色，请向 Google APIs 服务代理授予以下角色，以便其创建登录节点：

- Compute Instance Admin (v1) (`roles/compute.instanceAdmin.v1`)：允许服务代理创建、列出和删除虚拟机实例。
- Service Account User (`roles/iam.serviceAccountUser`)：允许服务代理将服务账号附加到虚拟机。

### 创建采用灵活启动预配模型的 Slurm 集群

如需创建使用灵活启动预配模型的 Slurm 集群，您必须在使用 API 提交集群创建请求时，在集群规范的节点池配置中指定 `provisioning_model`。

**配置代码段示例：**将以下 JSON 配置保存到名为 `cluster_config.json` 的文件中。此示例明确使用了 `slurm_spec`。
将占位符（例如 `<project-id>, <region>, <zone>`）替换为您的实际值。

```json
{
  "display_name": "flexvm",
  "name": "projects/<project-id>/locations/<region>/modelDevelopmentClusters/",
  "network": {
    "network": "projects/<project-id>/global/networks/default",
    "subnetwork": "projects/<project-id>/regions/<region>/subnetworks/default"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": { "machine_type": "n2-standard-8" },
      "scaling_spec": { "min_node_count": 1, "max_node_count": 1 },
      "enable_public_ips": "true",
      "zone": "<zone>",
      "boot_disk": { "boot_disk_type": "pd-standard", "boot_disk_size_gb": 120 }
    },
    {
      "id": "a3u",
      "machine_spec": {
        "machine_type": "a3-ultragpu-8g",
        "accelerator_type": "NVIDIA_H200_141GB",
        "accelerator_count": 8
      },
      "provisioning_model": "FLEX_START",
      "flex_start_max_duration": "604800s",
      "scaling_spec": { "min_node_count": 0, "max_node_count": 2 },
      "zone": "<zone>",
      "enable_public_ips": "true",
      "boot_disk": { "boot_disk_type": "hyperdisk-balanced", "boot_disk_size_gb": 400 }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/<project-id>/locations/<zone>/instances/<filestore-id>",
      "partitions": [ { "id": "a3u", "node_pool_ids": [ "a3u" ] } ],
      "login_node_pool_id": "login"
    }
  }
}
```

按照[创建 Slurm 集群](create-cluster.md)中的步骤进行身份验证并提交请求。

**灵活启动时长上限：**您可以选择为灵活启动实例设置运行时长上限。在节点池配置中使用 `flex_start_max_duration` 字段，将值指定为以秒为单位的字符串，并附加“s”（例如，“172800s”表示 2 天）。如果省略，系统默认值为 7 天。

## 运营生命周期和弹性

了解 Gemini Enterprise Agent Platform 环境中 Slurm 内 Flex Start 节点的生命周期，对于规划作业至关重要。

### 灵活启动限制

所有灵活启动虚拟机都有固定的运行时长上限，该上限由 `flex_start_max_duration` 设置定义。

- 时长限制：默认情况下，`flex_start_max_duration` 设置为 7 天。
  您可以在节点池配置中指定一个介于 10 分钟（600 秒）到 7 天（604,800 秒）之间的自定义 `flex_start_max_duration`，以替换此限制，从而更好地匹配预期的作业运行时。
- 终止：达到此限制后，Compute Engine 会严格终止实例。

### 节点伸缩行为

以下部分介绍了两种可用的伸缩策略：静态和动态。

#### 静态节点

通过静态节点，您可以维护一个始终可用的固定资源池（例如 `min_node_count > 0`）。

- 预配：在创建集群或调整集群大小以满足节点数下限时，系统会立即请求节点。
- 到期和恢复：当静态 Flex Start 节点达到其 `flex_start_max_duration` 并被 Compute Engine 终止时，系统会自动尝试重新创建该节点，以恢复定义的集群容量。此周期可确保静态池保持填充状态，无论 Slurm 作业是否在节点上等待。

#### 动态节点

动态节点可让集群仅在需要时进行扩容。

- 预配：当作业排队（进入 `PENDING` 状态）时，Slurm 调度器会通过创建代管式实例组并发出规模调整请求来请求资源。
- 到期和恢复：到期后，仅当 Slurm 作业在节点上处于待处理状态时，系统才会预配新的 Flex Start 节点。

> **注意：**系统不会自动保存应用状态。为了从中断的位置继续训练，您的训练作业必须实现检查点和恢复逻辑。

### 集群弹性和自动修复

Gemini Enterprise Agent Platform 上的 Slurm 会在作业生命周期的关键阶段监控节点运行状况。健康检查会在作业开始前（prolog）和作业完成后（epilog）运行，以帮助维护作业稳定性。

- 硬件错误处理：如果服务检测到严重的硬件问题（例如 GPU 错误），则会自动修复健康状况不佳的虚拟机。
- 自动替换：如果作业仍处于 PENDING 状态（或由于节点故障而重新排队到 PENDING），系统会自动预配新的 Flex Start 实例来替换运行状况不佳的虚拟机。这样，您的工作负载就可以在运行状况良好的硬件上继续运行，而无需人工干预。
