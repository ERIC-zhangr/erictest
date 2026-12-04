本文介绍如何更新自定义镜像版本。

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。非预览模式下，无需指定版本，直接更新。

* **生效条件**：更新镜像后，需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。[查看发布记录](https://www.volcengine.com/docs/86681/2179034)

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“基本信息”区域，单击**镜像地址**后的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标 **。**

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c61653d5f8ea1f26756978ffce5ffdb9.png)

5. 在“编辑镜像”面板中，选择以下任一方式配置镜像：

   * 单击“从镜像仓库选择”，选择目标镜像。

   * 单击“输入火山镜像地址”，输入目标镜像地址。

   > **注意**

   > 使用其他账号镜像时，需确保该镜像所在实例[已开启公网访问](https://docs.volcengine.com/docs/6420/78513)，否则可能导致拉取失败，无法完成运行时部署。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_901f71432fe762c28b57c188ac614854.png)

6. 单击“确定”按钮，保存草稿配置。

7. 发布智能体运行时，使新配置生效：

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)
