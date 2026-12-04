---
title: "将嵌入模型与 RAG 引擎搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

本页介绍了可供选择的嵌入模型，并展示了如何使用嵌入模型创建 RAG 语料库。在 RAG 语料库的整个生命周期内，您的嵌入模型与 RAG 语料库之间的关联将保持不变。

## 嵌入简介

嵌入是输入的数值表示法。您可以在应用中使用嵌入来识别复杂含义和语义关系，以及处理和生成语言。

嵌入的工作原理是将文本、图片和视频转换为浮点数组（称为向量）。嵌入空间中两个向量越接近，它们的输入就越相似。

嵌入模型是语义检索系统的重要组成部分。检索系统的性能取决于嵌入模型映射数据中关系的程度。

## 嵌入模型选项

RAG Engine 实现了检索增强生成 (RAG)，并为您提供了以下可在 RAG 语料库中使用的嵌入模型：

| 嵌入模型类型 | 说明 |
| --- | --- |
| Gemini Enterprise Agent Platform 文本嵌入模型 | 由发布商（例如 Google）训练的模型。这些模型是在大量文本数据集上进行训练的，可为许多任务提供强大的基础。 |
| 经过微调的 Agent Platform 文本嵌入模型 | Agent Platform 文本嵌入模型经过微调，可具备专业知识或高度量身定制的性能。 |
| OSS 嵌入模型 | 仅提供英语版本和多语言变体的第三方开源嵌入模型。 |

## 支持的嵌入模型

嵌入模型用于创建语料库，并在生成回答期间用于搜索和检索。本部分列出了支持的嵌入模型。

| 模型版本 | 说明 |
| --- | --- |
| `text-embedding-005` | 默认嵌入模型。 建议与 RAG 语料库搭配使用。 |
| `text-embedding-004` | `text-embedding-004` 可直接通过嵌入 API 访问，在 Model Garden 中不可用。 |
| `text-multilingual-embedding-002` | 建议与 RAG 语料库搭配使用。 |

### 开源嵌入模型

还支持以下开放嵌入模型。您可以在 [Model Garden](../../models/model-garden/explore-models.md) 中找到这些模型。

- `e5-base-v2`
- `e5-large-v2`
- `e5-small-v2`
- `multilingual-e5-large`
- `multilingual-e5-small`

## 使用 Agent Platform 文本嵌入模型

Agent Platform 文本嵌入 API 支持多种嵌入模型，这些模型会生成一个 768 维的*密集嵌入向量*。与倾向于将字词直接映射到数字的稀疏向量不同，密集嵌入会存储文本的含义。在生成式 AI 中使用密集向量嵌入的优势在于，您可以更好地搜索与查询含义相符的段落，而不是搜索直接的字词或语法匹配项，即使段落不使用相同的语言也是如此。

如需查看支持的模型列表，请参阅[嵌入模型](../../models/model-versions.md#embeddings-models)。

### Gecko 模型

Gecko 模型提供英语版和多语言版。与经过微调的 Gecko 模型不同，发布商 Gecko 模型不需要部署，因此是与 RAG Engine 搭配使用的首选模型集。

如需确定使用的默认嵌入模型，或者您需要建议与 RAG 语料库搭配使用的 Gecko 模型列表，请参阅[支持的嵌入模型](../../index.md#supported-embedding-models)。

### Gecko 模型停用时

发布商 Gecko 模型可能会停用。如果发生这种情况，发布商 Gecko 模型无法与 RAG Engine 搭配使用，即使是停用之前创建的 RAG 语料库也是如此。当 Gecko 模型停用时，您必须迁移 RAG 语料库，这意味着您需要创建新的 RAG 语料库并重新导入数据。另一种方法是使用经过微调的 Gecko 模型或自行部署的 OSS 嵌入模型，这些模型在停用后仍受支持。

### 使用发布方 Gecko 模型创建 RAG 语料库

以下代码示例演示了如何使用发布商 Gecko 模型创建 RAG 语料库。

### curl

```bash
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Set this to your choice of publisher Gecko model. Note that the full resource name of the publisher model is required.
  // Example: projects/${PROJECT_ID}/locations/us-central1/publishers/google/models/text-embedding-004
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_embedding_model_config" : {
              "vertex_prediction_endpoint": {
                    "endpoint": '\""${ENDPOINT_NAME}"\"'
              }
        }
  }'
```

### Agent Platform SDK for Python

```python
  import vertexai
  from vertexai import rag

  # Set Project
  PROJECT_ID = "YOUR_PROJECT_ID"
  vertexai.init(project=${PROJECT_ID}, location="us-central1")

  # Configure a Google first-party embedding model
  embedding_model_config = rag.RagEmbeddingModelConfig(
        publisher_model="publishers/google/models/text-embedding-004"
  )

  # Name your corpus
  DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

  rag_corpus = rag.create_corpus(
        display_name=DISPLAY_NAME, rag_embedding_model_config=embedding_model_config
  )
```

## 使用经过微调的 Agent Platform 文本嵌入模型

虽然基础发布商模型是基于大量文本数据集进行训练的，并且为许多任务提供了强大的基础，但在某些情况下，您可能需要模型具备专业知识或高度量身定制的性能。在这种情况下，模型调优可让您使用相关数据微调模型的表示法。这种方法的另一个好处是，在对模型进行微调后，生成的图片归您所有，并且不会受到 Gecko 模型弃用的任何影响。所有经过微调的 Gecko 嵌入模型都会生成具有 768 维向量的嵌入。如需详细了解这些模型，请参阅[获取文本嵌入](../../models/embeddings/get-text-embeddings.md)。

如需详细了解如何调优嵌入模型，请参阅[调优文本嵌入](../../models/tuning/embeddings.md)。

以下代码示例演示了如何使用已部署且经过微调的 Gecko 模型创建 RAG 语料库。

### curl

```bash session
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Your Agent Platform endpoint resource with the deployed fine-tuned Gecko model
  // Example: projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_embedding_model_config" : {
                "vertex_prediction_endpoint": {
                      "endpoint": '\""${ENDPOINT_NAME}"\"'
                }
        }
    }'
```

### Agent Platform SDK for Python

```python
  import vertexai
  from vertexai import rag

  # Set Project
  PROJECT_ID = "YOUR_PROJECT_ID"
  vertexai.init(project=${PROJECT_ID}, location="us-central1")

  # Your Vertex Endpoint resource with the deployed fine-tuned Gecko model
  ENDPOINT_ID = "YOUR_MODEL_ENDPOINT_ID"
  MODEL_ENDPOINT = "projects/${PROJECT_ID}/locations/us-central1/endpoints/${ENDPOINT_ID}"

  embedding_model_config = rag.RagEmbeddingModelConfig(
      endpoint=${MODEL_ENDPOINT},
  )

  # Name your corpus
  DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

  rag_corpus = rag.create_corpus(
      display_name=${DISPLAY_NAME}, rag_embedding_model_config=embedding_model_config
  )
```

## 使用 OSS 嵌入模型

RAG 引擎支持仅提供英语版本和多语言变体的第三方开源嵌入模型。下表列出了支持的 E5 模型。

| 模型版本 | 基本模型 | 参数 | 嵌入维度 | 仅支持英语 |
| --- | --- | --- | --- | --- |
| `e5-base-v2` | `MiniLM` | 1.09 亿 | 768 | ✔ |
| `e5-large-v2` | `MiniLM` | 3.35 亿 | 1024 | ✔ |
| `e5-small-v2` | `MiniLM` | 3300 万 | 384 | ✔ |
| `multilingual-e5-large` | `xlm-roberta-large` | 5.6 亿 | 1024 | ✗ |
| `multilingual-e5-small` | `microsoft/Multilingual-MiniLM-L12-H384` | 1.18 亿 | 384 | ✗ |

如需将 E5 模型与 RAG Engine 搭配使用，必须从 Model Garden 部署 E5 模型。如需部署 E5 模型，请参阅 Google Cloud 控制台中的 [E5 文本嵌入](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5?hl=zh-cn)。

以下代码示例演示了如何使用已部署的 E5 模型创建 RAG 语料库。

### curl

```bash
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Your Vertex Endpoint resource with the deployed E5 model
  // Example: projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME</var>}"\"',
        "rag_embedding_model_config" : {
                "vertex_prediction_endpoint": {
                      "endpoint": '\""${ENDPOINT_NAME}"\"'
                }
        }
    }'
```

### Agent Platform SDK for Python

```python
  import vertexai
  from vertexai import rag

  # Set Project
  PROJECT_ID = "YOUR_PROJECT_ID"
  vertexai.init(project=PROJECT_ID, location="us-central1")

  # Your Vertex Endpoint resource with the deployed E5 model
  ENDPOINT_ID = "YOUR_MODEL_ENDPOINT_ID"
  MODEL_ENDPOINT = "projects/{PROJECT_ID}/locations/us-central1/endpoints/{ENDPOINT_ID}"

  embedding_model_config = rag.RagEmbeddingModelConfig(
      endpoint=MODEL_ENDPOINT,
  )

  # Name your corpus
  DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

  rag_corpus = rag.create_corpus(
      display_name=DISPLAY_NAME, rag_embedding_model_config=embedding_model_config
  )
```

## 后续步骤

- [RAG Engine 的文档类型](supported-documents.md)
