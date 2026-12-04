MCP 工具集中的工具会按所属 MCP 服务统一展示，当您希望扩展智能体可调用的能力时，可以向现有 MCP 工具集中添加新工具；当某些工具已废弃、重复或不再适合当前业务时，可以将其从工具集中移除。本文介绍如何早 MCP 工具集中添加/移除工具。

## 背景信息

MCP 工具（MCP Tool）是 MCP 服务对外暴露的标准化能力单元。模型或智能体通过这些工具访问文件、数据库、API 或系统命令等外部资源。向工具集中添加或移除工具，本质上是在调整该工具集向外提供的能力范围。

## 前提条件

* 已创建 MCP 工具集，操作详情参见 [创建 MCP 工具集](https://www.volcengine.com/docs/86681/1844858)。

* 如果准备新增工具，请先确认目标 MCP 服务可用，并且其中包含您需要的工具。

## 操作步骤

### 添加 MCP 工具

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 工具集”页签。

3. 单击目标工具集名称，在“MCP 工具”页签，单击“添加工具”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b0b716c2fda07321546bc0bcecc09431.png)

4. 在添加工具页面，先选择目标 MCP 服务，后选择需要添加的工具，单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7f78ddec696ca7b5fdbff6364ca1456b.png)

5. 添加成功后，在 MCP 工具页签可查看新添加的工具。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_53a193fea9022cb6f3466f9f2164b70b.png)

### 移除 MCP 工具

> **注意**

* > 工具集中至少保留 1 个 MCP 工具，不能将全部工具一次性移除。

* > 移除工具后，依赖该工具的 Agent 或调用方可能出现能力缺失、调用失败或检索结果变化。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 工具集”页签。

3. 单击目标工具集名称，在“MCP工具”页签，选择待移除的工具。

   * **单个移除**：单击目标工具“操作”列下的“移除”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_65be7ed7b5feed8e49d57a51cd837ae9.png)

   * **批量移除**：选择一个或多个工具后，单击页面下方的“批量移除”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b936ca301ec2f1f35758d3adae9743ef.png)

4. 在二次确认页面中单击“移除”按钮，完成操作，在 MCP 工具页签下已不存在被移除工具的信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_52c90aee233191f8c9f8346eb9c949e0.png)
