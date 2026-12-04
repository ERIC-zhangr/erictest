环境变量用于在沙箱实例运行时向应用程序传递配置参数（例如 API Key、调试开关、路径配置等）。当业务需要调整这些运行时参数时，可通过更新环境变量来修改。本文介绍如何更新环境变量。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在沙箱模板列表中，单击目标模板名称，在右上角单击“编辑”按钮 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9592cd07849730df9ae94f525e67bd66.png)

4. 在“编辑沙箱模板”页签“运行配置”区域，修改环境变量，参数说明详见 [创建沙箱模板](https://www.volcengine.com/docs/agentkit/creating-tools)，编辑完成后单击“保存”按钮。

   * **表单编辑**：通过键、值对方式，配置环境变量，适用于少量简单键值对。单击**添加环境变量**，根据控制台界面提示的变量输入要求，设置**键**和**值**。

   * **JSON 格式编辑**：通过 JSON 文件方式配置环境变量，适用于批量/复杂结构。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_166bbe088d201082a99afdf9a307a359.png)

5. 更新成功后，在“概览”页签右侧**模型与技能配置**区域查看新增的环境变量已存在。环境变量更新后，新创建的实例将使用更新后的环境变量。已有实例需要重新创建才能生效。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_336f73e7c3a082aafb311b9ed1f5a476.png)
