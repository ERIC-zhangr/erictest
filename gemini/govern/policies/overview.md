---
title: "政策概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview?hl=zh-cn
---

> **注意：**我们建议您改为[使用 Unified Access Policies (UAP)](overview-uap.md) 来管理对 Agent Gateway 的访问权限。

您可以定义、应用和管理用于控制代理互动的政策。

通过使用**政策**页面，您可以执行以下操作：

- [使用 Identity and Access Management (IAM) 政策来管理智能体通信](iam-overview.md)。
- [使用语义治理政策来治理智能体与 MCP 服务器及其他工具之间的流量](semantic-governance-overview.md)。

## 使用 IAM 政策来管理智能体通信

您可以创建 IAM 允许政策和拒绝政策，Agent Gateway 会使用这些政策来更安全地管理智能体与其他服务（包括其他智能体、MCP 服务器和端点）之间的智能体通信。Agent Gateway 使用 Identity-Aware Proxy (IAP) 强制执行政策。

如需详细了解 Agent Gateway 的 IAM 政策，请参阅 [IAM 政策概览](iam-overview.md)。如需创建 IAM 政策，请参阅[创建 IAM 政策](configure-iam-policies.md)。

## 使用语义治理政策

语义治理政策提供了一个基于自然语言的安全和合规层，有助于确保 AI 智能体的工具调用符合用户意图和组织业务限制。IAM 等安全机制是静态的，而语义治理政策则通过允许管理员使用自然语言约束条件 (NLC) 定义安全和业务规则，来应对大语言模型 (LLM) 的非确定性。

如需详细了解语义治理政策，请参阅[语义治理政策概览](semantic-governance-overview.md)。如需配置语义治理政策，请参阅[配置语义治理政策](configure-semantic-governance.md)。

## 后续步骤

        Codelab

### [Codelab：保护跨云智能体 AI 应用](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic?hl=zh-cn)

如需了解如何保护智能体应用，请参阅“保护跨云智能体 AI 应用”Codelab。

        概览

### [Agent Gateway 概览](../gateways/agent-gateway-overview.md)

简要了解 Agent Gateway。

        指南

### [安全控制](../../models/security-controls.md)

了解 Google Agent Platform 的安全控制措施。
