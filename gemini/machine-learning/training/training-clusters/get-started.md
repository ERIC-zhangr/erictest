---
title: "开始使用训练集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

在您可以在 Gemini Enterprise Agent Platform 训练集群上部署第一个集群之前，您必须配置您的Google Cloud 项目和环境。本指南涵盖了所有必要的前提条件，主要分为以下三类：

- 项目访问权限：获得对该服务的访问权限（仅限受邀用户）。
- 资源配置：启用 API 并设置所需的 VPC 网络和存储服务。
- 用户权限：授予进行集群管理和资源访问所需的 IAM 角色。

完成这些步骤可为您的项目成功部署做好准备。

## 前提条件

如需使用训练集群，您必须：

1. 联系您的销售代表获取访问权限，**将您的项目列入许可名单**。
2. 在受支持的区域中获取 [GPU 集群](https://docs.cloud.google.com/ai-hypercomputer/docs/process-overview?hl=zh-cn#choose-a-consumption-option-and-obtain-capacity)的**容量**。
3. **启用必要的 API**，包括 Compute Engine、Filestore、Cloud Storage、Managed Lustre（可选）、[Hypercomputer Configuration Service](https://docs.cloud.google.com/ai-hypercomputer/docs?hl=zh-cn) 和 Agent Platform API。
4. **配置网络**，确保现有网络满足特定条件（例如，Google 专用访问通道、防火墙规则），或者创建新的 VPC 网络和子网。
5. 通过创建可用区级或区域级 Filestore 实例作为 `/home` 目录来**配置存储空间**，并可以选择性地配置[Google Cloud 管理的 Lustre 实例](https://docs.cloud.google.com/managed-lustre/docs/overview?hl=zh-cn)。
6. 按照 [IAM 权限](../../../index.md#iam-permissions)部分所述，向用户**授予 IAM 权限**，以便用户管理集群、访问存储空间以及通过 SSH 访问集群节点。

### 支持的区域

加速器的可用性因区域和可用区而异。如需查看每个位置可用的加速器，请参阅[使用加速器](../../general/locations.md#accelerators)。

> **注意**：向此列表中未包含的任何区域发出请求都会导致 API 错误。

- `us-central1`
- `us-east1`
- `us-east4`
- `us-east5`
- `us-south1`
- `us-west1`
- `us-west4`
- `asia-southeast1`
- `europe-west1`
- `europe-west4`
- `europe-north1`
- `asia-south2`
- `me-central1`

### IAM 权限

1. 向将要管理训练集群的用户授予 `roles/aiplatform.admin` 角色。
2. 向仅需查看集群及其配置的用户授予 `roles/aiplatform.viewer` 角色。
3. 向管理（创建、删除和更新）集群的用户或服务账号授予以下 IAM 角色：

   | 角色名称 | 角色 ID |
   | --- | --- |
   | Compute Instance Admin (v1) | `roles/compute.instanceAdmin.v1` |
   | Logs Writer | `roles/logging.logWriter` |
   | Monitoring Metric Writer | `roles/monitoring.metricWriter` |
   | 服务账号用户 | `roles/iam.serviceAccountUser` |
   | Service Networking Admin | `roles/servicenetworking.networksAdmin` |
4. 如需通过 SSH 访问 Slurm 登录节点，请授予以下权限：

   | 权限 | 广告内容描述 | 用途 |
   | --- | --- | --- |
   | [Compute OS Login](https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin?hl=zh-cn#configure_users) | 以标准（非管理员）用户身份登录虚拟机。如果需要 `sudo`，请改用 Compute OS Admin Login。 | 通过 SSH 连接到已部署的登录节点 |
   | [IAP-secured Tunnel User](https://docs.cloud.google.com/iap/docs/managing-access?hl=zh-cn) | 可访问使用 Identity-Aware Proxy 的隧道资源。 | 通过 SSH 连接到已部署的登录节点 |

#### 集群服务账号所需的角色

如果您在创建集群时未设置 `runtime_spec.service_account`，Gemini Enterprise Agent Platform 训练集群会将 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)附加到集群节点。该账号可能拥有项目级角色（例如 `roles/editor`），这允许在集群上运行的任何用户或作业修改其他项目资源。

遵循最小权限原则，在集群所在项目中创建并关联一个专用的[用户代管式服务](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#user-managed)，并仅为其分配所需的最低权限角色。如果集群节点无法在之前已加入的项目中使用自定义服务账号进行初始化，请与您的客户支持团队联系，以更新项目的服务账号许可清单。向附加到集群节点的服务账号授予以下 IAM 角色：

| 角色名称 | 角色 ID | 用途 |
| --- | --- | --- |
| Logs Writer | `roles/logging.logWriter` | 必需。写入集群和工作负载日志。 |
| Monitoring Metric Writer | `roles/monitoring.metricWriter` | 必需。写入集群和节点指标。 |
| Storage Object User | `roles/storage.objectUser` | 可选。在集群使用的特定 Cloud Storage 存储桶（而非项目）上授予。允许节点使用 Cloud Storage FUSE 从这些存储桶读取数据和向其中写入数据。 |
| Artifact Registry Reader | `roles/artifactregistry.reader` | 可选。在集群从中拉取映像的特定 Artifact Registry 代码库（而非项目）上授予。允许节点从这些代码库中拉取容器映像。 |

向创建或更新集群或连接到登录节点的用户授予集群服务账号的 Service Account User 角色 (`roles/iam.serviceAccountUser`)。

创建集群后，您将无法更改 `runtime_spec.service_account`。如需将现有集群从权限过高的服务账号中移出，请在同一项目中创建一个具有专用用户代管式服务账号的新集群，然后删除现有集群。

如果您无法重新创建集群，则可以就地减少授予其关联服务账号的角色：

1. 向集群的关联服务账号授予上表中的最低必需角色。
2. 查看 [IAM 角色建议](https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview?hl=zh-cn)，并审核项目中使用同一服务账号的其他工作负载，确保它们不依赖于更广泛的权限。
3. 撤消服务账号的过于宽泛的角色，例如 `roles/editor`。

> **注意：**如果现有集群使用 Compute Engine 默认服务账号，则项目中的其他 Compute Engine 虚拟机和服务可能会共享该服务账号。从默认服务账号中撤消过于宽泛的角色（例如 `roles/editor`）会影响使用该账号的所有工作负载。

### 启用 API

1. 启用 Compute Engine API：

   ```text only
      gcloud services enable compute.googleapis.com
   ```
2. 启用服务网络，因为必须先部署 Filestore，然后才能创建集群。

   ```text only
      gcloud services enable servicenetworking.googleapis.com
   ```
3. 启用 Cloud Storage API：

   ```text only
       gcloud services enable storage.googleapis.com
   ```
4. 启用 Lustre API（如果使用 Lustre）：

   ```text only
   gcloud services enable lustre.googleapis.com
   ```
5. 启用 HCS API：

   ```text only
   gcloud services enable hypercomputecluster.googleapis.com
   ```
6. 启用 [Gemini Enterprise API](https://console.cloud.google.com/?hl=zh-cn)：

   ```text only
   gcloud services enable aiplatform.googleapis.com
   ```
7. 启用 [Cloud Resource Manager API](https://console.cloud.google.com/?hl=zh-cn):

   ```text only
   gcloud services enable cloudresourcemanager.googleapis.com
   ```

## 后续步骤

如需获取有关创建训练集群和运行 AI/机器学习工作负载的详细指南，请与您的销售代表联系。
