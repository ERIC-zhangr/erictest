完成 A2A 智能体注册后，您可以通过智能体的 JSON 文件查看智能体的注册、核对协议声明、确认对外暴露能力等信息。本文介绍如何查看 A2A 智能体的 JSON 文件。

## 背景信息

A2A 智能体 JSON 文件用于描述智能体的基础信息、通信协议、服务入口与部分能力声明，是外部系统理解该智能体“是谁、能做什么、通过什么方式访问”的结构化描述。

在 A2A 协作场景中，调用方通常需要先获取并解析这份描述信息，再决定是否继续发起能力发现、任务调用或兼容性校验。因此，当您遇到“智能体可见但不可用”“字段声明与实际服务不一致”“跨系统接入失败”等问题时，通常需要从查看 JSON 文件开始排查。

## 前提条件

已注册 A2A 智能体。[了解更多](https://www.volcengine.com/docs/86681/2229304)

## 操作说明

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“基础组件 \> A2A 中心”。

3. 在 A2A 智能体空间下拉框，选择目标智能体空间。

4. 单击目标智能体名称，单击右上角“JSON 文件”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_58cae1b5ed6e5a4a20baec52bfe19768.png)

5. 在 JSON 文件展示页面，您可以查看、复制代码信息。

   > **说明**

   > JSON 文件中各字段的具体定义、取值范围及校验规则等规范要求，请参见 [A2A 协议官网文档](https://a2a-protocol.org/latest/specification/#441-agentcard)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cf927a41609db5c2a6ebd7fe122dcf26.png)
