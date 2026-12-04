本文介绍如何关联或更新已关联的组件。

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。非预览模式下，无需指定版本，直接更新。

* **生效条件**：更新关联组件后，需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。[查看发布记录](https://www.volcengine.com/docs/86681/2179034)。

## 关联限制

* 关联组件与智能体运行时的网络访问方式必须一致，否则无法关联。

* 关联组件前，请确认智能体运行时中部署的 Agent 已集成目标组件。否则，系统无法注入所需的环境变量，Agent 也无法调用组件功能。

   不同组件的集成方式，请参见以下文档：

   * [在 Agent 中集成沙箱模板](https://www.volcengine.com/docs/86681/1848579)：使得 Agent 可以调用一个隔离环境完成代码运行、浏览器等复杂任务。

   * [在 Agent 中集成会话资源](https://www.volcengine.com/docs/86681/2175472)：为 Agent 提供短期记忆管理能力，负责会话的持久化连接与上下文管理。

   * [在 Agent 中集成记忆库](https://www.volcengine.com/docs/86681/1883791)：为 Agent 提供企业级的长期记忆管理能力。实现 Agent 跨会话的上下文感知、个性化交互和持续学习与演进。

   * [在 Agent 中集成知识库](https://www.volcengine.com/docs/86681/1883770)：调用 API 集成知识库能力，实现可维护、可更新、可溯源且低成本的 Agent。

   * [在 Agent 中集成 MCP 服务](https://www.volcengine.com/docs/86681/1892983)：实现无需改动代码，快速提升大模型与存量系统的交互能力。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 单击“关联组件”页签，在目标组件区域按需执行以下操作：

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   * 单击“立即关联”按钮，添加组件。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6bb36b89dd0a93630e9c6ae12c41f08e.png)

   * 单击“编辑”按钮，更新已关联的组件。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6640295adab3caab340d84c5828ce77c.png)

5. 在系统弹出的对话框中，选择目标组件，然后单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cc5a3dd75e52a6a2d0fb012c5a9d70f2.png)

6. 发布智能体运行时，使新配置生效。

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)
