---
title: "管理 RAG 知识库（语料库）"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

本页面介绍了如何通过执行语料库管理和文件管理来管理 RAG 任务的语料库。

## 语料库管理

语料库（也称为索引）是文档或信息来源的集合。可以查询语料库，以检索生成回答所需的相关上下文。首次创建语料库时，该过程可能需要额外花费一分钟来完成。

支持以下语料库操作：

| 操作 | 说明 | 参数 | 示例 |
| --- | --- | --- | --- |
| 创建 RAG 语料库。 | 创建 RAG 语料库以导入或上传文档。 如果您在使用 VPC-SC，并且是首次调用 `createRagCorpus`，而该调用返回了错误，那么只需等待几分钟，然后重试即可。 | [创建参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora/create.md) [创建参数 v1](../../reference/rest/v1/projects.locations.ragCorpora/create.md) |  |
| 更新 RAG 语料库。 | 更新之前创建的 RAG 语料库以导入或上传文档。 | [更新参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora/patch.md) [更新参数 v1](../../reference/rest/v1/projects.locations.ragCorpora/patch.md) |  |
| 列出 RAG 语料库。 | 列出所有 RAG 语料库。 | [列出参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora/list.md) [列出参数 v1](../../reference/rest/v1/projects.locations.ragCorpora/list.md) |  |
| 获取 RAG 语料库。 | 获取描述 RAG 语料库的元数据。 | [获取参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora/get.md) [获取参数 v1](../../reference/rest/v1/projects.locations.ragCorpora/get.md) |  |
| 删除 RAG 语料库。 | 删除 RAG 语料库。 | [删除参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora/delete.md) [删除参数 v1](../../reference/rest/v1/projects.locations.ragCorpora/delete.md) |  |

不支持对语料库执行并发操作。如需了解详情，请参阅 [v1beta1 的 RAG API 参考文档](../../reference/rest/v1beta1/projects.locations.ragCorpora.md)或 [v1 的 RAG API 参考文档](../../reference/rest/v1/projects.locations.ragCorpora.md)。

### 文件管理

支持以下文件操作：

| 操作 | 说明 | 参数 | 示例 |
| --- | --- | --- | --- |
| 上传 RAG 文件。 | 上传包含额外信息（用于为 LLM 提供上下文）的本地存储空间中的文件，以生成更准确的回答。 | [上传参数 v1beta1](../../reference/rest/v1beta1/media/upload.md) [上传参数 v1](../../reference/rest/v1/media/upload.md) |  |
| 导入 RAG 文件。 | 将一组文件从其他存储空间导入到存储位置。 | [导入参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import.md) [导入参数 v1](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/import.md) |  |
| 列出 RAG 文件。 | 列出 RAG 语料库中的所有文件。 | [列出参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list.md) [列出参数 v1](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/list.md) |  |
| 获取 RAG 文件。 | 获取供 LLM 使用的 RAG 文件的详细信息。 | [获取参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/get.md) [获取参数 v1](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/get.md) |  |
| 删除 RAG 文件。 | 从 RAG 语料库中删除文件。 | [删除参数 v1beta1](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/delete.md) [删除参数 v1](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/delete.md) |  |

## 后续步骤

- [Gemini Enterprise Agent Platform 上的 RAG 引擎配额](../../models/quotas.md#rag-engine-quotas)
- 如需详细了解 Gemini Enterprise Agent Platform 上的 RAG 引擎，请参阅以下内容：

  - [`RagEngineConfig`](../../reference/rest/v1/RagEngineConfig.md)
  - [`RagChunk`](../../reference/rest/v1/RagChunk.md)
  - [`RagContexts`](../../reference/rest/v1/RagContexts.md)
  - [`RagFileTransformationConfig`](../../reference/rest/v1/RagFileTransformationConfig.md)
  - [`RagQuery`](../../reference/rest/v1/RagQuery.md)
