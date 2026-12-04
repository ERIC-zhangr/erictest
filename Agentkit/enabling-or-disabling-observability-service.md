开启观测服务后，将会提供指标、链路、日志服务等一体化观测服务并绘制观测大盘。本文介绍如何开启/关闭观测服务。

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。非预览模式下，无需指定版本，直接更新。

* **生效条件**：开启/关闭观测服务后需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“基本信息”区域，单击**观测服务**下的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)按钮 **。**

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

5. 在系统弹出的对话框中，开启或关闭观测服务。

6. 单击“确定”按钮。

8. 发布智能体运行时，使新配置生效：

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)

## 相关文档

* 开启后，支持查看运行时、会话和 Trace 三个维度监控全链路的关键指标，以实时洞悉您的 Agent 性能、准确性和可靠性。详情请参见[数据观测](https://www.volcengine.com/docs/86681/2117509)。

* 开启后，Agent 的运行日志将自动投递至 AgentKit 专用日志项目`apmplus-server`下的日志主题`apmplus-server-log`，支持实时查询各资源的运行日志。详情请参见[查看日志](https://www.volcengine.com/docs/86681/1844827)。
