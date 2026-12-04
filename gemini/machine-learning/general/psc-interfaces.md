---
title: "关于通过 Private Service Connect 接口访问 Gemini Enterprise Agent Platform 服务"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-interfaces?hl=zh-cn
---

某些 Gemini Enterprise Agent Platform [服务提供方](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn)
要求您通过
[Private Service Connect 接口](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces?hl=zh-cn)连接到其服务。
Gemini Enterprise Agent Platform 访问方法
[https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview?hl=zh-cn#access-methods](netsec-overview.md#access-methods)
表中列出了这些服务。

创建 Private Service Connect 接口时，系统还会创建一个至少有两个网络接口的虚拟机实例。第一个接口连接到提供方 VPC 网络中的子网。第二个接口请求连接到使用方网络中的[网络连接](https://docs.cloud.google.com/vpc/docs/about-network-attachments?hl=zh-cn)子网。如果接受，系统会为此接口分配使用方子网中的一个内部 IP 地址。

在专用连接的服务提供方一端有一个 VPC 网络，您可以在其中预配服务资源。此网络专门为您创建，仅包含您的资源。
提供方网络与使用方网络之间的连接是通过
Private Service Connect 接口建立的。

下图展示了一个 Gemini Enterprise Agent Platform Pipelines 架构，其中在使用方的网络中启用并管理 Gemini
Enterprise。Gemini Enterprise Agent Platform Pipelines 资源以 Google 管理的基础设施即服务 (IaaS) 的形式部署在服务提供方的 VPC 网络中。由于 Private Service Connect 接口是使用来自使用方子网的 IP
地址部署的，因此提供方网络可以访问使用方学习到的路由，这些路由可以跨越 VPC 网络、多云环境和本地网络。

![图片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-psc-interfaces.png?hl=zh-cn)

## 功能和限制

以下是 Private Service Connect (PSC)接口的功能和限制：

- 服务使用方会在其 VPC 网络中创建一个网络连接，该连接是一种资源，表示专用连接的使用方一端。
- 服务提供方会创建一个具有 PSC 接口的受管资源，该接口引用使用方的网络连接。
- 使用方接受连接后，系统会从使用方 VPC 网络中的子网为 PSC 接口分配一个内部 IP 地址，从而实现安全、私密且双向的通信。
- 网络连接的 [子网](vpc-psc-i-setup.md#set-up-vpc-network)
  支持 RFC 1918 和非 RFC 1918 地址，但子网
  `100.64.0.0/10` 和 `240.0.0.0/4` 除外。
- Gemini Enterprise Agent Platform 只能连接到可从指定网络路由的 RFC 1918 IP 地址范围。
- Private Service Connect 接口不支持外部 IP 地址。
- Gemini Enterprise Agent Platform 无法访问私下使用的公共 IP 地址或以下非 RFC 1918 范围：

  - `100.64.0.0/10`
  - `192.0.0.0/24`
  - `192.0.2.0/24`
  - `198.18.0.0/15`
  - `198.51.100.0/24`
  - `203.0.113.0/24`
  - `240.0.0.0/4`

## Private Service Connect 连接偏好设置

Private Service Connect 在部署网络连接时提供连接偏好设置，用于确定是否自动接受来自提供方的连接请求，或者是否需要手动批准。在
Gemini Enterprise Agent Platform 中，访问偏好设置为“自动接受所有项目的连接”(`ACCEPT_AUTOMATIC`) 或“接受所选项目的连接”(`ACCEPT_MANUAL`)
的网络连接的处理方式如下：

- 在 Gemini Enterprise Agent Platform 中，支持配置了 `ACCEPT_MANUAL` 连接偏好设置的网络连接，而无需在接受的项目中配置 Gemini Enterprise Agent Platform 项目 ID。
- Gemini Enterprise Agent Platform 使用权限（`compute.networkAttachments.update` 和 `compute.regionOperations.get`）授权托管 Gemini Enterprise Agent Platform 的租户项目使用网络连接进行 PSC 接口部署，无论连接偏好设置为 `ACCEPT_AUTOMATIC` 还是 `ACCEPT_MANUAL`。

如需详细了解 IAM 和部署指南，请参阅
[为 Gemini Enterprise Agent Platform 资源设置 Private Service Connect 接口](vpc-psc-i-setup.md)。

## Private Service Connect 接口部署选项

如需创建 Private Service Connect 接口，请先在使用方 VPC 内部署一个与提供方服务位于同一区域的子网。查看具体服务的要求，确保没有需要避免的子网范围。然后，创建一个引用该子网的网络连接。我们建议您将为网络连接分配的子网专门用于
Private Service Connect 接口部署。

以下页面讨论了 Gemini Enterprise Agent Platform Private Service Connect 接口的具体使用场景：

- [为流水线配置 Private Service Connect 接口](../pipelines/configure-private-service-connect.md)
- [将 Private Service Connect 接口用于 Gemini Enterprise Agent Platform Training](../training/psc-i-egress.md)
- [在 Gemini Enterprise Agent Platform 上创建 Ray 集群](../open-source/ray/create-cluster.md#enable-psc-i)
- [将 Private Service Connect 接口与 Agent Runtime 搭配使用](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/private-service-connect-interface?hl=zh-cn)

## VPC Service Controls 注意事项

Gemini Enterprise Agent Platform 提供方的服务能否访问公共互联网取决于项目的安全配置，特别是您是否在使用 VPC Service Controls。

- **不使用 VPC Service Controls**：托管
  Gemini Enterprise Agent Platform 的 Google 管理的临时托管环境会保留其默认的互联网访问权限。此出站流量直接从运行着提供方服务的、安全的 Google 托管式环境中发出。此行为的例外情况是 Agent Runtime，它不提供互联网出站流量。
  您需要部署一个具有 RFC 1918 地址的代理虚拟机，以实现互联网出站流量。
- **使用 VPC Service Controls**：如果您的项目属于 VPC Service Controls
  边界的一部分，该边界会禁用托管 Gemini Enterprise Agent Platform 的 Google 管理的临时托管环境的默认
  互联网访问权限，以防止数据渗漏。如要在此场景中允许访问公共互联网，您必须明确配置一条通过您的 VPC 网络路由流量的安全出站路径。实现此目标的推荐方法是，在您的 VPC 边界内设置一个代理服务器，并创建一个 Cloud NAT 网关以允许代理虚拟机访问互联网。

如需详细了解 VPC Service Controls 注意事项，请参阅
[将 VPC Service Controls 与 Gemini Enterprise Agent Platform 搭配使用](vpc-service-controls.md)。

## 部署考虑事项

以下是有关从本地、多云和 VPC 工作负载与 Google 管理的 Gemini Enterprise Agent Platform 服务进行通信的注意事项。

### Gemini Enterprise Agent Platform 子网建议

下表列出了支持 Private Service Connect 接口的 Gemini Enterprise Agent Platform 服务的建议子网范围。

| Gemini Enterprise Agent Platform 功能 | 建议子网范围 |
| --- | --- |
| Agent Platform 流水线 | /28 |
| 自定义训练作业 | /28 |
| Ray on Agent Platform | /28 |
| Agent Runtime | /28 |

### IP 通告

- 使用 Private Service Connect 接口连接到使用方 VPC 网络中的服务时，您可以从 VPC 网络中的[受支持的 IP 范围列表](vpc-psc-i-setup.md#set-up-vpc-network)中选择一个 IP 地址。
- 默认情况下，除非配置自定义通告模式，否则 Cloud Router 会通告常规 VPC 子网。如需了解详情，请参阅[自定义通告](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes?hl=zh-cn#am-custom)。
- 网络连接与 Private Service Connect 接口之间的连接具有[传递性](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces?hl=zh-cn#other-networks)。提供方 VPC 网络中的工作负载可以与连接到使用方 VPC 网络的工作负载通信。

### 防火墙规则

虽然 Private Service Connect 接口由提供方组织创建和管理，但它们位于使用方 VPC 网络中。为保护使用方端的安全，我们建议使用基于使用方 VPC 网络中的 IP 地址范围的防火墙规则。您必须更新防火墙规则，以允许网络连接子网访问使用方网络。如需了解详情，请参阅[限制从提供方到使用方的入站流量](https://docs.cloud.google.com/vpc/docs/configure-security-network-attachments?hl=zh-cn#producer-to-consumer-ingress)。

### 域名解析

仅使用 Private Service Connect 接口需要通过服务的内部 IP 地址进行连接。对于生产系统，不建议采用这种做法，因为
IP 地址可能会发生变化，从而导致配置不稳定。

通过实现 DNS 对等互连，Gemini Enterprise Agent Platform 提供方可以改为解析并连接到 VPC
以及本地或多云网络中的服务。这是通过查询 VPC 网络中的 Cloud DNS 私有区域中的记录来实现的，即使底层 IP
地址被修改，也能确保稳定可靠的服务访问。

如需了解详情，请参阅
[设置专用 DNS 对等互连](vpc-psc-i-setup.md#set-up-private-dns-peering)。

## 后续步骤

- 了解
  [网络连接规范](https://docs.cloud.google.com/vpc/docs/about-network-attachments?hl=zh-cn#specifications)。
- 不妨尝试一下有关将 Private Service Connect 接口与 Agent Platform Pipelines 搭配使用的
  [Codelab](https://codelabs.developers.google.com/psc-interface-pipelines?hl=zh-cn)。
- 不妨尝试一下有关使用显式代理通过 Agent Platform Pipelines 访问非 rfc1918 端点的
  [Codelab](https://codelabs.developers.google.com/pipelines-psc-interface-proxy?hl=zh-cn)。
