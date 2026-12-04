创建 MCP 工具集后，您可以直接在控制台查看系统生成的、包含 MCP 工具集的域名、调用示例和 Access Token 的代码示例，帮助您快速完成调用操作，减少手动拼接配置的工作量，并降低因域名、认证头或参数格式填写错误导致的接入失败风险。本文介绍如何获取调用调用示例。

## 背景信息

* **调用示例：** 系统会根据目标工具集自动生成代码或配置示例，适合直接复制到 IDE、CLI 或其他客户端中使用。

   * **Gemini CLI 调用示例**：适用于 Gemini CLI 等 CLI 工具。Gemini CLI 中调用 MCP 工具集的方法参见 [Server-specific configuration](https://geminicli.com/docs/tools/mcp-server/#server-specific-configuration-mcpservers)。

   * **Trae 调用示例**：适用于Trae、Cursor 等 IDE 工具。Trae 中调用 MCP 工具集的方法参见 [手动配置 MCP Server](https://docs.trae.cn/ide/add-mcp-servers#47a33ec0)。

* **Access** ** token：** 入站身份认证为 **OAuth JWT ** 的 MCP 工具集需要获取 Access Token 作为验证凭证。

## 前提条件

* 已创建 MCP 工具集，操作详情参见 [创建 MCP 工具集](https://www.volcengine.com/docs/86681/1844858)。

* 如果工具集的入站身份认证方式为 OAuth JWT，您需要额外准备 Access Token，才能在实际调用时完成认证。

## 操作步骤

### 获取调用示例

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 工具集”页签。

3. 在 MCP 工具集列表中，单击目标工具集“操作”列的“调用示例”按钮，查看调用示例。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e9550d2c39c8ff5e9a3b6d36aa85d3dc.png)

   **调用示例**：

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ceaca896029e4ed3ec47824517d26b3e.png)

### 获取Access Token

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP”，单击“MCP 工具集”页签。

3. 单击目标 MCP 工具集名称“操作”列的“调用示例”按钮。

4. 在“调用示例”区域，单击“如何获取Access Token”查看生成 Access Token 的代码示例。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_694f1c44d79fc9d9c0b5d859cfe9eb4a.png)
