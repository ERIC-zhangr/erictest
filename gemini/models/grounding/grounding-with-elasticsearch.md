---
title: "与 Elasticsearch 进行接地"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch?hl=zh-cn
---

本页面介绍了如何使用 Elasticsearch 实例来利用数据进行接地。

## 使用 Elasticsearch 让 Gemini 接地

[接地](overview.md)是指使用公开和私有数据集来提供上下文和事实，以便让大语言模型 (LLM) 回答接地。通过使用 Elasticsearch 进行接地，您可以利用现有的 Elasticsearch 索引来帮助提高 Gemini 输出的质量和可靠性，减少幻觉并帮助确保回答与您的数据相关。这样一来，您就可以构建强大的 RAG 应用，例如：

- 生成式搜索摘要
- 可使用企业数据的问答聊天机器人
- 根据您的数据进行接地的智能体

您一次最多可以基于 10 个数据源让回答接地。您可以将“使用 Elasticsearch 进行接地”与[依托 Google 搜索进行接地](grounding-with-google-search.md)相结合，将模型与世界知识、各种主题或互联网上的最新信息相连接。

## 支持的模型

以下[模型支持使用 Elasticsearch 进行连接](../../models.md)（仅限文本输入）：

#### 点击即可展开支持的模型

- [Gemini Robotics ER 2](../gemini/robotics-er-2.md)
  预览版
- [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md)
- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Live](../gemini/3-8-live.md)
- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md)
- [Gemini 3 Pro Image](../gemini/3-pro-image.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

## 在 Elasticsearch 中设置搜索模板

本部分介绍如何使用 Elasticsearch 实例来利用存储在该实例中的数据进行接地。

### 最佳做法

为了获得最佳接地回答，请在创建搜索模板时遵循以下原则：

- 仅包含相关且有用的数据。例如，在产品目录中，指定图片网址可能无法帮助 LLM 回答有关产品属性的提示，除非提示明确要求提供网址。同样，避免输出嵌入向量。
- 接地会移除与提示相关性较低的 Elasticsearch 结果。您应提供更多 Elasticsearch 结果，以捕获所有相关上下文。
- 结果数据可以位于一个字段中，也可以分布在多个字段中。

### 示例模板

您可以使用搜索模板。不过，我们建议您使用具有 Elasticsearch 接地的通用 kNN 搜索模板。如需查看其他搜索模板，请参阅 [GitHub 代码库](https://github.com/elastic/elasticsearch-labs/tree/main/supporting-blog-content/Cloud-Vertex-AI/search-templates)。

这种基于 Gemini Enterprise Agent Platform 的语义搜索是一种通用的 kNN 搜索。

```json
    PUT _scripts/google-template-knn-multioutput
    {
      "script": {
        "lang": "mustache",
        "source": {
          "_source": {
            "excludes": [ "title_embedding", "description_embedding", "images"]
          },
            "size": "num_hits",
              "knn" : [
              {
                "field": "description_embedding",
                "k": 5,
                "num_candidates": 10,
                "query_vector_builder": {
                  "text_embedding": {
                    "model_id": "googlevertexai_embeddings_004",
                    "model_text": "query"
                  }
                },
                "boost": 0.4
              },
              {
                "field": "title_embedding",
                "k": 5,
                "num_candidates": 10,
                "query_vector_builder": {
                  "text_embedding": {
                    "model_id": "googlevertexai_embeddings_004",
                    "model_text": "query"
                }
              },
              "boost": 0.6
              }
              ]
        }
      }
    }
```

## 使用 Elasticsearch 生成接地的回答

本部分介绍了如何使用 Agent Platform API 让 LLM 回答接地。

### 前提条件

在使用 Elasticsearch 让 LLM 回答接地之前，您必须完成以下操作：

1. **激活 Agent Platform API**：确保已为您的 Google Cloud 项目启用 Agent Platform API。
2. **安装并登录 Google Cloud CLI**：安装并初始化 gcloud CLI [命令行工具](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)。
3. **Elasticsearch 设置**：使用您想要用于接地的现有 Elasticsearch 集群和索引。从 Elasticsearch 设置中获取以下信息：

  - **端点**：Elasticsearch 集群的网址。
  - **索引名称**：要搜索的索引的名称，例如 my-data-index。
  - **API 密钥**：允许访问 Elasticsearch 集群的 API 密钥。
    API 密钥必须以 ApiKey 前缀开头。

4. **创建 Elasticsearch 搜索模板**：使用采用引用[模板](../../index.md#sample-templates)的 Elasticsearch 数据源，该模板会返回用于接地的搜索结果数据。

### 生成接地的回答

### 控制台

如需在 Google Cloud 控制台中使用 Elasticsearch 进行接地，请执行以下操作：

1. 前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt?hl=zh-cn)
2. 在侧边栏中的**模型设置**下，前往**接地**部分，然后开启**您的数据**切换开关。
3. 在配置窗格中，选择 **Elasticsearch**。
4. 在 **Elasticsearch 端点**字段中输入端点。
5. 在 **Elasticsearch API 密钥**字段中输入 `ApiKey YOUR_API_KEY`。
6. 在 **Elasticsearch 索引**字段中输入索引。
7. 在 **Elasticsearch 搜索模板**字段中输入搜索模板。
8. 滑动**命中数**滑块，来调整命中数。
9. 点击**保存**。
10. 输入您的提示。
11. 点击**提交**。

### 理解回答

如果您的模型提示使用 Agent Studio 或 API 成功接地到 Elasticsearch 数据存储区，则模型的回答会包含具有引用和来源内容的元数据。如果模型回答中出现来源相关性低或信息不完整的情况，则可能不会提供元数据，并且提示回答不会接地。

### Python

#### 安装

```
pip install --upgrade google-genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    Elasticsearch,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your Elasticsearch details
ELASTIC_SEARCH_ENDPOINT = "YOUR_ELASTICSEARCH_ENDPOINT"
ELASTIC_SEARCH_API_KEY = "YOUR_ELASTICSEARCH_API_KEY"
INDEX_NAME = "YOUR_INDEX_NAME"
SEARCH_TEMPLATE_NAME = "YOUR_SEARCH_TEMPLATE_NAME"
NUM_HITS = 5

tool = Tool(
    retrieval=Retrieval(
        external_api=Elasticsearch(
            api_spec="ELASTIC_SEARCH",
            endpoint=ELASTIC_SEARCH_ENDPOINT,
            api_auth={
                "apiKeyConfig": {
                    "apiKeyString": f"ApiKey {ELASTIC_SEARCH_API_KEY}"
                }
            },
            elastic_search_params={
                "index": INDEX_NAME,
                "searchTemplate": SEARCH_TEMPLATE_NAME,
                "numHits": NUM_HITS,
            },
        )
    )
)

response = client.models.generate_content(
    model="gemini-2.5-flash",  # Or another supported model
    contents="What are the main features of product X?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

如需发送文本提示词并使用 Elasticsearch 建立依据，请向 Agent Platform API 发送 POST 请求。您必须至少提供请求正文。请务必进行以下替换：

- `PROMPT`：要接地的文本提示。
- `ELASTIC_SEARCH_ENDPOINT`：要使用的 Elasticsearch 资源的绝对端点路径。
- `ELASTIC_SEARCH_API_KEY`：Elasticsearch 数据端点的 API 密钥。
- `INDEX_NAME`：用于接地的 Elasticsearch 索引的名称。
- `SEARCH_TEMPLATE_NAME`：用于接地的 Elasticsearch 搜索模板。
- `NUM_HITS`：从 Elasticsearch 数据源返回并用于接地的结果的数量。

  HTTP 方法和网址：

  ```bash
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
  ```

  请求 JSON 正文：

  ```json
    {
      "contents": [
        {
          "role": "user",
          "parts": [
            {
              "text": "PROMPT"
            }
          ]
        }
      ],
      "tools": [{
        "retrieval": {
          "externalApi": {
            "api_spec": "ELASTIC_SEARCH",
            "endpoint": "ELASTIC_SEARCH_ENDPOINT",
            "apiAuth": {
              "apiKeyConfig": {
                "apiKeyString": "ApiKey ELASTIC_SEARCH_API_KEY"
              }
            },
            "elasticSearchParams": {
              "index": "INDEX_NAME",
              "searchTemplate": "SEARCH_TEMPLATE_NAME",
              "numHits": "NUM_HITS",
            }
          }
        }
      }]
    }
  ```

如需详细了解其他 API 字段（例如系统指令和多轮对话），请参阅[生成式 AI 新手指南](../beginners-guide.md)。

#### 发送 API 请求

您可以将请求正文保存在名为 `request.json` 的文件中。然后执行 POST API 请求，并进行以下替换：

- `LOCATION`：处理请求的区域。如需使用[全球端点](../../resources/locations.md#use_the_global_endpoint)，请清除端点名称中的相应位置，并将资源位置配置为 `global`。
- **`PROJECT_ID`**：您的 Google Cloud 项目 ID。如需详细了解项目 ID，请参阅[创建和管理项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- **`MODEL_ID`**：多模态模型的模型 ID。

```bash
  curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @request.json \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

您应该收到类似以下内容的 JSON 响应：

```json
  {
    "candidates": [
      {
        "content": {
          "role": "model",
          "parts": [
            {
              "text": "Based on the information ..."
            }
          ]
        },
        "finishReason": "STOP",
        "safetyRatings": [ "..." ],
        "groundingMetadata": {
          "groundingChunks": [
            {
              "retrievedContext": {
                "text": "ipsum lorem ..."
              }
            },
            {...},
            {...},
          ],
          "groundingSupports": [
            {
              "segment": {
                "startIndex": 25,
                "endIndex": 147,
                "text": "ipsum lorem ..."
              },
              "groundingChunkIndices": [1,2],
              "confidenceScores": [0.6626542, 0.82018316],
            },
          ],
        },
      }
    ],
  }
```

### 理解回答

这两个 API 的回答都包含 LLM 生成的文本，称为候选回答。如果您的模型提示成功接地到 Elasticsearch 数据源，则回答会包含接地元数据，用于标识回答中源自 Elasticsearch 数据的部分。但是，有多种原因可能会导致此元数据无法提供，并且提示回答不会接地。这些原因包括模型回答中的来源相关性低或信息不完整。

以下是输出数据的细分：

- **角色**：指示接地回答的发送者。由于回答始终包含接地的文本，因此角色始终为 `model`。
- **文本**：由 LLM 生成的有依据的回答。
- **接地元数据**：有关接地来源的信息，包含以下元素：

  - **接地块**：来自 Elasticsearch 索引且支持回答的结果列表。
  - **接地支持**：回答中有关特定声明的信息，可用于显示引用：
  - **片段**：模型回答中由接地块证实的部分。
  - **接地块索引**：接地块列表中与相应声明对应的接地块的索引。
  - **置信度得分**：一个介于 0 到 1 之间的数字，表示声明在所提供的接地块集中的接地程度。不适用于 Gemini 2.5 Pro 和 Gemini 2.5 Flash 及更高版本。

## 后续步骤

- 如需了解如何发送聊天提示请求，请参阅[多轮聊天](../capabilities/send-chat-prompts-gemini.md)。
- 如需了解 Responsible AI 最佳实践和 Agent Platform 的安全过滤器，请参阅[安全最佳实践](../responsible-ai.md)。
