---
title: "使用 RAG 将回答接地"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag?hl=zh-cn
---

接地是一项技术，可用于帮助模型生成更值得信赖、更有帮助且更符合事实的回答。当您对生成式 AI 模型的回答进行接地时，就是将其连接到可验证的信息来源。如要实现接地，您必须检索相关来源数据。建议的最佳实践是使用检索增强生成 (RAG) 技术。检索通常通过搜索引擎完成，该引擎会使用一种嵌入了源文本语义的索引。

此外，也有一些服务和组件 API 可实现 RAG 生命周期，例如 Agent Search on Gemini Enterprise Agent Platform Builder API，该 API 支持混合搭配式构建。通过混合搭配式构建，您可以使用以下任意服务或 API 实现 RAG 解决方案：

- **Grounding Generation API**：您可以使用此 API 实现接地，也可以链接到检索提供方来完成 RAG 生命周期。
- **文档布局解析器**：此解析器融合了 Document AI 和 Gemini 在文档理解领域的精华技术。如需详细了解布局解析器，请参阅[使用布局解析器](../../build/rag-engine/layout-parser-integration.md)。
- **Gemini Enterprise Agent Platform Vector Search**：此搜索服务性能出色，并使用高质量的向量数据库。
- **Check Grounding API**：此 API 会将 RAG 输出与检索到的事实进行比较，确保所有陈述均已接地，之后才会向用户返回回答。

## 使用 Gemini Enterprise Agent Platform 上的 RAG Engine 将回答接地

如要使用 RAG Engine 将回答接地，您必须创建提示。执行以下操作：

1. 在 Google Cloud 控制台中，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt?hl=zh-cn)
2. 在侧边栏中，在**模型设置**下，前往**接地**部分，然后开启**您的数据**切换开关。
3. 在配置窗格中，选择 **RAG Engine** 作为接地来源。
4. 从**语料库**列表中，选择您的语料库名称。
5. 在 **Top-K 相似度**字段中，选择默认值 **20**。
6. 点击**保存**。

## 后续步骤

- 如需详细了解 Responsible AI 及其安全性过滤机制，请参阅 [Responsible AI 最佳实践和 Gemini Enterprise Agent Platform 的安全性过滤机制](../responsible-ai.md)。
- 如需详细了解 RAG Engine 如何实现 RAG，请参阅 [RAG Engine](../../build/rag-engine/rag-overview.md)。
