当您需要通过 E2B 协议兼容能力调用已有沙箱模板时，可在沙箱模板的“配置信息”页签中开启或关闭 E2B 协议兼容，开启后，新建实例可使用 E2B 协议兼容能力。本文介绍如何更新 E2B 配置。

> **注意**

> E2B API Key 当前为白名单功能，仅开通后可见、可使用，如需试用，请联系客户经理。

## 前提条件

已创建有效的 E2B API Key。详细操作请参见 [创建和管理 E2B API Key](https://docs.volcengine.com/docs/agentkit/create-manage-e2b-api-key?lang=zh)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在沙箱模板列表中，单击目标模板名称，在右上角单击“编辑”按钮 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9592cd07849730df9ae94f525e67bd66.png)

4. 在“编辑沙箱模板”页签“权限与访问控制”区域，根据需要打开或关闭 **E2B 协议兼容**开关。**开关只影响后续新建实例，已有 E2B 实例会继续运行和计费**。

   * **开启**：单击打开开关，单击“保存”按钮，E2B 协议兼容状态为 **已开启**。开启后新建沙箱实例具备 E2B 协议兼容能力，平台提供 E2B Template ID，调用 E2B 协议兼容能力时，请使用此 ID。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f20c577f6c98b7f53d0fcaa5aaa49c59.png)

   * **关闭**：：单击已开启的开关可关闭，单击“保存”按钮，E2B 协议兼容状态为 **未开启**。关闭后新建沙箱实例不再具备 E2B 协议兼容能力。

      ## ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9f7ce084c3950006aa152749364600e5.png)
