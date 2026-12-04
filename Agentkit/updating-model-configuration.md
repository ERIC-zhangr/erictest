本文介绍如何更新智能体运行时的模型配置。

> **注意**

> 更新模型可能影响输出风格、能力边界、响应延迟与调用成本。建议发布后先进行关键用例验证，并在一段观察期内持续关注核心指标（例如延迟与调用成本）。平台支持[灰度发布](https://docs.volcengine.com/docs/86681/2173218)，建议优先在小范围完成验证并观察稳定性后，再逐步扩大影响范围。

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。非预览模式下，无需指定版本，直接更新。

* **生效条件**：更新模型后，需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。[查看发布记录](https://www.volcengine.com/docs/86681/2179034)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“模型配置”区域，单击“编辑”按钮。

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4f4b67db843bbd593b412935e39d5efd.png)

5. 在系统弹出的对话框中，按需配置模型。

   * **模型服务：**

      1. 在**模型选择**下拉框中切换到**模型服务**页签，选择对应的 Proxy API Key 名称，再选择所需模型。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9fd2fa503aab955b148918a8c10a126e.png)

      2. 选择完成后，无需再配置 API Key，单击“确定”按钮。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_06a60d45fb8e9f9d27dd75d01f173811.png)

   * **火山方舟：**

      1. 在**模型选择**下拉框中切换到**火山方舟**页签，选择所需模型。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_25aefc143dfdbf818b72b54dc38c5518.png)

      2. 在 **API Key** 下拉框中选择对应的 **API Key**，然后单击“确定”按钮。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_65ea9762c0e1452eef7befc0f818a8fe.png)

6. 发布智能体运行时，使新配置生效：

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)
