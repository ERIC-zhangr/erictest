---
title: "管理集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

部署集群后，您可以使用以下 Agent Platform API 端点来更改或移除集群：

- `Update`：修改现有集群配置。
- `Delete`：永久移除集群及其资源。

只能通过 Agent Platform API 更新集群。您可以通过 Agent Platform API 或 Google Cloud 控制台删除集群。

如需了解如何列出所有集群或查看单个集群，请参阅[查看集群](view-clusters.md)。

## 身份验证

```text only
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

## 更新集群

`UPDATE_PAYLOAD` 指定 JSON 文件的本地路径，该文件定义了您要更新到的完整 `ModelDevelopmentCluster`。

例如，如需更新[仅限使用 CPU 的集群](create-cluster.md#cpu-only-cluster)的节点池的节点数量，请使用以下 JSON 载荷：

```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "cpu",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": UPDATED_MIN_NODE_COUNT,
        "max_node_count": UPDATED_MAX_NODE_COUNT
      },
      "zone": "ZONE",
      "enable_public_ips": true,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    },
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": 1,
        "max_node_count": 1
      },
      "zone": "ZONE",
      "enable_public_ips": true,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "cpu",
          "node_pool_ids": [
            "cpu"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

```transact-sql
gcurl -X PATCH -d @UPDATE_PAYLOAD https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID
```

**查询参数**

- `updateMask`（字符串，可选）：一个 [FieldMask](https://protobuf.dev/reference/protobuf/google.protobuf/#field-mask)，用于指定要更新的模型开发集群资源的哪些字段。只有 `updateMask` 中列出的字段会发生更改。

  `ModelDevelopmentCluster` 资源中的以下字段可在 `updateMask` 中指定：

  - `labels`
  - `resource_manager_tags`：更改标记会替换集群的计算节点并重新创建其登录节点。请参阅 [Resource Manager 标记](create-cluster.md#resource-manager-tags)。
  - `node_pools`
  - `orchestrator_spec.slurm_spec.partitions`
  - `orchestrator_spec.slurm_spec.default_partition_id`
  - `orchestrator_spec.slurm_spec.login_node_pool_id`
  - `orchestrator_spec.slurm_spec.prolog_bash_scripts`
  - `orchestrator_spec.slurm_spec.epilog_bash_scripts`
  - `orchestrator_spec.slurm_spec.config`
  - `orchestrator_spec.slurm_spec.scheduling` 和 `orchestrator_spec.slurm_spec.accounting`：`config` 取代的旧字段。集群只能使用其中一种。请参阅[更新 Slurm 配置设置](../../../index.md#update-slurm-config-maps)。
  - `orchestrator_spec.slurm_spec.node_sets`

- `updateMode`（枚举，可选）：指定更新模式。可能的值包括：

        我们建议使用 `USER_AND_SERVICE`，以确保您的集群处于最新状态。

  - `UPDATE_MODE_UNSPECIFIED`：默认值，被视为 `USER_AND_SERVICE`。
  - `USER_ONLY`：仅应用请求中用户指定的字段更改。该服务不会刷新服务管理的字段，例如启动、序言或尾声脚本。除非您自行设置 `node_image`，否则每个节点池也会保留在当前运行的映像上，因此省略 `node_image` 的 `USER_ONLY` 更新不会重新创建节点。
  - `USER_AND_SERVICE`：应用用户指定的字段更改，并让服务刷新服务管理的字段。

以下命令会同时更新节点池配置和 Slurm 分区。

```gdscript
gcurl -X PATCH -d @update-payload.json \
'https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID?updateMask=orchestrator_spec.slurm_spec.partitions,node_pools&updateMode=USER_AND_SERVICE'
```

**有关重复字段的重要说明**

对于 `node_pools`、`prolog_bash_scripts` 和 `epilog_bash_scripts` 等重复字段，该 API 仅支持完全替换操作。用户必须在请求载荷中提供完整的预期商品列表，才能完全替换现有列表。

**更改默认分区**

如需在不重新发送 `partitions` 的情况下更改默认分区，请设置 `default_partition_id`，并仅在 `updateMask` 中指定 `orchestrator_spec.slurm_spec.default_partition_id`。如果更新会移除或重命名 `default_partition_id` 指定的分区，则会被拒绝。

**更新 Slurm 配置设置**

您可以在正在运行的集群上更改 Slurm 配置。应用这些设置不会重启或排空任何节点：服务会重新生成 `slurm.conf` 并重新加载 Slurm 控制器，因此已加入队列和正在运行的作业不会受到影响。

  由于底层依赖项发生变化，节点始终存在在运行中的作业完成后重新启动的风险。不过，`USER_ONLY` 更新模式可将这种风险降至最低。

操作完成后，新设置可能需要一些时间才会显示在 `scontrol show config` 中。

> **注意：**如果更新包含无效的 Slurm 设置，则更新可能会成功，但会导致 Slurm 控制器无法启动，从而导致集群上的 Slurm 命令失败。请参阅 [Slurm 配置映射](create-cluster.md#slurm-config-maps)。

集群级设置由 `orchestrator_spec.slurm_spec.config` 命名，节点池设置由 `orchestrator_spec.slurm_spec.node_sets` 命名，分区设置由 `orchestrator_spec.slurm_spec.partitions` 命名，其中包含每个分区的 `config` 及其成员资格。每个映射都会被完全替换，就像前面介绍的重复字段一样。发送您需要的完整参数集；您省略的参数会被移除。如需清除映射，请在 `updateMask` 中指定其路径，并将其留空。

以下命令会为现有集群开启分区优先级抢占功能。

```gdscript
gcurl -X PATCH -d @update-payload.json \
'https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID?updateMask=orchestrator_spec.slurm_spec.config&updateMode=USER_ONLY'
```

其中 `update-payload.json` 包含以下部分内容：

```json
{
  ...,
  "orchestrator_spec": {
    "slurm_spec": {
      ...,
      "config": {
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "REQUEUE",
        "PreemptExemptTime": "1:01",
        "SchedulerParameters": "bf_continue,bf_window=1440"
      }
    }
  }
}
```

在 `config` 中设置集群级参数，而不是在 `scheduling` 和
`accounting` 中设置，因为 会取代它们。集群只能使用其中一种；如果请求同时设置了这两种，则会被拒绝。

如果您在调用 `PATCH` 时未指定 `updateMask`，该服务会将您的整个载荷与当前集群进行比较，因此省略这些设置的载荷会清除集群中已有的所有设置。传递 `updateMask`，将更新范围限定为您要更改的字段。您指定但未包含在载荷中的字段会被清除。

如需将现有集群从 `scheduling` 和 `accounting` 移至 `config`，请使用 `slurm.conf` 名称（例如 `AccountingStorageEnforce` 或 `PriorityWeightQOS`）发送 `config` 中的每项设置，将 `scheduling` 和 `accounting` 留出载荷，并在 `updateMask` 中命名所有这三项设置，以便清除旧字段。之后，仅使用 `orchestrator_spec.slurm_spec.config` 的 `updateMask` 就足够了。

**节点映像选择**

由于 `node_pools` 会被完全替换，因此如果更新载荷中的节点池省略了 `node_image`，则会解析为其机器类型的当前默认映像。该默认值会随着时间的推移而更新，因此省略 `node_image` 会将节点池移至最新的可用映像，这通常是您想要的结果：它会获取驱动程序、安全性和 bug 修复。

> **注意：**将节点池移至其他映像会重新创建其节点。池中的计算节点会被排空并替换，登录节点会被重新创建，这会结束活跃的 SSH 会话并舍弃存储在登录节点启动磁盘上的数据。由于每次 `USER_AND_SERVICE` 更新都会解析映像，因此一旦有更新的默认映像可用，即使是不相关的更改（例如修改标签）也足以触发此操作。如需在不将任何节点池从其当前映像中移出的情况下应用更改，请使用 `updateMode=USER_ONLY`。

如需在更新过程中将节点池保持在特定映像上，请将 `node_image` 设置为该映像（例如 `projects/IMAGE_PROJECT/global/images/IMAGE`）。如果您从 `Get` 读取当前值以便将其发送回来，请注意，除非在创建集群时设置了 `node_image`，否则从未更新过的集群会报告空的 `node_image`。

**更新后的行为和集群状态**

如果请求成功，则会返回长时间运行的操作 (LRO)。然后，您可以使用以下命令监控此操作的状态：

```scdoc
gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
```

更新操作成功完成后，大多数修改会立即生效（或在 15 秒的 Slurm 同步时间内生效），无需进一步操作。只有对底层集群计算基础架构（包括对存储来源和启动脚本的修改）的更改才需要重新创建资源。

## 删除集群

```scdoc
  gcurl -X DELETE https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID

```

如果成功，此命令会返回一个长时间运行的操作，然后您可以使用 `operations describe` 命令监控该操作。

```scdoc
gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
```

## 后续步骤

管理 Gemini Enterprise Agent Platform 训练集群可让您优化其使用情况、将其集成到自动化工作流中，并为部署训练好的模型做好准备。

- 使用 Gemini Enterprise Agent Platform Pipelines 编排训练：使用以托管式集群为目标的流水线，自动执行训练作业的整个生命周期，从数据准备到模型注册。

  - [了解如何在训练集群上编排作业](orchestration.md)

- 监控和调试训练作业：跟踪进度和资源使用情况，并找出在集群上运行的分布式训练作业存在的问题。

  - [监控 Gemini Enterprise Agent Platform 上的训练作业](../../general/monitoring-metrics.md)

- 部署模型以进行推理：模型训练和注册完成后，将其部署到 Gemini Enterprise Agent Platform 端点，以便大规模处理在线推理请求。

  - [将模型部署到端点](../../general/deployment.md)

- 优化费用：定期检查集群利用率，并在不使用集群时将其删除，以最大限度地减少预留硬件的费用。
