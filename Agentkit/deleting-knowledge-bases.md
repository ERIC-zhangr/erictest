当测试任务或相关业务结束，且知识库不再被任何智能体运行时使用、其中的数据也无需保留时，可以删除该知识库，以清理不再使用的资源。本文为您介绍如何删除知识库。

> **注意**

> 删除只是解除知识库与 AgentKit 的关联关系，并不会实际删除对应平台的资源。若您已将知识库集成至 Agent ，解除关联关系后，Agent 将无法再调用该知识库，请评估对业务的影响后谨慎操作。

## 删除知识库

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“知识库”。

3. 单击目标知识库操作列的“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_89ccfc4d6412c3add652ef0eb97b31f5.png)

4.  **（可选）**  如果您曾通过**关联组件**方式将知识库关联到智能体运行时，删除知识库时系统会提示：“该资源已被以下智能体运行时关联，请先前往智能体运行时的关联组件页面解绑后再删除。”此时，您可按照以下步骤解除知识库与智能体运行时的关联关系。

   > 注意

   * > 解除知识库与智能体运行时的关联关系后，立即生效，Agent 将无法再调用该知识库，请评估对业务的影响后谨慎操作。

   * > 从智能体运行时中解除知识库与 AgentKit 智能体运行时的关联关系，并不会实际删除原始知识库的资源。

   1. 单击智能体运行时名称，跳转至该智能体运行时的关联组件页面。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5bc92863ac7c9e791e1ef478cbb941e2.png)

   2. 在知识库模块，单击“编辑”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bea1bba15fca0faa2723dc1006f739a0.png)

   3. 在弹出的对话框中，单击“删除”按钮，然后单击“确定”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e1cce4cb3b2c4de4e2d429a82a2a8fe4.png)

5. 返回知识库页面，单击目标知识库操作列的“删除”按钮，解除知识库与 AgentKit 的关联关系。
