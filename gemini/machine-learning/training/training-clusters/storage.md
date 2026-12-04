---
title: "Storage"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/storage?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

选择合适的存储配置对于训练集群的性能和稳定性至关重要。该服务与两种不同的高性能存储解决方案集成：

- Filestore：一种必需的托管式文件服务，可为集群中的所有节点提供共享 `/home` 目录。
- Google Cloud Managed Lustre：一种可选的并行文件系统，旨在提供出色的 I/O 性能，非常适合用于对海量数据集进行训练。请将其视为高性能工作存储，而不是记录系统，并将 Cloud Storage 作为可信来源。如需了解详情，请参阅[将 Managed Lustre 数据备份到 Cloud Storage](../../../index.md#lustre-backup)。

本页概述了这些加速器的主要用途，并简要介绍了成功与集集群成所需的特定网络和部署要求。

## 训练集群的存储集成

Gemini Enterprise Agent Platform 训练集群依赖于特定的联网存储解决方案来运行。Filestore 是为集群提供共享 `/home` 目录所必需的，而 Managed Lustre 是一种可选的高性能文件系统，适用于要求严苛的工作负载。

在部署集群之前，务必正确配置这些存储服务的网络。

### 用于主目录的 Filestore

此服务使用 Filestore 实例为集群提供共享 `/home` 目录。为确保正常连接，您必须按以下特定顺序创建云资源：

1. 创建 VPC 网络：首先，部署一个配置了建议 MTU（例如 8896）的 VPC 网络。
2. 创建 Filestore 实例：接下来，将 Filestore 实例部署到您刚刚创建的 VPC 中。
3. 创建训练集群：最后，部署集群，然后该集群将能够连接到同一网络中的 Filestore 实例。

### Google Cloud Managed Lustre，适用于高性能工作负载

对于需要最高 I/O 性能的工作负载，您可以挂接 Managed Lustre 文件系统。此服务使用专用服务访问通道连接到您的 VPC。

Managed Lustre 针对吞吐量而非耐用性进行了优化。实例是可用区级实例，不具备快照、备份或取消删除功能。将无法重新生成的所有内容备份到 Cloud Storage。如需了解详情，请参阅[将 Managed Lustre 数据备份到 Cloud Storage](../../../index.md#lustre-backup)。

### 将 Managed Lustre 数据备份到 Cloud Storage

将 Cloud Storage 保留为 Managed Lustre 背后的可信来源。这样做可以保护您的检查点，并在实例失败或被删除时快速恢复。

> **注意** ：删除 Managed Lustre 实例会永久销毁其内容。由于该服务不提供快照和取消删除功能，因此无法恢复仅存在于实例中的数据。

Managed Lustre 包含内置的高吞吐量传输功能，可直接导出到 Cloud Storage。转移是增量式的：每次运行仅复制目标位置中尚不存在的文件，或自上次转移以来发生更改的文件。

两个身份需要权限。启动导出的用户或服务账号需要 `lustre.instances.exportData`，该权限包含在 `roles/lustre.admin` 角色中，您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)授予该权限。Managed Lustre 服务代理需要单独拥有对目标存储桶的写入权限。

1. 向 Managed Lustre 服务代理授予对目标存储桶的写入权限。您只需为每个存储桶执行一次此操作：

   ```bash
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
     --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-lustre.iam.gserviceaccount.com \
     --role=roles/storage.objectUser
   ```

   其中：

  - `BUCKET_NAME` 是目标存储桶。
  - `PROJECT_NUMBER` 是包含 Managed Lustre 实例的项目的编号。如需了解详情，请参阅 [Managed Lustre 服务代理的权限](https://docs.cloud.google.com/managed-lustre/docs/transfer-data?hl=zh-cn#sa-permissions)。

2. 将文件系统导出到存储桶：

   ```bash
   gcloud lustre instances export-data INSTANCE_ID \
     --location=ZONE \
     --lustre-path="/" \
     --gcs-path-uri="gs://BUCKET_NAME/INSTANCE_ID/"
   ```

   其中：

   `--gcs-path-uri` 值可以是存储桶本身，也可以是存储桶中的路径。如果您添加了路径，则该路径必须以正斜杠结尾。将每个实例导出到以其命名的路径可使实例保持独立：如果您将多个 Managed Lustre 实例挂接到集群，请为每个实例指定自己的路径，因为导出到同一路径的两个实例会覆盖彼此的文件。

  - `INSTANCE_ID` 是要备份的 Managed Lustre 实例的名称。
  - `ZONE` 是实例所在的可用区，例如 `us-central1-a`。

为了使备份保持最新状态，请按时间表运行导出作业。例如，您可以在登录节点上运行每日 cron 作业，而不是仅在训练运行结束时运行。由于转移作业是增量式的，因此首次运行后的每次运行都只会复制更改的内容。

在规划备份时，请考虑以下事项：

- 每个实例一次只能有一个转移操作处于活跃状态。在另一个转移作业仍在运行时启动的转移作业会失败，并显示 `ABORTED: unable to queue the operation`。
- 导出操作绝不会从目标位置删除对象，因此您在 Managed Lustre 上删除的文件仍会保留在存储桶中。在目标存储桶上启用[对象版本控制](https://docs.cloud.google.com/storage/docs/object-versioning?hl=zh-cn)，以便您还可以恢复被不需要的内容覆盖的文件。
- 系统不会保留符号链接、空目录和使用 `lfs setstripe` 设置的条带化布局，并且硬链接会作为单独的对象导出，因此硬链接文件在存储桶中每个链接都会占用一次空间。POSIX UID、GID、模式和 mtime 会保留为自定义对象元数据。
- 以原子方式写入检查点（写入临时路径，然后重命名文件），以便在写入期间运行的导出操作捕获上一个文件或完整的新文件，而不会捕获部分文件。

如需恢复，请创建一个新的 Managed Lustre 实例，然后使用 `gcloud lustre instances import-data` 重新加载数据。如需了解详情，请参阅[向 Cloud Storage 传输数据或从 Cloud Storage 传输数据](https://docs.cloud.google.com/managed-lustre/docs/transfer-data?hl=zh-cn)。

### 关键网络限制：不支持传递性对等互连

Filestore 和 Google Cloud Managed Lustre 的一个严重限制是，它们不支持传递性对等互连。这意味着只有直接连接的 VPC 内的资源才能访问存储服务。例如，如果集群的 VPC (N1) 与存储服务对等互连，则与 N1 对等互连的另一个 VPC (N2) 将无法访问该存储服务。

### 训练集群的存储集成

Gemini Enterprise Agent Platform 训练集群依赖于特定的联网存储解决方案来运行。Filestore 是为集群提供共享 `/home` 目录所必需的，而 Google Cloud Managed Lustre 是一种可选的高性能文件系统，适用于要求严苛的工作负载。在部署集群之前，务必正确配置这些存储服务的网络。

### Filestore

### 将 Filestore 与训练集群搭配使用的主要用途

除了作为必需的主目录之外，Filestore 还提供了一种灵活的方式来与集群共享数据。

**额外的共享存储空间**：您可以将一个或多个额外的 Filestore 实例附加到任何节点池。这对于向训练作业提供共享数据集、应用二进制文件或其他常用文件非常有用。如果在节点池配置中指定了这些实例，训练集群会自动将这些实例装载到每个节点上的 `/mnt/filestore` 目录中。

### Filestore 要求

若要成功将 Filestore 与训练集群集成，需要进行以下配置：

- **启用 API**：您必须先在 Google Cloud 项目中启用 Filestore API，然后才能创建集群。
- **必需的 `/home` 目录**：每个训练集群都需要一个专用 Filestore 实例作为共享 `/home` 目录。此实例具有特定的配置要求：

  - **网络**：必须与集群的计算节点和登录节点位于同一 VPC 网络中。
  - **位置**：必须与集群位于同一区域或可用区。
  - **配置**：通过 API 创建集群时，您必须在 `orchestrator_spec.slurm_spec.home_directory_storage` 字段中指定此实例的完整资源名称。

### 配置 Filestore 存储空间

在要创建集群的可用区中创建可用区级或区域级 Filestore 实例。Agent Platform API 要求将 Filestore 附加到集群，充当 `/home` 目录。此 Filestore 必须与所有计算节点和登录节点位于同一可用区或区域以及同一网络中。在下例中，172.16.10.0/24 用于 Filestore 部署。

```python
    SERVICE_TIER=ZONAL # Can use BASIC_SSD

    # Create reserved IP address range
    gcloud compute addresses create CLUSTER_IDfs-ip-range \
        --project=PROJECT_ID \
        --global \
        --purpose=VPC_PEERING \
        --addresses=172.16.10.0 \
        --prefix-length=24 \
        --description="Filestore instance reserved IP range" \
        --network=NETWORK

    # Get the CIDR range
    FS_IP_RANGE=$(
      gcloud compute addresses describe CLUSTER_IDfs-ip-range \
        --global  \
        --format="value[separator=/](address, prefixLength)"
    )

    # Create the Filestore instance
    gcloud filestore instances create FS_INSTANCE_ID \
        --project=PROJECT_ID \
        --location=ZONE \
        --tier=ZONAL \
        --file-share=name="nfsshare",capacity=1024 \
    --network=name=NETWORK,connect-mode=DIRECT_PEERING,reserved-ip-range="${FS_IP_RANGE}"

```

### Lustre

Google Cloud Managed Lustre 提供了一种高性能、全托管式并行文件系统，可针对 AI 和 HPC 应用进行优化。Managed Lustre 具有 PB 级容量和高达 1 TBps 的吞吐量，可帮助您将要求苛刻的工作负载迁移到云端。

托管 Lustre 实例位于[区域内的各个可用区](https://docs.cloud.google.com/managed-lustre/docs/locations?hl=zh-cn)中。区域是指您可以在其中运行资源的特定地理位置。每个区域都被划分为几个可用区。例如，美国中部的 `us-central1` 区域有 `us-central1-a`、`us-central1-b`、`us-central1-c` 和 `us-central1-f` 这四个可用区。如需了解详情，请参阅[地理位置和区域](https://docs.cloud.google.com/docs/geography-and-regions?hl=zh-cn)。

为降低网络延迟，建议在计划使用 Managed Lustre 实例的地点附近的区域和可用区创建该实例。

创建 Managed Lustre 实例时，您必须定义以下属性：

- Google Cloud使用的实例的名称。
- 客户端工具使用的文件系统名称，例如 `lfs`。
- 存储空间容量，以吉比字节 (GiB) 为单位。容量范围可以从 9,000 GiB 到大约 8 PiB（7,632,000 GiB）。实例的最大大小取决于其性能层级。
- Managed Lustre 提供从每 TiB 125 MBps 到每 TiB 1000 MBps 的**性能层级**。
- 为获得最佳性能，请在与训练集群相同的可用区中创建实例。
- 此实例的 VPC 网络必须与训练集群所用的 VPC 网络相同。

Managed Lustre 提供 [4 个性能层级](https://docs.cloud.google.com/managed-lustre/docs/performance?hl=zh-cn)，每个层级具有不同的每 TiB 最大吞吐速度。性能层级还会影响最小和最大实例大小，以及可接受的容量值之间的步长。实例创建后，您便无法更改其实例性能层级。

部署 Managed Lustre 需要专用服务访问通道，该通道使用专用 /20 子网在训练集群的 VPC 与托管 Managed Lustre 的 VPC 之间建立 VPC 对等互连。

> **注意**：Managed Lustre 针对吞吐量而非耐用性进行了优化。
> 实例是可用区级实例，没有快照、备份或恢复删除功能，因此删除实例会永久销毁其内容。将 Cloud Storage 保留为 Managed Lustre 背后的可信来源，并备份无法重新生成的所有内容。
> Managed Lustre 提供内置的增量传输功能，可直接导出到 Cloud Storage。如需了解详情，请参阅[向 Cloud Storage 传输数据或从 Cloud Storage 传输数据](https://docs.cloud.google.com/managed-lustre/docs/transfer-data?hl=zh-cn)。

### 配置 Managed Lustre 实例（可选）

仅当您想在模型开发服务中使用 Managed Lustre 时，才使用 Google Cloud Managed Lustre。

Google Cloud Managed Lustre 是 Google Cloud上的一项全代管式高性能并行文件系统服务。它专为加速 AI/机器学习和高性能计算 (HPC) 领域的要求严苛的工作负载而设计。

为了在使用训练集群时获得最佳性能，应使用 VPC 对等互连从与训练集群相同的 VPC 和可用区部署 Google Cloud Managed Lustre，以实现[服务联网](https://docs.cloud.google.com/managed-lustre/docs/vpc?hl=zh-cn#create_and_configure_the_vpc)。

### 创建 Lustre 实例

```scdoc
    gcloud lustre instances create LUSTRE_INSTANCE_ID \
    --project=PROJECT_ID \
    --location=ZONE \
    --filesystem=lustrefs \
    --per-unit-storage-throughput=500 \
    --capacity-gib=36000 \
    --network=NETWORK_NAME

```

## Cloud Storage 装载

作为前提条件，请确保虚拟机服务账号具有 Storage Object User 角色。

### 默认装载

Gemini Enterprise Agent Platform 训练集群使用 Cloud Storage FUSE 在所有登录节点和计算节点上动态装载您的 Cloud Storage 存储桶，使其可在 `/gcs` 目录下访问。无法从根装载点 `/gcs` 列出动态装载的存储桶。您可以将动态装载的存储桶作为子目录进行访问：

> **注意**：无法从根装载点 `/gcs` 列出动态装载的存储桶。必须在操作中指定存储桶名称。

```transact-sql
user@testcluster:$ ls /gcs/your-bucket-name
user@testcluster:$ cd /gcs/your-bucket-name
```

### 自定义装载

如需使用自定义选项将特定 Cloud Storage 存储桶装载到本地目录，请使用以下命令结构，方法是在创建集群时将其作为启动脚本的一部分传递，或者在创建集群后直接在节点上运行。

```scdoc
sudo mkdir -p $MOUNT_DIR
echo "$GCS_BUCKET $MOUNT_DIR gcsfuse $OPTION_1,$OPTION_2,..." | sudo tee -a /etc/fstab
sudo mount -a
```

例如，如需将存储桶 `mtdata` 装载到 `/data` 目录，请使用以下命令：

```carbon
sudo mkdir -p /data
echo "mtdata /data gcsfuse defaults,_netdev,implicit_dirs,allow_other,dir_mode=777,file-mode=777,metadata_cache_negative_ttl_secs=0,metadata_cache_ttl_secs=-1,stat_cache_max_size_mb=-1,type_cache_max_size_mb=-1,enable_streaming_writes=true" | sudo tee -a /etc/fstab
sudo mount -a
```

如需实现完全自动化且一致的设置，请将自定义装载脚本包含在集群的启动脚本中。此实践可确保您的 Cloud Storage 存储桶在启动时自动装载到所有节点，从而无需手动配置。

如需了解针对 AI/机器学习工作负载量身定制的其他配置建议，请参阅[性能调优最佳实践指南](https://docs.cloud.google.com/storage/docs/cloud-storage-fuse/performance?hl=zh-cn)。其中提供了有关优化 Cloud Storage FUSE 以进行训练、推理和设置检查点的具体指南。

## 后续步骤

接下来的步骤将重点介绍如何有效地使用集群进行大规模训练。

- 调整代码以进行分布式训练：为了充分利用多节点集群和高性能存储，请调整训练代码以适应分布式环境。

  - [了解 Agent Platform 上的分布式训练](../distributed-training.md)

- 使用 Gemini Enterprise Agent Platform 流水线编排作业：对于生产工作流，请使用 Agent Platform 流水线自动执行数据准备、作业提交和模型注册流程。

  - [在流水线中运行自定义训练作业](../../pipelines/run-pipeline.md#run_a_custom_training_job_in_a_pipeline)

- 监控和调试训练作业：跟踪分布式训练作业的进度和资源利用率，以发现并解决问题。

  - [监控 Agent Platform 上的训练作业](../../general/monitoring-metrics.md)
