当测试任务或相关业务结束，且记忆库不再被任何智能体运行时使用、其中的记忆数据也无需保留时，可以删除该记忆库，以清理不再使用的资源。本文为您介绍如何删除记忆库。

> **注意**

* > 删除创建的记忆库，相关数据会全部删除，操作不可恢复，请谨慎操作。

* > 删除导入的记忆库，只是解除了导入，并不会实际删除对应平台的资源。如果需要删除记忆库，请前往创建平台进行删除。

## 操作步骤

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“记忆库” 。

3. 在记忆库列表中，单击目标记忆库操作列的“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4b210ef131c891b5855684f286c40933.png)

4.  **（可选）**  如果您曾通过**关联组件**方式将记忆库关联到智能体运行时，删除记忆库时系统会提示：“该资源已被以下智能体运行时关联，请xxxx。”此时，您可按照以下步骤解除记忆库与智能体运行时的关联关系。

   > 注意

   * > 解除记忆库与智能体运行时的关联关系后，立即生效，Agent 将无法再调用记忆库，请评估对业务的影响后谨慎操作。

   * > 解除关联后，仅会移除智能体运行时与记忆库之间的关联，原始记忆库资源仍会保留。

   1. 单击智能体运行时名称，跳转至该智能体运行时的关联组件页面。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_866f4fec4df96fb6fa6322f2b07c6f30.png)

   2. 在记忆库模块，单击“编辑”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2c9983cc38cbb969e587ed64211ff3a3.png)

   3. 在弹出的对话框中，单击“删除”按钮，然后单击“确定”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_595f4ab68c820f300fd582675e7c2cd8.png)

   4. 返回记忆库页面，单击目标记忆库操作列的“删除”按钮，删除记忆库。
