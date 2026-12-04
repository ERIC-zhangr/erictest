当 MCP 工具集的网络配置方式为“私网访问”（即 MCP 工具集可被私网访问）时，您可以在详情页查看该工具集关联的 VPC 和子网 ID 信息，并将其配置到数据库或其他目标服务的访问白名单中。完成白名单配置后，目标服务才能放行来自 MCP 工具集私网环境的访问请求。

## 前提条件

已创建 MCP 工具集，并在创建时配置为**私网访问**，操作详见 [创建 MCP 工具集](https://www.volcengine.com/docs/86681/1844858)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 工具集”页签。

3. 在 MCP 工具集列表，单击目标 MCP 工具集名称，在详情页的“基本信息”页签，查看私有网络/子网的 ID 信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3273fc22d7b96c4e60abbd0e5ee9d6eb.png)

4. 单击目标私有网关/子网，跳转至对应详情页查看更详细的信息（例如 IPv4 CIDR）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c2760b70c3c23f43688c185210cbce64.png)
