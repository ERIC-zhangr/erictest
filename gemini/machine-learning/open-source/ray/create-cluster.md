---
title: "在 Gemini Enterprise Agent Platform 上创建 Ray 集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster?hl=zh-cn
---

> 如需查看 Ray on 上的 Gemma 使用入门示例，请在以下某个环境中运行“Ray on 上的 Gemma 使用入门”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)

本文档提供了有关如何在 Gemini Enterprise Agent Platform 上设置 Ray 集群以满足各种需求的说明。例如，如需构建您自己的映像，请参阅[自定义映像](../../../index.md#custom-image)。某些企业可以使用专用网络。本文档介绍了 [Gemini Enterprise Agent Platform 上的 Ray 的 Private Service Connect 接口](../../../index.md#use-psc-i-egress)。另一个应用场景是像访问本地文件一样访问远程文件（请参阅 [Ray on Agent Platform 网络文件系统](../../../index.md#rov-on-nfs)）。

## 概览

本文介绍的主题包括：

- [在 Gemini Enterprise Agent Platform 上创建 Ray 集群](../../../index.md#create-ray-cluster)
- [管理 Ray 集群的生命周期](../../../index.md#lifecycle-management)
- [创建自定义映像](../../../index.md#custom-image)
- [设置专用连接和公共连接 (VPC)](../../../index.md#private-and-public-connectivity)
- [将 Private Service Connect 接口用于 Ray on Agent Platform](../../../index.md#use-psc-i-egress)
- [设置 Agent Platform 网络文件系统 (NFS) 上的 Ray](../../../index.md#rov-on-nfs)
- [设置使用 VPC-SC + VPC 对等互连的 Ray 信息中心和交互式 Shell](../../../index.md#workaround)

## 创建 Ray 集群

您可以使用 Google Cloud 控制台或 Agent Platform SDK for Python 创建 Ray 集群。一个集群最多可以有 2,000 个节点。一个工作器池中的节点数上限为 1,000。虽然工作器池的数量没有限制，但如果有大量工作器池（例如，有 1,000 个工作器池，每个工作器池有一个节点），可能会对集群性能产生负面影响。

在开始之前，请阅读 [Ray on Gemini Enterprise Agent Platform 概览](../ray.md)并[设置](set-up.md)您需要的所有必要工具。

Agent Platform 上的 Ray 集群在您创建后可能需要 10-20 分钟才能启动。

### 控制台

根据 [OSS Ray 最佳实践](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建议，强制在 Ray 头节点上将逻辑 CPU 数量设置为 0，以便避免在头节点上运行任何工作负载。

1. 在 Google Cloud 控制台中，前往“Ray on Agent Platform”页面。

   [前往“Ray on Agent Platform”页面](https://console.cloud.google.com/vertex-ai/ray?hl=zh-cn)
2. 点击**创建集群**，打开**创建集群**面板。
3. 对于**创建集群**面板中的每个步骤，请查看或替换默认集群信息。点击**继续**以完成每个步骤：

  1. 在**名称和区域**中，为集群指定**名称**并选择**位置**。
  2. 在**计算设置**中，指定 Gemini Enterprise Agent Platform 上的 Ray 集群的头节点的配置，包括其机器类型、加速器类型和数量、磁盘类型和大小以及副本数量。您可以酌情添加自定义映像 URI 来指定自定义容器映像，以添加默认容器映像未提供的 Python 依赖项。请参阅[自定义映像](../../../index.md#custom-image)。

     在**高级选项**下，您可以：

    - 指定您自己的加密密钥。
    - 指定[自定义服务账号](../../general/custom-service-account.md)。
    - 如果您在训练期间不需要监控工作负载的资源统计信息，请停用指标收集。

  3. （可选）如需为集群部署专用端点，建议使用 Private Service Connect。如需了解详情，请参阅 [Ray on Agent Platform 的 Private Service Connect 接口](../../../index.md#use-psc-i-egress)。

4. 点击**创建**。

### Ray on Agent Platform SDK

根据 [OSS Ray 最佳实践](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建议，强制在 Ray 头节点上将逻辑 CPU 数量设置为 0，以便避免在头节点上运行任何工作负载。

> **注意**：不建议将头节点配置为 GPU 节点并将其用于运行实际的训练工作负载。请改为创建 CPU 节点类型的头节点，并采用推荐的机器类型 n1-standard-16（或更高版本），同时使用 GPU 节点类型的工作器节点来训练和运行代码。

在交互式 Python 环境中，使用以下命令在 Gemini Enterprise Agent Platform 上创建 Ray 集群：

```python
import ray
import vertex_ray
from google.cloud import aiplatform
from vertex_ray import Resources
from vertex_ray.util.resources import NfsMount

# Define a default CPU cluster, machine_type is n1-standard-16, 1 head node and 1 worker node
head_node_type = Resources()
worker_node_types = [Resources()]

# Or define a GPU cluster.
head_node_type = Resources(
  machine_type="n1-standard-16",
  node_count=1,
  custom_image="us-docker.pkg.dev/my-project/ray-custom.2-9.py310:latest",  # Optional. When not specified, a prebuilt image is used.
)

worker_node_types = [Resources(
  machine_type="n1-standard-16",
  node_count=2,  # Must be >= 1
  accelerator_type="NVIDIA_TESLA_T4",
  accelerator_count=1,
  custom_image="us-docker.pkg.dev/my-project/ray-custom.2-9.py310:latest",  # When not specified, a prebuilt image is used.
)]
# Optional. Create cluster with Network File System (NFS) setup.
nfs_mount = NfsMount(
    server="10.10.10.10",
    path="nfs_path",
    mount_point="nfs_mount_point",
)
aiplatform.init()
# Initialize Agent Platform to retrieve projects for downstream operations.
# Create the Ray cluster on Agent Platform
CLUSTER_RESOURCE_NAME = vertex_ray.create_ray_cluster(
  head_node_type=head_node_type,
  network=NETWORK, #Optional
  worker_node_types=worker_node_types,
  python_version="3.10",  # Optional
  ray_version="2.47",  # Optional
  cluster_name=CLUSTER_NAME, # Optional
  service_account=SERVICE_ACCOUNT,  # Optional
  enable_metrics_collection=True,  # Optional. Enable metrics collection for monitoring.
  labels=LABELS,  # Optional.
  nfs_mounts=[nfs_mount],  # Optional.

)
```

其中：

- `CLUSTER_NAME`：Gemini Enterprise Agent Platform 上的 Ray 集群的名称，该名称在整个项目中必须是唯一的。
- `NETWORK`：（可选）VPC 网络的完整名称，格式为 `projects/PROJECT_ID/global/networks/VPC_NAME`。如需为集群设置专用端点（而非公共端点），请指定要与 Ray on Agent Platform 搭配使用的 VPC 网络。如需了解详情，请参阅[专用连接和公共连接](../../../index.md#private-and-public-connectivity)。
- **`VPC_NAME`**（可选）：虚拟机在运行时所在的 VPC。
- **`PROJECT_ID`**：您的 Google Cloud 项目 ID。您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到项目 ID。
- **`SERVICE_ACCOUNT`**：可选：用于在集群中运行 Ray 应用的服务账号。授予[必需的角色](../../training/persistent-resource-create.md#required_roles)。
- **`LABELS`**：（可选）带有用户定义元数据的标签，用于整理 Ray 集群。标签键和值不能超过 64 个字符（Unicode 代码点），并且只能包含小写字母、数字字符、下划线和短划线。允许使用国际字符。如需了解详情和标签示例，请访问 [https://goo.gl/xmQnxf](https://goo.gl/xmQnxf)。

> **注意**： 与使用开源 Ray 不同，您无需使用 `ray start` 或 `ray up` 在 Gemini Enterprise Agent Platform 上创建 Ray 集群。Gemini Enterprise Agent Platform 会管理机器和 Ray 集群的预配。

在状态更改为 `RUNNING` 之前，您应该会看到以下输出：

`none [Ray on Agent Platform]: Cluster State = State.PROVISIONING Waiting for cluster provisioning; attempt 1; sleeping for 0:02:30 seconds ... [Ray on Agent Platform]: Cluster State = State.RUNNING`

请注意以下几点：

- 第一个节点是头节点。
- 不支持 TPU 机器类型。

## 生命周期管理

在 Gemini Enterprise Agent Platform 上的 Ray 集群的生命周期内，每个操作都与一个状态相关联。下表总结了各个状态的结算状态和管理选项。[参考文档](../../../reference/rest/v1/projects.locations.persistentResources.md#state)提供了每种状态的定义。

| 操作 | 状态 | 计费？ | 是否可以执行删除操作？ | 是否可以执行取消操作？ |
| --- | --- | --- | --- | --- |
| 用户创建集群 | 正在预配 | 否 | 否 | 否 |
| 用户手动纵向扩容或缩容 | 正在更新 | 是，按实时大小 | 是 | 否 |
| 集群运行 | 正在运行 | 是 | 是 | 不适用 - 您可以删除 |
| 集群会自动扩容或缩容 | 正在更新 | 是，按实时大小 | 是 | 否 |
| 用户删除了集群 | 正在停止 | 否 | 否 | 不适用 - 已停止 |
| 集群进入错误状态 | 错误 | 否 | 是 | 不适用 - 您可以删除 |
| 不适用 | 状态不明 | 否 | 是 | 不适用 |

## 自定义映像（可选）

[预构建映像](../../supported-frameworks.md#ray)适用于大多数应用场景。如果您想构建自己的映像，请使用 Ray on Gemini Enterprise Agent Platform 预构建映像作为基础映像。如需了解如何根据基础映像构建自己的映像，请参阅 [Docker 文档](https://docs.cloud.google.com/build/docs/building/build-containers?hl=zh-cn)。

> **注意** ：如需详细了解可用的 Ray on Agent Platform 预构建容器映像，请参阅[支持的 Ray on Agent Platform 版本](../../supported-frameworks.md#ray)。

这些基础映像包含 Python、Ubuntu 和 Ray 的安装。
它们还包含以下依赖项，例如：

- python-json-logger
- google-cloud-resource-manager
- ca-certificates-java
- libatlas-base-dev
- liblapack-dev
- g++、libio-all-perl
- libyaml-0-2。

> **注意** ：如果您使用的 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn) 映像与您使用的 Gemini Enterprise Agent Platform 都在同一 Google Cloud 项目中，则无需进一步配置权限。您可以立即创建使用容器映像的 Ray 集群 Gemini Enterprise Agent Platform。

## 专用连接和公共连接

默认情况下，Ray on Agent Platform 会创建一个安全的公共端点，以便在 Gemini Enterprise Agent Platform 上的 Ray 集群中使用 Ray 客户端进行交互式开发。在开发或临时应用场景中使用公共连接。此公共端点可通过互联网访问。只有在 Ray 集群的用户项目中至少拥有 [Agent Platform User 角色权限](../../general/access-control.md#aiplatform.user)的授权用户才能访问集群。

如果您需要与集群建立专用连接，或者如果您使用 VPC Service Controls，则 Gemini Enterprise Agent Platform 上的 Ray 集群支持 VPC 对等互连。只有从与 Gemini Enterprise Agent Platform 对等互连的 VPC 网络中的客户端才能访问具有专用端点的集群。

如需使用 VPC 对等互连为 Ray on Agent Platform 设置专用连接，请在创建集群时选择 VPC 网络。VPC 网络需要在您的 VPC 网络和 Gemini Enterprise Agent Platform 之间建立[专用服务连接](../../general/vpc-peering.md#set-up-psa)。如果您要在控制台中使用 Ray on Agent Platform，则可以在[创建集群](../../../index.md#create-ray-cluster)时设置专用服务访问通道连接。

如果您想将 VPC Service Controls 和 VPC 对等互连与 Agent Platform 上的 Ray 集群搭配使用，则需要进行额外的设置才能使用 Ray 信息中心和交互式 Shell。按照[使用 VPC-SC + VPC 对等互连的 Ray 信息中心和交互式 Shell](../../../index.md#workaround) 中的说明，在您的用户项目中使用 VPC-SC 和 VPC 对等互连配置交互式 Shell 设置。

在 Gemini Enterprise Agent Platform 上创建 Ray 集群后，您可以使用 Python 版 Agent Platform SDK 连接到头节点。连接环境（例如 Compute Engine 虚拟机或 Vertex AI Workbench 实例）必须位于与 Gemini Enterprise Agent Platform 对等互连的 VPC 网络中。请注意，专用服务连接的 IP 地址数量有限，这可能会导致 IP 地址耗尽。因此，我们建议您为长时间运行的集群使用专用连接。

## Gemini Enterprise Agent Platform 上的 Ray 的 Private Service Connect 接口

Gemini Enterprise Agent Platform 上的 Ray 集群支持 Private Service Connect 接口出站和 Private Service Connect 接口入站。

如需使用 Private Service Connect 接口出站流量，请按照以下部分中的说明操作。如果未启用 VPC Service Controls，则使用 Private Service Connect 接口出站的集群会通过 Ray 客户端使用安全的公共端点进行入站。

如果启用了 VPC Service Controls，则 Private Service Connect 接口入站默认与 Private Service Connect 接口出站搭配使用。如需连接到 Ray 客户端，或通过笔记本为使用 Private Service Connect 接口入站的集群提交作业，请确保该笔记本位于用户项目 VPC 和子网中。如需详细了解如何设置 VPC Service Controls，请参阅[将 VPC Service Controls 与 Gemini Enterprise Agent Platform 搭配使用](../../general/vpc-service-controls.md)。

![启用 Private Service Connect 接口的示意图](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/psc-i-egress.png?hl=zh-cn)

### 启用 Private Service Connect 接口

按照[设置资源](../../general/vpc-psc-i-setup.md)指南设置 Private Service Connect 接口。设置资源后，您就可以在 Gemini Enterprise Agent Platform 上的 Ray 集群上启用 Private Service Connect 接口了。

### 控制台

1. 在创建集群时，指定**名称和区域**以及**计算设置**后，系统会显示**网络**选项。

   ![使用控制台指定网络](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/networking-optional.png?hl=zh-cn)
2. 请执行以下操作之一来设置网络连接：

   ![使用控制台创建新网络](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/networking-optional-2.png?hl=zh-cn)

  - 使用您在为 Private Service Connect 设置资源时指定的 `NETWORK_ATTACHMENT_NAME` 名称。
  - 点击下拉菜单中显示的**创建网络连接**按钮，创建新的网络连接。

3. 点击**创建网络连接**。
4. 在显示的子任务中，为新的网络连接指定名称、网络和子网。

   ![网络连接](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/network-attachment-new.png?hl=zh-cn)
5. 点击**创建**。

### Ray on Agent Platform SDK

Ray on Agent Platform SDK 是 Agent Platform SDK for Python 的一部分。如需了解如何安装或更新 Agent Platform SDK for Python，请参阅[安装 Agent Platform SDK for Python](../../start/install-sdk.md)。如需了解详情，请参阅 [Agent Platform SDK for Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google.cloud import aiplatform
import vertex_ray

# Initialization
aiplatform.init()

# Create a default cluster with network attachment configuration

psc_config = vertex_ray.PscIConfig(network_attachment=NETWORK_ATTACHMENT_NAME)
cluster_resource_name = vertex_ray.create_ray_cluster(
   psc_interface_config=psc_config,
)
```

其中：

- `NETWORK_ATTACHMENT_NAME`：您在用户项目中为 Private Service Connect 设置资源时指定的名称。

## Ray on Agent Platform 网络文件系统 (NFS)

如需让集群可以访问远程文件，请装载网络文件系统 (NFS) 共享。然后，您的作业可以像访问本地文件那样访问远程文件，从而实现高吞吐量和短延时。

### VPC 设置

您可以通过以下两种方式设置 VPC：

1. [创建 Private Service Connect 接口网络连接](../../general/vpc-psc-i-setup.md)。（推荐）
2. [设置 VPC 网络对等互连](../../general/vpc-peering.md)。

### 设置 NFS 实例

> **注意** ：如果您使用的是[第三方 NFS 解决方案](https://docs.cloud.google.com/architecture/filers-on-compute-engine?hl=zh-cn#filer_solutions_in_marketplace)，则可以跳过此步骤。

如需详细了解如何创建 Filestore 实例，请参阅[创建实例](https://docs.cloud.google.com/filestore/docs/creating-instances?hl=zh-cn#gcloud)。如果您使用的是 Private Service Connect 接口方法，则无需在创建 Filestore 时选择专用服务访问通道模式。

### 使用网络文件系统 (NFS)

如需使用网络文件系统，请指定**网络**或**网络连接**（推荐）。

### 控制台

1. 在创建页面的“网络”步骤中，在指定**网络**或**网络连接**后。为此，请点击“网络文件系统 (NFS)”部分下的**添加 NFS 装载**，然后指定 NFS 装载（服务器、路径和装载点）。

   | 字段 | 说明 |
   | --- | --- |
   | `server` | NFS 服务器的 IP 地址。此地址必须是您的 VPC 中的专用地址。 |
   | `path` | NFS 共享路径。此路径必须是以 `/` 开头的绝对路径。 |
   | `mountPoint` | 本地装载点。这必须是有效的 UNIX 目录名称。比方说，如果本地装载点是 `sourceData`，则指定训练虚拟机实例中的路径 `/mnt/nfs/ sourceData`。 |

   如需了解详情，请参阅[在何处指定计算资源](../../training/configure-compute.md)。
2. 指定服务器、路径和装载点。

   ![NFS 文件系统](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/network-file-system-mount.png?hl=zh-cn)

   > **注意** ：您可以装载多个 NFS 共享。点击**添加 NFS 装载**以指定其他 NFS 共享。
3. 点击**创建**。这将创建 Ray 集群。

## 使用 VPC-SC + VPC 对等互连的 Ray 信息中心和交互式 Shell

1. 配置 `peered-dns-domains`。

   ```bash
   {
     VPC_NAME=NETWORK_NAME
     REGION=LOCATION
     gcloud services peered-dns-domains create training-cloud \
     --network=$VPC_NAME \
     --dns-suffix=$REGION.aiplatform-training.cloud.google.com.

     # Verify
     gcloud beta services peered-dns-domains list --network $VPC_NAME;
   }

   ```

  - `NETWORK_NAME`：更改为对等互连的网络。
  - `LOCATION`：所需位置（例如 `us-central1`）。

2. 配置 `DNS managed zone`。

   ```bash
   {
     PROJECT_ID=PROJECT_ID
     ZONE_NAME=$PROJECT_ID-aiplatform-training-cloud-google-com
     DNS_NAME=aiplatform-training.cloud.google.com
     DESCRIPTION=aiplatform-training.cloud.google.com

     gcloud dns managed-zones create $ZONE_NAME  \
     --visibility=private  \
     --networks=https://www.googleapis.com/compute/v1/projects/$PROJECT_ID/global/networks/$VPC_NAME  \
     --dns-name=$DNS_NAME  \
     --description="Training $DESCRIPTION"
   }

   ```

  - `PROJECT_ID`：您的项目 ID。您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。

3. 记录 DNS 事务。

   ```bash
   {
     gcloud dns record-sets transaction start --zone=$ZONE_NAME

     gcloud dns record-sets transaction add \
     --name=$DNS_NAME. \
     --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction add \
     --name=*.$DNS_NAME. \
     --type=CNAME $DNS_NAME. \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction execute --zone=$ZONE_NAME
   }

   ```
4. 提交已启用交互式 Shell 和 VPC-SC 以及 VPC 对等互连的训练作业。

## 责任共担

保护 Gemini Enterprise Agent Platform 上的工作负载是一项责任共担。虽然 Gemini Enterprise Agent Platform 会定期升级基础架构配置以解决安全漏洞，但 Gemini Enterprise Agent Platform 不会自动升级 Gemini Enterprise Agent Platform 上的现有 Ray 集群和永久性资源，以避免抢占正在运行的工作负载。因此，您需要负责以下任务：

1. 定期删除并重新创建 Ray on Gemini Enterprise Agent Platform 集群和永久性资源，以使用最新的基础设施版本。Gemini Enterprise Agent Platform 建议您至少每 30 天重新创建一次集群和永久性资源。
2. 正确配置您使用的所有自定义映像。

如需了解详情，请参阅[责任共担](../../shared-responsibility.md)。

## 后续步骤

- [在 Gemini Enterprise Agent Platform 上开发 Ray 应用](develop-application.md)
