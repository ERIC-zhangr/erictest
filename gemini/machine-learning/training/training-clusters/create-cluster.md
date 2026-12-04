---
title: "创建集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

本页面提供了创建和管理训练集群的直接的 API 驱动型方法。您将学习如何在 JSON 文件内定义集群的完整配置，包括登录节点、A4 等高性能 GPU 分区和 Slurm 编排器设置。此外，还介绍了如何使用 curl 和 REST API 调用来部署此配置，以及如何使用 `GET`、`LIST`、`UPDATE` 和 `DELETE` 操作创建集群并管理生命周期。

## 定义集群配置

创建一个 JSON 文件，以定义训练集群的完整配置。

如果您的组织政策禁止计算实例使用公共 IP 地址，请使用 `enable_public_ips: false` 参数部署训练集群，并利用 Cloud NAT 实现互联网出站流量。

预配训练集群的第一步是在 JSON 文件中定义完整配置。此文件充当集群的蓝图，指定了从集群名称和网络设置到登录节点和工作器节点的硬件的所有内容。

以下部分提供了多个完整的 JSON 配置文件，可作为各种常见应用场景的实用模板。请参阅此列表，找到最符合您需求的示例，并将其作为起点。

- [仅带 Filestore 的 GPU](../../../index.md#gpu-filestore-only)：一种用于通用 GPU 训练的标准配置。
- [带 Filestore 和 Managed Lustre 的 GPU](../../../index.md#gpu-filestore-lustre)：一种适用于 I/O 密集型作业的高级设置。
- [带启动脚本的 GPU](../../../index.md#gpu-startup)：演示如何在启动时在节点上运行自定义命令。
- [纯 CPU 集群](../../../index.md#cpu-only-cluster)：仅使用 CPU 资源的基本配置。
- [高级 Slurm 配置](../../../index.md#slurm-config-maps-example)：演示如何在集群、分区或节点池范围内设置 `slurm.conf` 参数，以及如何运行 prolog 和 epilog 脚本。

每个示例后面都详细介绍了该特定配置内使用的关键参数。

### 仅带 Filestore 的 GPU

这是标准配置。它提供了一个 Filestore 实例，该实例充当集群的 `/home` 目录，适合一般用途和存储用户数据。

以下示例显示了 `gpu-filestore.json` 的内容。此规范会创建一个具有 GPU 分区的集群。您可以将此代码用作模板，并根据需要修改 `machineType` 或 `nodeCount` 等值。

如需查看参数列表，请参阅[参数参考文档](create-cluster.md#param-reference)。

```json
 {
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "RESERVATION",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

### 带 Filestore 和 Managed Lustre 的 GPU

此高级配置除了包含标准 Filestore 实例之外，还包含高性能 Lustre 文件系统。如果您的训练作业需要以高吞吐量方式访问大型数据集，请选择此选项。

如需查看参数列表，请参阅[参数参考文档](create-cluster.md#param-reference)。

```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "lustres": [
        "projects/PROJECT_ID/locations/ZONE/instances/LUSTRE"
      ]
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "RESERVATION",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "lustres": [
        "projects/PROJECT_ID/locations/ZONE/instances/LUSTRE"
      ]
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}

```

### 带启动脚本的 GPU

此示例演示了如何向节点池添加自定义脚本。此脚本会在启动时在相应池中的所有节点上执行。如需配置此功能，请在节点池的定义中添加相关字段，以及常规设置。如需查看参数列表及其说明，请参阅[参数参考文档](create-cluster.md#param-reference)。

```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "startup_script" : "#Example script\nsudo mkdir -p /data\necho 'Script Finished'\n"
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "PROVISIONING_MODEL",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "startup_script" : "#Example script\nsudo mkdir -p /data\necho 'Script Finished'\n"
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

### 纯 CPU 集群

如需预配训练集群环境，您必须先在 JSON 文件中定义其完整配置。此文件充当集群的蓝图，指定了从集群名称和网络设置到登录节点和工作器节点的硬件的所有内容。

如需查看参数列表，请参阅[参数参考文档](create-cluster.md#param-reference)。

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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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

### 高级 Slurm 配置

此示例通过按名称设置 `slurm.conf` 参数，以及运行 prolog 和 epilog 脚本以实现自动化作业设置和清理，对 Slurm 进行精细控制。可以针对整个集群、单个分区或单个节点池设置参数。

有三个配置映射，每个 `slurm.conf` 记录对应一个：

- `config`，了解集群级设置的 Slurm 规范
- `config`（在分区上）
- 节点池的 `node_sets` 条目

如需了解参数名称、值以及哪些参数会被拒绝的规则，请参阅 [Slurm 配置映射](create-cluster.md#slurm-config-maps)。

您无需在创建时结算这些费用。所有这三个映射都可以在正在运行的集群上进行更改，而无需重启节点或中断已加入队列的作业。请参阅[更新 Slurm 配置设置](manage-cluster.md#update-slurm-config-maps)。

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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
      "config": {
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PriorityWeightFairshare": "10000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "SUSPEND,GANG",
        "SchedulerParameters": "bf_continue,bf_window=1440,bf_resolution=600",
        "AccountingStorageEnforce": "limits,qos"
      },
      "prolog_bash_scripts": [
        "#!/bin/bash\necho 'Prolog script running'"
      ],
      "epilog_bash_scripts": [
        "#!/bin/bash\necho 'Epilog script running'"
      ],
      "partitions": [
        {
          "id": "cpu",
          "node_pool_ids": [
            "cpu"
          ],
          "config": {
            "MaxTime": "4-00:00:00",
            "DefMemPerCPU": "4096",
            "PriorityTier": "20"
          }
        }
      ],
      "node_sets": [
        {
          "node_pool_id": "cpu",
          "config": {
            "Weight": "10",
            "Features": "cpu,spot"
          }
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

集群范围的映射会设置多因素优先级、分区优先级抢占和 `SchedulerParameters`，其 `bf_continue` 项显示复合形式：裸项会开启标志，并且各项以逗号分隔。分区映射仅限制 `cpu` 分区的作业运行时和默认内存，而 `node_sets` 条目会为该池的节点添加标签，以便作业可以使用 `--constraint` 选择这些节点。

#### 在分区中使用您自己的 QoS

分区的 `AllowQos`、`DenyQos` 和 `QOS` 参数必须指定集群的 Slurm 记账数据库中已存在的 QoS。新集群只有 `normal` QoS。如果分区指定了不存在的 QoS，则 Slurm 控制器不会启动，并且 `sinfo` 等 Slurm 命令会失败。

如需在分区中使用您自己的 QoS，请按以下步骤操作：

1. 在分区 `config` 中创建不含 `AllowQos`、`DenyQos` 或 `QOS` 的集群，或仅将其设置为 `normal`。
2. 集群运行后，连接到登录节点并使用 `sacctmgr` 创建 QoS。例如，以下命令会创建一个高优先级 QoS 和一个限制每个用户可以使用的作业和 GPU 数量的 QoS：

   ```bash
   sudo sacctmgr add qos high Priority=100
   sudo sacctmgr add qos gpulimits MaxJobsPerUser=4 MaxTRESPerUser=gres/gpu=8
   ```

       如需详细了解账号和 QoS，请参阅[管理共享 Slurm 集群](manage-shared-slurm-cluster.md)。
3. 通过集群更新将 QoS 添加到分区 `config`，例如 `"AllowQos": "high,normal"` 和 `"QOS": "gpulimits"`。请参阅[更新 Slurm 配置设置](manage-cluster.md#update-slurm-config-maps)。

在 JSON 文件中定义集群后，您可以使用以下 REST API 命令来部署和管理集群。这些示例使用 `gcurl` 别名，该别名是一种方便的经过身份验证的快捷方式，可用于与 API 端点进行互动。这些命令涵盖了整个生命周期，从最初部署集群到更新集群、获取集群状态、列出所有集群，再到最终删除集群。

## 身份验证

```text only
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

## 创建一个 JSON 文件

创建一个 JSON 文件（例如 `@cpu-cluster.json`），以指定模型训练集群的配置。

## 部署集群

创建 JSON 配置文件后，您可以使用 REST API 部署集群。

### 设置环境变量

在运行命令之前，设置以下环境变量。这样可使 API 命令更简洁，更易于管理。

- `PROJECT_ID`：您要在其中创建集群的 Google Cloud 项目 ID。
- `REGION`：集群及其资源的 Google Cloud 区域。
- `ZONE`：将在其中预配集群资源的 Google Cloud 可用区。
- `CLUSTER_ID`：训练集群的唯一标识符，也用作命名相关资源的前缀。

### 运行创建命令

现在，执行以下 gcurl 命令。它使用 JSON 文件（在本例中为 `cpu-cluster.json`）作为请求正文，并使用您刚设置的环境变量来构建 API 端点和查询参数。

```transact-sql
  gcurl -X POST -d @cpu-cluster.json https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?model_development_cluster_id=CLUSTER_ID

```

部署开始后，系统会生成一个操作 ID。请务必复制此 ID。您需要在下一步中使用此ID来验证集群。

```carbon
  gcurl -X POST -d @cpu-cluster.json https://us-central1-aiplatform.googleapis.com/v1beta1/projects/managedtraining-project/locations/us-central1/modelDevelopmentClusters?model_development_cluster_id=training
  {
      "name": "projects/1059558423163/locations/us-central1/operations/2995239222190800896",
      "metadata": {
      "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateModelDevelopmentClusterOperationMetadata",
      "genericMetadata": {
        "createTime": "2025-10-24T14:16:59.233332Z",
        "updateTime": "2025-10-24T14:16:59.233332Z"
      },
      "progressMessage": "Create Model Development Cluster request received, provisioning..."
  }

```

## 验证集群部署

使用部署集群时提供的操作 ID 跟踪部署进度。例如，`2995239222190800896` 是前面引用的示例中的操作 ID。

```scdoc
    gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID

```

## 总结

使用 `gcurl` POST 命令提交集群配置会启动集群的预配，这是一项异步的长时间运行的操作。该 API 会立即返回包含 `Operation ID` 的响应。请务必保存此 ID，因为您将在后续步骤中使用它来监控部署进度、验证集群是否已成功创建并管理生命周期。

## 参数引用

以下列表介绍了配置示例中使用的所有参数。
这些参数根据其配置的资源分为若干逻辑分组。

### 常规设置和网络设置

- `DISPLAY_NAME`：训练集群的唯一名称。
      字符串只能包含小写字母数字字符，必须以字母开头，且长度不得超过 10 个字符。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `REGION`：集群及其资源所在的 Google Cloud 区域。
- `NETWORK`：要用于集群资源的虚拟私有云网络。
- `ZONE`：集群及其资源的 Google Cloud 可用区。
- `SUBNETWORK`：用于集群资源的子网。

### 节点池配置

以下参数用于定义登录节点和工作器节点的节点池。

#### 常见节点池设置

- `ID`：集群内节点池的唯一标识符（例如“`login`”“`a4`”“`cpu`”）。
- `PROVISIONING_MODEL`：工作器节点的预配模型（例如 `ON_DEMAND`、`SPOT`、`RESERVATION`、`FLEX_START`）。
- `MACHINE_TYPE`：工作器节点的机器类型（例如 `a3-highgpu-8g`、`a3-megagpu-8g`、`a3-ultragpu-8g`、`a4-highgpu-8g`）。如需查看受支持机器类型的完整列表，请参阅[计算资源](compute-resources.md)。
- `MIN_NODE_COUNT`：`MIN_NODE_COUNT` 必须与 `MAX_NODE_COUNT` 相同。
- `MAX_NODE_COUNT`：对于登录节点池，`MAX_NODE_COUNT` 必须与 `MIN_NODE_COUNT` 相同。
- `ENABLE_PUBLIC_IPS`：一个布尔值（`true` 或 `false`），用于确定登录节点是否具有公共 IP 地址。
- `BOOT_DISK_TYPE`：登录节点的启动磁盘类型（例如 `pd-standard`、`pd-ssd`）。
- `BOOT_DISK_SIZE_GB`：登录节点的启动磁盘大小（以 GB 为单位）。
- `LABELS`：用于标记节点池的一组键值对。
- `NODE_IMAGE`（对应于 `node_pools` 对象内的 `node_image`）：节点池的节点从中启动的虚拟机映像，作为完整映像或映像系列资源路径（例如 `projects/IMAGE_PROJECT/global/images/IMAGE` 或 `projects/IMAGE_PROJECT/global/images/family/IMAGE_FAMILY`）。如果您省略此参数，节点池将使用其机器类型的当前默认映像，该映像会随着时间的推移而更新。将其设置为将节点池保留在特定映像上。更改节点池的映像会重新创建其节点。

#### 其他存储空间设置

- `FILESTORES`（对应于 `node_pools` 对象内的 `filestores`）：要装载在节点池以实现共享文件访问的预先存在的 Filestore 实例的列表。
- `LUSTRES`（对应于 `node_pools` 对象内的 `lustres`）：要装载在节点池以实现高性能文件访问的预先存在的 Lustre 实例的列表。

### 特定于工作器的设置

- `ACCELERATOR_TYPE`：要挂接到工作器节点的相应 GPU 加速器。
       支持的值包括：

  - `NVIDIA_H100_80GB`
  - `NVIDIA_H100_MEGA_80GB`
  - `NVIDIA_H200_141GB`
  - `NVIDIA_B200`

- `ACCELERATOR_COUNT`：要挂接到每个工作器节点的加速器数量。
- `RESERVATION_AFFINITY_TYPE`（对应于 `machine_spec.reservation_affinity.reservationAffinityType`）：节点池的预留亲和性。此参数必须为 `SPECIFIC_RESERVATION`，这是唯一受支持的值。使用 `SPECIFIC_RESERVATION` 时，您必须在 `machine_spec.reservation_affinity.values` 中指定预留。
- `RESERVATION_NAME`：要用于节点池的预留的名称。这用于 `machine_spec.reservation_affinity.values` 中提供的完整预留资源名称，例如 `projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME`。
       当 `RESERVATION_AFFINITY_TYPE` 为 `SPECIFIC_RESERVATION` 时，必须选择预留。

### 编排器和存储配置

这些字段在 JSON 文件的 `orchestrator_spec.slurm_spec` 块中定义。

#### 核心 Slurm 和存储设置

- `HOME_DIRECTORY_STORAGE`（对应于 `home_directory_storage`）：要装载为 `/home` 目录的预先存在的 Filestore 实例的完整资源名称。
- `LOGIN_NODE_POOL_ID`（对应于 `login_node_pool_id`）：应为登录节点使用的节点池的 ID。
- `partitions`：分区对象列表，其中每个对象都需要一个 `id` 和一个 `node_pool_ids` 列表。
- `default_partition_id`（可选）：未明确指定分区时（例如，在运行不带 `--partition` 标志的 `sbatch` 时），用于执行 Slurm 作业的分区的 `id`。如果未设置，分区列表中的第一个分区将成为默认分区，因此对列表重新排序会更改默认分区。
- `controller_version`（可选）：控制器节点使用的 Slurm 版本。支持的值包括 `"26.05"` 和 `"25.05"`。如果未设置，则集群默认使用版本 `"26.05"`。创建集群后，您无法更改 Slurm 控制器版本。

#### 高级 Slurm 设置

- `prolog_bash_scripts`：一个字符串列表，其中每个字符串都包含要在作业开始之前执行的 Bash 脚本的完整内容。
- `epilog_bash_scripts`：一个字符串列表，其中每个字符串都包含在作业完成后要执行的 Bash 脚本的完整内容。
- `config`、`partitions[].config` 和 `node_sets`：按名称设置的 Slurm 参数。请参阅 [Slurm 配置映射](../../../index.md#slurm-config-maps)。
- `scheduling` 和 `accounting`：已取代。这两个对象公开了一组固定的优先级、抢占和记账参数，每个参数都可以改为在集群范围的 `config` 映射中按名称进行设置（`priority_type` 设为 `"PriorityType"`，`preempt_mode` 设为 `"PreemptMode"`，以此类推）。
      它们仍适用于使用它们的集群，但新集群应使用 `config`，它支持的 `slurm.conf` 参数比此子集多得多。

#### Slurm 配置映射

Slurm 参数按名称设置，分为三个映射，每个 `slurm.conf` 记录一个：

- `config`：集群范围的设置，写为全局 `Key=Value` 行。
- `partitions[].config`：一个分区的设置，在该分区的 `PartitionName=` 行中以额外键值对的形式写入。
- `node_sets`：对象列表，每个对象都有一个 `node_pool_id` 和一个 `config` 映射。这些设置会作为额外键值对写入该节点池节点的 `NodeName=` 行。每个节点池最多一个条目，并且该池必须是集群的计算池，而不是登录池。

在这三种情况下，键都是 Slurm 参数名称，如 [SchedMD 文档](https://slurm.schedmd.com/slurm.conf.html)中所述，不区分大小写并忽略下划线，因此 `DefMemPerCPU`、`defmempercpu` 和 `def_mem_per_cpu` 都表示同一个参数。值的写入方式与 `slurm.conf` 写入值的方式相同，包括逗号分隔列表（例如 `"PreemptMode": "SUSPEND,GANG"`）和复合值（例如 `"SchedulerParameters": "bf_window=1440,bf_resolution=600"`）。

每个映射都支持对其记录有效的 `slurm.conf` 参数的子集，而不是全部。如果您需要不受支持的参数，请与 Gemini Enterprise Agent Platform 训练集群联系人联系。

如果您在设置参数时使用了不受支持的范围，或者为参数设置了无效值，则系统会在您发出请求时拒绝该参数，并在错误消息中指出该参数。不会静默丢弃任何内容。某些参数因特定原因而被拒绝：

- 该服务负责管理节点健康检查和作业重新排队，因此无法设置 `HealthCheckProgram`、`HealthCheckInterval`、`HealthCheckNodeState` 和 `RequeueExit`。
- `Prolog` 和 `Epilog` 则是通过 `prolog_bash_scripts` 和 `epilog_bash_scripts` 设置。
- `slurmdbd.conf` 参数（例如 `StorageHost` 和 `PurgeJobAfter`）不可配置：记账数据库由服务管理。
- 在分区范围内，`Default` 会被拒绝。默认分区是集群范围的选择，使用 `default_partition_id` 设置。

> **警告：**该服务会单独验证每个参数，而不会验证生成的 `slurm.conf` 作为一个整体是否有效。某些接受的设置会阻止 Slurm 控制器启动，例如 `"PreemptType": "preempt/none"` 与 `"PreemptMode": "SUSPEND,GANG"`，或命名集群未定义的 QoS 的分区 `AllowQos`。创建或更新操作仍可能报告成功，但 `sinfo` 和 `scontrol` 等 Slurm 命令随后会失败。根据集群的 Slurm 版本的 [slurm.conf 参考文档](https://slurm.schedmd.com/slurm.conf.html)检查您的设置。如果 Slurm 命令在创建或更新后失败，请与 Gemini Enterprise Agent Platform 训练集群联系人联系，他们可以找出导致失败的设置。

> **注意：**集群范围的 `config` 映射会取代 `scheduling` 和 `accounting` 字段，因此集群会使用其中一个，而同时设置两者的请求会被拒绝。请注意，每个值都是字面量 `slurm.conf` 文本，因此数字会写为字符串：`"priority_weight_age": 1000` 变为 `"PriorityWeightAge": "1000"`。分区级和节点级映射不受影响：它们描述不同的 `slurm.conf` 记录，可以与这些字段一起使用。

### Resource Manager 标记

可选的集群级 `resource_manager_tags` 映射会将[标记](https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview?hl=zh-cn)绑定到集群创建的每个虚拟机，包括登录节点和工作器节点。当节点被替换、重置映像或扩缩时，标记会保留在虚拟机上。使用它们将 IAM 条件和防火墙政策限定到集群的虚拟机。

映射中的标记使用以下格式和限制：

- 键使用数字格式 `tagKeys/TAG_KEY_ID` 或命名空间格式 `ORG_OR_PROJECT_ID/TAG_KEY_SHORT_NAME`。
- 对于数字键，值使用 `tagValues/TAG_VALUE_ID` 格式；对于命名空间键，值使用 `TAG_VALUE_SHORT_NAME` 格式。
- 一个集群最多可以有 48 个标签。
- 标记仅适用于集群创建的虚拟机，不适用于您附加的网络或存储。

以下示例设置了一个具有数字键的标记和一个具有命名空间键的标记：

```json
"resource_manager_tags": {
  "tagKeys/TAG_KEY_ID": "tagValues/TAG_VALUE_ID",
  "PROJECT_ID/env": "prod"
}
```

如需设置或更改标签，您需要满足以下条件：

- 针对每个标记值的 `resourcemanager.tagValueBindings.create` 权限，例如通过 Tag User 角色 (`roles/resourcemanager.tagUser`) 授予。
- 集群项目的 `compute.instances.createTagBinding` 权限。
- 作为 Google APIs 服务代理 `PROJECT_NUMBER@cloudservices.gserviceaccount.com` 运行的代管式实例组会创建登录节点。向此服务代理授予每个标记值的 Tag User 角色，以及包含项目 `compute.instances.createTagBinding` 的角色，例如 Compute Instance Admin (v1) (`roles/compute.instanceAdmin.v1`)。

更改现有集群上的 `resource_manager_tags` 会替换其计算节点并重新创建其登录节点。

### 运行时配置

这些字段在 JSON 文件的 `runtime_spec` 块中定义。

- `service_account`：附加到集群节点的服务账号。如果未指定，系统会使用 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)。集群创建后，此字段便无法更新。

> **注意：**如果未设置 `service_account`，则会附加 Compute Engine 默认服务账号，这可能会向在集群节点上运行的任何用户或作业授予过于宽泛的项目级权限（例如 `roles/editor`）。在集群所在的同一项目中创建并指定一个专用的用户代管式服务账号，该账号仅具有[最低限度的必需角色](get-started.md#service-account-roles)。如果集群节点无法在之前已加入的项目中使用自定义服务账号进行初始化，请与您的客户支持团队联系，以更新项目的服务账号许可清单。

## 后续步骤

使用处于活跃状态的永久性训练集群来运行机器学习工作负载。

- 在集群上运行作业：提交 `CustomJob` 以在永久性集群上运行训练作业。

  - [了解如何运行分布式训练作业](../distributed-training.md)

- 使用 Gemini Enterprise Agent Platform Pipelines 编排训练：对于可重复的生产级工作流，可使用 Agent Platform Pipelines 自动执行作业提交流程。

  - [了解如何在训练集群上编排作业](orchestration.md)

- 查看集群：使用 Google Cloud 控制台或 Agent Platform API 列出项目中的现有集群、检查其状态并查看配置详细信息。

  - [了解如何查看训练集群](view-clusters.md)

- 更改集群：更新现有集群的配置，例如其节点数或 Slurm 分区。

  - [了解如何管理训练集群](manage-cluster.md)

- 删除集群以停止产生费用：
  训练集群是永久性的，在处于活跃状态时会产生费用。

  - [了解如何删除训练集群](manage-cluster.md#delete-a-cluster)
