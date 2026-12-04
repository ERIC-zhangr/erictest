沙箱模板的模型配置决定了实例中智能体所使用的大语言模型。当需要更换模型（例如从 doubao\-seed\-2.0\-pro 切换为其他模型版本）以适配不同的推理能力需求时，可执行此操作。本文介绍如何更新模型配置。

## 操作说明

仅以下沙箱模板类型支持更新模型配置，其他类型的沙箱模板不支持此操作。

* **ArkClaw Sandbox**

* **Hermes Sandbox**

* **Skills Sandbox**

* **Code Sandbox**

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在沙箱模板列表中，单击目标模板名称，在右上角单击“编辑”按钮 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9592cd07849730df9ae94f525e67bd66.png)

4. 在“编辑沙箱模板”页面，重新配置模型信息，单击“保存”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8e874c2a0fe172994b29c099ece6895c.png)

5. 更新成功后，在“概览”页签右侧**模型与技能配置**区域确认智能体模型已更新为目标模型。模型配置更新后对已有实例不生效，新创建的实例将使用更新后的模型。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9a3153e93f73522bc53f70c8169494a8.png)
