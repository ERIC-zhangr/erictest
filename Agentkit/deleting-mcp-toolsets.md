如果某个 MCP 工具集已经不再被 Agent、工作流或外部调用方使用，或者您准备以新的配置重新创建同类工具集，可以执行删除操作。本文为您介绍如何删除 MCP 工具集。

> **警告**

* > **MCP 工具集删除后无法恢复**，请谨慎操作。如果仍有 Agent 或调用方依赖该工具集，删除后将直接导致调用失败。

* > 如果您只是暂时不想使用某个工具集，优先评估是否可以通过调整调用配置或移除部分工具满足需求，详见 [在 MCP 工具集添加/移除工具](https://docs.volcengine.com/docs/86681/2227957)；只有在确认该工具集整体不再需要时，再执行删除。

## 前提条件

已创建 MCP 工具集，操作详情参见 [创建 MCP 工具集](https://www.volcengine.com/docs/86681/1844858)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 工具集”页签。

3. 在 MCP 工具集列表，单击目标服务操作列的“删除”按钮，删除 MCP 工具集。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1e042f08a7795b5751caa453a6e0c5f9.png)
