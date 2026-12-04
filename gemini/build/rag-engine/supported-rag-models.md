---
title: "Gemini Enterprise Agent Platform 支持的型号上的 RAG 引擎"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

本页面列出了 Agent Platform 上支持 Gemini Enterprise Agent Platform 上的 RAG 引擎的 Gemini 模型、自行部署的模型以及具有托管式 API 的模型。

## Gemini 模型

以下模型支持 RAG Engine：

#### 点击即可展开支持的模型

- [Gemini 4 Neon](../../models/gemini/4-neon.md)
- [Gemini 4 Hydrogen](../../models/gemini/4-hydrogen.md)
- [Gemini 4 Carbon](../../models/gemini/4-carbon.md)
- [Gemini 4 Argon](../../models/gemini/4-argon.md)
- [Gemini 3.8 Flash](../../models/gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../../models/gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../../models/gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../../models/gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../../models/gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../../models/gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../../models/gemini/3-1-flash-lite.md)
- [Gemini 3 Flash](../../models/gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../../models/gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../../models/gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../../models/gemini/2-5-flash.md)

当 Gemini 模型使用 Gemini Enterprise Agent Platform 上的 RAG 引擎时，不支持对 Gemini 模型进行微调。

## 自行部署的模型

Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [Model Garden](../../models/model-garden/explore-models.md) 中的所有模型。

将 RAG 引擎与自行部署的开放模型端点搭配使用。

替换代码示例中使用的变量：

- **`PROJECT_ID`**：您的项目 ID。
- **`LOCATION`**：处理请求的区域。
- **`ENDPOINT_ID`**：您的端点 ID。

  ```python
    # Create a model instance with your self-deployed open model endpoint
    rag_model = GenerativeModel(
        "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
        tools=[rag_retrieval_tool]
    )
  ```

## Agent Platform 上具有托管式 API 的模型

Agent Platform 上支持 RAG Engine 的具有托管式 API 的模型包括：

- [Agent Platform 上的 Mistral](../../models/partner-models/mistral.md)
- [Llama 3.1 和 3.2](../../models/partner-models/llama.md)

以下代码示例演示了如何使用 Gemini `GenerateContent` API 创建生成式模型实例。模型 ID `/publisher/meta/models/llama-3.1-405B-instruct-maas` 可在[模型卡片](../../models/model-garden/explore-models.md)中找到。

替换代码示例中使用的变量：

- **`PROJECT_ID`**：您的项目 ID。
- **`LOCATION`**：处理请求的区域。
- **`RAG_RETRIEVAL_TOOL`**：您的 RAG 检索工具。

  ```python
    # Create a model instance with Llama 3.1 MaaS endpoint
    rag_model = GenerativeModel(
        "projects/PROJECT_ID/locations/LOCATION/publisher/meta/models/llama-3.1-405B-instruct-maas",
        tools=RAG_RETRIEVAL_TOOL
    )
  ```

以下代码示例演示了如何使用与 OpenAI 兼容的 `ChatCompletions` API 生成模型回答。

替换代码示例中使用的变量：

- **`PROJECT_ID`**：您的项目 ID。
- **`LOCATION`**：处理请求的区域。
- **`MODEL_ID`**：用于内容生成的 LLM 模型。例如 `meta/llama-3.1-405b-instruct-maas`。
- **`INPUT_PROMPT`**：发送到 LLM 用于生成内容的文本。使用与 Agent Search 中文档相关的提示。
- **`RAG_CORPUS_ID`**：RAG 语料库资源的 ID。
- **`ROLE`**：您的角色。
- **`USER`**：您的用户名。
- **`CONTENT`**：您的内容。

  ```python
    # Generate a response with Llama 3.1 MaaS endpoint
    response = client.chat.completions.create(
        model="MODEL_ID",
        messages=[{"ROLE": "USER", "content": "CONTENT"}],
        extra_body={
            "extra_body": {
                "google": {
                    "vertex_rag_store": {
                        "rag_resources": {
                            "rag_corpus": "RAG_CORPUS_ID"
                        },
                        "similarity_top_k": 10
                    }
                }
            }
        },
    )
  ```

## 后续步骤

- [将嵌入模型与 RAG 引擎搭配使用](use-embedding-models.md)。
