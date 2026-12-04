---
title: "保存和共享提示"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompt-sharing?hl=zh-cn
---

本文档介绍了如何在 Agent Studio 中保存和共享提示。
借助共享提示，您可以与团队成员协作，确保提示的一致性，并为各种任务构建有效的提示库。

共享功能的运作方式如下：

- 默认情况下，所有 Gemini Enterprise Agent Platform 用户 (`roles/aiplatform.user`) 都可以完全访问项目中的所有已保存提示。除非组织或项目对已保存的提示或数据集等特定资源施加了限制，否则无需与项目中的其他用户共享已保存的提示。
- Agent Platform 管理员 (`roles/aiplatform.admin`) 可以分享任何提示，Agent Platform 用户可以分享他们创建的提示。
- 只有 Agent Platform 用户可以分享提示。如果外部用户受邀协作处理提示，则无法与其他用户共享该提示。
- 提示共享是按提示进行的，而不是按项目进行的。受邀用户只能访问他们受邀参与协作的提示。他们无法访问项目中的其他提示。

## 保存提示

如需保存提示以供日后使用或分享，请执行以下操作：

1. 前往 Agent Studio。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)
2. 撰写新提示或打开现有提示，然后点击 发送 **提交**。
3. 点击 save 保存按钮。

## 分享已保存的提示

如需分享已保存的提示，请执行以下操作：

1. 在 Agent Studio 中，前往**提示管理**或**聊天 Playground**

   [前往“提示管理”](https://console.cloud.google.com/agent-platform/studio/saved-prompts?hl=zh-cn)

   [前往聊天 Playground](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)
2. 打开已保存的提示，然后点击 share
   **分享**按钮。

   如果成功启用提示共享，您将看到类似于以下内容的窗口：

   ![提示共享窗口](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing.png?hl=zh-cn)

   共享提示后，共享提示的接收者会收到一封电子邮件通知，类似于以下内容：

   ![提示分享邮件](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing-email.png?hl=zh-cn)

## 停止共享提示

如需撤销对提示的访问权限，请执行以下操作：

1. 打开已保存的提示，然后点击 share **分享**按钮。
2. 在相应主账号旁边，选择**移除**，然后点击**保存**。

   ![提示共享停止共享](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing-stop-sharing.png?hl=zh-cn)

   请注意，删除已保存的提示会自动撤销所有分享对象的访问权限。

## 后续步骤

        窗口概览

### [Agent Studio 功能](../agent-studio/agent-studio-capabilities.md)

Agent Studio 中实现的关键功能，这些功能有助于将创新想法转化为生成式 AI 解决方案。

        指南

### [从 Google AI Studio 迁移到 Agent Platform](migrate/migrate-google-ai.md)

有关如何将 Google AI Studio 项目迁移到 Agent Studio 的信息。

        教程

### [将 Agent Studio 提示部署为 Web 应用](../agent-studio/deploy-vais-prompt.md)

了解如何使用 Agent Studio 创建包含提示变量的提示；将提示部署为 Web 应用；以及部署、监控和测试应用。
