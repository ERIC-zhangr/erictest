当 **自定义** 来源的 A2A 智能体业务能力、描述信息、对外暴露的技能或版本定义等发生变化时，您可通过修改其 JSON 文件更新智能体配置。本文介绍如何更新 A2A 智能体的 JSON 文件。

## 背景信息

通过 JSON 文件或 AgentCard 方式注册 A2A 智能体，平台会根据导入内容保存该智能体的配置信息并用于后续发现、版本管理和调用。更新 JSON 文件并不只是维护文档字段，而是在调整智能体“如何被平台识别、如何被其他 Agent 发现、以及调用时使用什么配置”的基础元数据。

当业务能力、描述信息、对外暴露的技能或版本定义发生变化时，就需要同步更新 JSON 文件，避免影响调用方正常使用。

## 前提条件

已注册来源为 **自定义 ** 的 A2A 智能体。[了解更多](https://www.volcengine.com/docs/86681/2229304)

## 操作说明

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“基础组件 \> A2A 中心”。

3. 在 A2A 智能体空间下拉框，选择目标智能体空间。

4. 单击目标智能体名称，单击右上角“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4f622b448b5560d157394dc0295a0190.png)

5. 在“AgentCard”区域中按需调整 JSON 配置。

   > **说明**

   > JSON 文件示例参见 [A2A 智能体 JSON 文件示例](https://www.volcengine.com/docs/86681/2249094)，其中各字段的具体定义、取值范围及校验规则等规范要求，请参见 [A2A 协议官网文档](https://a2a-protocol.org/latest/specification/#441-agentcard)。

6. 完成更新后，单击“立即注册”按钮，并在确认页面单击“确定”按钮完成操作。

   * 若本次更新涉及 `version` 参数，平台将生成新的 A2A 智能体版本，并自动将其设为默认版本，供智能体正常调用。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_133358f37575f7893799a282320101e9.png)

   * 若本次更新不涉及 `version`  参数，平台将覆盖当前版本参数配置。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_efb5bd5caab7927167b77550685203ed.png)
