---
title: "使用 Private Service Connect 从本地访问训练流水线"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-pipelines?hl=zh-cn
---

Gemini Enterprise Agent Platform Pipelines 是一项代管式服务，可帮助您在 Google Cloud 平台上构建、部署和管理端到端机器学习 (ML) 工作流。它提供了一个用于运行流水线的无服务器环境，因此您无需担心管理基础架构。

在本教程中，您将使用 Agent Platform 流水线在混合网络环境中运行自定义训练作业，并在 Gemini Enterprise Agent Platform 中部署经过训练的模型。

整个过程需要两到三个小时才能完成，其中流水线运行需要约 50 分钟。

本教程适用于熟悉 Gemini Enterprise Agent Platform、虚拟私有云 (VPC)、 Google Cloud 控制台和 [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 的企业网络管理员、数据科学家和研究人员。熟悉 [Vertex AI Workbench](../../notebooks/workbench/introduction.md) 会很有帮助，但不强制要求。

![使用 Private Service Connect 访问训练流水线的架构图。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-psc-pipelines.png?hl=zh-cn)

## 目标

- 创建两个 Virtual Private Cloud (VPC) 网络：

  - 一个 (`vertex-networking-vpc`) 用于使用 Agent Platform Pipelines API 创建和托管流水线模板，以训练机器学习模型并将其部署到端点。
  - 另一个 (`onprem-dataservice-vpc`) 代表本地网络。

- 将这两个 VPC 网络连接如下所示：

  - 部署高可用性 VPN 网关、Cloud VPN 隧道和 Cloud Router 路由器，以连接 `vertex-networking-vpc` 和 `onprem-dataservice-vpc`。
  - 创建 Private Service Connect (PSC) 端点，以将专用请求转发到 Agent Platform Pipelines REST API。
  - 在 `vertex-networking-vpc` 中配置 Cloud Router 路由器自定义路由通告，以向 `onprem-dataservice-vpc` 通告 Private Service Connect 端点的路由。

- 在 `onprem-dataservice-vpc` VPC 网络中创建 Filestore 实例，并在 NFS 共享中向其添加训练数据。
- 为训练作业创建 Python 软件包应用。
- 创建 Agent Platform Pipelines 作业模板，以执行以下操作：

  - 针对 NFS 共享中的数据创建并运行训练作业。
  - 导入经过训练的模型，并将其上传到 Gemini Enterprise Agent Platform Model Registry。
  - 创建用于在线预测的 Gemini Enterprise Agent Platform 端点。
  - 将模型部署到端点。

- 将流水线模板上传到 Artifact Registry 代码库。
- 使用 Agent Platform Pipelines REST API 从本地数据服务主机 (`on-prem-dataservice-host`) 触发流水线运行。

## 费用

在本文档中，您将使用 Google Cloud的以下收费组件：

- [Cloud NAT](https://docs.cloud.google.com/nat/pricing?hl=zh-cn)
- [Cloud Storage](https://docs.cloud.google.com/storage/pricing?hl=zh-cn)
- [Cloud VPN](https://docs.cloud.google.com/network-connectivity/pricing?hl=zh-cn#vpn-pricing)
- [Compute Engine](https://cloud.google.com/compute/all-pricing?hl=zh-cn)
- [Filestore](https://docs.cloud.google.com/filestore/pricing?hl=zh-cn)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)
- [Virtual Private Cloud](https://docs.cloud.google.com/vpc/pricing?hl=zh-cn)

如需根据您的预计使用量来估算费用，请使用[价格计算器](https://docs.cloud.google.com/products/calculator?hl=zh-cn)。

      新 Google Cloud 用户可能有资格申请[免费试用](https://docs.cloud.google.com/free?hl=zh-cn)。

完成本文档中描述的任务后，您可以通过删除所创建的资源来避免继续计费。如需了解详情，请参阅[清理](../../index.md#clean-up)。

## 准备工作

1. 在 Google Cloud 控制台中，前往项目选择器页面。

   [转到“项目选择器”](https://console.cloud.google.com/projectselector2/home/dashboard?hl=zh-cn)
2. 选择或创建 Google Cloud 项目。

   **选择或创建项目所需的角色**

   - **选择项目**：选择项目不需要特定的 IAM 角色，您可以选择已获授角色的任何项目。
   - **创建项目**：如需创建项目，您需要拥有 Project Creator 角色 (`roles/resourcemanager.projectCreator`)，该角色包含 `resourcemanager.projects.create` 权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。
3. 验证是否已为您的 Google Cloud 项目[启用结算功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled?hl=zh-cn#confirm_billing_is_enabled_on_a_project)。
4. 打开 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor?hl=zh-cn) 以执行本教程中列出的命令。Cloud Shell 是 Google Cloud 的互动式 shell 环境，可让您通过网络浏览器管理项目和资源。
5. 在 Cloud Shell 中，将当前项目设置为您的 Google Cloud 项目 ID，并将同一项目 ID 存储在 `projectid` shell 变量中：

   ```
     projectid="PROJECT_ID"
     gcloud config set project ${projectid}
   ```

     将 `PROJECT_ID` 替换为您的项目 ID。如有必要，您可以在 Google Cloud 控制台中查找项目 ID。如需了解详情，请参阅[查找项目 ID](../tutorials/tabular-bq-prediction/prerequisites.md#find-project-id)。
6. 如果您不是 Project Owner，请让 Project Owner 为您授予 [Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj?hl=zh-cn#resourcemanager.projectIamAdmin) 角色。您必须具有此角色才能在下一步中授予 IAM 角色。
7. 向您的用户账号授予角色。对以下每个 IAM 角色运行以下命令一次：
    `roles/artifactregistry.admin, roles/artifactregistry.repoAdmin, roles/compute.instanceAdmin.v1, roles/compute.networkAdmin, roles/compute.securityAdmin, roles/dns.admin, roles/file.editor, roles/logging.viewer, roles/logging.admin, roles/notebooks.admin, roles/iam.serviceAccountAdmin, roles/iam.serviceAccountUser, roles/servicedirectory.editor, roles/servicemanagement.quotaAdmin, roles/serviceusage.serviceUsageAdmin, roles/storage.admin, roles/storage.objectAdmin, roles/aiplatform.admin, roles/aiplatform.user, roles/aiplatform.viewer, roles/iap.admin, roles/iap.tunnelResourceAccessor, roles/resourcemanager.projectIamAdmin`

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替换以下内容：

  - `PROJECT_ID`：您的项目 ID。
  - `USER_IDENTIFIER`：您的用户账号的标识符。 例如 `myemail@example.com`。
  - `ROLE`：您向用户账号授予的 IAM 角色。

8. 启用 DNS、Artifact Registry、IAM、Compute Engine、Cloud Logging、Network Connectivity、Notebooks、Cloud Filestore、Service Networking、Service Usage 和 Agent Platform API（如果尚未启用）：

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   ```bash
   gcloud services enable dns.googleapis.com artifactregistry.googleapis.com iam.googleapis.com compute.googleapis.com logging.googleapis.com networkconnectivity.googleapis.com notebooks.googleapis.com file.googleapis.com servicenetworking.googleapis.com serviceusage.googleapis.com aiplatform.googleapis.com
   ```

## 创建 VPC 网络

在本部分中，您将创建两个 VPC 网络：一个用于访问 Agent Platform Pipelines 的 Google API，另一个用于模拟本地网络。在两个 VPC 网络中，您都需要创建一个 Cloud Router 路由器和 Cloud NAT 网关。Cloud NAT 网关为没有外部 IP 地址的 Compute Engine 虚拟机实例提供传出连接。

1. 在 Cloud Shell 中，运行以下命令，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 创建 `vertex-networking-vpc` VPC 网络：

   ```bash
   gcloud compute networks create vertex-networking-vpc \
       --subnet-mode custom
   ```
3. 在 `vertex-networking-vpc` 网络中，创建一个名为 `pipeline-networking-subnet1` 的子网，其主要 IPv4 范围为 `10.0.0.0/24`：

   ```bash
   gcloud compute networks subnets create pipeline-networking-subnet1 \
       --range=10.0.0.0/24 \
       --network=vertex-networking-vpc \
       --region=us-central1 \
       --enable-private-ip-google-access
   ```
4. 创建用于模拟本地网络的 VPC 网络 (`onprem-dataservice-vpc`)：

   ```bash
   gcloud compute networks create onprem-dataservice-vpc \
       --subnet-mode custom
   ```
5. 在 `onprem-dataservice-vpc` 网络中，创建一个名为 `onprem-dataservice-vpc-subnet1` 的子网，其主要 IPv4 范围为 `172.16.10.0/24`：

   ```bash
   gcloud compute networks subnets create onprem-dataservice-vpc-subnet1 \
       --network onprem-dataservice-vpc \
       --range 172.16.10.0/24 \
       --region us-central1 \
       --enable-private-ip-google-access
   ```

### 验证 VPC 网络是否已正确配置

1. 在 Google Cloud 控制台中，前往 **VPC 网络**页面上的**当前项目中的网络**标签页。

   [进入 VPC 网络页面](https://console.cloud.google.com/networking/networks/list?pageTab=CURRENT_PROJECT_NETWORKS&hl=zh-cn)
2. 在 VPC 网络列表中，验证是否已创建 `vertex-networking-vpc` 和 `onprem-dataservice-vpc` 这两个网络。
3. 点击**当前项目中的子网**标签页。
4. 在 VPC 子网列表中，验证是否已创建 `pipeline-networking-subnet1` 和 `onprem-dataservice-vpc-subnet1` 子网。

## 配置混合连接

在本部分中，您将创建两个相互连接的高可用性 VPN 网关。一个位于 `vertex-networking-vpc` VPC 网络中。另一个位于 `onprem-dataservice-vpc` VPC 网络中。 每个网关包含一个 Cloud Router 路由器和一对 VPN 隧道。

### 创建高可用性 VPN 网关

1. 在 Cloud Shell 中，为 `vertex-networking-vpc` VPC 网络创建高可用性 VPN 网关：

   ```bash
   gcloud compute vpn-gateways create vertex-networking-vpn-gw1 \
       --network vertex-networking-vpc \
       --region us-central1
   ```
2. 为 `onprem-dataservice-vpc` VPC 网络创建高可用性 VPN 网关：

   ```bash
   gcloud compute vpn-gateways create onprem-vpn-gw1 \
       --network onprem-dataservice-vpc \
       --region us-central1
   ```
3. 在 Google Cloud 控制台中，前往 **VPN** 页面上的 **Cloud VPN 网关**标签页。

   [转到 VPN](https://console.cloud.google.com/hybrid/vpn?tab=gateways&hl=zh-cn)
4. 验证是否已创建两个网关（`vertex-networking-vpn-gw1` 和 `onprem-vpn-gw1`），并且每个网关具有两个接口 IP 地址。

### 创建 Cloud Router 路由器和 Cloud NAT 网关

在两个 VPC 网络中，您都需要创建两个 Cloud Router 路由器：一个用于与 Cloud NAT 搭配使用，另一个用于管理高可用性 VPN 的 BGP 会话。

1. 在 Cloud Shell 中，为将用于 VPN 的 `vertex-networking-vpc` VPC 网络创建一个 Cloud Router 路由器：

   ```bash
   gcloud compute routers create vertex-networking-vpc-router1 \
       --region us-central1 \
       --network vertex-networking-vpc \
       --asn 65001
   ```
2. 为将用于 VPN 的 `onprem-dataservice-vpc` VPC 网络创建一个 Cloud Router 路由器：

   ```bash
   gcloud compute routers create onprem-dataservice-vpc-router1 \
       --region us-central1 \
       --network onprem-dataservice-vpc \
       --asn 65002
   ```
3. 为将用于 Cloud NAT 的 `vertex-networking-vpc` VPC 网络创建 Cloud Router 路由器：

   ```bash
   gcloud compute routers create cloud-router-us-central1-vertex-nat \
       --network vertex-networking-vpc \
       --region us-central1
   ```
4. 在 Cloud Router 路由器上配置 Cloud NAT 网关：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1 \
       --router=cloud-router-us-central1-vertex-nat \
       --auto-allocate-nat-external-ips \
       --nat-all-subnet-ip-ranges \
       --region us-central1
   ```
5. 为将用于 Cloud NAT 的 `onprem-dataservice-vpc` VPC 网络创建 Cloud Router 路由器：

   ```bash
   gcloud compute routers create cloud-router-us-central1-onprem-nat \
       --network onprem-dataservice-vpc \
       --region us-central1
   ```
6. 在 Cloud Router 路由器上配置 Cloud NAT 网关：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1-on-prem \
       --router=cloud-router-us-central1-onprem-nat \
       --auto-allocate-nat-external-ips \
       --nat-all-subnet-ip-ranges \
       --region us-central1
   ```
7. 在 Google Cloud 控制台中，前往 **Cloud Router** 页面。

   [前往“Cloud Router 路由器”](https://console.cloud.google.com/hybrid/routers/list?hl=zh-cn)
8. 在 **Cloud Router 路由器**列表中，验证是否已创建以下路由器：

   您可能需要刷新 Google Cloud 控制台浏览器标签页才能查看新值。

  - `cloud-router-us-central1-onprem-nat`
  - `cloud-router-us-central1-vertex-nat`
  - `onprem-dataservice-vpc-router1`
  - `vertex-networking-vpc-router1`

9. 在 Cloud Router 路由器列表中，点击 `cloud-router-us-central1-vertex-nat`。
10. 在**路由器详情**页面中，验证是否已创建 `cloud-nat-us-central1` Cloud NAT 网关。
11. 点击 arrow_back 返回箭头以返回 **Cloud Router 路由器**页面。
12. 在 Cloud Router 路由器列表中，点击 `cloud-router-us-central1-onprem-nat`。
13. 在**路由器详情**页面中，验证是否已创建 `cloud-nat-us-central1-on-prem` Cloud NAT 网关。

### 创建 VPN 隧道

1. 在 Cloud Shell 中，在 `vertex-networking-vpc` 网络中创建一个名为 `vertex-networking-vpc-tunnel0` 的 VPN 隧道：

   ```bash
   gcloud compute vpn-tunnels create vertex-networking-vpc-tunnel0 \
       --peer-gcp-gateway onprem-vpn-gw1 \
       --region us-central1 \
       --ike-version 2 \
       --shared-secret [ZzTLxKL8fmRykwNDfCvEFIjmlYLhMucH] \
       --router vertex-networking-vpc-router1 \
       --vpn-gateway vertex-networking-vpn-gw1 \
       --interface 0
   ```
2. 在 `vertex-networking-vpc` 网络中，创建一个名为 `vertex-networking-vpc-tunnel1` 的 VPN 隧道：

   ```bash
   gcloud compute vpn-tunnels create vertex-networking-vpc-tunnel1 \
       --peer-gcp-gateway onprem-vpn-gw1 \
       --region us-central1 \
       --ike-version 2 \
       --shared-secret [bcyPaboPl8fSkXRmvONGJzWTrc6tRqY5] \
       --router vertex-networking-vpc-router1 \
       --vpn-gateway vertex-networking-vpn-gw1 \
       --interface 1
   ```
3. 在 `onprem-dataservice-vpc` 网络中，创建一个名为 `onprem-dataservice-vpc-tunnel0` 的 VPN 隧道：

   ```bash
   gcloud compute vpn-tunnels create onprem-dataservice-vpc-tunnel0 \
       --peer-gcp-gateway vertex-networking-vpn-gw1 \
       --region us-central1\
       --ike-version 2 \
       --shared-secret [ZzTLxKL8fmRykwNDfCvEFIjmlYLhMucH] \
       --router onprem-dataservice-vpc-router1 \
       --vpn-gateway onprem-vpn-gw1 \
       --interface 0
   ```
4. 在 `onprem-dataservice-vpc` 网络中，创建一个名为 `onprem-dataservice-vpc-tunnel1` 的 VPN 隧道：

   ```bash
   gcloud compute vpn-tunnels create onprem-dataservice-vpc-tunnel1 \
       --peer-gcp-gateway vertex-networking-vpn-gw1 \
       --region us-central1\
       --ike-version 2 \
       --shared-secret [bcyPaboPl8fSkXRmvONGJzWTrc6tRqY5] \
       --router onprem-dataservice-vpc-router1 \
       --vpn-gateway onprem-vpn-gw1 \
       --interface 1
   ```
5. 在 Google Cloud 控制台中，前往 **VPN** 页面。

   [转到 VPN](https://console.cloud.google.com/hybrid/vpn?hl=zh-cn)
6. 在 VPN 隧道列表中，验证是否已创建这四个 VPN 隧道。

## 建立 BGP 会话

Cloud Router 路由器使用边界网关协议 (BGP) 在 VPC 网络（在本例中为 `vertex-networking-vpc`）和本地网络（由 `onprem-dataservice-vpc` 表示）之间交换路由。在 Cloud Router 路由器上，为本地路由器配置接口和 BGP 对等端。此接口和 BGP 对等配置共同构成了 BGP 会话。在本部分中，您将分别为 `vertex-networking-vpc` 和 `onprem-dataservice-vpc` 创建两个 BGP 会话。

在路由器之间配置接口和 BGP 对等方后，它们将自动开始交换路由。

### 为 `vertex-networking-vpc` 建立 BGP 会话

1. 在 Cloud Shell 中，在 `vertex-networking-vpc` 网络中为 `vertex-networking-vpc-tunnel0` 创建一个 BGP 接口：

   ```bash
   gcloud compute routers add-interface vertex-networking-vpc-router1 \
       --interface-name if-tunnel0-to-onprem \
       --ip-address 169.254.0.1 \
       --mask-length 30 \
       --vpn-tunnel vertex-networking-vpc-tunnel0 \
       --region us-central1
   ```
2. 在 `vertex-networking-vpc` 网络中，为 `bgp-onprem-tunnel0` 创建一个 BGP 对等方：

   ```bash
   gcloud compute routers add-bgp-peer vertex-networking-vpc-router1 \
       --peer-name bgp-onprem-tunnel0 \
       --interface if-tunnel0-to-onprem \
       --peer-ip-address 169.254.0.2 \
       --peer-asn 65002 \
       --region us-central1
   ```
3. 在 `vertex-networking-vpc` 网络中，为 `vertex-networking-vpc-tunnel1` 创建一个 BGP 接口：

   ```bash
   gcloud compute routers add-interface vertex-networking-vpc-router1 \
       --interface-name if-tunnel1-to-onprem \
       --ip-address 169.254.1.1 \
       --mask-length 30 \
       --vpn-tunnel vertex-networking-vpc-tunnel1 \
       --region us-central1
   ```
4. 在 `vertex-networking-vpc` 网络中，为 `bgp-onprem-tunnel1` 创建一个 BGP 对等方：

   ```bash
   gcloud compute routers add-bgp-peer vertex-networking-vpc-router1 \
       --peer-name bgp-onprem-tunnel1 \
       --interface if-tunnel1-to-onprem \
       --peer-ip-address 169.254.1.2 \
       --peer-asn 65002 \
       --region us-central1
   ```

### 为 `onprem-dataservice-vpc` 建立 BGP 会话

1. 在 `onprem-dataservice-vpc` 网络中，为 `onprem-dataservice-vpc-tunnel0` 创建一个 BGP 接口：

   ```bash
   gcloud compute routers add-interface onprem-dataservice-vpc-router1 \
       --interface-name if-tunnel0-to-vertex-networking-vpc \
       --ip-address 169.254.0.2 \
       --mask-length 30 \
       --vpn-tunnel onprem-dataservice-vpc-tunnel0 \
       --region us-central1
   ```
2. 在 `onprem-dataservice-vpc` 网络中，为 `bgp-vertex-networking-vpc-tunnel0` 创建一个 BGP 对等方：

   ```bash
   gcloud compute routers add-bgp-peer onprem-dataservice-vpc-router1 \
       --peer-name bgp-vertex-networking-vpc-tunnel0 \
       --interface if-tunnel0-to-vertex-networking-vpc \
       --peer-ip-address 169.254.0.1 \
       --peer-asn 65001 \
       --region us-central1
   ```
3. 在 `onprem-dataservice-vpc` 网络中，为 `onprem-dataservice-vpc-tunnel1` 创建一个 BGP 接口：

   ```bash
   gcloud compute routers add-interface onprem-dataservice-vpc-router1  \
       --interface-name if-tunnel1-to-vertex-networking-vpc \
       --ip-address 169.254.1.2 \
       --mask-length 30 \
       --vpn-tunnel onprem-dataservice-vpc-tunnel1 \
       --region us-central1
   ```
4. 在 `onprem-dataservice-vpc` 网络中，为 `bgp-vertex-networking-vpc-tunnel1` 创建一个 BGP 对等方：

   ```bash
   gcloud compute routers add-bgp-peer onprem-dataservice-vpc-router1 \
       --peer-name bgp-vertex-networking-vpc-tunnel1 \
       --interface if-tunnel1-to-vertex-networking-vpc \
       --peer-ip-address 169.254.1.1 \
       --peer-asn 65001 \
       --region us-central1
   ```

### 验证 BGP 会话创建

1. 在 Google Cloud 控制台中，前往 **VPN** 页面。

   [转到 VPN](https://console.cloud.google.com/hybrid/vpn/list?hl=zh-cn)
2. 在 VPN 隧道列表中，验证每个隧道的 **BGP 会话状态**列中的值是否已从 **配置 BGP 会话**更改为 **BGP 已建立**。您可能需要刷新 Google Cloud 控制台浏览器标签页才能查看新值。

### 验证 `onprem-dataservice-vpc` 是否了解路由

1. 在 Google Cloud 控制台中，前往 **VPC 网络**页面。

   [进入 VPC 网络页面](https://console.cloud.google.com/networking/networks/list?hl=zh-cn)
2. 在 VPC 网络列表中，点击 `onprem-dataservice-vpc`。
3. 点击**路由**标签页。
4. 在**区域**列表中选择 **us-central1（爱荷华）**，然后点击**查看**。
5. 在**目标 IP 范围**列中，验证 `pipeline-networking-subnet1` 子网 IP 范围 (`10.0.0.0/24`) 是否出现两次。

   您可能需要刷新 Google Cloud 控制台浏览器标签页才能看到这两项条目。

### 验证 `vertex-networking-vpc` 是否了解路由

1. 点击 arrow_back 返回箭头以返回 **VPC 网络**页面。
2. 在 VPC 网络列表中，点击 `vertex-networking-vpc`。
3. 点击**路由**标签页。
4. 在**区域**列表中选择 **us-central1（爱荷华）**，然后点击**查看**。
5. 在**目标 IP 范围**列中，验证 `onprem-dataservice-vpc-subnet1` 子网的 IP 范围 (`172.16.10.0/24`) 是否出现两次。

## 为 Google API 创建 Private Service Connect 端点

在本部分中，您将为 Google API 创建 Private Service Connect 端点，以便通过该端点从您的本地网络访问 Agent Platform Pipelines REST API。

1. 在 Cloud Shell 中，预留将用于访问 Google API 的使用方端点 IP 地址：

   ```bash
   gcloud compute addresses create psc-googleapi-ip \
       --global \
       --purpose=PRIVATE_SERVICE_CONNECT \
       --addresses=192.168.0.1 \
       --network=vertex-networking-vpc
   ```
2. 创建转发规则以将端点连接到 Google API 和服务。

   ```bash
   gcloud compute forwarding-rules create pscvertex \
      --global \
      --network=vertex-networking-vpc \
      --address=psc-googleapi-ip \
      --target-google-apis-bundle=all-apis
   ```

## 为 `vertex-networking-vpc` 创建自定义路由通告

在本部分中，您将为 `vertex-networking-vpc-router1`（`vertex-networking-vpc` 的 Cloud Route 路由器）创建[自定义路由通告](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip?hl=zh-cn)，以将 PSC 端点的 IP 地址通告给 `onprem-dataservice-vpc` VPC 网络。

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 页面。

   [前往“Cloud Router 路由器”](https://console.cloud.google.com/hybrid/routers/list?hl=zh-cn)
2. 在 Cloud Router 路由器列表中，点击 `vertex-networking-vpc-router1`。
3. 在**路由器详情**页面上，点击 edit **修改**。
4. 在**通告的路由**部分，对于**路由**，选择**创建自定义路由**。
5. 选中**通告向 Cloud Router 路由器公开的所有子网**复选框，以继续通告 Cloud Router 路由器可用的子网。启用此选项可模拟 Cloud Router 路由器在默认通告模式下的行为。
6. 点击**添加自定义路由**。
7. 对于**来源**，选择**自定义 IP 范围**。
8. 在 **IP 地址范围**字段中，输入以下 IP 地址：

   ```
   192.168.0.1
   ```
9. 在**说明**字段中，输入以下文本：

   ```
   Custom route to advertise Private Service Connect endpoint IP address
   ```
10. 点击**完成**，然后点击**保存**。

### 验证 `onprem-dataservice-vpc` 是否已获知通告的路由

1. 在 Google Cloud 控制台中，转到**路由**页面。

   [进入“路由”](https://console.cloud.google.com/networking/routes/list?hl=zh-cn)
2. 在**有效路由**标签页上，执行以下操作：

  1. 在**网络**字段中，选择 `onprem-dataservice-vpc`。
  2. 在**区域**字段中，选择 `us-central1 (Iowa)`。
  3. 点击**视图**。
  4. 在路由列表中，验证是否存在名称以 `onprem-dataservice-vpc-router1-bgp-vertex-networking-vpc-tunnel0` 开头的两个条目，以及名称以 `onprem-dataservice-vpc-router1-bgp-vertex-networking-vpc-tunnel1` 开头的两个条目。

     如果这些条目没有立即显示，请等待几分钟，然后刷新 Google Cloud 控制台浏览器标签页。
  5. 验证其中两个条目的**目标 IP 范围**为 `192.168.0.1/32`，另外两个条目的**目标 IP 范围**为 `10.0.0.0/24`。

## 在 `onprem-dataservice-vpc` 中创建虚拟机实例

在本部分中，您将创建一个虚拟机实例，以模拟本地数据服务主机。按照 Compute Engine 和 IAM [最佳实践](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts?hl=zh-cn#single-purpose)，此虚拟机使用用户管理的服务账号，而不是 Compute Engine [默认服务账号](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#default)。

### 为虚拟机实例创建用户管理的服务账号

1. 在 Cloud Shell 中，运行以下命令，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 创建名为 `onprem-user-managed-sa` 的服务账号：

   ```bash
   gcloud iam service-accounts create onprem-user-managed-sa \
       --display-name="onprem-user-managed-sa"
   ```
3. 将 [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) 角色分配给该服务账号：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
4. 分配 [Agent Platform Viewer (`roles/aiplatform.viewer`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.viewer) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.viewer"
   ```
5. 分配 [Filestore Editor (`roles/file.editor`)](https://docs.cloud.google.com/iam/docs/roles-permissions/file?hl=zh-cn#file.editor) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/file.editor"
   ```
6. 分配 [Service Account Admin (`roles/iam.serviceAccountAdmin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountAdmin) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/iam.serviceAccountAdmin"
   ```
7. 分配 [Service Account User`roles/iam.serviceAccountUser` (](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountUser)) 角色。

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/iam.serviceAccountUser"
   ```
8. 分配 [Artifact Registry Reader (`roles/artifactregistry.reader`)](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry?hl=zh-cn#artifactregistry.reader) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/artifactregistry.reader"
   ```
9. 分配 [Storage Object Admin`roles/storage.objectAdmin` (](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.objectAdmin)) 角色。

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/storage.objectAdmin"
   ```
10. 分配 [Logging Admin (`roles/logging.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.admin) 角色：

    ```bash
    gcloud projects add-iam-policy-binding $projectid \
        --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
        --role="roles/logging.admin"
    ```

### 创建 `on-prem-dataservice-host` 虚拟机实例

您创建的虚拟机实例没有外部 IP 地址，也不允许通过互联网直接访问。如需启用对虚拟机的管理员权限，请使用 Identity-Aware Proxy (IAP) TCP 转发。

1. 在 Cloud Shell 中，创建 `on-prem-dataservice-host` 虚拟机实例：

   ```bash
   gcloud compute instances create on-prem-dataservice-host \
       --zone=us-central1-a \
       --image-family=debian-11 \
       --image-project=debian-cloud \
       --subnet=onprem-dataservice-vpc-subnet1 \
       --scopes=https://www.googleapis.com/auth/cloud-platform \
       --no-address \
       --shielded-secure-boot \
       --service-account=onprem-user-managed-sa@$projectid.iam.gserviceaccount.com \
       --metadata startup-script="#! /bin/bash
   sudo apt-get update
   sudo apt-get install tcpdump dnsutils -y"
   ```
2. 创建一条防火墙规则以允许 IAP 连接到虚拟机实例：

   ```bash
   gcloud compute firewall-rules create ssh-iap-on-prem-vpc \
       --network onprem-dataservice-vpc \
       --allow tcp:22 \
       --source-ranges=35.235.240.0/20
   ```

## 更新 `/etc/hosts` 文件以指向 PSC 端点

在本部分中，您将在 `/etc/hosts` 文件中添加一行，以使发送到公共服务端点 (`us-central1-aiplatform.googleapis.com`) 的请求重定向到 PSC 端点 (`192.168.0.1`)。

1. 在 Cloud Shell 中，使用 IAP 登录到 `on-prem-dataservice-host` 虚拟机实例：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
     --zone=us-central1-a \
     --tunnel-through-iap
   ```
2. 在 `on-prem-dataservice-host` 虚拟机实例中，使用文本编辑器（例如 [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf) 或 [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)）打开 `/etc/hosts` 文件，例如：

   ```bash
   sudo vim /etc/hosts
   ```
3. 将以下代码行添加到文件中：

   ```
   192.168.0.1 us-central1-aiplatform.googleapis.com
   ```

   此行将 PSC 端点的 IP 地址 (`192.168.0.1`) 分配给 Gemini Enterprise Agent Platform Google API (`us-central1-aiplatform.googleapis.com`) 的完全限定域名。

   修改后的文件应如下所示：

   ```text only
   127.0.0.1       localhost
   ::1             localhost ip6-localhost ip6-loopback
   ff02::1         ip6-allnodes
   ff02::2         ip6-allrouters

   192.168.0.1 us-central1-aiplatform.googleapis.com  # Added by you
   172.16.10.6 on-prem-dataservice-host.us-central1-a.c.PROJECT_ID.internal on-prem-dataservice-host  # Added by Google
   169.254.169.254 metadata.google.internal  # Added by Google
   ```
4. 按如下方式保存文件：

  - 如果您使用的是 `vim`，请按 `Esc` 键，然后输入 `:wq` 以保存文件并退出。
  - 如果您使用的是 `nano`，请输入 `Control+O` 并按 `Enter` 以保存该文件，然后输入 `Control+X` 以退出。

5. 对 Agent Platform API 端点执行 Ping 操作，如下所示：

   ```bash
   ping us-central1-aiplatform.googleapis.com
   ```

   `ping` 命令应返回以下输出。`192.168.0.1` 是 PSC 端点 IP 地址：

   ```bash
   PING us-central1-aiplatform.googleapis.com (192.168.0.1) 56(84) bytes of data.
   ```
6. 输入 `Control+C` 以从 `ping` 退出。
7. 输入 `exit` 以退出 `on-prem-dataservice-host` 虚拟机实例并返回到 Cloud Shell 提示。

## 为 Filestore 实例配置网络

在本部分中，您将为 VPC 网络启用专用服务访问通道，为创建 Filestore 实例并将其作为网络文件系统 (NFS) 共享内容进行装载做好准备。如需了解您将在本部分和下一部分中执行的操作，请参阅[为自定义训练挂载 NFS 共享](../training/train-nfs-share.md)和[设置 VPC 网络对等互连](vpc-peering.md#gcloud)。

### 在 VPC 网络上启用专用服务访问通道

在本部分中，您将创建一个 Service Networking 连接，并使用该连接通过 VPC 网络对等互连实现专用服务对 `onprem-dataservice-vpc` VPC 网络的访问。

1. 在 Cloud Shell 中，使用 [`gcloud compute addresses create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create?hl=zh-cn) 设置预留 IP 地址范围：

   ```bash
   gcloud compute addresses create filestore-subnet \
      --global \
      --purpose=VPC_PEERING \
      --addresses=10.243.208.0 \
      --prefix-length=24 \
      --description="filestore subnet" \
      --network=onprem-dataservice-vpc
   ```
2. 使用 [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect?hl=zh-cn) 在 `onprem-dataservice-vpc` VPC 网络与 Google 的 Service Networking 之间建立对等互连连接：

   ```bash
   gcloud services vpc-peerings connect \
       --service=servicenetworking.googleapis.com \
       --ranges=filestore-subnet \
       --network=onprem-dataservice-vpc
   ```
3. 更新 VPC 网络对等互连以启用自定义已学路由的导入和导出：

   ```bash
   gcloud compute networks peerings update servicenetworking-googleapis-com \
       --network=onprem-dataservice-vpc \
       --import-custom-routes \
       --export-custom-routes
   ```
4. 在 Google Cloud 控制台中，打开 **VPC 网络对等互连**页面。

   [前往 VPC 网络对等互连](https://console.cloud.google.com/networking/vpc-connectivity/peering?hl=zh-cn)
5. 在 VPC 对等互连列表中，验证是否存在 `servicenetworking.googleapis.com` 与 `onprem-dataservice-vpc` VPC 网络之间的对等互连条目。

### 为 `filestore-subnet` 创建自定义路由通告

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 页面。

   [前往“Cloud Router 路由器”](https://console.cloud.google.com/hybrid/routers/list?hl=zh-cn)
2. 在 Cloud Router 路由器列表中，点击 `onprem-dataservice-vpc-router1`。
3. 在**路由器详情**页面上，点击 edit **修改**。
4. 在**通告的路由**部分，对于**路由**，选择**创建自定义路由**。
5. 选中**通告向 Cloud Router 路由器公开的所有子网**复选框，以继续通告 Cloud Router 路由器可用的子网。启用此选项可模拟 Cloud Router 路由器在默认通告模式下的行为。
6. 点击**添加自定义路由**。
7. 对于**来源**，选择**自定义 IP 范围**。
8. 在 **IP 地址范围**字段中，输入以下 IP 地址范围：

   ```
   10.243.208.0/24
   ```
9. 在**说明**字段中，输入以下文本：

   ```
   Filestore reserved IP address range
   ```
10. 点击**完成**，然后点击**保存**。

## 在 `onprem-dataservice-vpc` 网络中创建 Filestore 实例

为 VPC 网络启用专用服务访问权限后，您可以[创建 Filestore 实例](https://docs.cloud.google.com/filestore/docs/creating-instances?hl=zh-cn#google-cloud-console)，并将该实例作为[NFS 共享](../training/train-nfs-share.md)挂载到自定义训练作业。这允许您的训练作业访问远程文件，就像它们在本地一样，从而实现高吞吐量和短延时。

### 创建 Filestore 实例

1. 在 Google Cloud 控制台中，前往 **Filestore 实例**页面。

   [前往 Filestore 实例](https://console.cloud.google.com/filestore/instances?hl=zh-cn)
2. 点击**创建实例**，然后按如下所示配置实例。

  - 将**实例 ID** 设置为以下值：

    ```
    image-data-instance
    ```
  - 将**实例类型**设置为**基本**。
  - 将**存储类型**设置为 **HDD**。
  - 将**分配容量**设置为 1 `TiB`。
  - 将**地区**设置为 **us-central1**，将**区域**设置为 **us-central1-c**。
  - 将 **VPC 网络**设置为 `onprem-dataservice-vpc`。
  - 将**分配的 IP 范围**设置为**使用现有的已分配 IP 范围**，然后选择 `filestore-subnet`。
  - 将**文件共享名称**设置为以下内容：

    ```
    vol1
    ```
  - 将**访问权限控制**设置为**向 VPC 网络中的所有客户端授予访问权限**。

3. 点击**创建**。
4. 记下新 Filestore 实例的 IP 地址。您可能需要刷新 Google Cloud 控制台浏览器标签页才能看到新实例。

### 装载 Filestore 文件共享

1. 在 Cloud Shell 中，运行以下命令，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 登录到 `on-prem-dataservice-host` 虚拟机实例：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
       --zone=us-central1-a \
       --tunnel-through-iap
   ```
3. 在虚拟机实例上安装 NFS 软件包：

   ```bash
   sudo apt-get update -y
   sudo apt-get -y install nfs-common
   ```
4. 为 Filestore 文件共享创建一个装载目录：

   ```bash
   sudo mkdir -p /mnt/nfs
   ```

   > **注意**：请确保 `/mnt/` 中装载点的文件夹名称为 `nfs`。这是因为 NFS 文件共享是在自定义训练作业内的 `/mnt/nfs/` 下装载的。
5. 将文件共享装载到 `FILESTORE_INSTANCE_IP`，并将其替换为 Filestore 实例的 IP 地址：

   ```bash
   sudo mount FILESTORE_INSTANCE_IP:/vol1 /mnt/nfs
   ```

   如果连接超时，请检查以确保提供 Filestore 实例的正确 IP 地址。
6. 通过运行以下命令验证 NFS 装载是否成功：

   ```bash
   df -h
   ```

   验证 `/mnt/nfs` 文件共享是否显示在结果中：

   ```bash
   Filesystem           Size  Used Avail Use% Mounted on
   udev                 1.8G     0  1.8G   0% /dev
   tmpfs                368M  396K  368M   1% /run
   /dev/sda1            9.7G  1.9G  7.3G  21% /
   tmpfs                1.8G     0  1.8G   0% /dev/shm
   tmpfs                5.0M     0  5.0M   0% /run/lock
   /dev/sda15           124M   11M  114M   9% /boot/efi
   tmpfs                368M     0  368M   0% /run/user
   10.243.208.2:/vol1  1007G     0  956G   0% /mnt/nfs
   ```
7. 更改权限，将文件共享设置为可访问：

   ```bash
   sudo chmod go+rw /mnt/nfs
   ```

   > **注意**：在生产环境中，我们建议您设置更精细的权限。如需了解详情，请参阅[配置文件共享的访问权限](https://docs.cloud.google.com/filestore/docs/access-control?hl=zh-cn#file-share-access)。

### 将数据集下载到文件共享空间

1. 在 `on-prem-dataservice-host` 虚拟机实例中，将数据集下载到文件共享：

   ```bash
   gcloud storage cp gs://cloud-samples-data/vertex-ai/dataset-management/datasets/fungi_dataset /mnt/nfs/ --recursive
   ```

   下载过程需要几分钟时间。
2. 通过运行以下命令确认数据集已成功复制：

   ```bash
   sudo du -sh /mnt/nfs
   ```

   预期输出为：

   ```text only
   104M    /mnt/nfs
   ```
3. 输入 `exit` 以退出 `on-prem-dataservice-host` 虚拟机实例并返回到 Cloud Shell 提示。

## 为流水线创建暂存存储桶

Agent Platform Pipelines 使用 Cloud Storage 存储流水线运行的制品。在运行流水线之前，您需要为暂存流水线运行创建一个 Cloud Storage 存储桶。

在 Cloud Shell 中，创建一个 Cloud Storage 存储桶：

```bash
gcloud storage buckets create gs://pipelines-staging-bucket-$projectid --location=us-central1
```

## 为 Vertex AI Workbench 创建用户管理的服务账号

1. 在 Cloud Shell 中，创建服务账号：

   ```bash
   gcloud iam service-accounts create workbench-sa \
       --display-name="workbench-sa"
   ```
2. 将 [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) 角色分配给该服务账号：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
3. 分配 [Artifact Registry Administrator (`artifactregistry.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry?hl=zh-cn#artifactregistry.admin) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/artifactregistry.admin"
   ```
4. 分配 [Storage Admin (`storage.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) 角色：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/storage.admin"
   ```

## 创建 Python 训练应用

在本部分中，您将创建 Vertex AI Workbench 实例，并使用该实例创建 Python 自定义训练应用软件包。

### 创建 Vertex AI Workbench 实例

1. 在 Google Cloud 控制台中，前往 **Vertex AI Workbench** 页面中的**实例**标签页。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**，然后单击**高级选项**。

   系统会打开**新建实例**页面。
3. 在**新建实例**页面的**详细信息**部分中，为新实例提供以下信息，然后点击**继续**：

  - **名称**：输入以下内容，并将 `PROJECT_ID` 替换为项目 ID：

    ```python
    pipeline-tutorial-PROJECT_ID
    ```
  - **区域**：选择 **us-central1**。
  - **可用区**：选择 **us-central1-a**。
  - 清除**启用 Dataproc 无服务器交互式会话**复选框。

4. 在**环境**部分中，点击**继续**。
5. 在**机器类型**部分中，提供以下内容，然后点击**继续**：

  - **机器类型**：选择 **N1**，然后从**机器类型**菜单中选择 `n1-standard-4`。
  - **安全强化型虚拟机**：选中以下复选框：

    - **安全启动**
    - **虚拟可信平台模块 (vTPM)**
    - **完整性监控**

6. 在**磁盘**部分中，确保选中 **Google-managed encryption key**，然后点击**继续**：
7. 在**网络**部分中，提供以下内容，然后点击**继续**：

  - **网络**：选择**此项目中的网络**并完成以下步骤：

    1. 在**网络**字段中，选择 **vertex-networking-vpc**。
    2. 在**子网**字段中，选择 **pipeline-networking-subnet1**。
    3. 清除**分配外部 IP 地址**复选框。不分配外部 IP 地址可防止实例接收来自互联网或其他 VPC 网络的未经请求的通信。
    4. 选中**允许代理访问**复选框。

8. 在 **IAM 和安全**部分，提供以下内容，然后点击**继续**：

  - **IAM 和安全**：要向单个用户授予对实例的 JupyterLab 界面的访问权限，请完成以下步骤：

    1. 选择 **Service account**（服务账号）。
    2. 清除**使用 Compute Engine 默认服务账号**复选框。此步骤非常重要，因为 Compute Engine 默认服务账号（以及您刚刚指定的单个用户）可能拥有项目的 Editor 角色 (`roles/editor`)。
    3. 在**服务账号电子邮件地址**字段中，输入以下内容，并将 `PROJECT_ID` 替换为项目 ID：

       ```text only
       workbench-sa@PROJECT_ID.iam.gserviceaccount.com
       ```

       （这是您先前创建的自定义服务账号电子邮件地址。）此服务账号的权限有限。

       如需详细了解如何授予访问权限，请参阅[管理对 Agent Platform Workbench 实例的 JupyterLab 界面的访问权限](../../notebooks/workbench/instances/manage-access-jupyterlab.md)。

  - **安全选项**：清除以下复选框：

    选中以下复选框：

    清除以下复选框：

    除非您处于生产环境，否则请选择以下复选框：

    - **对实例的根访问权限**

    - **nbconvert**：[`nbconvert`](https://nbconvert.readthedocs.io/en/latest/) 可让用户以其他文件类型（如 HTML、PDF 或 LaTeX）导出和下载笔记本文件。[Google Cloud 生成式 AI](https://github.com/GoogleCloudPlatform/generative-ai/) GitHub 代码库中的某些笔记本需要此设置。

    - **文件下载**

    - **终端访问权限**：这将从 JupyterLab 界面对终端进行终端访问。

9. 在**系统健康状况**部分中，清除**环境自动升级**并提供以下信息：

  - 在**报告**中，选中以下复选框：

    - **报告系统健康状况**
    - **向 Cloud Monitoring 报告自定义指标**
    - **安装 Cloud Monitoring**
    - **报告所需 Google 域名的 DNS 状态**

10. 点击**创建**，然后等待几分钟，让 Agent Platform Workbench 实例完成创建。

### 在 Agent Platform Workbench 实例中运行训练应用

1. 在 Google Cloud 控制台中，前往 **Gemini Enterprise Agent Platform Workbench** 页面上的**实例**标签页。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在 Agent Platform Workbench 实例名称 (`pipeline-tutorial-PROJECT_ID`) 旁边（其中 `PROJECT_ID` 是项目 ID），点击**打开 JupyterLab**。

   您的 Agent Platform Workbench 实例会在 JupyterLab 中打开。
3. 选择**文件 > 新建 > 终端**。
4. 在 JupyterLab 终端（而不是 Cloud Shell）中，为您的项目定义环境变量。请将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   ```
5. 为训练应用创建父级目录（仍然在 JupyterLab 终端中）：

   ```bash
   mkdir fungi_training_package
   mkdir fungi_training_package/trainer
   ```
6. 在 folder **文件浏览器**中，双击 `fungi_training_package` 文件夹，然后双击 `trainer` 文件夹。
7. 在 folder **文件浏览器**中，右键点击空白文件列表（**名称**标题下方），然后选择**新建文件**。
8. 右键点击新文件，然后选择**重命名文件**。
9. 将文件从 `untitled.txt` 重命名为 `task.py`。
10. 双击 `task.py` 文件即可将其打开。
11. 将以下代码复制到 `task.py`：

    ```bash
    # Import the libraries
    import tensorflow as tf
    from tensorflow.python.client import device_lib
    import argparse
    import os
    import sys
    # add parser arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', dest='dataset_dir', type=str,
                     help='Dir to access dataset.')
    parser.add_argument('--model-dir', dest='model_dir', default=os.getenv("AIP_MODEL_DIR"), type=str,
                     help='Dir to save the model.')
    parser.add_argument('--epochs', dest='epochs', default=10, type=int,
                     help='Number of epochs.')
    parser.add_argument('--batch-size', dest='batch_size', default=32, type=int,
                     help='Number of images per batch.')
    parser.add_argument('--distribute', dest='distribute', default='single', type=str,
                     help='distributed training strategy.')
    args = parser.parse_args()
    # print the tf version and config
    print('Python Version = {}'.format(sys.version))
    print('TensorFlow Version = {}'.format(tf.__version__))
    print('TF_CONFIG = {}'.format(os.environ.get('TF_CONFIG', 'Not found')))
    print('DEVICES', device_lib.list_local_devices())

    # Single Machine, single compute device
    if args.distribute == 'single':
        if tf.test.is_gpu_available():
            strategy = tf.distribute.OneDeviceStrategy(device="/gpu:0")
        else:
            strategy = tf.distribute.OneDeviceStrategy(device="/cpu:0")
    # Single Machine, multiple compute device
    elif args.distribute == 'mirror':
        strategy = tf.distribute.MirroredStrategy()
    # Multiple Machine, multiple compute device
    elif args.distribute == 'multi':
        strategy = tf.distribute.experimental.MultiWorkerMirroredStrategy()

    # Multi-worker configuration
    print('num_replicas_in_sync = {}'.format(strategy.num_replicas_in_sync))

    # Preparing dataset
    BUFFER_SIZE = 1000
    IMG_HEIGHT = 224
    IMG_WIDTH = 224

    def make_datasets_batched(dataset_path, global_batch_size):
        # Configure the training data generator
        train_data_dir = os.path.join(dataset_path,"train/")
        train_ds = tf.keras.utils.image_dataset_from_directory(
                             train_data_dir,
                             seed=36,
                             image_size=(IMG_HEIGHT, IMG_WIDTH),
                             batch_size=global_batch_size
                   )
        # Configure the validation data generator
        val_data_dir = os.path.join(dataset_path,"valid/")
        val_ds = tf.keras.utils.image_dataset_from_directory(
                           val_data_dir,
                           seed=36,
                           image_size=(IMG_HEIGHT, IMG_WIDTH),
                           batch_size=global_batch_size
                 )
        # get the number of classes in the data
        num_classes = len(train_ds.class_names)

        # Configure the dataset for performance
        AUTOTUNE = tf.data.AUTOTUNE
        train_ds = train_ds.cache().shuffle(BUFFER_SIZE).prefetch(buffer_size=AUTOTUNE)
        val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)
        return train_ds, val_ds, num_classes

    # Build the Keras model
    def build_and_compile_cnn_model(num_classes):
        # build a CNN model
        model = tf.keras.models.Sequential([
          tf.keras.layers.Rescaling(1./255, input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
          tf.keras.layers.Conv2D(16, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Conv2D(32, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Conv2D(64, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Flatten(),
          tf.keras.layers.Dense(128, activation='relu'),
          tf.keras.layers.Dense(num_classes)
        ])
        # compile the CNN model
        model.compile(optimizer='adam',
                   loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
                   metrics=['accuracy'])
        return model

    # Get the strategy data
    NUM_WORKERS = strategy.num_replicas_in_sync
    # Here the batch size scales up by number of workers
    GLOBAL_BATCH_SIZE = args.batch_size * NUM_WORKERS

    # Create dataset generator objects
    train_ds, val_ds, num_classes = make_datasets_batched(args.dataset_dir, GLOBAL_BATCH_SIZE)
    # Compile the model
    with strategy.scope():
        # Creation of dataset, and model building/compiling need to be within
        # `strategy.scope()`.
        model = build_and_compile_cnn_model(num_classes)
    # fit the model on the data
    history = model.fit(train_ds, validation_data=val_ds, epochs=args.epochs)
    # save the model to the output dir
    model.save(args.model_dir)
    ```
12. 依次选择**文件 > 保存 Python 文件**。
13. 在 JupyterLab 终端中，在每个子目录中创建一个 [`__init__.py`](https://docs.python.org/3/reference/import.html#regular-packages) 文件，使其成为软件包：

    ```bash
    touch fungi_training_package/__init__.py
    touch fungi_training_package/trainer/__init__.py
    ```
14. 在 folder **文件浏览器**中，双击 `fungi_training_package` 文件夹。
15. 依次选择**文件 > 新建 > Python 文件**。
16. 右键点击新文件，然后选择**重命名文件**。
17. 将文件从 `untitled.py` 重命名为 `setup.py`。
18. 双击 `setup.py` 文件即可将其打开。
19. 将以下代码复制到 `setup.py`：

    ```python
    from setuptools import find_packages
    from setuptools import setup
    setup(
       name='trainer',
       version='0.1',
       packages=find_packages(),
       include_package_data=True,
       description='Training application package for fungi-classification.'
    )
    ```
20. 依次选择**文件 > 保存 Python 文件**。
21. 在终端中，前往 `fungi_training_package` 目录：

    ```bash
    cd fungi_training_package
    ```
22. 使用 [`sdist`](https://docs.python.org/3.10/distutils/sourcedist.html) 命令创建训练应用的源代码分发：

    ```bash
    python setup.py sdist --formats=gztar
    ```
23. 导航到父级目录：

    ```bash
    cd ..
    ```
24. 验证您位于正确的目录中：

    ```bash
    pwd
    ```

    输出类似于以下内容：

    ```text only
    /home/jupyter
    ```
25. 将 Python 软件包复制到暂存存储桶：

    ```bash
    gcloud storage cp fungi_training_package/dist/trainer-0.1.tar.gz gs://pipelines-staging-bucket-$projectid/training_package/
    ```
26. 验证暂存存储桶是否包含该软件包：

    ```bash
    gcloud storage ls gs://pipelines-staging-bucket-$projectid/training_package
    ```

    输出为：

    ```bash
    gs://pipelines-staging-bucket-PROJECT_ID/training_package/trainer-0.1.tar.gz
    ```

## 为 Agent Platform Pipelines 创建 Service Networking 连接

在本部分中，您将创建一个 Service Networking 连接，用于通过 VPC 网络对等互连建立与 `vertex-networking-vpc` VPC 网络相关联的提供方服务。如需了解详情，请参阅 [VPC 网络对等互连](https://docs.cloud.google.com/vpc/docs/vpc-peering?hl=zh-cn)。

1. 在 Cloud Shell 中，运行以下命令，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 使用 [`gcloud compute addresses create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create?hl=zh-cn) 设置预留 IP 地址范围：

   ```bash
   gcloud compute addresses create vertex-pipeline-subnet \
       --global \
       --purpose=VPC_PEERING \
       --addresses=192.168.10.0 \
       --prefix-length=24 \
       --description="pipeline subnet" \
       --network=vertex-networking-vpc
   ```
3. 使用 [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect?hl=zh-cn) 在 `vertex-networking-vpc` VPC 网络与 Google 的 Service Networking 之间建立对等互连连接：

   ```bash
   gcloud services vpc-peerings connect \
       --service=servicenetworking.googleapis.com \
       --ranges=vertex-pipeline-subnet \
       --network=vertex-networking-vpc
   ```
4. 更新 VPC 对等互连连接以启用自定义已学路由的导入和导出：

   ```bash
   gcloud compute networks peerings update servicenetworking-googleapis-com \
       --network=vertex-networking-vpc \
       --import-custom-routes \
       --export-custom-routes
   ```

## 从 `pipeline-networking` Cloud Router 通告流水线子网

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 页面。

   [前往“Cloud Router 路由器”](https://console.cloud.google.com/hybrid/routers/list?hl=zh-cn)
2. 在 Cloud Router 路由器列表中，点击 `vertex-networking-vpc-router1`。
3. 在**路由器详情**页面上，点击 edit **修改**。
4. 点击**添加自定义路由**。
5. 对于**来源**，选择**自定义 IP 范围**。
6. 在 **IP 地址范围**字段中，输入以下 IP 地址范围：

   ```bash
   192.168.10.0/24
   ```
7. 在**说明**字段中，输入以下文本：

   ```bash
   Agent Platform Pipelines reserved subnet
   ```
8. 点击**完成**，然后点击**保存**。

## 创建流水线模板并将其上传到 Artifact Registry

在本部分中，您将创建和上传 Kubeflow Pipelines (KFP) [流水线模板](../pipelines/create-pipeline-template.md)。此模板包含一个工作流定义，可供单个用户或多个用户多次重复使用。

### 定义并编译流水线

1. 在 JupyterLab 的 folder **文件浏览器**中，双击顶级文件夹。
2. 选择**文件 >新建 >笔记本**。
3. 在**选择内核**菜单中，选择 `Python 3 (ipykernel)`，然后点击**选择**。
4. 在新的笔记本单元格中，运行以下命令，确保您拥有最新版本的 `pip`：

   ```python
   !python -m pip install --upgrade pip
   ```
5. 运行以下命令，从 Python Package Index (PyPI) 安装 Google Cloud Pipeline Components SDK：

   ```python
   !pip install --upgrade google-cloud-pipeline-components
   ```
6. 安装完成后，依次选择**内核 > 重启内核**来重启内核，并确保该库可用于导入。
7. 在新的笔记本单元中运行以下代码，以定义流水线：

   ```python
   from kfp import dsl
   # define the train-deploy pipeline
   @dsl.pipeline(name="custom-image-classification-pipeline")
   def custom_image_classification_pipeline(
    project: str,
    training_job_display_name: str,
    worker_pool_specs: list,
    base_output_dir: str,
    model_artifact_uri: str,
    prediction_container_uri: str,
    model_display_name: str,
    endpoint_display_name: str,
    network: str = '',
    location: str="us-central1",
    serving_machine_type: str="n1-standard-4",
    serving_min_replica_count: int=1,
    serving_max_replica_count: int=1
    ):
    from google_cloud_pipeline_components.types import artifact_types
    from google_cloud_pipeline_components.v1.custom_job import CustomTrainingJobOp
    from google_cloud_pipeline_components.v1.model import ModelUploadOp
    from google_cloud_pipeline_components.v1.endpoint import (EndpointCreateOp,
                                                              ModelDeployOp)
    from kfp.dsl import importer

    # Train the model task
    custom_job_task = CustomTrainingJobOp(
         project=project,
         display_name=training_job_display_name,
         worker_pool_specs=worker_pool_specs,
         base_output_directory=base_output_dir,
         location=location,
         network=network
         )

    # Import the model task
    import_unmanaged_model_task = importer(
         artifact_uri=model_artifact_uri,
         artifact_class=artifact_types.UnmanagedContainerModel,
         metadata={
            "containerSpec": {
               "imageUri": prediction_container_uri,
               },
            },
            ).after(custom_job_task)
    # Model upload task
    model_upload_op = ModelUploadOp(
         project=project,
         display_name=model_display_name,
         unmanaged_container_model=import_unmanaged_model_task.outputs["artifact"],
         )
    model_upload_op.after(import_unmanaged_model_task)
    # Create Endpoint task
    endpoint_create_op = EndpointCreateOp(
         project=project,
         display_name=endpoint_display_name,
         )
    # Deploy the model to the endpoint
    ModelDeployOp(
         endpoint=endpoint_create_op.outputs["endpoint"],
         model=model_upload_op.outputs["model"],
         dedicated_resources_machine_type=serving_machine_type,
         dedicated_resources_min_replica_count=serving_min_replica_count,
         dedicated_resources_max_replica_count=serving_max_replica_count,
         )
   ```
8. 在新的笔记本单元格中运行以下代码，以编译流水线定义：

   ```python
   from kfp import compiler
   PIPELINE_FILE = "pipeline_config.yaml"
   compiler.Compiler().compile(
       pipeline_func=custom_image_classification_pipeline,
       package_path=PIPELINE_FILE,
   )
   ```

   在 folder **文件浏览器**中，文件列表中会显示一个名为 `pipeline_config.yaml` 的文件。

### 创建 Artifact Registry 仓库

1. 在新的笔记本单元中运行以下代码，以创建 KFP 类型的制品存储库：

   ```bash
   REPO_NAME="fungi-repo"
   REGION="us-central1"
   !gcloud artifacts repositories create $REPO_NAME --location=$REGION --repository-format=KFP
   ```

### 将流水线模板上传到 Artifact Registry

在本部分中，您将配置 Kubeflow Pipelines SDK 注册表客户端，并从 JupyterLab 笔记本将已编译的流水线模板上传到 Artifact Registry。

1. 在 JupyterLab 笔记本中，运行以下代码以上传流水线模板，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```python
   PROJECT_ID = "PROJECT_ID"
   from kfp.registry import RegistryClient
   host = f"https://{REGION}-kfp.pkg.dev/{PROJECT_ID}/{REPO_NAME}"
   client = RegistryClient(host=host)
   TEMPLATE_NAME, VERSION_NAME = client.upload_pipeline(
      file_name=PIPELINE_FILE,
      tags=["v1", "latest"],
      extra_headers={"description":"This is an example pipeline template."})
   ```
2. 在 Google Cloud 控制台中，如需验证您的模板是否已上传，请前往 **Agent Platform Pipelines 模板**。

   [打开“流水线”](https://console.cloud.google.com/agent-platform/pipelines/templates?hl=zh-cn)
3. 如需打开**选择制品库**窗格，请点击**选择制品库**。
4. 在代码库列表中，点击您创建的代码库 (`fungi-repo`)，然后点击**选择**。
5. 验证您的流水线 (`custom-image-classification-pipeline`) 是否显示在列表中。

## 从本地触发流水线运行

在本部分中，您将使用 cURL 触发从本地应用运行的流水线，因为您的流水线模板和训练软件包已准备就绪。

### 提供流水线参数

1. 在 JupyterLab 笔记本中，运行以下命令以验证流水线模板名称：

   ```bash
   print (TEMPLATE_NAME)
   ```

   返回的模板名称为：

   ```text only
   custom-image-classification-pipeline
   ```
2. 运行以下命令以获取流水线模板版本：

   ```bash
   print (VERSION_NAME)
   ```

   返回的流水线模板版本名称如下所示：

   ```text only
   sha256:41eea21e0d890460b6e6333c8070d7d23d314afd9c7314c165efd41cddff86c7
   ```

   记下完整的版本名称字符串。
3. 在 Cloud Shell 中，运行以下命令，并将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
4. 登录到 `on-prem-dataservice-host` 虚拟机实例：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
       --zone=us-central1-a \
       --tunnel-through-iap
   ```
5. 在 `on-prem-dataservice-host` 虚拟机实例中，使用文本编辑器（例如 [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf) 或 [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)）创建 `request_body.json` 文件，例如：

   ```bash
   sudo vim request_body.json
   ```
6. 将以下文本添加到 `request_body.json` 文件：

   ```json
   {
   "displayName": "fungi-image-pipeline-job",
   "serviceAccount": "onprem-user-managed-sa@PROJECT_ID.iam.gserviceaccount.com",
   "runtimeConfig":{
   "gcsOutputDirectory":"gs://pipelines-staging-bucket-PROJECT_ID/pipeline_root/",
   "parameterValues": {
      "project": "PROJECT_ID",
      "training_job_display_name": "fungi-image-training-job",
      "worker_pool_specs": [{
         "machine_spec": {
            "machine_type": "n1-standard-4"
         },
         "replica_count": 1,
         "python_package_spec":{
            "executor_image_uri":"us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest",
            "package_uris": ["gs://pipelines-staging-bucket-PROJECT_ID/training_package/trainer-0.1.tar.gz"],
            "python_module": "trainer.task",
            "args": ["--data-dir","/mnt/nfs/fungi_dataset/", "--epochs", "10"],
            "env": [{"name": "AIP_MODEL_DIR", "value": "gs://pipelines-staging-bucket-PROJECT_ID/model/"}]
         },
         "nfs_mounts": [{
            "server": "FILESTORE_INSTANCE_IP",
            "path": "/vol1",
            "mount_point": "/mnt/nfs/"
         }]
      }],
      "base_output_dir":"gs://pipelines-staging-bucket-PROJECT_ID",
      "model_artifact_uri":"gs://pipelines-staging-bucket-PROJECT_ID/model/",
      "prediction_container_uri":"us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest",
      "model_display_name":"fungi-image-model",
      "endpoint_display_name":"fungi-image-endpoint",
      "location": "us-central1",
      "serving_machine_type":"n1-standard-4",
      "network":"projects/PROJECT_NUMBER/global/networks/vertex-networking-vpc"
        }
   },
   "templateUri": "https://us-central1-kfp.pkg.dev/PROJECT_ID/fungi-repo/custom-image-classification-pipeline/latest",
   "templateMetadata": {
      "version":"VERSION_NAME"
   }
   }
   ```

   替换以下值：

  - `PROJECT_ID`：您的项目 ID
  - `PROJECT_NUMBER`：项目编号。该编号与项目 ID 不同。您可以在Google Cloud 控制台中项目的[项目设置](https://console.cloud.google.com/iam-admin/settings?hl=zh-cn)页面上找到项目编号。
  - `FILESTORE_INSTANCE_IP`：Filestore 实例 IP 地址，例如 `10.243.208.2`。您可以在实例的 Filestore 实例页面中找到此信息。
  - `VERSION_NAME`：您在第 2 步中记下的流水线模板版本名称 (`sha256:...`)。

7. 按如下方式保存文件：

  - 如果您使用的是 `vim`，请按 `Esc` 键，然后输入 `:wq` 以保存文件并退出。
  - 如果您使用的是 `nano`，请输入 `Control+O` 并按 `Enter` 以保存该文件，然后输入 `Control+X` 以退出。

### 基于模板提交流水线运行

1. 在 `on-prem-dataservice-host` 虚拟机实例中，运行以下命令，将 `PROJECT_ID` 替换为您的项目 ID：

   ```bash
   curl -v -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json; charset=utf-8" \
   -d @request_body.json \
   https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs
   ```

   您看到的输出内容很长，但您需要关注的主要内容是以下这行，它表示服务正在准备运行流水线：

   ```text only
   "state": "PIPELINE_STATE_PENDING"
   ```

   整个流水线运行大约需要 45 到 50 分钟。
2. 在 Google Cloud 控制台的 **Gemini Enterprise Agent Platform** 部分中，前往**流水线**页面中的**运行**标签页。

   [前往“运行”](https://console.cloud.google.com/agent-platform/pipelines/runs?hl=zh-cn)
3. 点击流水线运行的运行名称 (`custom-image-classification-pipeline`)。

   此时会显示流水线运行页面，其中显示流水线的运行时图。流水线的摘要会显示在**流水线运行分析**窗格中。

   如需了解如何理解运行时图中显示的信息，包括如何查看日志以及如何使用 [Vertex ML Metadata](../ml-metadata/introduction.md) 详细了解流水线的制品，请参阅[直观呈现和分析流水线结果](../pipelines/visualize-pipeline.md)。

## 清理

为避免因本教程中使用的资源导致您的 Google Cloud 账号产生费用，请[删除包含这些资源的项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#shutting_down_projects)，或者保留该项目但删除各个资源。

您可以按如下方式删除项目中的各个资源：

1. 按如下方式删除所有流水线运行作业：

  1. 在 Google Cloud 控制台的 **Gemini Enterprise Agent Platform** 部分中，前往**流水线**页面中的**运行**标签页。

     [前往“运行”](https://console.cloud.google.com/agent-platform/pipelines/runs?hl=zh-cn)
  2. 选择要删除的流水线运行，然后点击 delete**删除**。

2. 按如下方式删除流水线模板：

  1. 在 **Gemini Enterprise Agent Platform** 部分中，前往**流水线**页面中的**您的模板**标签页。

     [打开“流水线”](https://console.cloud.google.com/agent-platform/pipelines/templates?hl=zh-cn)
  2. 在 `custom-image-classification-pipeline` 流水线模板旁边，点击 more_vert **操作**，然后选择**删除**。

3. 按如下方式从 Artifact Registry 中删除代码库：

  1. 在 **Artifact Registry** 页面中，前往**仓库**标签页。

     [前往制品库](https://console.cloud.google.com/artifacts?hl=zh-cn)
  2. 选择 `fungi-repo` 仓库，然后点击 delete**删除**。

4. 从端点取消部署模型，如下所示：

  1. 在 **Gemini Enterprise Agent Platform** 部分中，前往**在线预测**页面中的**端点**标签页。

     [转至 Endpoints](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
  2. 点击 `fungi-image-endpoint` 以转到端点详情页面。
  3. 在模型所对应的行 (`fungi-image-model`) 中，点击 more_vert
     **操作**，然后选择**从端点取消部署模型**。
  4. 在**从端点取消部署模型**对话框中，点击**取消部署**。

5. 按如下方式删除端点：

  1. 在 **Gemini Enterprise Agent Platform** 部分中，前往**在线预测**页面中的**端点**标签页。

     [转至 Endpoints](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
  2. 选择 `fungi-image-endpoint`，并点击**删除**。

6. 按如下方式删除模型：

  1. 进入 **Model Registry** 页面。

     [转到“模型”](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
  2. 在模型对应的行 `fungi-image-model` 中，点击 more_vert
     **操作**，然后选择**删除模型**。

7. 按如下方式删除预备存储桶：

  1. 转到 **Cloud Storage** 页面。

     [转到 Cloud Storage](https://console.cloud.google.com/storage?hl=zh-cn)
  2. 选择 `pipelines-staging-bucket-PROJECT_ID`（其中 `PROJECT_ID` 是项目 ID），然后点击 delete**删除**。

8. 按如下方式删除 Agent Platform Workbench 实例：

  1. 在 **Gemini Enterprise Agent Platform** 部分中，前往 **Workbench** 页面中的**实例**标签页。

     [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
  2. 选择 `pipeline-tutorial-PROJECT_ID` Agent Platform Workbench 实例（其中 `PROJECT_ID` 是项目 ID），然后点击 delete**删除**。

9. 按如下方式删除 Compute Engine 虚拟机实例：

  1. 前往 **Compute Engine** 页面。

     [转到 Compute Engine](https://console.cloud.google.com/compute/instances?hl=zh-cn)
  2. 选择 `on-prem-dataservice-host` 虚拟机实例，然后点击 delete**删除**。

10. 按如下方式删除 VPN 隧道：

  1. 前往 **VPN** 页面。

     [转到 VPN](https://console.cloud.google.com/hybrid/vpn/list?hl=zh-cn)
  2. 在 **VPN** 页面上，点击 **Cloud VPN 隧道**标签页。
  3. 在 VPN 隧道列表中，选择您在本教程中创建的四个 VPN 隧道，然后点击 delete **删除**。

11. 按如下方式删除高可用性 VPN 网关：

  1. 在 **VPN** 页面上，点击 **Cloud VPN 网关**标签页。

     [转到“Cloud VPN 网关”](https://console.cloud.google.com/hybrid/vpn?tab=gateways&hl=zh-cn)
  2. 在 VPN 网关列表中，点击 `onprem-vpn-gw1`。
  3. 在 **Cloud VPN 网关详情**页面中，点击 delete **删除 VPN 网关**。
  4. 如有必要，请点击 arrow_back 返回箭头以返回 VPN 网关列表，然后点击 `vertex-networking-vpn-gw1`。
  5. 在 **Cloud VPN 网关详情**页面中，点击 delete **删除 VPN 网关**。

12. 按如下方式删除 Cloud Router 路由器：

  1. 转到 **Cloud Router 路由器**页面。

     [前往“Cloud Router 路由器”](https://console.cloud.google.com/hybrid/routers/list?hl=zh-cn)
  2. 在 Cloud Router 路由器列表中，选择您在本教程中创建的四个路由器。
  3. 如需删除路由器，请点击 delete **删除**。

     这还将删除连接到 Cloud Router 路由器的两个 Cloud NAT 网关。

13. 按如下方式删除与 `vertex-networking-vpc` 和 `onprem-dataservice-vpc` VPC 网络的 Service Networking 连接：

  1. 前往**“VPC 网络对等互连”页面**。

     [前往 VPC 网络对等互连](https://console.cloud.google.com/networking/peering?hl=zh-cn)
  2. 选择 `servicenetworking-googleapis-com`。
  3. 如需删除连接，请点击 delete**删除**。

14. 按如下方式删除 `vertex-networking-vpc` VPC 网络的 `pscvertex` 转发规则：

  1. 转到**负载均衡**页面的**前端**标签页。

     [转到“前端”](https://console.cloud.google.com/net-services/loadbalancing/list/frontends?hl=zh-cn)
  2. 在转发规则列表中，点击 `pscvertex`。
  3. 在**全球转发规则详情**页面中，点击 delete **删除**。

15. 按如下方式删除 Filestore 实例：

  1. 前往 **Filestore** 页面。

     [前往 Filestore](https://console.cloud.google.com/filestore/instances?hl=zh-cn)
  2. 选择 `image-data-instance` 实例。
  3. 如需删除实例，请点击 more_vert
     **操作**，然后点击**删除实例**。

16. 按如下方式删除 VPC 网络：

  1. 转到 **VPC 网络**页面。

     [进入 VPC 网络页面](https://console.cloud.google.com/networking/networks/list?hl=zh-cn)
  2. 在 VPC 网络列表中，点击 `onprem-dataservice-vpc`。
  3. 在 **VPC 网络详情**页面中，点击 delete **删除 VPC 网络**。

     删除每个网络会同时删除其子网、路由和防火墙规则。
  4. 在 VPC 网络列表中，点击 `vertex-networking-vpc`。
  5. 在 **VPC 网络详情**页面中，点击 delete **删除 VPC 网络**。

17. 按如下方式删除 `workbench-sa` 和 `onprem-user-managed-sa` 服务账号：

  1. 转到**服务账号**页面。

     [转到“服务账号”](https://console.cloud.google.com/iam-admin/serviceaccounts?hl=zh-cn)
  2. 选择 `onprem-user-managed-sa` 和 `workbench-sa` 服务账号，然后点击 delete**删除**。

## 后续步骤

- 了解如何使用 [Agent Platform Pipelines](../pipelines/introduction.md) 编排构建和部署机器学习模型的过程。
- 了解 [deFungi 数据集](https://www.kaggle.com/datasets/anshtanwar/microscopic-fungi-images/data)。
