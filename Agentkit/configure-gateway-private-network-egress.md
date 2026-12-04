专属网关需要通过私网访问后端服务时（例如 MCP 服务使用私网域名后端、模型服务通过私网 Base URL 访问模型供应商），需要依次完成配置网关私网出口。本文为您介绍完整的私网出口配置流程。

> **注意**

> 本文配置仅适用于 **2026年11月06日（包含）**之后创建的专属网关实例。在此之前已创建的网关实例的出站访问配置方式，请参见 [配置火山引擎私网出口](https://docs.volcengine.com/docs/agentkit/configure-volcengine-private-network-outlet)。

## 功能简介

网关实例的出站访问分为**公网出口**和**私网出口**：

* **公网出口**：由系统在创建网关实例时自动创建，暂不支持修改。

* **私网出口**：由您在 [空间网络服务（SpaceNetwork）](https://docs.volcengine.com/docs/space-network/what-is-space-network) 中创建后，再关联到网关实例，每个网关实例仅支持关联一个空间网络服务。AgentKit 控制台升级后新建的网关实例，系统会自动创建新的 SpaceNetwork，后续该账号下所有新增网关实例均在该空间网络服务中。

   > **注意**

   > 只有资源（MCP 服务、模型服务）关联的网关实例配置了私网出口，平台才能通过私网访问对应的后端服务。

   ## 出口路径说明

网关私网出口只作用于**网关实例访问后端服务**的出站流量。由平台托管运行或由自身网络配置承载的资源，其自身出向访问不经过网关私网出口，不需要按本文配置。

|**是否经过网关私网出口** |**场景或资源** |**实际出口路径** |
|---|---|---|
|经过 |**MCP 网关后端**：通过**导入 MCP 服务**或 **HTTP 转 MCP** 接入的私网固定域名等私网后端。 |Agent → MCP 网关 → 网关私网出口 → 后端服务 |
||**模型网关后端**：网络类型为**私网**的供应商 Base URL。 |Agent → 模型网关 → 网关私网出口 → 模型供应商 |
|不经过 |通过**部署 MCP 服务**方式创建的 MCP 服务。 |由平台托管运行。<br><br>服务自身出向访问（如拉取依赖、调用外部 API）使用运行环境所在 VPC 的公网出口，或开启共享公网访问时使用平台公网出口。 |
||智能体运行时（Runtime）的自身出向访问。 |* Runtime 在自身网络配置的 VPC 内运行，出向访问使用该 VPC 的网络出口，或开启共享公网访问时使用平台公网出口。<br><br>* 通过 MCP Client 调用 MCP 工具时，先进入 MCP 网关，再由网关出站访问 MCP 后端。 |
||沙箱 |Agent 通过 SDK/API 直连沙箱，沙箱网络访问由沙箱自身的网络配置决定，不在网关出站链路内。 |

## 前提条件

* **已创建网关实例**，操作详见 [创建专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)。

* **已规划后端服务所在的网络**。明确后端服务所在地域、VPC、子网及可用区。**私网出口与关联网关实例、后端资源需在同一地域内，不支持跨地域**。

* **已创建用于私网出口的私有网络和子网资源**。配置私网访问请确保已开通火山引擎私有网络并准备可用的私有网络和子网资源，详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/6401/69467)、[创建子网](https://www.volcengine.com/docs/6401/67823)。

* **已按需完成端口放通与 DNS 解析准备**。

   * **业务端口**：已放通网关待关联空间网络服务的私网出口 VPC 到后端服务之间的网络访问（安全组、网络 ACL、主机防火墙等）。例如：后端服务部署在腾讯云，在开始配置前需要先完成火山 VPC 与腾讯云 VPC 的私网打通。网络打通操作详细配置可参考：[中转路由器 TR - 搭建云上 VPC 网络与云下 IDC 的独立互通](https://docs.volcengine.com/docs/6979/1127486?lang=zh)、[专线连接-最佳实践](https://docs.volcengine.com/docs/6407/1328785?lang=zh)。

   * **DNS 解析**：根据后端域名的解析方式选择对应准备方式。若后端直接使用私网 IP 访问，不涉及 DNS 解析，无需执行本项。

      * **方式一：在 PrivateZone 中直接配置解析记录。** 在私网出口关联 VPC 的私网解析 PrivateZone 中为域名添加解析记录并关联生效范围。该方式不涉及 DNS 入站 Endpoint，也无需额外放通 53 端口。相关配置请参考 [在 PrivateZone 添加解析记录](https://docs.volcengine.com/docs/traffic-route-dns-suite/create-a-dns-record)。

      * **方式二：将 DNS 查询转发到云厂商 Private DNS 入站 Endpoint**：后端域名由第三方云或自建 IDC 的 DNS 系统解析时，需要在云厂商侧创建 Private DNS 入站 Endpoint，并在 DNS 服务侧放通 **UDP 53 和 TCP 53**（如使用自定义 DNS 端口，以实际端口为准）。

         * **腾讯云**：如果业务 Server 或 DNS 部署在腾讯云，需要创建腾讯云 Private DNS 入站 Endpoint，在腾讯云 Private DNS 的“内网解析 / 服务地址”中新建入站终端节点，选择已与火山 VPC 互通的腾讯云 VPC，并记录入站服务 IP 地址。DNS 端口按标准使用 53，建议同时放通 UDP 53 和 TCP 53。相关配置可参考腾讯云官方文档 [Private DNS 服务地址](https://cloud.tencent.com/document/product/1338/123753)。

         * **阿里云**：如果业务 Server 或 DNS 部署在阿里云，配置思路和腾讯云相同：创建 PrivateZone 入站终端节点，记录入站流量服务 IP，并确保安全组放通 53 端口。相关配置可参考阿里云官网文档 [阿里云入站终端节点](https://help.aliyun.com/zh/dns/pvtz-inbound-endpoint)。

## 步骤一：在空间网络服务控制台创建私网出口

私网出口是网关访问私网后端的网络通道。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 网关总览”，在专属网关页签下，单击目标网关名称。

3. 在“配置信息”页签下“网络配置 \> 出站访问”区域，单击当前网关关联的空间网络服务名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8a3f187ea3877c09ee683e1fe01266e5.png)

4. 在空间网络控制台目标空间网络下，单击“新增空间出口”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1619d0baffc55e497128b4dd87686d28.png)

5. 参考下表，配置空间出口信息，完成后单击“确定”按钮。

   |配置项  |说明  |示例值 |
   |---|---|---|
   |**基本信息** |||
   |空间出口名称 |请输入空间出口名称，创建成功后空间出口名称不支持修改，建议设置为带有业务特性、易识别的名称。 |mcp\-standard\-egress |
   |空间出口类型 |选择空间出口的类型，此处配置为**私网出口**。 |私网出口 |
   |私网出口类型 |无需配置，固定为**资源级私网出口**。 |资源级私网出口 |
   |**网络配置** |||
   |所属项目 |选择为私网出口提供私网环境的 VPC 所属的项目。选定项目后，则只能选择该项目中的 VPC、子网、安全组。 |default |
   |私有网络 VPC  |选择专属网关的私网出口所在的 VPC。<br><br>> **注意**<br><br><br>> **请务必确保此 VPC 与后端资源所在 VPC/本地 IDC 之间的网络已通**。例如：MCP 服务后端资源部署在腾讯云 VPC 上，必须确保此 VPC 与腾讯云 VPC 之间网络已打通。<br> |vpc\-mcp\-standard\-egress (vpc\-iih7fjklewjf\*\*\*\*) |
   |可用区及子网  |选择私网出口所属的 2 个可用区及子网。<br><br><br>* 子网用于为私网出口分配私网 IP 地址。<br><br>* 私网出口将占用每个子网中的 **6** 个私网 IP 地址，以保障访问性能。 |可用区A，subnet01<br><br>可用区B，subnet02 |
   |安全组  | 选择私网出口关联的安全组，以提升出口访问的安全性，**一旦配置，不支持修改**。<br><br><br>* 每个私网出口最多可同时配置 **4** 个安全。<br><br>* 私网出口仅承载从专属网关主动发起的出向流量。<br><br>   > **注意**<br>   <br><br>   > **此安全组的入向规则必须放通 UDP 53 端口**，不放通会导致私网域名解析失败。<br>   <br><br>* 私网出口分别部署在两个可用区时，两个可用区共用指定的安全组。 |Default (sg\-iihofjebwnsnkklsjdggn\*\*\*\*) |

6. 等待大约 2 分钟，刷新页面，确保新创建的空间出口状态为 **运行中**。

## 步骤二：配置网关私网出口

1. 返回 AgentKit 控制台，在目标网关“配置信息”页签下“网络配置 \> 出站访问”区域，单击私网出口后的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5bdda928494e274386affe759f5bc919.png)

2. 选择新创建的空间出口作为私网出口，单击“确认”按钮，完成配置。

   > **说明**

   > 仅可选择在空间网络服务创建的 Resource 类型出口，其他出口类型暂不支持接入网关。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c15fc9154d92141de866b9989b762615.png)

3. （可选）网关的私网出口配置完成后，可根据需要修改或删除。

   > **注意**

   > 当网关实例内存在如下类型私网后端资源时，不支持修改、解绑网关实例的私网出口，如需调整，请先删除或修改上述关联资源。

   * > **模型网关**：私网类型的供应商 Base URL。

   * > **MCP 网关**：私网域名类型后端的 MCP 服务。

   ## 步骤三：在出口 VPC 内配置私网域名解析

如果后端服务通过**私网域名**访问（而非直接使用私网 IP），还需确保该域名能通过私网出口关联的 VPC 被正确解析。配置原则如下表所示：

|场景 |是否需要配置 DNS |配置方式 |
|---|---|---|
|火山引擎云产品直接提供的私网域名 |通常无需额外配置 |云产品私网域名通常已在火山侧私有 DNS 中可解析，直接使用即可。 |
|后端部署在火山引擎 VPC 内，使用自定义私网域名（如 `api.internal.example.com`） |需要配置 |在私网解析 PrivateZone 控制台创建私有域名并添加解析记录，并将域名生效范围关联到**私网出口关联的 VPC**。详细操作请参见 [添加私有域名](https://docs.volcengine.com/docs/traffic-route-dns-suite/add-a-domain-2)、[添加解析记录](https://docs.volcengine.com/docs/traffic-route-dns-suite/create-a-dns-record)。 |
|后端部署在第三方云或自建 IDC，域名需由对方 DNS 系统解析 |需要配置 DNS 转发 |先完成火山 VPC 与对端网络的专线/TR/CEN 互通，再配置 DNS 转发。详细操作请参见 [MCP 服务通过私网域名方式接入网关实例](https://docs.volcengine.com/docs/agentkit/mcp-service-connects-to-gateway-instance-via-private-domain-name) |

> **注意**

* > PrivateZone 的域名生效范围必须关联到**私网出口关联的 VPC**，否则即使解析记录正确，该 VPC 内也无法解析域名。

* > 后端服务器只需放通来自私网出口 VPC 的业务访问端口，**无需放通 DNS 53 端口**。

* > 仅当采用 DNS 转发方式（将查询转发到客户自建 DNS 服务器或云厂商 Private DNS 入站 Endpoint）时，才需要在 **DNS 服务侧**放通 UDP/TCP 53 端口；在 PrivateZone 中直接配置解析记录时不涉及入站 Endpoint，也无需额外放通 53 端口。

**配置示例**

假如后端服务部署在第三方云上（腾讯云），需要把腾讯云 Private DNS 入站 Endpoint 的 IP 地址和端口传入。

> **说明**

> 建议按私网域名后缀维度配置，例如客户后端是 `mcp-api.service.internal.example.com`，则解析范围应覆盖 `service.internal.example.com`或实际私有域的**根域**。

|**配置项** |**推荐填写** |**校验方式** |
|---|---|---|
|DNS Server IP |腾讯云入站 Endpoint 的入站服务 IP，如果存在多个 IP，需全部填写。 |从火山 VPC 子网到该 IP 的 53 端口可达。 |
|DNS Server Port |53<br><br>> **说明**<br><br><br>> 如果云厂商页面展示了自定义端口，以页面实际端口为准。<br> |安全组和 ACL 同时放通 UDP/TCP 53。 |
|Domain |实际待转发的私网域名，避免把全部 DNS 请求都转发到腾讯云。<br><br>此处应该与在 AgentKit 中 MCP 服务填写的后端服务“固定域名”保持一致。此信息可在 MCP 服务基本信息中获取。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_42d88da8d94c1078290cb1723d2f6b03.png) |解析该域名返回腾讯云私网 IP 地址。 |

## 步骤四：连通性验证

建议在正式配置业务资源前，先在私网出口关联的 VPC 内选择一台可登录的云服务器完成以下验证：

1. **解析验证**：执行 `nslookup <后端域名>` 或 `dig <后端域名>`，确认域名可解析到预期的私网 IP。

2. **端口验证**：测试后端业务端口（如 443、8080）是否可访问，例如 `telnet <后端域名> <端口>` 或 `nc -vz <后端域名> <端口>`。仅解析成功不代表链路可达。

3. **业务验证**：在 AgentKit 控制台完成 MCP 服务/智能体/模型供应商配置后，使用控制台调试功能或发起实际调用，确认请求可正常到达后端并返回结果。

## 常见问题

**私网出口关联后为什么仍然访问不通后端？**

请按链路顺序排查：

1. 私网出口的 VPC 与后端所在网络是否已通过 VPC 对等、TR/CEN 或专线连通。

2. 后端安全组、网络 ACL、主机防火墙是否放通了来自出口 VPC 的业务端口。

3. 后端域名是否在出口 VPC 内可解析，即 PrivateZone 生效范围是否包含了目标 VPC。

**为什么无法修改或解绑网关的私网出口？**

网关实例内存在私网后端资源（私网域名 MCP 后端、私网 Base URL 供应商）时，不支持修改或解绑私网出口。如有需要请先删除或修改这些关联资源。

**公网出口是否需要配置？**

不需要。所有网关实例的公网出口均由系统在创建网关实例时自动创建并关联，且不支持修改。
