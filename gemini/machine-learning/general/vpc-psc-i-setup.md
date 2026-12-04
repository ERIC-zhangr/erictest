---
title: "为 Gemini Enterprise Agent Platform 资源设置 Private Service Connect 接口"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup?hl=zh-cn
---

本指南介绍了如何为 Gemini Enterprise Agent Platform 资源设置 [Private Service Connect 接口](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces?hl=zh-cn)。

您可以为 Gemini Enterprise Agent Platform 中的部分资源配置 Private Service Connect 接口连接，这些资源包括：

- [Ray on Vertex AI](../open-source/ray/create-cluster.md#enable-psc-i)
- [自定义训练](../training/psc-i-egress.md)
- [Gemini Enterprise Agent Platform 流水线](../pipelines/configure-private-service-connect.md)
- [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy?hl=zh-cn#psc-i)

与 [VPC 对等互连](vpc-peering.md)连接不同，Private Service Connect 接口连接具有传递性。这在使用方 VPC 网络中需要的 IP 地址更少。这样一来，您就可以更灵活地连接到 Google Cloud 项目和本地环境中的其他 VPC 网络。

本指南适用于熟悉 Google Cloud 网络概念的网络管理员。

## 目标

本指南包含以下任务：

- 配置使用方 VPC 网络、子网和网络连接。
- 向 Google Cloud 网络宿主项目添加防火墙规则。
- 创建 Agent Platform 资源，指定要使用 Private Service Connect 接口的网络连接。

## 准备工作

按照以下说明创建或选择一个 Google Cloud 项目，并将其配置为与 Gemini Enterprise Agent Platform 和 Private Service Connect 搭配使用。

1. 如果您不是 Project Owner，并且没有 [Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj?hl=zh-cn#resourcemanager.projectIamAdmin) 角色，请让 Project Owner 为您授予 [Compute Network Admin (`roles/compute.networkAdmin`)](https://docs.cloud.google.com/compute/docs/access/iam?hl=zh-cn#compute.networkAdmin) 角色，以便您管理网络资源。如果您只是在现有 VPC 网络中创建网络连接，则可以改用包含 `compute.networkAttachments.create` 权限的自定义角色。
2. 向 [AI Platform Service Agent](https://docs.cloud.google.com/iam/docs/service-agents?hl=zh-cn#ai-platform-service-agent) 分配所需角色。如需详细了解在不同场景中应授予哪些角色，请参阅本文档的 [Gemini Enterprise Agent Platform 服务代理所需角色](../../index.md#service-agent-required-role)部分。

## 设置 VPC 网络和子网

> **注意**：如果您已有现有的 VPC 网络，请确保子网 IPv4 范围在[有效的 RFC 1918 范围](https://docs.cloud.google.com/vpc/docs/subnets?hl=zh-cn#valid-ranges)内，然后前往[创建网络连接部分](../../index.md#create-network-attachment)继续执行相应操作。

如果您没有现有网络，请按照相应配置步骤创建新的 VPC 网络。

1. [创建 VPC 网络：](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks?hl=zh-cn#gcloud_1)

   ```bash
   gcloud compute networks create NETWORK \
       --subnet-mode=custom
   ```

   将 `NETWORK` 替换为 VPC 网络的名称。
2. [创建子网：](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks?hl=zh-cn#add-subnets)

   ```bash
   gcloud compute networks subnets create SUBNET_NAME \
       --network=NETWORK \
       --range=PRIMARY_RANGE \
       --region=REGION
   ```

   替换以下内容：

  - `SUBNET_NAME`：子网的名称。
  - `PRIMARY_RANGE`：新子网的主要 IPv4 范围（采用 CIDR 表示法）。

    以下是 Agent Platform 的 IP 要求和限制：

    如需了解详情，请参阅 [IPv4 子网范围](https://docs.cloud.google.com/vpc/docs/subnets?hl=zh-cn#manually_created_subnet_ip_ranges)。

    - Agent Platform 建议使用 `/28` 子网。
    - 网络连接的子网支持 RFC 1918 和非 RFC 1918 地址，但 100.64.0.0/20 和 240.0.0.0/4 这两个子网除外。
    - Agent Platform 只能连接到可从指定网络路由的 RFC 1918 IP 地址范围。
    - Agent Platform 无法访问以非公开方式使用的公共 IP 地址或以下非 RFC 1918 范围：

      - `100.64.0.0/20`
      - `192.0.0.0/24`
      - `192.0.2.0/24`
      - `198.18.0.0/15`
      - `198.51.100.0/24`
      - `203.0.113.0/24`
      - `240.0.0.0/4`

  - `REGION`：您在其中创建新子网的 Google Cloud 区域。

## 创建网络连接

在共享 VPC 部署中，在宿主项目中创建用于网络连接的子网，然后在服务项目中创建 Private Service Connect 网络连接。

以下示例展示了如何[创建可自动接受连接的网络连接](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments?hl=zh-cn)。

```bash
   gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME \
       --region=REGION \
       --connection-preference=ACCEPT_AUTOMATIC \
       --subnets=SUBNET_NAME
```

将 `NETWORK_ATTACHMENT_NAME` 替换为网络连接的名称。

如果网络连接是在与服务项目不同的项目中创建的，则您需要在调用 Gemini Enterprise 时传递完整的网络连接路径。

## Gemini Enterprise Agent Platform 服务代理所需角色

[Gemini Enterprise Agent Platform 服务代理](access-control.md#service-agents) (AI Platform Service Agent) 需要特定的 IAM 角色来管理网络资源并促进 Private Service Connect (Private Service Connect) 接口连接。

根据您的网络配置，向服务代理 (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 授予以下角色：

1. **Compute Network Admin (`roles/compute.networkAdmin`)**

   在您创建网络连接的项目中，您必须向服务代理授予 `roles/compute.networkAdmin` 角色。如果您不想授予 `roles/compute.networkAdmin` 角色，可以创建一个具有以下权限的[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并将其授予服务代理：

  - `compute.networkAttachments.get`
  - `compute.networkAttachments.update`
  - `compute.regionOperations.get`

2. **Compute Network User (`roles/compute.networkUser`)**

   如果您使用的是[共享 VPC](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc?hl=zh-cn#setting_up)，并且您在服务项目中创建了网络连接，请向服务代理（位于服务项目中）授予 VPC 宿主项目的 `roles/compute.networkUser` 角色。

   如果网络连接所在的项目与您部署 Agent Platform 资源的项目不同（例如，在共享 VPC 宿主项目中），请向您部署资源的项目中的服务代理授予对包含网络连接的项目的 `roles/compute.networkUser` 角色。如果您不想授予 `roles/compute.networkUser` 角色，可以创建一个具有 `compute.networkAttachments.get` 权限的[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并在包含网络连接的项目中将其授予该服务代理。
3. **DNS 对等互连 (`roles/dns.peer`)**

   如需使 Agent Platform Managed Training 或 Agent Runtime 等资源能够解析专用 DNS 记录，请向服务代理授予 `roles/dns.peer` 角色。在您使用服务的项目中授予此角色。如果使用共享 VPC，您还必须在 VPC 宿主项目中向服务代理授予 `roles/dns.peer` 角色。

## 配置防火墙规则

系统会在使用方 VPC 中应用[入站防火墙规则](https://docs.cloud.google.com/firewall/docs/firewalls?hl=zh-cn)，以便从计算端点和本地端点与 Private Service Connect 接口网络连接子网进行通信。

配置防火墙规则是可选操作。不过，我们建议您设置常用的防火墙规则，如以下示例所示。

1. 创建一条允许通过 TCP 端口 22 进行 SSH 访问的防火墙规则：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall1 \
       --network NETWORK \
       --allow tcp:22
   ```
2. 创建一条允许 TCP 端口 443 上的 HTTPS 流量的防火墙规则：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall2 \
       --network NETWORK \
       --allow tcp:443
   ```
3. 创建一条允许 ICMP 流量（例如 ping 请求）的防火墙规则：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall3 \
       --network NETWORK \
       --allow icmp
   ```

## 设置专用 DNS 对等互连

如需使配置了 Private Service Connect 接口的 Agent Platform 托管式训练作业或 Agent Runtime 代理能够解析客户管理的 Cloud DNS 区域中的专用 DNS 记录，您可以在配置或部署资源时指定网络连接并创建专用 DNS 对等互连。

您可以通过在 `psc_interface_config` 下的 `dns_peering_configs` 字段中指定目标网络和域名后缀来配置 DNS 对等互连：

- **`dns_peering_configs`**：DNS 对等互连配置列表：

  - **`domain`**：专用 Cloud DNS 区域的 DNS 名称。
  - **`target_project`**：托管 VPC 网络的项目。该项目可以不同于您创建网络连接的项目。
  - **`target_network`**：目标项目中建立 DNS 对等互连的 VPC 网络名称。

例如，在 Python 中创建资源时，您可以按如下方式配置专用 DNS 对等互连：

```python
psc_interface_config = {
    "network_attachment": "NETWORK_ATTACHMENT",
    "dns_peering_configs": [
        {
            "domain": "DOMAIN_SUFFIX",
            "target_project": "TARGET_PROJECT",
            "target_network": "TARGET_NETWORK",
        },
    ],
}
```

替换以下内容：

- `NETWORK_ATTACHMENT`：网络连接的名称或完整路径。例如 `projects/SERVICE_PROJECT/regions/REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`。如果您在与使用 Agent Platform 的服务项目不同的项目中创建网络连接，则必须传递网络连接的完整路径。
- `DOMAIN_SUFFIX`：专用 Cloud DNS 区域的 DNS 名称（例如 `example.com.`）。
- `TARGET_PROJECT`：托管 VPC 网络的项目。该项目可以不同于您创建网络连接的项目。
- `TARGET_NETWORK`：目标项目中建立 DNS 对等互连的 VPC 网络名称。

## 问题排查

本部分介绍了为 Gemini Enterprise Agent Platform 配置 Private Service Connect 时的一些常见问题。

为 Agent Platform 配置共享 VPC 时，请在您使用 Agent Platform 的服务项目中创建网络连接。此方法有助于避免某些出错提示，例如：

```
_Please make sure that the Agent Platform API is enabled for the
project_, by ensuring the
necessary permissions and APIs are enabled in the correct project.
```

## 后续步骤

- 了解如何为[Vertex AI 上的 Ray](../open-source/ray/create-cluster.md) 使用 Private Service Connect 接口出站流量。
- 了解如何使用 Private Service Connect 接口出站流量进行[自定义训练](../training/psc-i-egress.md)。
- 了解如何为 [Agent Platform Pipelines](../pipelines/configure-private-service-connect.md) 使用 Private Service Connect 接口出站流量。
- 了解如何为 [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy?hl=zh-cn#psc-i) 使用 Private Service Connect 接口出站流量
