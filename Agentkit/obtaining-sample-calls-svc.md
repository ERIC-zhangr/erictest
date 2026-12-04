MCP 服务创建完成后，可通过 IDE 或 CLI 工具发起调用。平台会自动生成包含 MCP 服务的域名、调用示例和 Access Token 的代码片段，帮助您快速完成接入。本文介绍如何获取调用示例。

## 背景信息

* **调用示例**

   * **Gemini CLI 调用示例**：适用于Gemini CLI 等 CLI 工具。Gemini CLI 中调用MCP服务的方法参见 [Server-specific configuration](https://geminicli.com/docs/tools/mcp-server/#server-specific-configuration-mcpservers)。

   * **Trae 调用示例**：适用于Trae、Cursor等 IDE 工具。Trae中调用MCP 服务的方法参见 [手动配置 MCP Server](https://docs.trae.cn/ide/add-mcp-servers#47a33ec0)。

* **Access** ** token**

   入站身份认证为 **OAuth JWT ** 的 MCP 服务，需要获取 Access Token 作为验证凭证。

## 前提条件

已创建 MCP 服务，操作详情参见 [创建 MCP 服务](https://www.volcengine.com/docs/agentkit/mcp-services)。

## 操作步骤

### 获取调用示例

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在目标 MCP 服务名称“操作”列，单击“调用示例”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e169611ee0ddc25beea014a11e734d34.png)

4. 查看并复制代码示例，单击“确定”按钮关闭窗口。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_980c495815341f8967fdc26531f09676.png)

### 获取 Access Token

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 单击目标 MCP 服务名称，在基本信息页签“调用示例”区域，单击“如何获取 Access Token ”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d36a2d7f36f77927ee9c54d435282012.png)

4. 查看并复制代码示例，实际使用中请将示例中的参数配置为您的真实信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_809dfae7b237fa6f235e0f4951d416f4.png)
