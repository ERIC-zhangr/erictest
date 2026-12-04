当沙箱模板不再使用时，可执行删除操作以释放资源。删除后模板将不可恢复，请确认业务不再依赖该模板后再执行。本文介绍如何删除沙箱模板。

## 注意事项

* **删除沙箱模板是不可逆操作**。删除沙箱模板的同时，会自动回收关联的 Session（会话实例）。如果当前沙箱工具被智能体运行时关联，删除后智能体的功能将受到影响。请在删除前确认无关联资源。

* 如果待删除的模板已被智能体运行时关联，请先在运行时详情页**关联组件**页签下，更新关联的工具后再参考本文删除沙箱模板。操作参考 [更新关联组件](https://docs.volcengine.com/docs/agentkit/updating-runtime-configuration?lang=zh)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在沙箱模板列表中，单击目标模板操作列的“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ed5686695e6973d0dce64c6495637f80.png)

4. 在系统弹出的对话框，确认删除操作对业务无影响后，单击“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_eabbece92a9c8e1da6562babbca5508d.png)

5. 删除成功后，在沙箱模板列表中，确认目标模板已不存在。
