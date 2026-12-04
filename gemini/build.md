---
title: "使用 Gemini Enterprise Agent Platform 进行构建"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供最全面的智能体构建方式，旨在满足您的各种需求。

您可以使用智能体开发套件 (ADK)（一个用于开发和部署 AI 智能体的开源框架），也可以使用您选择的任何其他开源框架。您可以使用 Gemini 模型或通过 Gemini Enterprise Agent Platform Model Garden 访问的任何其他模型。

Agent Platform 提供了一套 Google Cloud 工具和连接功能，包括 RAG、高级搜索、接地服务和地图。Agent Platform 还可确保无缝的生态系统集成，使智能体能够通过 Model Context Protocol (MCP) 和 Agent-to-Agent (A2A) 协议支持智能体间协作，从而在整个企业中轻松连接。

## 在控制台中创建代理

        概览

### [Agent Garden](build/agent-garden.md)

探索 Agent Garden 中的预构建智能体。

        概览

### [Agent Studio](agent-studio/design-agents.md)

使用 Agent Studio 构建智能体。

## Agent Platform 上的 Managed Agents API（预览版）

        概览

### [Agent Platform 上的 Managed Agents API 概览](build/managed-agents.md)

了解 Agent Platform 上的 Managed Agents API，这是一个配置驱动型、以 REST 为优先的环境，用于构建自主智能体。

        指南

### [创建和管理代理](build/managed-agents/create-manage.md)

了解如何使用 REST API 创建、更新、列出、获取和删除代理。

        指南

### [与代理互动](build/managed-agents/interact-with-agents.md)

了解如何在运行时与智能体互动、管理会话状态以及动态替换配置。

        参考文档

### [Agent Platform 沙盒环境中的 Managed Agents API](build/managed-agents/sandbox-environment.md)

了解隔离的沙盒容器、权限以及预安装的软件包/工具。

## 使用框架创建智能体

使用热门开源框架或 Google 提供的 ADK，通过代码优先的方法创建智能体。

### 开始使用

        快速入门

### [Agent Platform Runtime 快速入门](build/runtime/quickstart.md)

使用 Python SDK 创建智能体。

        快速入门

### [Agent Platform Runtime 快速入门](build/runtime/quickstart-adk.md)

使用智能体开发套件 (ADK) 创建智能体。

        指南

### [Agent Platform Runtime 设置](build/runtime/setup.md)

设置环境以使用 Agent Platform Runtime。

        概览

### [创建代理](build/runtime/create-an-agent.md)

了解如何使用 Agent Platform Runtime 创建智能体。

### 框架

        概览

### [智能体开发套件](build/adk.md)

使用智能体开发套件 (ADK) 创建、部署和编排智能体架构，覆盖从简单任务到复杂工作流的全场景。

        指南

### [创建 Agent2Agent 智能体](build/runtime/create-an-a2a-agent.md)

使用 Agent Platform Runtime 创建 Agent2Agent 智能体。

        指南

### [创建智能体开发套件智能体](build/runtime/create-an-adk-agent.md)

使用 Agent Platform Runtime 创建智能体开发套件智能体。

        指南

### [创建 AG2 代理](build/runtime/create-an-ag2-agent.md)

使用 Agent Platform Runtime 创建 AG2 代理。

        指南

### [创建自定义智能体](build/runtime/create-a-custom-agent.md)

使用 Agent Platform Runtime 创建自定义智能体。

        指南

### [创建 LangChain 智能体](build/runtime/create-a-langchain-agent.md)

使用 Agent Platform Runtime 创建 LangChain 智能体。

        指南

### [创建 LangGraph 智能体](build/runtime/create-a-langgraph-agent.md)

使用 Agent Platform Runtime 创建 LangGraph 智能体。

        指南

### [创建 LlamaIndex 查询流水线代理](build/runtime/create-a-llamaindex-agent.md)

使用 Agent Platform Runtime 创建 LlamaIndex Query Pipeline 智能体。

## 身份验证

        指南

### [使用三方模式 OAuth 进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-3lo?hl=zh-cn)

使用身份验证管理器通过三方模式 OAuth 对服务进行身份验证。

        指南

### [使用两方模式 OAuth 进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-2lo?hl=zh-cn)

使用两方模式 OAuth 通过身份验证管理器对服务进行身份验证。

        指南

### [使用 API 密钥进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-api-key?hl=zh-cn)

使用 API 密钥和身份验证管理器向服务进行身份验证。
