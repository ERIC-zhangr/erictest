以 **HTTP 转 MCP** 方式创建的 MCP 服务，后续可按需上传 API 文件添加/更新工具，控制台会把其中的每一个 API 转换为一个 MCP 工具，供 Agent 调用。本文介绍如何为一个已创建的 HTTP 转 MCP 服务添加 MCP 工具。

> **注意**

> 本文仅适用于接入方式为 **HTTP 转 MCP** 类型的 MCP 服务。

> ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_51937d9bd2d000eb9087bb5f11000fb7.png)

## 背景信息

MCP 工具（MCP Tool）是模型上下文协议（Model Context Protocol）中由 MCP 服务器对外暴露的可执行功能单元。它用于把文件、数据库、API 或系统命令等外部能力封装成模型可调用的标准接口。

## 前提条件

* 已通过 **HTTP 转 MCP** 的方式创建 MCP 服务。创建方法参见 [创建 MCP 服务](https://www.volcengine.com/docs/agentkit/mcp-services)。

* 已准备符合要求的 API 文件。API 文件的编写规范参见 [MCP 服务 API 文件规范与示例](https://www.volcengine.com/docs/agentkit/mcp-service-api-file-specifications-and-examples)。

* 确认 API 文件中的工具名称不与现有工具发生非预期冲突，如果新上传的 API 文件包含同名工具，选择“覆盖原工具”会替换原工具配置，可能影响正在调用该工具的智能体。

   ## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在服务列表单击目标服务名称，在“MCP 工具”页签，单击“上传 API 信息”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_172b794032b86c7ed67a6b09a0afa239.png)

4. 在“上传时存在同名工具”选择同时文件的处理方式。

   * **坚持上传，覆盖原工具**：API 文件中的同名工具会覆盖 MCP 服务内已有工具。适用于确认新工具定义是目标版本，并已评估对现有调用方的影响。

   * **跳过上传，不覆盖原工具**：保留 MCP 服务内已有工具，跳过 API 文件中的同名工具。适用于不确定同名工具是否可替换，或只想新增非同名工具。

5. 单击或拖拽文件到控制台，上传准备好的 API 文件，单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_44a394341bee456011678210055f6960.png)

6. 上传完成后，您可以在“MCP工具”页面中查看已上传的工具。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e01e3754ca7d15c8adfaceb6ba27b4ad.png)

7. （可选）管理已上传工具。您可单击目标工具卡片右上角“… \> 编辑描述”或“… \> 删除”，修改工具描述信息或删除工具。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ffde95ae31c71f37080e7f2eca146e0f.png)
