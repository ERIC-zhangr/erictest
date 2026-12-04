您可以为专属网关实例配置自定义域名，使用您自己的域名访问网关实例。配置自定义域名后，客户端可通过自定义域名访问网关实例上的模型服务、MCP 服务和智能体运行时等资源。本文为您介绍如何配置自定义域名。

## 操作说明

* **支持范围**：支持模型网关、智能体运行时网关和 MCP 网关三类专属网关实例。非专属网关下的 MCP 服务、MCP 工具集和 Runtime 不支持配置自定义域名配置。

* **数量限制**：单个网关实例最多可配置 **1** 个自定义域名。

> **注意**

> AgentKit 不提供包装 DNS 解析配置和证书管理能力。在 AgentKit 控制台完成自定义域名配置后，您需自行在 DNS 服务中添加 CNAME 解析记录，并在证书中心管理 HTTPS 证书。

## 前提条件

* 已创建专属网关实例，操作详见 [创建专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)。

* 已准备符合要求的自定义域名：

   * 如绑定到**公网入口**，该域名需提前在工信部完成 ICP 备案或接入备案。火山引擎可提供备案能力，详见 [备案流程](https://www.volcengine.com/docs/6428/68727)。

   * 如选择 HTTPS 协议，需提前在火山引擎证书中心购买或上传 SSL 证书，且证书域名必须覆盖待绑定的域名，操作详见 [证书管理](https://docs.volcengine.com/docs/certificate-center/getting-started-with-ssl-certificate-service)。

   * 泛域名证书仅支持同级匹配，例如：`*.test.com`的证书无法用于`test.test.test.com`。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 网关总览”，在“专属网关”页签单击目标网关名称。

3. 在“配置信息”页签“网络配置 \> 入站访问”区域，单击自定义域名下的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_92678f18c0b252254ca12d94a3830705.png)

4. 参照下表，配置自定义域名信息。

   |参数  |说明  |
   |---|---|
   |域名  |输入待绑定的自定义域名。请确保输入的域名是您已根据本文**前提条件**部分，完成备案的域名或已被证书域名覆盖的域名。  |
   |协议类型  |选择自定义域名支持的访问协议。 <br><br><br>* **HTTP**：仅支持 HTTP 访问。 <br><br>* **HTTPS**：仅支持 HTTPS 访问。 <br><br>* **HTTP&HTTPS**：同时支持 HTTP 和 HTTPS 访问。  |
   |SSL 证书 |仅当协议类型包含 HTTPS 时，需配置 SSL 证书。购买或上传 SSL 证书操作详见 [证书管理](https://docs.volcengine.com/docs/certificate-center/getting-started-with-ssl-certificate-service)。 <br><br><br>* 仅支持选择证书中心\-SSL 证书中的可用证书。 <br><br>* 证书中的域名必须覆盖待绑定的自定义域名。  |
   |强制 HTTPS 跳转 |仅当协议类型包含 HTTPS 时，支持配置强制 HTTPS 跳转。<br><br><br>* **开启**：HTTP 请求将被重定向至 HTTPS。 <br><br>* **不开启**：HTTP 请求不会被重定向至 HTTPS，可能无法访问。 |

5. 单击“确定”按钮，完成自定义域名配置。

   > **注意**

   > **配置完成后，自定义域名不会立即生效，**您需要前往 DNS 服务商处添加 CNAME 记录，将您的自定义域名指向当前服务的默认域名。详细操作可参考 [添加 CNAME 记录](https://docs.volcengine.com/docs/apig/adding-cname-record)。

   * > 火山云解析 DNS 或其他公网 DNS 服务商：添加 CNAME 记录，记录值指向网关实例的**默认公网域名**。

   * > 火山私网解析 PrivateZone 或自建私网 DNS ：添加 CNAME 记录，记录值指向网关实例的**默认私网域名**。如在 PrivateZone 中配置，需确认解析域名已关联到网关实例开放访问的 VPC。

   6. 添加 DNS CNAME 记录。

   AgentKit 不会自动为您配置 DNS 解析。请先确认自定义域名用于**公网访问**还是**私网访问**，再按下表在对应的 DNS 服务中添加 CNAME 记录，将自定义域名指向网关实例的默认域名。

   |**访问方式** |**解析目标** |**DNS 服务** |**操作** |
   |---|---|---|---|
   |公网访问 |网关实例的**默认公网域名** |* 火山云解析 DNS <br><br>* 其他公网 DNS 服务商 |添加 CNAME 记录，记录值填写网关实例的默认公网域名。<br><br>例如您的 DNS 服务商为火山引擎/阿里云（万网）/腾讯云/新网，详见 [添加 CNAME 记录](https://docs.volcengine.com/docs/apig/adding-cname-record)。 |
   |私网访问 |网关实例的**默认私网域名** |* 火山私网解析 PrivateZone <br><br>* 自建私网 DNS |添加 CNAME 记录，记录值填写网关实例的默认私网域名。<br><br>例如在火山引擎 PrivateZone 中配置，需确认解析域名已关联到网关实例开放访问的 VPC，详见 [在 PrivateZone 添加解析记录](https://docs.volcengine.com/docs/traffic-route-dns-suite/create-a-dns-record)。 |

   7. 验证域名访问。DNS 解析生效后（TTL 取决于 DNS 服务商配置），通过自定义域名访问网关实例上的资源，验证访问是否正常。

      1. 使用 HTTPS 协议时，浏览器或客户端能正常建立 TLS 连接且无证书告警。

      2. 使用自定义域名调用模型服务、MCP 服务或智能体运行时，请求应能正常到达网关并返回结果。

   8. （可选）自定义域名配置成功后，您可随时根据业务需求，单击自定义域名后的“编辑”/“移除”按钮，更新或移除自定义域名。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a579ad221df1a02a98578bce599bc26c.png)
