---
title: "关于通过 Private Service Connect 端点访问 Gemini Enterprise Agent Platform 服务"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints?hl=zh-cn
---

某些 Gemini Enterprise Agent Platform 服务提供方要求您通过 [Private Service Connect 端点](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn#endpoints)连接到其服务。[Gemini Enterprise Agent Platform 访问方法](netsec-overview.md#access-methods)表中列出了这些服务。它们支持从服务使用方的本地、多云和 VPC 工作负载与 Google 管理的 Gemini Enterprise Agent Platform 服务进行单向通信。客户端使用内部 IP 地址连接到端点。Private Service Connect 执行网络地址转换 (NAT)，以将请求路由到服务。

服务使用方可以使用自己的内部 IP 地址访问这些 Gemini Enterprise Agent Platform 服务，而无需离开其 VPC 网络，或是通过创建使用方端点来使用外部 IP 地址。端点使用 Private Service Connect 转发规则连接到另一个 VPC 网络中的服务。

在专用连接的服务提供方一端有一个 VPC 网络，您可以在其中预配服务资源。此网络专门为您创建，仅包含您的资源。

下图展示了一个 Vector Search 架构，其中的服务项目 (`serviceproject`) 是[共享 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn) 部署的一部分，在该服务项目中启用并管理 Vector Search API。Vector Search Compute Engine 资源以 Google 管理的基础设施即服务 (IaaS) 的形式部署在服务提供方的 VPC 网络中。

Private Service Connect 端点部署在服务使用方的 VPC 网络 (`hostproject`) 中以进行索引查询，此外还部署了 [Google API 的 Private Service Connect 端点](googleapi-access-methods.md#psc)以进行专用索引创建。

如需了解详情，请参阅 [Private Service Connect 端点](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn#endpoints)。

![图片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-psc-endpoints.png?hl=zh-cn)

在配置 Private Service Connect 端点之前，请先了解访问[注意事项](https://docs.cloud.google.com/vpc/docs/about-accessing-vpc-hosted-services-endpoints?hl=zh-cn#limitations)。

## Private Service Connect 端点部署选项

Private Service Connect 服务连接是从提供方服务（例如 Gemini Enterprise Agent Platform）生成的。作为使用方，您可以在一个或多个 VPC 网络中部署使用方端点，从而获得对服务提供方的访问权限。

## 部署考虑事项

以下各部分介绍了有关从本地、多云和 VPC 工作负载与 Google 管理的 Gemini Enterprise Agent Platform 服务进行通信的注意事项。

### Private Service Connect 后端

Google 不支持将 [Private Service Connect 后端](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends?hl=zh-cn)与 Gemini Enterprise Agent Platform 在线预测端点搭配使用。

### IP 通告

- 使用 Private Service Connect 连接到另一个 VPC 网络中的服务时，您可以从您的 VPC 网络的[常规子网](https://docs.cloud.google.com/vpc/docs/subnets?hl=zh-cn#purpose)中选择一个 IP 地址。
- 默认情况下，除非配置自定义通告模式，否则 Cloud Router 会通告常规 VPC 子网。如需了解详情，请参阅[自定义通告模式](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes?hl=zh-cn#am-custom)。
- 使用方端点的 IP 地址必须与服务提供方的服务连接处于同一区域。如需了解详情，请参阅[服务连接](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn#service-attachments)和[通过端点访问已发布的服务](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn)。

### 防火墙规则

您必须更新将本地和多云环境连接到 Google Cloud 的 VPC 网络的防火墙规则，以允许流向 Private Service Connect 端点子网的出站流量。如需了解详情，请参阅[防火墙规则](https://docs.cloud.google.com/vpc/docs/manage-security-private-service-connect-consumers?hl=zh-cn#firewall-rules)。

### ServiceAttachment 重用

> **注意**： 本部分介绍的是网络资源重用，与[模型共同托管](../predictions/model-co-hosting.md)不同，后者介绍的是使用 `DeploymentResourcePool` 的计算资源重用。

如果多个 Gemini Enterprise Agent Platform 预测端点配置为使用 Private Service Connect，且具有相同的项目许可名单，则它们可能会共享同一 `ServiceAttachment` 资源。这样，许可名单中的使用方项目就可以通过同一 `ServiceAttachment` 连接到这些预测端点。不过，我们不保证一定会重复使用。

如果预测端点使用不同的项目许可名单，则它们会使用不同的 `ServiceAttachment` 资源，以确保仅接受来自其各自许可名单中项目的连接。

当多个预测端点共享一个 `ServiceAttachment` 时，建议您为该 `ServiceAttachment` 创建并重复使用一个 Private Service Connect 端点，而不是为每个预测端点分别创建一个 Private Service Connect 端点。
