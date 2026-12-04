本文为您介绍如何通过**导入 MCP 服务**方式和**HTTP 转 MCP 服务**方式，在 AgentKit 控制台创建 MCP 服务。

## 前提条件

* 已详细了解创建 MCP 服务的前置操作，详见 [前置操作](https://docs.volcengine.com/docs/agentkit/create-pre-action?lang=zh)。

* 使用**导入 MCP 服务**方式，需提前完成如下配置。

   * 准备已有服务的接入信息，确认可通过固定域名/函数服务方式被平台识别接入。

   * 通过已有的后端服务创建 MCP 服务前，请先完成对应后端服务的创建。

      * **函数服务**：已创建函数实例，操作详情参见 [函数创建方式选型](https://www.volcengine.com/docs/vefaas/function-creation-option-selection)。

* 使用 **HTTP 转 MCP 服务**方式，需提前完成如下配置。

   * 提前准备对应的 API 文件及后端服务地址，缺少则无法完成转换和接入。

   * 当前仅支持 Swagger 2.0 与 OpenAPI 3.0 格式的 API 描述文件。若后端仅有非规范化的接口文档（例如 Word / Wiki 描述），需要先整理为 OpenAPI 3.0 规范文件后再接入。API 文件的编写规范参见 [MCP 服务 API 文件规范与示例](https://docs.volcengine.com/docs/agentkit/mcp-service-api-file-specifications-and-examples)。

* 在专属网关模式下使用**导入 MCP 服务**或 **HTTP 转 MCP 服务**方式，并且后端服务为私网访问固定域名的场景，请提前完成网络打通。

   * **打通专属网关与后端服务间网络**。详细配置可参考：[中转路由器 TR - 搭建云上 VPC 网络与云下 IDC 的独立互通](https://docs.volcengine.com/docs/transit-router/buildindependentinteroperabilitybetweencloud-based-vpc-network-and-cloud-based?lang=zh)、[专线连接-最佳实践](https://docs.volcengine.com/docs/direct-connect/best-practice-overview?lang=zh)。

   * **放通业务端口，以及 DNS 所需的 UDP/TCP 53**（如使用自定义 DNS 端口，以实际端口为准）。以后端服务部署在第三方云服务为例，需要创建Private DNS 入站 Endpoint，在第三方云的 Private DNS “内网解析 / 服务地址”中新建入站终端节点，选择已与火山 VPC 互通的第三方 VPC，并记录入站服务 IP 地址。DNS 端口按标准使用 53，建议同时放通 UDP 53 和 TCP 53。

      * 腾讯云：相关配置可参考腾讯云官方文档 [Private DNS 服务地址](https://cloud.tencent.com/document/product/1338/123753)。

      * 阿里云：相关配置可参考阿里云官网文档 [阿里云入站终端节点](https://help.aliyun.com/zh/dns/pvtz-inbound-endpoint)。

## 导入 MCP 服务

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_19debdf830ce197ba0de75456fe1e663.png)

3. 单击“创建 MCP 服务”按钮，在创建页面参照下表完成参数配置，配置完成后单击“创建”按钮，完成操作。

   |参数 |说明 |
   |---|---|
   |**基本信息** ||
   |名称 |配置 MCP 服务的名称，MCP 服务创建成功后不支持修改名称。 |
   |所属网关 |选择 MCP 服务所属的网关类型。<br><br><br>* **专属网关**（推荐）：MCP 服务运行在您独立创建的网关实例上，资源专属不共享，可提供稳定的容量保障，适用于对可靠性要求较高的生产环境。<br><br>* **共享模式**：MCP 服务运行在平台统一提供的共享网关资源上，无需创建网关实例。共享模式下存在 QPS 等限流限制，适用于功能验证（POC）或低流量测试场景，不建议用于生产环境。<br><br><br>> **注意**<br><br><br>> MCP 服务创建后，所属网关不可更换，请根据实际业务场景谨慎选择。<br> |
   |网关实例 |**MCP 服务所属的网关类型为“专属网关”时需配置此参数**。指定MCP 服务关联的**网关实例**，如果没有可用网关实例，单击下拉框中“去创建”按钮创建，操作详见 [创建网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)。 |
   |接入方式 |选择接入 MCP 服务的方式，此处选择**导入 MCP 服务**。 |
   |协议支持 |选择协议支持类型，当前仅支持 **Streamable HTTP ** 协议。<br><br>Streamable HTTP（流式 HTTP 模式） 是基于标准HTTP协议的双向、可选择流式传输机制，服务器能够边生产请求边发送请求，适合实时、大文件、流式响应场景。 |
   |访问路径 |配置新创建 MCP 服务的访问路径，默认路径为`/mcp`。 |
   |**网络配置** ||
   |网络配置 |当**所属网关**选择**共享模式**时需配置此参数，**专属网关**模式下 MCP 服务使用所关联网关实例的网络访问配置。<br><br>配置 MCP 服务的网络访问方式，即新创建  MCP 服务能被哪种网络访问。<br><br><br>* **公网访问**：默认访问方式。希望被 Trae / Codex 等外部服务访问，选择此方式。<br><br>* **私网访问**：希望被 AgenKit 上的 Agent 访问，不对外提供服务，仅在内部使用，选择此方式。地域下的任意一个 VPC 和子网，每个可用区支持最多选择一个子网。<br><br><br>> **注意**<br><br><br>> 当前 MCP 工具集暂不支持添加仅开启“私网访问”的 MCP 服务，若您要使用**私网访问**的方式从 MCP 工具集中暴露 MCP 服务中的工具，请同时开启公网访问。<br> |
   |**认证信息** ||
   |入站身份认证 |配置 MCP 服务身份认证方式。入站身份认证是构建服务访问的第一道安全屏障，确保只有经过授权的主体才能调用 MCP 服务，避免非法访问、数据泄露和恶意攻击。支持以下配置方式：<br><br><br>* **API Key**：输入名称后，平台会自动创建并绑定对应 API Key，用于服务访问和身份校验，可在服务详情页查看。<br><br>* **OAuth JWT**：使用 OAuth 授权模式完成访问令牌申请和 API 调用，提升安全性，同时简化配置。若无符合要求的用户池和客户端，可单击用户池下拉框下方的“去创建”按钮创建，详见 [创建用户池](https://docs.volcengine.com/docs/agentkit/create-user-pool?lang=zh) 和 [客户端](https://docs.volcengine.com/docs/agentkit/create-client-side?lang=zh)。<br><br><br>> **注意**<br><br><br><br>* > API Key 与 OAuth JWT 为互斥的认证方式，同一 MCP 服务仅可启用其中一种。<br><br><br>* > API Key 模式最多可配置 1 个，OAuth JWT 模式最多可绑定 5 个客户端。<br><br><br>* > 生产环境中所有 MCP 服务必须开启入站认证。未开启入站认证的 MCP 端点等同于把内部业务 API 暴露到公网，可能被未授权访问，带来越权访问与数据泄露风险。<br> |
   |**后端配置** ||
   |服务类型 |配置 MCP 服务对接的后端服务类型。<br><br><br>* **不同网关模式下支持服务类型说明**<br><br>   * 所属网关为**专属网关**：支持**函数服务、** **固定域名。** <br><br>   * 所属网关为**共享模式**：支持**函数服务、** **固定域名。** <br><br>* **后端服务类型说明**<br><br>   * **函数服务**：已有 MCP Server 部署在火山引擎函数服务中。请选择目标 [函数服务 veFaaS](https://www.volcengine.com/docs/vefaas/faas-quick-start)。<br><br>   * **固定域名**：已有 MCP Server 可通过域名直接访问。<br><br>      * **网络类型**：请选择域名的访问方式（仅所属网关为专属网关需配置）。<br><br>         * **公网**：专属网关通过公网访问指定域名。<br><br>         * **私网**：专属网关通过私网路径访问，需提前完成网络互通配置。在私网场景下，默认使用网关实例的入站 VPC 作为私网出口。私网域名访问场景下的详细配置，请参见 [配置私网域名访问](https://docs.volcengine.com/docs/agentkit/configuring-private-network-domain-access)、[MCP 服务通过私网域名方式接入网关实例](https://docs.volcengine.com/docs/agentkit/mcp-service-connects-to-gateway-instance-via-private-domain-name?lang=zh)。<br><br>      * **域名**：后端服务的访问地址，支持 HTTP / HTTPS 协议，需填写完整域名及端口号。私网场景下，域名须在所配置的私有网络内可解析并可访问。<br><br><br>> **注意**<br><br><br><br>* > 后端服务类型为**函数服务**时，必须开启私网访问，且选择的子网可用区为 AZ\-a 或 AZ\-b（即可用区 A、可用区 B），其他可用区暂不支持。<br><br><br>* > 后端服务类型为**私网域名**时，需额外调用网络侧 API 完成相关网络配置，服务才能正常运行。<br><br><br>* > **2026年11月6日（包含）**之后创建的网关：配置详情请参见 [配置网关私网出口](https://docs.volcengine.com/docs/agentkit/configure-gateway-private-network-egress)。<br><br><br>* > **2026年11月6日（不包含）**之前创建的网关：配置详情请参见 [配置网关私网出口（旧版）](https://docs.volcengine.com/docs/agentkit/configure-volcengine-private-network-outlet)。<br> |
   |出站凭证 |配置 MCP 服务的出站授权，允许智能体使用该凭据访问下游资源。<br><br><br>* **凭据类型**：<br><br>   * **API Key**：适用于使用固定密钥进行认证的外部服务。<br><br>   * **OAuth Client（M2M）** ：适用于需要通过 OAuth 2.0 流程进行认证的下游服务。<br><br>      * 当前“入站身份认证”类型为“API Key”时：仅支持“机器对机器 (M2M)”类型的访问凭证。<br><br>      * 当前“入站身份认证”类型为“OAuth JWT”时：同时支持“机器对机器 (M2M)”和“用户委托（USER_FEDERATION）”类型的访问凭证。<br><br>   * **无需凭证**：后端服务不需要单独认证时选择。如果配置为“无需凭证”，系统不会为 MCP 服务访问目标服务的请求注入出站凭据。<br><br>* 若无可用 API Key 或 OAuth Client（M2M），在下拉框中单击“添加”按钮创建，创建凭证的方式和凭证的相关概念参见 [创建凭据](https://www.volcengine.com/docs/agent-identity/create-credentials)。 |
   |**高级配置** ||
   |所属项目 |当**所属网关**选择**共享模式**时需配置此参数，当**所属网关**选择**专属网关**时，MCP 服务所属项目与关联的网关实例一致。<br><br>项目是一组资源的集合，您可以将本次创建的 MCP 服务添加至项目中并按项目维度统一管理，有利于保持资源独立，维护数据安全。有关项目的更多信息请参见 [项目管理](https://www.volcengine.com/docs/agentkit/managing-projects)。<br><br><br>* 默认为 default，一个资源只能归属于一个项目。<br><br>* 选定项目后，创建的 MCP 服务只能被具有该项目权限的用户使用。创建 MCP 服务工具集后，您可以按需 [更改实例所属项目](https://www.volcengine.com/docs/resource-management/project-management)。<br><br>* 若无可用项目，您可单击“新建项目”按钮进行创建，创建完成后，返回本页面即可选择新添加的项目。 |
   |标签 |标签由一个**键\-值**对（Key\-Value）组成，用于标识云资源，可以从不同维度（例如用途、所有者或环境等）对云资源进行分类，便于搜索和聚合。<br><br>单击“+ 添加标签” 按钮，选择已有标签或输入新的标签，为 MCP 服务绑定标签。更多信息，请参见 [标签管理](https://www.volcengine.com/docs/agentkit/tag-management)。<br><br>> **说明**<br><br><br>> 单次操作最多可绑定 20 个标签，单个资源最多可绑定 50 个标签。<br> |

4. 创建成功后，在 MCP 服务列表中可看到新创建的 MCP 服务。

## HTTP 转 MCP 服务

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_19debdf830ce197ba0de75456fe1e663.png)

3. 单击“创建 MCP 服务”按钮，在创建页面参照下表完成参数配置，配置完成后单击“创建”按钮，完成操作。

   |参数 |说明 |
   |---|---|
   |**基本信息** ||
   |名称 |配置 MCP 服务的名称，MCP 服务创建成功后不支持修改名称。 |
   |所属网关 |选择 MCP 服务所属的网关类型。<br><br><br>* **专属网关**（推荐）：MCP 服务运行在您独立创建的网关实例上，资源专属不共享，可提供稳定的容量保障，适用于对可靠性要求较高的生产环境。<br><br>* **共享模式**：MCP 服务运行在平台统一提供的共享网关资源上，无需创建网关实例。共享模式下存在 QPS 等限流限制，适用于功能验证（POC）或低流量测试场景，不建议用于生产环境。<br><br><br>> **注意**<br><br><br>> MCP 服务创建后，所属网关不可更换，请根据实际业务场景谨慎选择。<br> |
   |网关实例 |**MCP 服务所属的网关类型为“专属网关”时需配置此参数**。指定MCP 服务关联的**网关实例**，如果没有可用网关实例，单击下拉框中“去创建”按钮创建，操作详见 [创建网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)。 |
   |接入方式 |选择接入 MCP 服务的方式，此处选择 **HTTP 转 MCP**。 |
   |访问路径 |配置新创建 MCP 服务的访问路径，默认路径为`/mcp`。 |
   |API 信息 |单击上传 Swagger 2.0 和 OpenAPI 3.0 格式的 OpenAPI 文件，最大支持 5 MiB。API 文件的编写规范参见 [MCP 服务 API 文件规范与示例](https://www.volcengine.com/docs/agentkit/mcp-service-api-file-specifications-and-examples)。 |
   |**网络配置** ||
   |网络配置 |当**所属网关**选择**共享模式**时需配置此参数，**专属网关**模式下 MCP 服务使用所关联网关实例的网络访问配置。<br><br>配置 MCP 服务的网络访问方式，即新创建  MCP 服务能被哪种网络访问。<br><br><br>* **公网访问**：默认访问方式。希望被 Trae / Codex 等外部服务访问，选择此方式。<br><br>* **私网访问**：希望被 AgenKit 上的 Agent 访问，不对外提供服务，仅在内部使用，选择此方式。地域下的任意一个 VPC 和子网，每个可用区支持最多选择一个子网。<br><br><br>> **注意**<br><br><br>> 当前 MCP 工具集暂不支持添加仅开启“私网访问”的 MCP 服务，若您要使用**私网访问**的方式从 MCP 工具集中暴露 MCP 服务中的工具，请同时开启公网访问。<br> |
   |**认证信息** ||
   |入站身份认证 |配置 MCP 服务身份认证方式。入站身份认证是构建服务访问的第一道安全屏障，确保只有经过授权的主体才能调用 MCP 服务，避免非法访问、数据泄露和恶意攻击。支持以下配置方式：<br><br><br>* **API Key**：输入名称后，平台会自动创建并绑定对应 API Key，用于服务访问和身份校验，可在服务详情页查看。<br><br>* **OAuth JWT**：使用 OAuth 授权模式完成访问令牌申请和 API 调用，提升安全性，同时简化配置。若无符合要求的用户池和客户端，可单击用户池下拉框下方的“去创建”按钮创建，详见 [创建用户池](https://docs.volcengine.com/docs/agentkit/create-user-pool?lang=zh) 和 [客户端](https://docs.volcengine.com/docs/agentkit/create-client-side?lang=zh)。<br><br><br>> **注意**<br><br><br><br>* > API Key 与 OAuth JWT 为互斥的认证方式，同一 MCP 服务仅可启用其中一种。<br><br><br>* > API Key 模式最多可配置 1 个，OAuth JWT 模式最多可绑定 5 个客户端。<br><br><br>* > 生产环境中所有 MCP 服务必须开启入站认证。未开启入站认证的 MCP 端点等同于把内部业务 API 暴露到公网，可能被未授权访问，带来越权访问与数据泄露风险。<br> |
   |**后端配置** ||
   |服务类型 |配置 MCP 服务对接的后端服务类型。<br><br><br>* **不同网关模式下支持服务类型说明**<br><br>   * 所属网关为**专属网关**：支持**函数服务、** **固定域名。** <br><br>   * 所属网关为**共享模式**：支持**函数服务、** **固定域名。** <br><br>* **后端服务类型说明**<br><br>   * **函数服务**：已有 MCP Server 部署在火山引擎函数服务中。请选择目标 [函数服务 veFaaS](https://www.volcengine.com/docs/vefaas/faas-quick-start)。<br><br>   * **固定域名**：已有 MCP Server 可通过域名直接访问。<br><br>      * **网络类型**：请选择域名的访问方式（仅所属网关为专属网关需配置）。<br><br>         * **公网**：专属网关通过公网访问指定域名。<br><br>         * **私网**：专属网关通过私网路径访问，需提前完成网络互通配置。在私网场景下，默认使用网关实例的入站 VPC 作为私网出口。私网域名访问场景下的详细配置，请参见 [配置私网域名访问](https://docs.volcengine.com/docs/agentkit/configuring-private-network-domain-access)、[MCP 服务通过私网域名方式接入网关实例](https://docs.volcengine.com/docs/agentkit/mcp-service-connects-to-gateway-instance-via-private-domain-name?lang=zh)。<br><br>      * **域名**：后端服务的访问地址，支持 HTTP / HTTPS 协议，需填写完整域名及端口号。私网场景下，域名须在所配置的私有网络内可解析并可访问。<br><br><br>> **注意**<br><br><br><br>* > 后端服务类型为**函数服务**时，必须开启私网访问，且选择的子网可用区为 AZ\-a 或 AZ\-b（即可用区 A、可用区 B），其他可用区暂不支持。<br><br><br>* > 后端服务类型为**私网域名**时，需额外调用网络侧 API 完成相关网络配置，服务才能正常运行。<br><br><br>   * > **2026年11月6日（包含）**之后创建的网关：配置详情请参见 [配置网关私网出口](https://docs.volcengine.com/docs/agentkit/configure-gateway-private-network-egress)。<br><br><br>   * > **2026年11月6日（不包含）**之前创建的网关：配置详情请参见 [配置网关私网出口（旧版）](https://docs.volcengine.com/docs/agentkit/configure-volcengine-private-network-outlet)。<br> |
   |出站凭证 |配置 MCP 服务的出站授权，允许智能体使用该凭据访问下游资源。<br><br><br>* **凭据类型**：<br><br>   * **API Key**：适用于使用固定密钥进行认证的外部服务。<br><br>   * **OAuth Client（M2M）** ：适用于需要通过 OAuth 2.0 流程进行认证的下游服务。<br><br>      * 当前“入站身份认证”类型为“API Key”时：仅支持“机器对机器 (M2M)”类型的访问凭证。<br><br>      * 当前“入站身份认证”类型为“OAuth JWT”时：同时支持“机器对机器 (M2M)”和“用户委托（USER_FEDERATION）”类型的访问凭证。<br><br>   * **无需凭证**：后端服务不需要单独认证时选择。如果配置为“无需凭证”，系统不会为 MCP 服务访问目标服务的请求注入出站凭据。<br><br>* 若无可用 API Key 或 OAuth Client（M2M），在下拉框中单击“添加”按钮创建，创建凭证的方式和凭证的相关概念参见 [创建凭据](https://www.volcengine.com/docs/agent-identity/create-credentials)。 |
   |**高级配置** ||
   |所属项目 |当**所属网关**选择**共享模式**时需配置此参数，当**所属网关**选择**专属网关**时，MCP 服务所属项目与关联的网关实例一致。<br><br>项目是一组资源的集合，您可以将本次创建的 MCP 服务添加至项目中并按项目维度统一管理，有利于保持资源独立，维护数据安全。有关项目的更多信息请参见 [项目管理](https://www.volcengine.com/docs/agentkit/managing-projects)。<br><br><br>* 默认为 default，一个资源只能归属于一个项目。<br><br>* 选定项目后，创建的 MCP 服务只能被具有该项目权限的用户使用。创建 MCP 服务工具集后，您可以按需 [更改实例所属项目](https://www.volcengine.com/docs/resource-management/project-management)。<br><br>* 若无可用项目，您可单击“新建项目”按钮进行创建，创建完成后，返回本页面即可选择新添加的项目。 |
   |标签 |标签由一个**键\-值**对（Key\-Value）组成，用于标识云资源，可以从不同维度（例如用途、所有者或环境等）对云资源进行分类，便于搜索和聚合。<br><br>单击“+ 添加标签” 按钮，选择已有标签或输入新的标签，为 MCP 服务绑定标签。更多信息，请参见 [标签管理](https://www.volcengine.com/docs/agentkit/tag-management)。<br><br>> **说明**<br><br><br>> 单次操作最多可绑定 20 个标签，单个资源最多可绑定 50 个标签。<br> |

4. 创建成功后，在 MCP 服务列表中可看到新创建的 MCP 服务。

## 后置操作

### 配置网关私网出口和 DNS 解析

MCP 后端服务类型为**私网域名**时，需额外完成一些网络配置，服务才能正常运行。其中私网域名场景还需单独配置 DNS Server。

* **2026年11月6日（包含）** 之后创建的网关：配置详情请参见 [配置网关私网出口](https://docs.volcengine.com/docs/agentkit/configure-gateway-private-network-egress)。

* **2026年11月6日（不包含）** 之前创建的网关：配置详情请参见 [配置网关私网出口（旧版）](https://docs.volcengine.com/docs/agentkit/configure-volcengine-private-network-outlet)。
