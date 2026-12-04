支持一键将您在 [mem0 记忆库](https://console.volcengine.com/mem0) 或 [Viking 记忆库](https://console.volcengine.com/vikingdb/memory) 中已沉淀的记忆库一键导入 AgentKit，避免在 AgentKit 中重复搭建用户画像与会话记忆，快速完成环境配置。本文介绍如何在 AgentKit 控制台中导入已有记忆库。

## 使用说明

* 导入的记忆库仅支持在 AgentKit 平台使用，不支持在 AgentKit 平台进行策略的修改。如需修改，则需要删除该记忆库，在回到源平台（mem0 / Viking）更新记忆策略后重新导入。

   > **注意**

   > 如果该记忆库已经集成到智能体中，重新导入后，您还需要同步更新智能体运行时中与该记忆库相关的环境变量。否则，智能体将继续使用旧的记忆库配置，**导致记忆检索结果与最新策略不一致。**

* 当 AgentKit 记忆库位于华东 2（上海）地域时，可导入位于华北 2（北京）地域的 Viking 记忆库。

* 导入已有记忆库后，仅支持使用“用户偏好”和“会话摘要”两种记忆提取策略，分别对应原记忆库中的“画像规则”和“事件规则”。

## 前提条件

待导入的 mem0 / Viking 记忆库在原平台已初始化完成，且状态为**构建成功**。

## 费用说明

在 AgentKit 中导入并使用 Viking 或 Mem0 记忆库服务时，产生的费用由对应服务按照各自的计费规则独立收取，**AgentKit 不统一收取或代收相关费用**。详情请参见 [Viking 记忆库计费说明](https://docs.volcengine.com/docs/vector_database_vikingdb/Translationmemorybilling?lang=zh)和 [mem0 记忆库计费说明](https://docs.volcengine.com/docs/mem0/billing_instructions?lang=zh)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“记忆库”。

3. 单击“导入记忆库”按钮，选择“Viking”或“mem0”。

4. 在列表中勾选状态为"就绪"的记忆库，单击“导入”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_652a34552db4847be2039bc9e3dfbcba.png)

## 后续操作

导入记忆库后，您可以在 Agent 中集成记忆库，以保留上下文、知识和用户偏好跨会话。详情请参见 [在 Agent 中集成记忆库](https://www.volcengine.com/docs/86681/1883791)。
