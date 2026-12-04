---
title: "将 Private Service Connect 接口与代理运行时搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface?hl=zh-cn
---

Agent Runtime 支持 Private Service Connect 接口（PSC 接口）和 DNS 对等互连，以实现私密且安全的出站流量。这样，您的代理就可以安全地访问 VPC 或本地网络中的资源。

本文档介绍了将 PSC 接口与 Agent Runtime 搭配使用的概览和设置详情。

## 概览

您的代理部署在一个由 Google 管理的安全网络中，该网络无法访问您的虚拟私有云 (VPC) 网络。PSC 接口可构建通往您网络的私密且安全的桥梁，因此是与 VPC、本地和多云环境中的私有托管服务进行交互的推荐解决方案。

配置 PSC 接口时，Agent Runtime 会在 Google 拥有的租户项目中预配一个接口，您的代理便运行在该项目中。此接口直接与您项目中的[网络连接](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments?hl=zh-cn)相连。您的代理与 VPC 之间的所有流量都会在 Google 的网络内部安全传输，绝不会通过公共互联网传输。

除了提供专用访问通道之外，在使用 VPC Service Controls 时，也需要使用 PSC 接口来启用互联网访问权限。

代理能否访问公共互联网取决于您项目的安全配置，特别是您是否在使用 VPC Service Controls。

- **不使用 VPC Service Controls**：如果您仅为代理配置了 PSC 接口，则来自代理的流量会路由到您的 VPC。默认情况下，您的 VPC 不会为此类流量提供通往公共互联网的出站路径。如需为代理启用互联网访问权限，您必须在 VPC 中明确配置出站路径。例如，您可以在 VPC 中设置专用代理虚拟机。如需了解详情，请参阅 [Agent Runtime PSC 接口 Codelab](https://codelabs.developers.google.com/agent-engine-psc-interface-private?hl=zh-cn)。
- **使用 VPC Service Controls**：如果您的项目属于 VPC Service Controls 边界的一部分，该边界会禁用代理的默认互联网访问权限，以防止数据渗漏。如要在此场景中允许代理访问公共互联网，您必须明确配置一条通过您的 VPC 路由流量的安全出站路径。实现此目标的推荐方法是，在您的 VPC 边界内设置一个代理服务器，并创建一个 Cloud NAT 网关以允许代理虚拟机访问互联网。

## Private Service Connect 接口的设置详情

如要使用 Private Service Connect 接口为所部署的代理启用专用连接，您需要在用户项目中设置 VPC 网络、子网和网络连接。

### 子网 IP 地址范围要求

Agent Runtime 要求每个 Agent Engine 用户项目至少有一个 /28 子网。

网络连接的子网支持 RFC 1918 和非 RFC 1918 地址，但 `100.64.0.0/20` 和 `240.0.0.0/4` 这两个子网除外。Agent Runtime 只能连接到可从指定网络路由的 RFC 1918 IP 地址范围。Agent Runtime 无法访问以非公开方式使用的公共 IP 地址或以下非 RFC 1918 范围：

- `100.64.0.0/20`
- `192.0.0.0/24`
- `192.0.2.0/24`
- `198.18.0.0/15`
- `198.51.100.0/24`
- `203.0.113.0/24`
- `240.0.0.0/4`

如需了解详情，请参阅[设置 Private Service Connect 接口](../../machine-learning/general/vpc-psc-i-setup.md)。

### 将 Private Service Connect 接口与共享 VPC 搭配使用

您可以将 Private Service Connect 接口与[共享 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn) 架构搭配使用，这样您就可以在服务项目中创建 Agent Runtime，同时使用来自中央宿主项目的网络。

为了让服务项目能够使用宿主项目的网络，服务项目中的 Agent Platform Service Agent 需要在宿主项目上拥有 Compute Network User (`roles/compute.networkUser`) 角色。

请完成以下步骤：

1. 在宿主项目中[创建子网](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks?hl=zh-cn#add-subnets)。
2. 在服务项目或宿主项目中[创建网络连接](../../machine-learning/general/vpc-psc-i-setup.md#create-network-attachment)。网络连接可以在任何连接到该共享 VPC 的项目中进行创建，但我们建议将其放置在服务项目中以简化权限管理：

  - **服务项目中的网络连接（推荐）**：向服务项目的 Agent Platform Service Agent 授予 Compute Network Admin (`roles/compute.networkAdmin`) 角色。此角色是必需的，以便服务代理可以更新网络连接，从而接受来自 Google 内部项目的流量。如果您不想使用 Compute Network Admin 角色，可以改为创建具有以下权限的[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并将该角色授予服务项目的 Agent Platform Service Agent：

    - `compute.networkAttachments.get`
    - `compute.networkAttachments.update`
    - `compute.regionOperations.get`

  - **宿主项目中的网络连接**：请完成以下步骤：

    1. 在宿主项目中启用 Agent Platform API。如需了解详情，请参阅[设置 Private Service Connect 接口](../../machine-learning/general/vpc-psc-i-setup.md#before-you-begin)。
    2. 如果宿主项目中不存在 Agent Platform Service Agent，请使用以下命令进行创建：

       ```bash
       gcloud beta services identity create --service=aiplatform.googleapis.com --project=PROJECT_ID
       ```

       其中，`PROJECT_ID` 是您的项目 ID。
    3. 向宿主项目的 Agent Platform Service Agent 授予 Compute Network Admin (`roles/compute.networkAdmin`) 角色。如需了解详情，请参阅[设置 Private Service Connect 接口](../../machine-learning/general/vpc-psc-i-setup.md#before-you-begin)。如果您不想使用 Compute Network Admin 角色，可以改为创建一个具有以下权限的[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并将该角色授予宿主项目的 Agent Platform Service Agent：

      - `compute.networkAttachments.get`
      - `compute.networkAttachments.update`
      - `compute.regionOperations.get`

    4. 向部署代理的服务项目的 Agent Platform Service Agent 授予宿主项目上的 Compute Network User (`roles/compute.networkUser`) 角色。如果您不想使用 Compute Network User 角色，可以改为创建具有 `compute.networkAttachments.get` 权限的[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并在宿主项目中将该角色授予服务项目的 Agent Platform Service Agent。只要网络连接所在的项目与您部署智能体的项目不同，此要求就适用。

### DNS 对等互连

Private Service Connect 接口提供安全的网络路径，而 DNS 对等互连则提供服务发现机制。使用 PSC 接口时，您需要知道 VPC 网络中服务的具体 IP 地址。虽然您可以使用服务的内部 IP 地址连接到服务，但对于 IP 地址可能会发生变化的生产系统而言，不推荐这样做。借助 DNS 对等互连，所部署代理可以使用人类可读的稳定 DNS 名称（而不是 IP 地址）连接到 VPC 网络中的服务。通过 DNS 对等互连，所部署代理可以在 VPC 中使用 Cloud DNS 专用区域的记录来解析 DNS 名称。如需了解详情，请参阅[设置专用 DNS 对等互连](../../machine-learning/general/vpc-psc-i-setup.md#set-up-private-dns-peering)。

## 限制

具有 Agent Runtime 的 Private Service Connect 接口存在以下限制：

- 如果不重新创建资源，您将无法更改 Runtime 代理的现有 Private Service Connect 接口。

## 后续步骤

        指南

### [部署代理](deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。
