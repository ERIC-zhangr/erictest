---
title: "设置具有 VPC 连接的 Agent Gateway"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity?hl=zh-cn
---

本文档将指导您在部署 Agent Gateway 时配置 VPC 连接，以便它能够与您组织中的 VPC 网络进行私密通信。

设置 VPC 连接后，您可以执行以下操作：

- **强制执行 VPC 出站流量**：使用 `PRIVATE_RANGES_ONLY` 或 `ALL_TRAFFIC` 模式，通过 Private Service Connect 网络连接将来自智能体的流量路由到 VPC 网络。
- **静态来源 IP 地址范围**：出站流量使用 Private Service Connect 网络连接子网的专用 IP 地址范围作为其来源 IP 地址。借助此静态来源 IP 范围，您可以为 VPC 网络配置防火墙政策，以控制来自网关的流量。
- **自定义 DNS 解析**：使用 Cloud DNS 对等互连直接从代理中解析内部私有域名和外部域名。
- **边界安全**：使用 VPC Service Controls 服务边界保护智能体通信。
- **私有或自签名证书验证**：连接到使用私有 CA 或自签名证书的目标。

如需配置 VPC 连接，您需要创建一个 *Agent Gateway 连接模板* (`AgentConnectivityTemplate`)，在其中定义和管理 Agent Gateway 实例的出站流量网络设置。

## VPC 连接的工作原理

Agent Gateway 在 Google 管理的环境中运行。如需让智能体以私密方式访问内部资源（例如数据库、企业工具或本地系统），而无需将其公开到公共互联网，您可以建立专用 VPC 连接。

如需将 Agent Gateway 连接到您的 VPC 网络，您需要在网络内的专用子网中创建 Private Service Connect 网络连接。然后，您需要定义一个引用此网络连接的 Agent Gateway 连接模板 (`AgentConnectivityTemplate`)，并将该模板应用于您的网关。

当您使用连接模板部署 Agent Gateway 实例时，Google 会预配一个 Private Service Connect 接口，用于将网关连接到您的网络连接。来自代理的出站流量通过此接口流入 VPC 网络，并使用从网络连接子网分配的来源 IP 地址。此配置可让您现有的 VPC 路由规则、防火墙政策、Cloud NAT 网关和 VPC Service Controls 服务边界管理和保护来自代理的所有出站流量。

### VPC 出站流量模式

连接模板中的 `vpcEgress` 设置可控制哪些来自代理的出站流量通过网络连接路由到 VPC 网络，以及哪些流量直接通过 Google 管理的网络路径流出。

您可以根据组织的安全状况和路由要求，配置以下两种出站流量模式之一：

- **发往专用 IP 地址范围 (`PRIVATE_RANGES_ONLY`) 的流量**：仅将发往专用 IP 地址范围的流量路由到 VPC 网络。仅当目标 IP 地址属于以下范围之一时，出站流量才会路由到您的 VPC 网络：

  对标准公共 Google API 的请求会使用专用 Google 访问通道自动处理，而流向互联网的流量会直接通过 Agent Gateway 路由，而不是通过 VPC 网络路由。

  - **RFC 1918**：`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`
  - **RFC 6598**：`100.64.0.0/10`
  - **E 类**：`240.0.0.0/4`
  - **`private.googleapis.com`**：`199.36.153.8/30`
  - **`restricted.googleapis.com`**：`199.36.153.4/30`
  - **适用于 Google API 的 PSC 端点**：如果您使用 VPC 网络中的内部专用 IP 地址为 Google API 部署自定义 Private Service Connect 端点，则流向此端点的流量会通过您的 VPC 网络进行路由。确保在连接模板中配置了 Cloud DNS 对等互连，以便 Agent Gateway 正确地将 Google API 域名解析为您的内部 PSC 端点 IP 地址。

- **发往所有 IP 地址范围 (`ALL_TRAFFIC`) 的流量**：通过 VPC 网络路由源自代理的所有出站流量，包括公共互联网、外部 SaaS API 和非 RFC 1918 地址。

  - **路由和安全**：由于此设置会将所有出站流量路由到您的 VPC，因此您需要负责管理其路由和安全。确保您的 VPC 网络具有默认路由 (`0.0.0.0/0`)，以便将此流量转发到出站网关或安全设备（例如下一跃点防火墙或 Cloud Interconnect 接口）。
  - **公共互联网出站流量**：Agent Gateway 将出站流量发送到您的 VPC 网络，然后通过 Private Service Connect 网络连接子网上的 [Cloud NAT 网关](https://docs.cloud.google.com/nat/docs/overview?hl=zh-cn)流向公共互联网。如果您为 Cloud NAT 网关分配[静态外部 IP 地址](https://docs.cloud.google.com/nat/docs/ports-and-addresses?hl=zh-cn#addresses)，远程服务可以根据这些来源 IP 地址将代理的出站流量列入许可清单。
  - **VPC Service Controls**：出站流量模式必须设置为 `ALL_TRAFFIC`，以支持 VPC Service Controls 服务边界。

### 专用 DNS 解析和流量路由

默认情况下，Agent Gateway 会使用公共递归 DNS 解析域名。如果您的智能体需要访问 VPC 网络中托管在私有域名上的内部工作负载、私有工具或 Google API（例如 `corp.internal.` 或 PSC 端点），您可以在连接模板中配置 Cloud DNS 对等互连。

配置 Cloud DNS 对等互连时，DNS 解析和出站数据包路由会独立运行：

- **DNS 解析路径 (`dnsPeeringConfig.targetNetwork`)**：Agent Gateway 使用 Cloud DNS 对等互连将针对您配置的 `domains` 的 DNS 查询转发到目标 VPC 网络 (`targetNetwork`)。根据您的网络架构，您可以使用相对于网络连接子网的两个选项之一来配置 `targetNetwork`：

  无论采用哪种选项，`targetNetwork` 都可以通过以下两种方式之一解析 DNS 查询：

  - **同一 VPC 网络**：目标网络是包含网络连接子网的同一 VPC 网络。对于独立（单项目）或共享 VPC 部署，请使用此选项。
  - **单独的 VPC 网络（例如中央 DNS hub）**：目标网络位于另一个项目中，例如中央 DNS hub 网络（绕过 spoke Cloud DNS）。在中心辐射型架构中，如果您的组织将 DNS 解析集中在专用 hub 项目中，而该项目与托管网络连接的辐射型网络分开，请使用此选项。

  - **直接解析（一个对等互连跃点）**：`targetNetwork` 使用权威专用可用区、[跨项目绑定可用区](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding?hl=zh-cn)或为 `targetNetwork` 授权的转发可用区来回答查询。
  - **传递 Cloud DNS 对等互连（两个对等互连跃点）**：`targetNetwork` 与将查询转发到另一个 VPC 网络的 Cloud DNS 对等互连区域匹配。由于 Agent Gateway 支持[传递性 DNS 对等互连](https://docs.cloud.google.com/dns/docs/zones/zones-overview?hl=zh-cn#dns_peering_limitations_and_key_points)，最多可进行一次传递性跃点（跨三个 VPC 网络最多进行两次 Cloud DNS 对等互连跃点），因此从 Agent Gateway 到 `targetNetwork` 的对等互连连接使用第一个跃点（跃点 1），而从 `targetNetwork` 到目标网络的对等互连区域使用第二个跃点（跃点 2）。该目标网络必须使用权威专用可用区或转发可用区来回答查询，并且不能跨第三个对等互连跃点转发查询。

- **流量出站路径 (`networkAttachment`)**：无论您在 `targetNetwork` 中指定哪个网络，出站数据包都会进入 Private Service Connect 网络连接子网的 VPC 网络。如果您的目标工作负载位于其他网络中（例如，位于通过 VPC 网络对等互连和高可用性 VPN 或 Cloud Interconnect 与 Cloud Router 连接的中央 hub 后面），请确保 IP 路由和防火墙规则允许网络连接子网与解析的目标 IP 地址之间的流量。

下表总结了在 `ALL_TRAFFIC` 模式下配置 VPC 连接时，不同目的地的 Cloud DNS 对等互连要求和流量路由行为：

| 流量目的地 | 是否需要 Cloud DNS 对等互连？ | DNS 解析 | 出站路径 |
| --- | --- | --- | --- |
| **专用 IP 服务** （RFC 1918/内部） | **是**（例如 `corp.internal.`） | 使用与目标 VPC 网络的 Cloud DNS 对等互连（直接或通过一个传递性 Cloud DNS 对等互连跃点）进行解析。 | 流量进入网络连接的 VPC 网络，并遵循其路由到达内部或对等互连的工作负载。 |
| **具有专用 IP 的公共主机名** （水平分割 DNS） | **否** | 在网关代理处使用标准公共递归 DNS 进行解析，无需 Cloud DNS 对等互连。 | 流量通过网络连接进入您的 VPC 网络，以连接到内部工作负载。 |
| **公共网络和 SaaS API** （外部网域） | **否** | 在网关代理处使用标准公共递归 DNS 进行解析，无需 Cloud DNS 对等互连。 | 流量通过网络连接进入 VPC 网络，并使用在子网上配置的 Cloud NAT 传出到公共互联网。 |
| **Google Cloud API** （标准，不使用 VPC Service Controls） | **否** | 在网关代理处使用标准公共递归 DNS 进行解析，无需 Cloud DNS 对等互连。 | 流量通过网络连接进入您的 VPC 网络，并使用子网上启用的专用 Google 访问通道进行私密路由，而无需使用 Cloud NAT 或 DNS 对等互连。 |
| **Google Cloud API** （使用 VPC Service Controls） | **是**（适用于 `googleapis.com.`） | 使用专用 Cloud DNS 区域解析为受限 Google API 范围 (`199.36.153.4/30`) 或内部 Private Service Connect 端点。 | 流量通过网络连接进入 VPC 网络，以强制执行 VPC Service Controls 边界安全规则[1](../../index.md#vpcsc-note)。 |

1 如果请求因 VPC Service Controls 违规（例如引用宿主项目的 `compute.googleapis.com` 或 `dns.googleapis.com` 上的 `NETWORK_NOT_IN_SAME_SERVICE_PERIMETER` 或 `SECURITY_POLICY_VIOLATED`）而失败，请验证宿主项目是否与网关项目位于同一边界内。

### TLS 证书要求

通过 HTTPS 路由出站流量时，Agent Gateway 会在 TLS 握手期间验证目标服务器的 TLS 证书链。HTTPS 连接的证书要求取决于您的目标端点使用的是受大众信任的证书授权机构 (CA) 还是私有/自签名 CA。

- **公共 CA**：默认情况下，Agent Gateway 信任由[公开可信证书授权机构 (CA)](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls?hl=zh-cn#public-roots-of-trust) 颁发的证书，这些证书需满足标准[服务器证书要求](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls?hl=zh-cn#certificate-requirements)（包括与目标主机名匹配的主题备用名称 [SAN]）。
- **专用 CA 和自签名证书**：如果您的目标目的地（VPC 网络中的代理、工具或 MCP 服务器）使用专用 CA 或内部 PKI，您可以使用连接模板中的 `tlsConfig` 设置来配置自定义信任锚。

  通过引用 Certificate Manager `TrustConfig` 资源，您可以将 Agent Gateway 配置为仅信任特定的私有 CA，或将私有根 CA 与公开信任的 CA (`PUBLICLY_TRUSTED_ROOTS`) 结合使用。这样可以为公共端点和私有端点建立信任。

  如果您的智能体连接到 Google Cloud API (`*.googleapis.com`) 或其他公共 HTTPS 端点，则必须将 `additionalRoots` 设置为 `PUBLICLY_TRUSTED_ROOTS`；如果不进行此设置，Agent Gateway 将不信任 Google 签名的 `googleapis.com` 证书。

  使用 `tlsConfig` 时，请注意以下限制：

  - 使用 `trustConfig` 将流量路由到使用私有 CA 的目标位置时，您必须手动轮替 PEM 文件。不支持使用 Secret Manager（例如 [Google Cloud的 Secret Manager](https://docs.cloud.google.com/secret-manager/docs/overview?hl=zh-cn)）自动轮替 PEM 文件。
  - `trustConfig` 字段在连接模板上配置后便不可变，并且 Agent Gateway 不会自动获取对所附加连接模板上的 `tlsConfig` 所做的更改（例如更新 `additionalRoots`）。如需了解如何更新 TLS 设置，请参阅[更新 VPC 出站流量设置](../../index.md#updating-egress-settings)。

如果 Agent Gateway 无法[验证证书链](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls?hl=zh-cn#validation-steps)，则连接会失败。

## 所需的角色和权限

如需为 Agent Gateway 配置 VPC 连接，请确保用于预配的身份和网关服务代理具有所需角色。

### 独立项目部署

在网关、网络连接和 VPC 网络位于同一项目的独立项目中，适用标准 Agent Gateway 权限。如需了解详情，请参阅[所需权限](set-up-agent-gateway.md#required-roles)。

如果您配置了网络连接，则创建或更新网关或代理连接模板的身份（您的用户账号或部署服务账号）还必须对网络连接拥有 `compute.networkAttachments.use` 权限，例如通过对包含网络连接的项目拥有 Compute Network Admin 角色 (`roles/compute.networkAdmin`)。Compute Network User 角色不够。如果没有此权限，请求将失败，并显示 `PERMISSION_DENIED` 错误，其中会指明网络连接。

此外，如果您配置了 DNS 对等互连，Agent Gateway 会使用 Agent Gateway 服务代理 (`service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`) 验证 DNS 对等互连配置（以及任何网络连接及其子网）。请为该服务代理授予您项目中的以下角色：

- Compute Network Viewer (`roles/compute.networkViewer`)
- DNS Reader (`roles/dns.reader`)

这些角色不会自动授予。仅使用网络连接而不使用 DNS 对等互连时，不需要这些权限。

如果没有这些角色，创建或更新配置 DNS 对等互连的网关或代理连接模板将无法通过验证，并出现 `INVALID_ARGUMENT` 错误，其中会指明服务代理和缺少的角色。

### 共享 VPC 或跨项目部署

在[共享 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn) 部署中，您可以在服务项目或宿主项目中预配 Agent Gateway。如果您在宿主项目（共享 VPC 网络、子网和网络连接也位于其中）中预配网关，则适用[独立项目权限](../../index.md#standalone-project-permissions)（除非 `targetNetwork` 位于单独的 DNS hub 项目中）。

如果您在服务项目中预配 Agent Gateway，而共享 VPC 网络、子网、网络连接或专用 DNS 区域位于宿主项目 (`HOST_PROJECT_ID`) 中，或者 `targetNetwork` 位于单独的中央 DNS hub 项目 (`DNS_HUB_PROJECT_ID`) 中，则服务项目中的身份不会自动拥有验证、连接或对等互连这些项目中网络和 DNS 资源的权限。除了[标准 Agent Gateway 权限](set-up-agent-gateway.md#required-roles)之外，还需授予以下角色：

| 主账号或身份 | 在项目上授予 | 所需 IAM 角色 | 用途 |
| --- | --- | --- | --- |
| **预配身份1** （用户账号或部署服务账号） | 宿主项目 (`HOST_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - Network Connectivity Regional Endpoint Admin (`roles/networkconnectivity.regionalEndpointAdmin`) - Network Connectivity Consumer Network Admin (`roles/networkconnectivity.consumerNetworkAdmin`) - 包含网络连接的项目上的 Compute Network Admin (`roles/compute.networkAdmin`) 角色，用于获取 `compute.networkAttachments.use` 权限 | 允许预配身份查看宿主项目网络和专用 DNS 资源（例如在 Google Cloud 控制台中）、管理区域端点以及使用网络连接。在创建或更新网关期间，Agent Gateway 服务代理（而非预配身份）会验证目标 VPC 网络、子网、网络连接和专用 DNS 区域。 |
| **网络连接创建者** （创建 PSC 连接的管理员） | 宿主项目 (`HOST_PROJECT_ID`) | - Compute Network User (`roles/compute.networkUser`) | 允许使用宿主项目中的共享 VPC 子网创建 Private Service Connect 网络连接。 |
| **服务项目中的网络连接（推荐）** |  |  |  |
| **Agent Gateway Service Agent2** | 宿主项目 (`HOST_PROJECT_ID`) | - Compute Network User (`roles/compute.networkUser`) - Compute Network Viewer (`roles/compute.networkViewer`)，使用 DNS 对等互连时 - DNS Reader (`roles/dns.reader`)，使用 DNS 对等互连时 - DNS 对等方 (`roles/dns.peer`)，使用 DNS 对等互连时 | 允许 Agent Gateway 服务代理使用宿主项目子网进行网络连接、连接 Private Service Connect 接口以路由出站流量，以及与宿主项目中的私有 Cloud DNS 区域进行对等互连，并允许服务代理在网关创建或更新期间验证目标 VPC 网络、子网和私有 DNS 区域。 |
| **Agent Gateway Service Agent2** | 服务项目 (`AGENT_GATEWAY_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) | 允许服务代理在网关创建或更新期间验证 DNS 对等互连配置时，读取位于服务项目中的网络连接。服务代理的默认角色不包含 `compute.networkAttachments.get`。 |
| **宿主项目中的网络连接** |  |  |  |
| **Agent Gateway Service Agent2** | 宿主项目 (`HOST_PROJECT_ID`) | - Compute Network Admin (`roles/compute.networkAdmin`) 或具有以下权限的自定义角色： - `compute.networkAttachments.get` - `compute.networkAttachments.update` - `compute.regionOperations.get` - `compute.networks.get`（使用 DNS 对等互连时） - `compute.subnetworks.get`（使用 DNS 对等互连时） - DNS Reader (`roles/dns.reader`)，使用 DNS 对等互连时 - DNS 对等方 (`roles/dns.peer`)，使用 DNS 对等互连时 | 允许 Agent Gateway 服务代理更新宿主项目网络连接，以允许来自 Agent Gateway 租户项目的连接，从而路由出站流量并与宿主项目中的私有 Cloud DNS 区域对等互连，并允许服务代理在网关创建或更新期间验证目标 VPC 网络、子网、网络连接和私有 DNS 区域。 |
| **跨项目 DNS hub 拓扑（`targetNetwork` 位于单独的项目中）** |  |  |  |
| **Agent Gateway Service Agent2** | DNS 中心项目 (`DNS_HUB_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - DNS 对等互连 (`roles/dns.peer`) | 允许 Agent Gateway 服务代理验证 hub VPC 网络及其专用 Cloud DNS 区域（包括对等互连跃点距离），并与 hub 网络中的专用 Cloud DNS 区域建立对等互连。如果 `targetNetwork` 位于单独的项目中，请在中心项目（而非独立项目或宿主项目）中授予这些 DNS 角色。如需了解设置步骤，请参阅[设置 DNS 对等互连](../../index.md#set-up-dns-peering)。 |

1 对于预配身份，宿主项目上的基本项目级角色（例如 Viewer [`roles/viewer`] 或 Editor [`roles/editor`]）也足够。

2 Agent Gateway Service Agent 的格式为：`service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`，其中 `AGENT_GATEWAY_PROJECT_NUMBER` 是您预配 Agent Gateway 的项目的项目编号。对于共享 VPC 部署，此项目可以是服务项目，也可以是宿主项目。

如果您将多个 Agent Runtime 服务项目连接到 Agent Gateway 宿主项目，则还必须在网关项目中向每个 Agent Runtime 服务代理授予跨项目访问权限。对于大规模部署，请参阅[使用 Google 群组扩缩 Agent Runtime 服务项目](../../index.md#scale-runtime-service-projects)。

## 配置 VPC 连接性

> **重要提示：**如果您有在没有 Agent Gateway 连接模板的情况下创建的现有 Agent Gateway，则必须删除该网关，并使用新的连接模板重新创建。

如需使用连接模板部署 Agent Gateway，请完成以下部分中的步骤。

### 创建 Private Service Connect 网络连接

在目标 VPC 网络中创建 Private Service Connect 网络连接。

确保您的网络连接满足以下要求：

- **连接偏好设置**：将网络连接配置为[自动接受连接](https://docs.cloud.google.com/vpc/docs/about-network-attachments?hl=zh-cn#connection-policies) (`--connection-preference=ACCEPT_AUTOMATIC`)。
- **VPC 网络 MTU 支持**：对于包含网络连接子网的 VPC 网络，Agent Gateway 支持的最大传输单元 (MTU)[https://docs.cloud.google.com/vpc/docs/mtu?hl=zh-cn](https://docs.cloud.google.com/vpc/docs/mtu?hl=zh-cn) 高达 1,500 字节。如果该 VPC 网络使用较大的 MTU（例如巨型帧），请[与 Cloud Customer Care 团队联系](https://docs.cloud.google.com/support/docs/customer-care-procedures?hl=zh-cn)，使 Agent Gateway 提供方服务与您的自定义 VPC MTU 保持一致。
- **子网要求**：请注意网络连接子网的以下要求：

  - **子网范围**：网络连接子网支持所有[有效范围](https://docs.cloud.google.com/vpc/docs/subnets?hl=zh-cn#valid-ranges)。
  - **子网大小**：Agent Gateway 要求网络连接至少使用 `/28` 子网。`/28` 子网提供 12 个可用 IP 地址，这对于单个 Agent Gateway 实例来说已经足够。如果您计划将多个网关连接到同一网络连接或子网，请使用更大的子网（例如 `/26` 或 `/24`），以避免 IP 地址耗尽。
  - **专用 Google 访问通道要求**：您必须在托管网络连接的子网上启用[专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn) (`private_ip_google_access = true`)。

- **共享 VPC 部署**：对于共享 VPC 部署，请参阅[共享 VPC 部署拓扑](../../index.md#shared-vpc-topologies)。

请记下网络连接的完整资源 URI（例如 `projects/NETWORK_ATTACHMENT_PROJECT_NUMBER/regions/NETWORK_ATTACHMENT_REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`）。在后续步骤中创建连接模板资源时，您需要用到它。

### 可选：设置 DNS 对等互连

仅当您的代理需要解析私有内部域名（例如 `corp.internal.`）或对 Google API 强制执行 VPC Service Controls (`googleapis.com.`) 时，才需要完成本部分。如果您要配置跨项目 DNS 对等互连，请参阅[私有 DNS 解析和流量路由](../../index.md#dns-resolution-traffic-routing)，并在[共享 VPC 或跨项目部署](../../index.md#shared-vpc-permissions)中授予跨项目服务代理角色。

如需设置 DNS 对等互连，请执行以下步骤：

1. 选择目标 VPC 网络 (`targetNetwork`)，该网络可以是包含网络连接子网的 VPC 网络，也可以是单独的网络（例如中央 DNS 中心），然后使用以下选项之一配置专用 Cloud DNS 区域：

  - **在 `targetNetwork` 上直接解析（一个对等互连跃点）**：当 `targetNetwork` 在独立、共享 VPC 或单中心部署中直接解析查询时，请使用此选项。在与 `targetNetwork` 相同的项目中或在使用[跨项目绑定](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding?hl=zh-cn)的单独 DNS 项目中，为 `targetNetwork` 授权[专用托管可用区](https://docs.cloud.google.com/dns/docs/zones?hl=zh-cn#create-private-zone)（并[添加 DNS 记录](https://docs.cloud.google.com/dns/docs/records?hl=zh-cn#add-rrset)）或[转发可用区](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones?hl=zh-cn)。
  - **从 `targetNetwork` 到另一个 VPC 网络的传递性对等互连（两个对等互连跃点）**：当 `targetNetwork`（您的连接网络或中央 DNS 中心网络）将查询转发到托管或转发 DNS 记录的目标 VPC 网络时，请使用此选项：

    1. 在目标项目中，为目标 VPC 网络授权[权威专用区域](https://docs.cloud.google.com/dns/docs/zones?hl=zh-cn#create-private-zone)（并[添加 DNS 记录](https://docs.cloud.google.com/dns/docs/records?hl=zh-cn#add-rrset)）或[转发区域](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones?hl=zh-cn)。
    2. 在 `targetNetwork` 项目中，验证 `targetNetwork` 没有针对同一 DNS 名称的冲突区域，然后[创建一个对等互连区域](https://docs.cloud.google.com/dns/docs/zones/peering-zones?hl=zh-cn)，该区域已获得 `targetNetwork` 的授权，并以目标 VPC 网络（例如，针对特定专用网域后缀或根 `.` 网域）为目标。

       > **注意：**根 (`.`) 对等互连区域会影响 `targetNetwork` 中的*每个*工作负载，而不仅仅是 Agent Gateway。`targetNetwork` 中的所有 DNS 查询（包括 Google Cloud API 名称 [`*.googleapis.com`]）都会在目标 VPC 网络的 DNS 视图中解析。确保目标网络可以解析公共名称，或将对等互连区域和连接模板 `domains` 列表的范围限定为特定的私有网域后缀，而不是 `.`。

2. 收集以下信息，以便在[部署 Agent Gateway](../../index.md#deploy-agent-gateway) 中配置连接性模板：

  - **目标网络 URI (`targetNetwork`)**：请注意目标 VPC 网络的完整资源 URI，格式如下：`projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME`。根据您的部署拓扑，`TARGET_VPC_PROJECT_ID` 是以下项目 ID 之一：

    - `AGENT_GATEWAY_PROJECT_ID`，适用于 `targetNetwork` 位于同一项目中的独立部署。
    - `HOST_PROJECT_ID`（对于共享 VPC 部署，其中 `targetNetwork` 是宿主网络）。
    - 当 `targetNetwork` 位于单独的中央 DNS hub 项目中时，`DNS_HUB_PROJECT_ID`。

  - **域名 (`domains`)**：一个或多个以英文句点 (`.`) 结尾的域名后缀，例如 `corp.internal.`、`googleapis.com.` 或 `.`（将所有查询转发到 `targetNetwork` 中的根转发或根对等互连区域时）。

    如需了解对等互连网域格式和验证规则，请参阅 [DNS 对等互连网域格式](../../index.md#dns-peering-domain-patterns)和[跨项目 DNS 区域和对等互连要求](../../index.md#dns-zone-type)。

### 可选：设置 TLS 信任配置

如果目标目的地使用私有 CA 或自签名证书，您需要在 Certificate Manager 中创建 `TrustConfig` 资源。`TrustConfig` 资源定义了 Agent Gateway 用于验证 TLS 连接的信任锚和证书。

1. 准备 PEM 格式的证书文件：

  - **受信任证书存储区**：PEM 格式的根 CA 证书或中间 CA 证书。Agent Gateway 会信任信任链指向其中一个 CA 证书的任何服务器证书。*受信任证书存储区必须至少包含一个根 CA 证书或中间 CA 证书。*
  - **许可清单中的证书（可选）**：您要明确信任的 PEM 格式的服务器证书，例如自签名证书。

2. 运行以下命令以创建 `TrustConfig` 资源。`TrustConfig` 必须在 Agent Gateway 和连接模板所在的同一项目和区域中创建。

   ```
   gcloud certificate-manager trust-configs create TRUST_CONFIG_NAME \
       --location=LOCATION \
       --trust-store="trust-anchors=ROOT_CERT_FILE" \
       --allowlisted-certificates=ALLOWLISTED_CERT_FILE
   ```

   替换以下内容：

   如需详细了解如何管理信任配置，请参阅[创建和管理信任配置](https://docs.cloud.google.com/certificate-manager/docs/trust-configs?hl=zh-cn)。

  - `TRUST_CONFIG_NAME`：`TrustConfig` 资源的名称。
  - `LOCATION`：信任配置所在的区域（例如 `europe-west1`）。此区域必须与 Agent Gateway 和连接模板所在的区域相同。
  - `ROOT_CERT_FILE`：PEM 编码的根 CA 证书或中间 CA 证书的路径。
  - `ALLOWLISTED_CERT_FILE`：（可选）您要明确信任的 PEM 编码证书的路径。如果您不使用已列入许可名单的证书，请省略此标志。

### 部署 Agent Gateway

使用 VPC 连接设置部署 Agent Gateway：

### 控制台

1. 在 Google Cloud 控制台中，前往**网关**页面。

   [前往“网关”](https://console.cloud.google.com/agent-platform/gateways?hl=zh-cn)
2. 点击**添加网关**。
3. 在**名称**字段中，输入网关的名称。
4. 在**区域**列表中，选择一个区域。
5. 在**部署模式**部分，确认已选中 **Google 管理**。
6. **Agent Registry** 字段会自动填充与 Agent Gateway 区域匹配的区域注册表的 URI。
7. 在**受管控的访问路径**列表中，选择**代理到任何位置（出站流量）**。
8. 在**访问权限授权**部分中，配置 Identity-Aware Proxy (IAP) 如何处理流量：

  - 如需在试运行模式下部署网关，即网关允许所有流量通过并仅生成[审计日志](monitor-agent-gateway.md)，请选择**仅记入审计日志**。
  - 如需屏蔽没有明确 `Allow` IAM 政策的请求，请选择**强制执行政策**。建议在生产环境中使用此选项。
  - 在**政策模型**部分，选择**Unified Access Policies**。

9. 可选：在 **AI 安全**部分中，配置其他安全设置：

  1. 如需使用 Model Armor 保护 AI 模型互动，请点击**启用 Model Armor** 切换开关，将其切换到开启位置。
  2. 为传入网关的请求选择[模板](https://docs.cloud.google.com/model-armor/manage-templates?hl=zh-cn)。
  3. 如需为回答使用其他模板，请清除**为请求和回答使用相同模板**复选框，然后从列表中选择一个模板。

10. 在**连接性模板**部分中，进行以下更改：

  1. 如需通过专用 VPC 网络路由出站网关流量，请点击**通过 VPC 网络路由出站流量**切换开关，将其切换到开启位置，然后执行以下操作：

    1. 对于**网络连接**，输入您在目标 VPC 网络中创建的网络连接的完整 URI：`projects/TARGET_VPC_PROJECT_ID/regions/REGION/networkAttachments/ATTACHMENT_NAME`
    2. 对于 **VPC 出站流量**，请选择以下选项之一：

      - **仅限专用范围**：仅允许专用 IP 流量。
      - **所有流量**：允许专用 IP 流量和公共 IP 流量。如需符合 VPC Service Controls 的要求，必须选择此选项。

  2. 可选：如需设置 DNS 对等互连，请选中**启用 DNS 对等互连**复选框，然后执行以下操作：

    1. 对于**网域**，输入一个或多个用于 DNS 对等互连的域名后缀。每个网域都必须以英文句点 (`.`) 结尾，例如 `corp.internal.` 或 `googleapis.com.`。
    2. 对于**目标网络**，输入您在其中创建了网络连接的目标 VPC 网络的完整 URI：`projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME`。

  3. 可选：如需连接到使用私有 CA 或自签名证书的目标，请点击**使用自定义 TLS 信任配置**切换开关，将其切换到开启位置，然后执行以下操作：

    1. 在**信任配置**字段中，输入您之前创建的信任配置的 URI，格式如下：`projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/REGION/trustConfigs/TRUST_CONFIG_NAME`。
    2. 对于**其他根**，请选择以下选项之一：

      - **受大众信任的根证书**：信任由**信任配置**设置和所有受大众信任的 CA 验证的证书。
      - **无其他根证书**：仅信任通过**信任配置**设置验证的证书。

11. 点击**添加网关**。

### gcloud

1. **创建连接性模板配置文件**：

   创建一个名为 `agw-connectivity-template.yaml` 的 YAML 文件：

   ```yaml
   name: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/CONNECTIVITY_TEMPLATE_NAME
   accessPath: AGENT_TO_ANYWHERE
   deploymentModel: CENTRALIZED
   egressNetworkConfig:
     networkAttachment: projects/NETWORK_ATTACHMENT_PROJECT_NUMBER/regions/NETWORK_ATTACHMENT_REGION/networkAttachments/NETWORK_ATTACHMENT_NAME
     dnsPeeringConfig:
       domains:
         - DOMAIN_NAME
       targetNetwork: projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME
     vpcEgress: VPC_EGRESS_MODE
     tlsConfig:
       trustConfig: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/trustConfigs/TRUST_CONFIG_NAME
       additionalRoots: ADDITIONAL_ROOTS_OPTION
   ```

   替换以下内容：

  - `AGENT_GATEWAY_PROJECT_NUMBER`：您在其中预配 Agent Gateway 的 Google Cloud 项目的项目编号。如需检索项目编号，请运行：`gcloud projects describe PROJECT_ID --format="value(projectNumber)"`。
  - `LOCATION`：连接模板的区域（例如 `europe-west1`）。
  - `CONNECTIVITY_TEMPLATE_NAME`：连接模板资源的名称。
  - `accessPath`：连接模板的[受管控访问路径](set-up-agent-gateway.md#choose-mode)。设置为 `AGENT_TO_ANYWHERE`（仅出站网关支持连接模板）。
  - `deploymentModel`：网关的部署模型。设置为 `CENTRALIZED`。
  - `networkAttachment`：Private Service Connect 网络连接的完整资源 URI：

    > **注意：**在连接模板和 Agent Gateway 上配置 `networkAttachment` 字段后，该字段便不可变。您无法通过切换到其他连接模板来更改现有网关的网络连接。

    - `NETWORK_ATTACHMENT_PROJECT_NUMBER`：您在其中创建了网络连接的项目的项目编号。如果您在共享 VPC 服务项目中预配 Agent Gateway，并在共享 VPC 宿主项目中创建网络连接，则此项目可能与 Agent Gateway 项目相同，也可能不同。
    - `NETWORK_ATTACHMENT_REGION`：包含网络连接的区域。
    - `NETWORK_ATTACHMENT_NAME`：网络连接名称。

  - `DOMAIN_NAME`：（可选）一个或多个用于 DNS 对等互连的域名后缀（例如 `corp.internal.`、`googleapis.com.` 或 `.`）。为您要对等互连的每个域名后缀在 `domains` 下添加一个列表项。每个值都必须以英文句点 (`.`) 结尾，并且具有为目标网络授权的相应专用 Cloud DNS 托管区域。

    如需有关如何配置 `domains` 字段的其他指导，请参阅 [DNS 对等互连网域模式](../../index.md#dns-peering-domain-patterns)。
  - `targetNetwork`：（可选）用于 DNS 对等互连的目标 VPC 网络的完整资源 URI。根据您的部署拓扑，这可以是包含网络连接子网的 VPC 网络，也可以是单独的 DNS hub 项目中的 VPC 网络：

    - `TARGET_VPC_PROJECT_ID`：拥有目标 VPC 网络的项目的项目 ID：`AGENT_GATEWAY_PROJECT_ID`（对于独立部署）、`HOST_PROJECT_ID`（对于共享 VPC 宿主网络）或 `DNS_HUB_PROJECT_ID`（对于单独的 DNS 中心网络）。请始终使用项目 ID 而不是项目编号来指定 `targetNetwork`。
    - `TARGET_VPC_NETWORK_NAME`：目标 VPC 网络的名称。

  - `VPC_EGRESS_MODE`：设置[出站流量路由模式](../../index.md#how-it-works)。设置为 `PRIVATE_RANGES_ONLY` 或 `ALL_TRAFFIC`。
  - `tlsConfig`：（可选）通过 HTTPS 连接到专用端点时用于服务器证书验证的 TLS 配置：

    > **注意：**`trustConfig` 字段在连接模板上配置后便不可变，并且当连接模板附加到网关时，Agent Gateway 不会自动获取对 `tlsConfig` 的就地更改（例如更新 `additionalRoots`）。如需更新 TLS 设置，请参阅[更新 VPC 出站流量设置](../../index.md#updating-egress-settings)。

    - `TRUST_CONFIG_NAME`：包含您的私有 CA 证书或信任锚点的 Certificate Manager `TrustConfig` 资源的名称。
    - `ADDITIONAL_ROOTS_OPTION`：指定除了自定义信任配置之外，是否还信任公开受信任的 CA 根：
    - 设置为 `PUBLICLY_TRUSTED_ROOTS`（默认）以信任由 `trustConfig` 参数验证的证书和所有受大众信任的 CA。如果您的智能体还连接到Google Cloud API (`*.googleapis.com`) 或其他公共 HTTPS 端点，则必须将 `additionalRoots` 设置为 `PUBLICLY_TRUSTED_ROOTS`；如果不进行此设置，Agent Gateway 将不会信任 `googleapis.com` 的 Google 签名证书。
    - 设置为 `NO_ADDITIONAL_ROOTS`，以便仅信任由 `trustConfig` 参数验证的证书。

2. **创建连接性模板**：

   运行以下命令以创建连接模板：

   ```
   gcloud network-services agent-connectivity-templates import CONNECTIVITY_TEMPLATE_NAME \
       --source="agw-connectivity-template.yaml" \
       --location=LOCATION
   ```

   替换以下内容：

  - `CONNECTIVITY_TEMPLATE_NAME`：连接模板资源的名称。
  - `LOCATION`：要在其中创建连接模板资源的位置。例如 `europe-west1`。

3. **定义 Agent Gateway 资源**：

   通过创建引用连接模板的网关 YAML 配置文件（例如 `my-agent-gateway-vpc-egress.yaml`），以 `AGENT_TO_ANYWHERE` 模式定义新的 Agent Gateway 资源：

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   agentConnectivityTemplate: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/CONNECTIVITY_TEMPLATE_NAME
   registries:
     - AGENT_REGISTRY_PATH
   ```

   替换以下内容：

  - `AGENT_GATEWAY_NAME`：Agent Gateway 资源的名称。
  - `AGENT_GATEWAY_PROJECT_NUMBER`：您在其中预配 Agent Gateway 和连接模板的 Google Cloud 项目的项目编号。对于共享 VPC 部署，此项目可以是服务项目，也可以是宿主项目。如需检索项目编号，请运行：`gcloud projects describe PROJECT_ID --format="value(projectNumber)"`。
  - `LOCATION`：连接模板的位置（例如 `europe-west1`）。
  - `CONNECTIVITY_TEMPLATE_NAME`：连接模板资源的名称。

    - `AGENT_REGISTRY_PATH`：与网关位于同一项目和区域的区域级 Agent Registry 实例的路径，格式为 `//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION`。如需获取指导，请参阅[规划 Agent Gateway 部署](set-up-agent-gateway.md#plan-agw)。

4. **导入并部署 Agent Gateway**：

   运行以下命令，根据 YAML 规范创建 Agent Gateway 资源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
       --source="my-agent-gateway-vpc-egress.yaml" \
       --location=LOCATION
   ```

   将 `LOCATION` 替换为您要在其中创建 Agent Gateway 资源的位置。例如 `europe-west1`。

## 架构和网络注意事项

本部分提供了通过 VPC 连接部署 Agent Gateway 的架构指南和高级网络模式。

### 更新 VPC 出站流量设置

连接模板在被 Agent Gateway 引用时无法就地修改，并且 Agent Gateway 不会自动应用对所附加连接模板所做的更改：

- **更新 DNS 对等互连、VPC 出站流量模式或 TLS 设置 (`tlsConfig`)**：在连接模板上，`tlsConfig.trustConfig` 字段一经配置便不可变，并且附加的 Agent Gateway 不会获取对 `tlsConfig` 的就地更新（例如添加或更改 `additionalRoots`）。如需更新现有网关上的 DNS 对等互连配置（包括将 `targetNetwork` 切换到其他 VPC 网络或项目）、VPC 出站流量模式或 `tlsConfig` 设置，请创建一个新的连接模板，该模板引用*同一* `networkAttachment` 并包含更新后的设置，然后运行 `gcloud network-services agent-gateways import`，将 Agent Gateway 指向新模板。此更新会就地完成，而无需重新创建网关或重新部署连接的代理。
- **更改网络连接**：`networkAttachment` 在连接模板和 Agent Gateway 上配置后，本身是不可变的。如需切换到其他网络连接，您必须创建新的连接模板和新的 Agent Gateway。

### 共享 VPC 部署拓扑

在[共享 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn) 架构中，您可以在服务项目或宿主项目中预配 Agent Gateway。在服务项目中预配 Agent Gateway 时，您可以在服务项目（推荐）或宿主项目中创建网络连接：

- **推荐：服务项目中的网络连接**：

  1. 在宿主项目中[创建子网](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks?hl=zh-cn#add-subnets)。
  2. 在服务项目中[创建网络连接](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments?hl=zh-cn#create-network-attachments)，并引用宿主项目的子网。

- **宿主项目中的网络连接**：

  1. 在宿主项目中[创建子网](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks?hl=zh-cn#add-subnets)。
  2. 在宿主项目中[创建网络连接](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments?hl=zh-cn#create-network-attachments)。

### VPC Service Controls 合规性

如需为智能体通信强制执行 VPC Service Controls 边界，请确保满足以下条件：

- 在连接模板中将 `vpcEgress` 设置为 `ALL_TRAFFIC`。
- 将 Google API 请求定向到 `restricted.googleapis.com` IP 范围 (`199.36.153.4/30`) 或 Google API 的内部 Private Service Connect 端点。
- 为 `googleapis.com` 配置 DNS 解析。在 VPC 网络中创建一个专用 Cloud DNS 区域，将 `*.googleapis.com` 映射到 `restricted.googleapis.com`，并在连接模板的 `domains` 字段中添加 `googleapis.com.`。

  如需详细了解 DNS 配置，请参阅专用 Google 访问通道文档中的[为 googleapis.com 配置 DNS](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn#dns-config-google-apis)。
- 对于共享 VPC 和跨项目 DNS 中心辐射型部署，出站流量和 DNS 解析路径中的每个项目（包括拥有网络连接子网的项目、拥有 `targetNetwork` 的项目，以及托管跨项目或对等互连专用 Cloud DNS 区域的任何单独项目）都必须与您部署 Agent Gateway 的项目位于同一服务边界内。即使您在共享 VPC 服务项目中创建网络连接，也同样适用，因为子网和 VPC 网络仍属于宿主项目。

### DNS 对等互连网域格式

本部分介绍了网域解析模式以及用于在连接模板中配置 `domains` 字段的选项。

**域名配置**：根据以下注意事项，在连接模板中配置 `domains` 字段：

- **专用内部网域**：如需解析 VPC 网络中托管的专用内部服务（例如 `service.corp.internal`），请指定内部网域后缀（例如 `corp.internal.`）。必须为目标 VPC 网络授权匹配的专用 Cloud DNS 托管可用区（完全匹配或父级后缀），或者该可用区必须在目标 VPC 网络的一个 DNS 对等互连跃点内可访问。
- **水平分割 DNS（具有 RFC 1918 IP 的公共网域）**：如果您使用公共 DNS 区域托管指向内部专用 IP 的记录（例如 `mcp.example.com` 解析为 Certificate Manager 公共证书的 RFC 1918 地址），则网关会自动使用公共递归 DNS 解析这些记录，而无需 DNS 对等互连。
- **Google Cloud 具有 VPC Service Controls 的 API**：当 `ALL_TRAFFIC` 配置为强制执行 VPC Service Controls 时，Google API 请求必须解析为 `restricted.googleapis.com` IP 范围 (`199.36.153.4/30`) 或内部 PSC 端点。在 VPC 网络中创建一个专用 Cloud DNS 区域，将 `*.googleapis.com` 映射到 `restricted.googleapis.com`，并在连接模板的 `domains` 字段中添加 `googleapis.com.`。
- **多域名解析模式**：如果您的部署需要解析多个私有域名后缀，请选择以下模式之一：

  - **对等互连多个单独的网域**：在 `dnsPeeringConfig` 的 `domains` 字段中指定网域后缀列表（例如 `corp.internal.`、`prod.internal.` 和 `googleapis.com.`）。列表中的每个网域都必须以英文句点 (`.`) 结尾，并且具有已获得目标 VPC 网络授权或与目标 VPC 网络对等互连的匹配专用 Cloud DNS 代管式区域。
  - **合并的父级域名后缀（推荐）**：将内部服务合并到共享的父级域名后缀（例如 `*.internal.` 或 `*.corp.internal.`）下，并将该父级域名包含在 `domains` 列表中。
  - **与转发或对等互连区域进行包罗万象的根对等互连**：在连接模板的 `domains` 字段中添加 `"."`，并在目标 VPC 网络 (`targetNetwork`) 中配置以下根 (`.`) 区域之一：

    > **注意：**请避免为根域名 (`.`) 配置*权威*私有可用区。权威根可用区仅解析其中定义的记录，并为所有其他网域返回 `NXDOMAIN`，这可能会导致外部 SaaS 端点和 Google Cloud API 无法解析。

    - 指向一个上游递归解析器（例如 `8.8.8.8` 或内部企业解析器）的 Cloud DNS **专用转发区域**，其中目标 VPC 网络中更具体的专用区域会首先通过最长后缀匹配进行匹配。
    - 中央 DNS 中心网络中的 Cloud DNS **对等互连区域**（请参阅[设置 DNS 对等互连](../../index.md#set-up-dns-peering)），该区域以解析内部专用区域和公共名称的第三个 VPC 网络为目标。

### 跨项目 DNS 区域和对等互连要求

连接模板的 `dnsPeeringConfig` 设置支持跨 VPC 网络和 Cloud DNS 区域项目的跨项目 DNS 拓扑：

- **跨项目 `targetNetwork`（与 `networkAttachment` 分离）**：当 `targetNetwork` 与 Agent Gateway 位于不同的项目中（例如共享 VPC 宿主项目或中央 DNS 中心项目）时，Agent Gateway 会使用 Agent Gateway 服务代理验证目标网络及其区域。按照[共享 VPC 或跨项目部署](../../index.md#shared-vpc-permissions)中的说明，在 `targetNetwork` 项目中授予所需的服务代理角色。
- **跨项目 DNS 区域绑定**：为 `targetNetwork` 授权的专用 Cloud DNS 托管区域可以位于拥有 `targetNetwork` 的项目中，也可以位于使用[跨项目绑定](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding?hl=zh-cn)的单独 DNS 项目中。

  如果专用区域位于 Agent Gateway 不会检查的单独项目中，例如单独的跨项目 DNS 绑定项目，或 Agent Gateway 服务代理缺少 `roles/dns.reader` 角色的第二跃点对等互连项目，Agent Gateway 会跳过区域验证并允许配置。请确保在 `domains` 中正确指定后缀，因为在模板创建期间不会捕获这些项目中可用区的域名拼写错误，并且在运行时会失败并显示 `NXDOMAIN`。
- **支持的可用区类型和两跃点对等互连限制**：在 `domains` 中配置的每个网域都可以通过以下任一托管可用区类型在 `targetNetwork` 中解析：

  - **权威专用区域**：解析直接在区域中定义的记录。
  - **转发区域**：将查询转发到配置的专用转发目标或上游解析器。
  - **Cloud DNS 对等互连区域（第二个对等互连跃点）**：Cloud DNS 最多遵循[两个对等互连跃点](https://docs.cloud.google.com/dns/docs/zones/zones-overview?hl=zh-cn#dns_peering_limitations_and_key_points)，而 Agent Gateway 到 `targetNetwork` 的代管式对等互连区域使用第一个跃点。如果 `targetNetwork` 与以第三个 VPC 网络为目标的 Cloud DNS 对等互连区域（跃点 2）匹配，则该目标网络必须使用**权威专用区域**或**转发区域**回答查询。通过另一个对等互连区域将查询转发到第四个网络（第三个对等互连跃点）或形成对等互连循环会导致验证失败（或在运行时无法解析）。

如果您的工作负载 spoke 网络与中央 DNS 中心对等互连，而该中心又与第三个项目对等互连，请将 `targetNetwork` 直接指向 DNS 中心网络，以保持在两个对等互连跃点内。如需了解设置步骤，请参阅[设置 DNS 对等互连](../../index.md#set-up-dns-peering)。

### 使用 Google 群组扩缩 Agent Runtime 服务项目

如果您将多个 Agent Runtime 服务项目连接到 Agent Gateway 宿主项目，并单独向每个服务代理授予跨项目访问权限，则每次添加项目时都必须更新宿主项目的 IAM 政策。在大规模部署中，您还可能会在添加角色绑定时达到 [IAM 政策限制](https://docs.cloud.google.com/iam/quotas?hl=zh-cn#limits)。

为避免针对每个新服务项目更新宿主项目的 IAM 政策，您可以通过单个 Google 安全群组管理访问权限：

1. **创建安全群组**：[在 Google 管理控制台中](https://docs.cloud.google.com/identity/docs/how-to/update-group-to-security-group?hl=zh-cn)或通过运行 [`gcloud identity groups create`](https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/create?hl=zh-cn) 命令[创建安全群组](https://knowledge.workspace.google.com/admin/groups/control-access-to-sensitive-data-with-security-groups?hl=zh-cn)。

   > **注意**：如需将[服务代理](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#service-agents)添加到 Google 群组，您必须为该群组开启[外部成员](https://support.google.com/a/answer/167097?hl=zh-cn#zippy=,can-external-users-participate-in-groups)选项。
2. **向该群组授予对 Agent Gateway 宿主项目的访问权限**：将该群组绑定到 `AGENT_GATEWAY_PROJECT_ID` 上的 Network Services Viewer 角色 (`roles/networkservices.viewer`)：

   ```
   gcloud projects add-iam-policy-binding AGENT_GATEWAY_PROJECT_ID \
       --member="group:GROUP_EMAIL" \
       --role="roles/networkservices.viewer"
   ```

   替换以下内容：

  - `AGENT_GATEWAY_PROJECT_ID`：Agent Gateway 宿主项目的项目 ID。
  - `GROUP_EMAIL`：安全群组的邮箱（例如 `agw-cross-project-runtime@example.com`）。

3. **将每个服务项目的 Agent Runtime 服务代理添加到群组**：对于每个 Agent Runtime 服务项目，请运行 [`gcloud identity groups memberships add`](https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/memberships/add?hl=zh-cn) 命令，将其服务代理添加到安全群组，如下所示：

   ```
   gcloud identity groups memberships add \
       --group-email="GROUP_EMAIL" \
       --member-email="service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com"
   ```

   将 `AGENT_RUNTIME_PROJECT_NUMBER` 替换为 Agent Runtime 服务项目的项目编号。

## 后续步骤

        指南

### [通过 Agent Gateway 路由 Agent Runtime 流量](../../scale/runtime/agent-gateway-runtime-deploy.md)

了解如何通过 Agent Gateway 路由 Agent Runtime 流量，以实现安全且受管控的连接。

        Codelab

### [Codelab：使用 Agent Platform 治理智能体工作负载](https://codelabs.developers.google.com/cloudnet-agent-gateway?hl=zh-cn)

了解如何在 Gemini Enterprise Agent Platform 上使用 Agent Gateway 治理智能体工作负载。

        Codelab

### [Codelab：从 Agent Runtime 到 VPC 网络的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc?hl=zh-cn)

了解如何针对访问 VPC 网络中目标位置的 AI 智能体进行 Agent Gateway 出站流量治理。

        指南

### [为 Agent Gateway 委托授权](delegate-authorization.md)

了解如何将 Agent Gateway 的授权委托给 IAP、Model Armor 或您自己的自定义授权服务。

        指南

### [管理 Agent Gateway](manage-agent-gateways.md)

了解如何查看、更新、解除关联和删除 Agent Gateway 资源。

        指南

### [监控 Agent Gateway](monitor-agent-gateway.md)

了解如何监控 Agent Gateway。

        指南

### [通过 Agent Gateway 路由 Gemini Enterprise 流量](agent-gateway-ge-deploy.md)

了解如何通过 Agent Gateway 路由 Gemini Enterprise 流量。
