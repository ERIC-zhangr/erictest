当通过 AgentCard 注册的 A2A 智能体发生托管域名迁移、路径调整或环境切换时，您可以更新智能体的 AgentCard 地址。更新后，平台将通过新地址读取智能体信息。本文介绍如何更新 A2A 智能体的 AgentCard 地址。

## 背景信息

AgentCard 是 A2A 协议中的标准化智能体描述文档，用于声明智能体身份、能力、服务端点和交互要求。AgentCard 地址是平台获取该描述文档的来源地址。当 AgentCard 的托管域名、文件路径、网关入口或部署环境发生变化时，需要及时更新已注册智能体的 AgentCard 地址，避免平台读取到失效或非预期的智能体信息。

## 前提条件

已注册来源为 **自定义**，且导入方式为 **AgentCard** 的 A2A 智能体。[了解更多](https://www.volcengine.com/docs/86681/2229304)

## 操作说明

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“基础组件 \> A2A 中心”。

3. 在 A2A 智能体空间下拉框，选择目标智能体空间。

4. 单击目标智能体名称，单击右上角“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4f622b448b5560d157394dc0295a0190.png)

5. 保持“导入方式”为“AgentCard”，并在“AgentCard 地址”区域中输入新的 AgentCard 地址。

6. 单击“立即注册”按钮，并在确认页面单击“确定”按钮，完成操作。
