---
title: "使用 Gemini 进行批量推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference?hl=zh-cn
---

> 如需查看使用批量推理的示例，请在以下其中一种环境中运行“使用 Gemini API 进行批量预测简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

借助 Gemini 的批量推理（以前称为批量预测），您可以异步、高吞吐量且经济高效地进行推理，满足大规模数据处理需求。本指南将详细介绍批量推理的价值、运作方式、限制以及可获得最佳效果的最佳实践。

## 为何使用批量推理？

在许多实际应用场景中，您不需要语言模型立即做出回答。相反，您可能需要高效且经济实惠地处理大量提示数据集。这正是批量推理的优势所在。

**主要优势包括以下各项：**

- **经济高效：**与实时推理相比，批处理的费用可享受 50% 的折扣，非常适合大规模的非紧急任务。
  对于 Gemini 2.5 及更高版本的模型，[隐式缓存](../context-cache/context-cache-overview.md#implicit-caching)默认处于启用状态，与标准输入 token 相比，缓存的输入 token 可享受 90% 的折扣：

  如需了解特定模型的费率，请参阅 [Gemini Enterprise Agent Platform 价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)。

  - **Gemini 3 及更高版本的模型**：对于受支持的模型，缓存折扣和批处理折扣可以叠加，与标准输入 token 相比，缓存输入 token 的总折扣为 95%。
  - **Gemini 2.5 模型**：缓存和批处理折扣不叠加。90% 的缓存命中率折扣优先于批量折扣。

- **高速率限制**：与实时 Gemini API 相比，以更高的速率限制在单个批量中处理数十万个请求。
- **简化工作流**：您无需管理由单个实时请求组成的复杂流水线，只需提交一个批量作业，并在处理完成后检索结果。该服务将处理格式验证、并行处理请求以实现并发处理，并自动重试，力求在 **24 小时**内完成处理，从而实现高完成率。

批量推理针对**大规模处理任务**进行了优化，例如：

- **内容生成**：批量生成商品说明、社交媒体帖子或其他创意文本。
- **数据注释和分类：**对用户评价进行分类、对文档进行分类，或对大量文本进行情感分析。
- **离线分析**：总结文章、从报告中提取关键信息或大规模翻译文档。
- **嵌入生成：**为大型文档语料库生成向量嵌入，以支持语义搜索、检索和聚类工作负载。

## 支持批量推理的 Gemini 模型

以下基础 Gemini 模型和调优的 Gemini 模型支持批量推理：

> **注意：**调优后的 Gemini 3 及更高版本模型不支持批量推理。

#### 点击即可展开支持的模型

- [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md)
- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md)
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md)
- [Gemini 3 Pro Image](../gemini/3-pro-image.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash 图片](../gemini/2-5-flash-image.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

## 支持批量推理的嵌入模型

批量推理也适用于嵌入模型：

- **Gemini 嵌入模型**（预览版）：`gemini-embedding-001` 和 `gemini-embedding-2`。每个批量作业最多支持 1,000,000 行，每个项目最多支持队列中的 10,000 个并发批量作业。
- **旧版文本嵌入模型**：所有稳定版，包括 `text-embedding-004`、`text-embedding-005` 和 `text-multilingual-embedding-002`。每个请求最多可包含 30,000 项提示。

嵌入批量作业使用的输入和输出架构与 Gemini 文本生成批量作业不同，并且[配额和限制](../../index.md#quotas-and-limits)中的请求限制不适用于嵌入批量作业。如需了解所需的 JSONL 架构、每个模型的配置选项和示例，请参阅[获取批量嵌入推理结果](../embeddings/batch-prediction-genai-embeddings.md)。

## 全球端点模型支持

批量推理支持为基础 Gemini 模型使用[全球端点](../../resources/locations.md#global-endpoint)。它不支持经过调优的 Gemini 模型的全球端点。

全球端点可使用您所用模型支持的任何区域来处理请求，从而有助于提高整体可用性。请注意，它不支持数据驻留要求。如果您有数据驻留要求，请使用区域端点。

## 配额和限制

虽然批量推理功能强大，但请务必注意以下限制。

- **配额**：您的用量没有预定义的配额限制。相反，批量服务提供对大型共享资源池的访问权限，并根据资源可用性和该模型所有客户的实时需求动态分配资源。当更多客户处于活跃状态且我们的容量达到饱和时，您的批量请求可能会因容量不足而排队。
- **排队时间**：当我们的服务遇到高流量时，您的批量作业将排队等待容量。作业在队列中最多保留 72 小时，然后过期。
- **请求限制**：单个批量作业最多可包含 20 万个请求。如果您使用 Cloud Storage 作为输入，则文件大小上限为 1GB。嵌入模型具有不同的请求限制。如需了解详情，请参阅[支持批量推理的嵌入模型](../../index.md#embedding-models-that-support-batch-inference)。
- **处理时间**：批量作业是异步处理的，不适合实时应用。大多数作业会在开始运行后的 24 小时内完成（不包括排队时间）。24 小时后，未完成的作业将被取消，您只需为已完成的请求付费。
- **已取消的作业**：您可以随时取消批量推理作业。取消作业后，所有剩余工作都会取消，并且系统会返回所有已完成的工作。您只需为已完成的工作付费。
- **不支持的功能**：批量推理不支持[预配吞吐量](../provisioned-throughput.md)、[显式缓存](../context-cache/context-cache-overview.md#explicit-caching)或 [RAG](../../build/rag-engine/rag-overview.md)。
  Gemini 2.0 Flash 或 Gemini 2.0 Flash-Lite 不支持批量推理隐式缓存。
- **图片输出**：批量推理仅支持默认的 1K 分辨率。
  不支持 2K 和 4K 输出。

> **注意**：批量推理不属于[涵盖的服务](https://cloud.google.com/vertex-ai/sla?hl=zh-cn)，并且已从任何服务等级协议 (SLA) 的服务等级目标 (SLO) 中排除。

## 最佳做法

为了充分利用 Gemini 进行批量推理，我们建议您遵循以下最佳实践：

- **合并作业**：为了最大限度地提高吞吐量，请在系统限制范围内将较小的作业合并为一个较大的作业。例如，提交一个包含 200,000 个请求的批量作业比提交 1,000 个作业（每个作业包含 200 个请求）的吞吐量更高。避免运行请求数少于 1,000 的作业，因为每个作业的固定开销会占用其大部分运行时间。
- **规划队列周转时间：**将大量作业排队不会使单个作业运行速度变慢，但会增加完成所有作业所需的总时间。如需更快地完成工作负载，请将请求合并为更少、更大的批量作业。
- **监控作业状态：**您可以使用 API、SDK 或界面监控作业进度。如需了解详情，请参阅[监控作业状态](batch-inference/new-job-from-cloud-storage.md#monitor)。如果作业失败，请查看错误消息，以诊断和排查问题。
- **优化费用：**对于不需要立即响应的任务，可以利用批处理提供的费用节省优势。

## 后续步骤

- [使用 Cloud Storage 创建批量作业](batch-inference/new-job-from-cloud-storage.md)
- [使用 BigQuery 创建批量作业](batch-inference/new-job-from-bigquery.md)
- [获取批量嵌入推理结果](../embeddings/batch-prediction-genai-embeddings.md)
