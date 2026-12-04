---
title: "快速入门：使用 Agent Studio 向 Gemini 发送文本提示"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart?hl=zh-cn
---

您可以使用 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/?hl=zh-cn) 来设计、测试和管理发送给 Google 的 [Gemini](../models/google-models.md) 大语言模型 (LLM) 以及合作伙伴模型和开放模型的提示。Agent Studio 支持在 Agent Platform 上以[模型即服务 (MaaS)](../models/partner-models/use-partner-models.md) 形式提供的某些合作伙伴模型和开放模型，例如 Anthropic Claude 模型和 Meta 的 Llama 模型。

> **注意：**首次使用合作伙伴模型和开放模型时，Agent Platform 会提示您接受提供商的条款及条件。您必须为每个合作伙伴和开放模型提供商均完成一次此操作，才能开始使用其模型。

在本快速入门中，您会执行以下操作：

- 使用生成式 AI 提示库中的示例将这些提示发送到 Agent Platform API，包括以下提示：

  - 文本总结提示
  - 代码生成提示

- 查看用于生成回答的代码。

## Agent Studio 中的提示示例

提示是一条自然语言请求，会提交到语言模型，让模型生成回答。提示可以包含问题、指令、情境信息、[少样本示例](../models/prompts/introduction-prompt-design.md#few_shot_examples)，以及要求模型补全的不完整输入。模型收到提示后，可以生成文本、嵌入、代码、图片、视频和音乐等，具体取决于所用的模型类型。

[Agent Studio](https://console.cloud.google.com/agent-platform/studio/?hl=zh-cn) [提示库](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery?hl=zh-cn)中的示例提示经过预先设计，用于帮助演示模型功能。每个提示都预配置了指定的模型和参数值，因此您只需打开示例提示，然后点击**提交** send 即可生成回答。

## 使用文本提示词测试 Gemini 模型

向 Agent Platform API 发送总结文本提示词。总结任务会从文本中提取最重要的信息。可以在提示中提供信息来帮助模型生成总结，也可以要求模型自行生成总结。

1. 在 Google Cloud 控制台中，打开智能体平台部分中的**提示库**页面。

   [前往提示库](https://console.cloud.google.com/agent-platform/studio/prompt-gallery?hl=zh-cn)
2. 在**任务**下拉菜单中，选择**总结**。
3. 打开**音频总结**卡片。

   此示例提示包含一个音频文件，并要求模型以项目符号列表的形式总结文件内容。
4. 请注意，在设置面板中，模型的默认值已设置为 **gemini-3.7-flash**。您可以在**模型设置**面板中选择其他 Gemini 模型。
5. 点击**提交** send 以生成总结。

   输出内容会显示在回答中。
6. 如需查看用于生成转写总结的 Gemini Enterprise Agent Platform 代码，请点击**代码**。

   在**获取代码**面板中，您可以选择以自己偏好的编程语言来获取提示对应的示例代码，也可以在 Colab Enterprise 笔记本中打开 Python 代码。

## 使用代码生成提示测试 Gemini 模型

向 Agent Platform API 发送代码生成提示。代码生成任务会根据自然语言说明生成相应的代码。

1. 在 Google Cloud 控制台中，打开智能体平台部分中的**提示库**页面。

   [前往提示库](https://console.cloud.google.com/agent-platform/studio/prompt-gallery?hl=zh-cn)
2. 在**任务**下拉菜单中，选择**代码**。
3. 打开**根据注释生成代码**卡片。

   此示例提示包含一条[系统指令](../models/prompts/system-instruction-introduction.md)，用于告知模型如何提供回答，此外还包含一些不完整的 Java 方法。
4. 请注意，在设置面板中，模型的默认值已设置为 **gemini-3.7-flash**。您可以在**模型设置**面板中选择其他 Gemini 模型。
5. 如需通过在标记为 `<WRITE CODE HERE>` 的区域中生成代码来补全每种方法，请点击**提交** send。

   输出内容会显示在回答中。
6. 如需查看用于生成代码的 Gemini Enterprise Agent Platform 代码，请点击**代码**。

   在**获取代码**面板中，您可以选择以自己偏好的编程语言来获取提示对应的示例代码，也可以在 Colab Enterprise 笔记本中打开 Python 代码。

## 提示工作区中的自动意图检测

在 Agent Studio 中聊天或测试提示时，后台 intent 检测功能会自动评估每条提交的消息，以识别您是打算构建自主智能体还是应用。如果检测到意图，系统会显示一个情境横幅，其中包含一键式操作，可将您的请求转换为适当的构建器。

### 意图检测的工作原理

每次您在对话提示词工作区中提交消息时，后台评估都会处理您的输入：

- 检测到智能体意图：系统会显示一个横幅，其中包含**创建智能体**操作。

  - 如果检测引擎有足够的上下文来确定您要构建哪种智能体，它会将您定向到智能体设计器，并自动提交您的种子提示，以立即开始构建智能体。
  - 画布打开后，会显示生成的指令、系统配置和预先附加的工具，供您进一步修改。

- 检测到应用意图：系统会显示一个横幅，其中包含**创建应用**操作。

  - 点击操作按钮可前往 App Builder 界面。
  - 如果上下文可用，系统会使用提示详情预先填充提示字段。
  - 与智能体流程不同，App Builder 绝不会自动提交构建；它会停留在页面上，以便您查看并手动提交提示。

### 结算和价格

每次后台 intent 检测评估都会向您的 Google Cloud账号收费：

- 使用的模型：意图检测由 Gemini 3.5 Flash-Lite 提供支持，这是一款经过优化的轻量级模型。
- 费用：由于模型轻量，因此每次检测的费用极低。每次消息评估大约 0.002 美元。
- 标准推理费用会分别应用于您的主要提示和回答。

### 创建使用 intent 检测的代理

如需使用自动意图检测功能通过聊天会话创建智能体，请执行以下操作：

1. 在 Google Cloud 控制台中，

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/?hl=zh-cn)
2. 在导航菜单中，依次点击 **Studio** > **+ 新建** > **对话** > **新对话**。
3. 在工作区底部的提示字段中，输入一条提示，明确说明您要构建智能体，并描述智能体的用途和任务。

   > **注意：**只有当您表达明确的代理构建意图时，该横幅才会显示。
4. 点击**提交** send。
5. 回答开始后，找到提示字段上方的意图检测横幅。
6. 在横幅中，点击**创建代理**。
7. 在确认对话框中，点击以继续。Agent Studio 会在 **Agent Designer** 中打开可视化画布，并初始化智能体流程。
8. 在侧边栏中，查看并配置已填充的设置：

  - **详细信息**：修改智能体名称和说明。
  - **指令**：查看并调整系统指令。
  - **工具**：验证和配置附加工具（例如 Google 搜索）。

### 使用 intent 检测功能创建应用

如需使用自动意图检测功能通过聊天会话创建应用，请执行以下操作：

1. 在 Google Cloud 控制台中，

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/?hl=zh-cn)
2. 在导航菜单中，依次点击 **Studio** > **+ 新建** > **对话** > **新对话**。
3. 在工作区底部的提示字段中，输入一条提示，明确说明您要构建应用的意图，并附上应用的说明。

   > **注意：**只有当您明确表示要构建应用时，该横幅才会显示。
4. 点击**提交** send。
5. 当 intent 检测横幅出现在提示字段上方时，点击**创建应用**。Agent Studio 会打开 **App Builder** 工作区，并在输入字段中预先填充您的提示。
6. 根据需要查看和修改提示文本。
7. 在提示字段中，点击**提交** send 以启动应用构建流程。

### 停用意图检测

如果您想在聊天时阻止后台评估并避免产生每条消息的检测费用，请执行以下操作：

1. 在 Google Cloud 控制台中，

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/?hl=zh-cn)
2. 在导航菜单中，依次点击 **Studio** > **+ 新建** > **对话** > **新对话**。
3. 在工作区标题中，点击**设置**（齿轮图标）。
4. 在设置菜单中，找到**检测构建 intent** 设置。
5. 点击切换开关，将其切换到关闭位置。

停用后，系统不会运行后台检测，不会显示建议横幅，也不会收取检测费用。

## 后续步骤

        概览

### [构建概览](../build.md)

了解如何在 Google Agent Platform 中构建代理。

        指南

### [Agent Studio 功能](agent-studio-capabilities.md)

了解 Agent Studio 的功能。

        指南

### [将提示部署为 Web 应用](deploy-vais-prompt.md)

按照指南，在 Agent Studio 中将提示部署为 Web 应用。
