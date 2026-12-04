---
title: "API 与参考"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供模型 API、平台 REST 和 RPC API、客户端库以及命令行工具，用于构建、部署和管理 AI 智能体、生成式 AI 应用和机器学习工作流。本页面重点介绍了关键模型 API 参考文档（例如 GenerateContent API、Interactions API、Gemini Live API 以及用于嵌入、调优和评估的 API），以及整个 Agent Platform 中的 RAG 和平台 SDK 参考文档。

## 模型 API

与 Gemini 和其他生成式 AI 模型交互，以进行文本和多模态生成、实时流式传输、嵌入、自定义和评估。

### [GenerateContent API](reference/models/inference.md)

使用 Gemini 模型在标准或流式回答中生成文本和多模态内容。

### [Interactions API](reference/models/interactions-api.md)

使用统一、有状态且流式传输的接口与模型和智能体进行交互。

### [Gemini Live API](reference/models/live-api.md)

与 Gemini 模型进行低延迟的双向语音和视频互动。

### [Embeddings API](reference/models/text-embeddings-api.md)

生成文本和多模态嵌入，用于语义搜索、分类和检索。

### [Tuning API](reference/models/tuning.md)

使用监督式微调自定义模型行为。

### [生成式 AI 评估 API](reference/models/evaluation.md)

使用评分标准和指标以编程方式评估生成式 AI 模型和代理。

## RAG API

使用检索增强生成 (RAG) 技术，让模型回答有据可依，并将智能体连接到外部数据源。

### [RAG API v1](reference/models/rag-api-v1.md)

使用 RAG 引擎管理 RAG 语料库、导入文件并检索相关上下文。

### [RAG 的检索和生成输出](reference/models/rag-output-explained.md)

了解检索查询和接地生成回答的结构。

## 平台 API

使用 SDK、命令行工具和服务级 API 管理 Agent Platform 资源、基础设施和开发者环境。

### [客户端库](models/sdks/overview.md)

使用 Google Gen AI SDK 和 Agent Platform SDK（支持 Python、Go、Java、Node.js 和 C#）进行构建。

### [REST API 参考文档](reference/rest.md)

探索 Agent Platform 服务的所有 HTTP REST 资源和方法。

### [RPC API 参考文档](reference/rpc.md)

查看 Agent Platform 的 gRPC 服务定义和协议缓冲区消息。

### [gcloud CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/ai?hl=zh-cn)

通过命令行管理 Agent Platform 资源。

### [Agent Platform 快速模式](reference/express-mode/api-reference.md)

使用简化的 REST 端点和 API 密钥，对生成式 AI 功能进行原型设计和测试。

### [MCP 参考文档](reference/use-agent-platform-mcp.md)

将 Model Context Protocol (MCP) 客户端和代理连接到 Agent Platform 工具。

### [智能体检索](build/vector-search-2/reference/rest.md)

构建、管理和查询大规模向量相似度搜索索引。

### [Agent Gateway](https://docs.cloud.google.com/service-mesh/docs/reference/network-services/rest/v1/projects.locations.agentGateways?hl=zh-cn)

配置和管理智能体、MCP 服务器和外部工具之间的网络流量。

### [Agent Platform Workbench](notebooks/workbench/reference.md)

使用 REST、RPC、CLI 和客户端库管理笔记本实例和开发环境。
