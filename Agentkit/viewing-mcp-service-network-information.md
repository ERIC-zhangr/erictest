当 MCP 服务的网络配置方式为“私网访问”（即 MCP 服务可被私网访问）时，您可以在详情页查看该服务关联的 VPC 和子网 ID 信息，并跳转至子网详情页获取子网网段（IPv4 CIDR）等网络参数，并将其配置到数据库或其他目标服务的访问白名单中。完成白名单配置后，目标服务才能放行来自 MCP 服务私网环境的访问请求。

### 应用场景

* MCP 服务需要通过私网访问数据库、缓存、内部 API 等目标服务。

* 目标服务要求配置来源网段白名单。

* 需要排查私网访问不通、连接超时或白名单配置错误等问题。

## 前提条件

已创建 MCP 服务，并在创建时配置为“私网访问”，操作详情参见 [创建 MCP 服务](https://www.volcengine.com/docs/86681/1844857)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在 MCP 服务列表中，单击目标 MCP 服务名称，在详情页的“基本信息”页签查看私有网络/子网 ID 信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b704856e7dffe72e00ef862279f75e40.png)

4. 单击目标私有网络/子网 ID，跳转至对应详情页获取更详细的信息（例如 IPv4 CIDR）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_db671511e119d95149da8eea83cf12c4.png)
