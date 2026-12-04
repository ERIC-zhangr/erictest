当沙箱实例不再使用或需要提前释放资源时，可手动删除实例。沙箱实例的删除是不可逆操作，执行后实例中的所有数据将被销毁。本文介绍如何删除沙箱实例。

## 注意事项

* **删除沙箱实例后，该实例将被销毁，实例中运行的任务将中断，且数据不可恢复**。请确认实例中无未保存的数据后再执行删除。

* 如果沙箱模板启用了快照功能，**删除沙箱实例时会同时删除该实例关联的所有快照**。

* 沙箱实例支持两种方式删除，本文操作为**手动删除**，另一种方式为实例生命周期时长到期后**自动销毁**，详情请参见 [更新生命周期时长](https://www.volcengine.com/docs/agentkit/modify-the-lifecycle-duration-of-a-tool-instance)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树选择“沙箱模板”，单击目标工具名称。

3. 在“概览”页面“实例列表”区域，单击目标实例操作列的“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_307f83f112cca5e2cf34ad1b30e902b3.png)

4. 在系统弹出的对话框中，单击“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a885b5c5e68400245bf890cac8a4e9c8.png)

5. 删除完成后，在“概览”页面“实例列表”区域可看到目标实例已从列表中消失。后续如需重新使用沙箱环境，请 [创建新的沙箱实例](https://www.volcengine.com/docs/agentkit/creating-tool-instances)。
