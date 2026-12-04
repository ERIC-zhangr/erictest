---
title: "在 Gemini Live API 中使用 Gemini Enterprise Agent Platform 上的 RAG 引擎"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-in-live-api?hl=zh-cn
---

> **实验性**
>
>
>
>
> 某些 RAG 功能是实验性产品，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。[如需了解详情，请参阅](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)发布阶段说明。

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

检索增强生成 (RAG) 是一种技术，用于检索相关信息并将其提供给 LLM，以生成可验证的回答。这些信息可以包括最新信息、主题和背景信息，或标准答案。

本页面介绍了如何将 RAG Engine 与 [Gemini Live API](../../models/live-api.md) 搭配使用，以便指定和检索 RAG 语料库中的信息。

## 前提条件

您必须先满足以下前提条件，然后才能将 RAG Engine 与 Gemini Live API 搭配使用：

1. 在 Agent Platform 中启用 RAG API。
2. [创建 RAG 语料库示例](../../reference/rest/v1beta1/projects.locations.ragCorpora/create.md)。
3. 如需将文件上传到 RAG 语料库，请参阅[导入 RAG 文件示例 API](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import.md)。

## 设置

您可以通过将 RAG Engine 指定为工具，来将 RAG Engine 与 Gemini Live API 搭配使用。以下代码示例演示了如何将 RAG Engine 指定为工具：

执行以下变量替换操作：

- **`YOUR_PROJECT_ID`**：您的 Google Cloud 项目的 ID。
- **`YOUR_CORPUS_ID`**：语料库的 ID。
- **`YOUR_LOCATION`**：处理请求的区域。

```python
PROJECT_ID = "YOUR_PROJECT_ID"
RAG_CORPUS_ID = "YOUR_CORPUS_ID"
LOCATION = "YOUR_LOCATION"

TOOLS = {
  "retrieval": {
    "vertex_rag_store": {
      "rag_resources": [
        {
          "rag_corpus": f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_ID}"
        }
      ]
    }
  }
}
```

## 使用 WebSocket 进行实时通信

如需在客户端与服务器之间实现实时通信，您必须使用 WebSocket。以下代码示例演示了如何通过 Python API 和 Python SDK 通过 WebSocket 进行连接。由于对话式 Gemini Live API 模型不支持 `response_modalities` 中的 `TEXT`，因此每个示例都会请求 `AUDIO` 响应，并从[输出音频转写](../../models/live-api/start-manage-session.md#enable-audio-transcription)中读取回复文本。

将 `MODEL_ID` 替换为对话式 Gemini Live API 模型 ID（`gemini-3.8-live` 或 `gemini-live-2.5-flash-native-audio`）。如需查看 Gemini Live API 模型列表，请参阅[支持的模型](../../models/live-api.md#supported-models)。

### Python API

```python
CONFIG = {
    "response_modalities": ["AUDIO"],
    "speech_config": {"language_code": "en-US"},
}
headers = {
  "Content-Type": "application/json",
  "Authorization": f"Bearer {bearer_token[0]}",
}
HOST = f"{LOCATION}-aiplatform.googleapis.com"
SERVICE_URL = f"wss://{HOST}/ws/google.cloud.aiplatform.v1beta1.LlmBidiService/BidiGenerateContent"
MODEL_ID = "MODEL_ID"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

# Connect to the server
async with connect(SERVICE_URL, additional_headers=headers) as ws:
  # Setup the session
  await ws.send(
json.dumps(
          {
              "setup": {
                  "model": MODEL,
                  "generation_config": CONFIG,
                  "output_audio_transcription": {},
                  # Setup RAG as a retrieval tool
                  "tools": [TOOLS],
              }
          }
      )
  )

  # Receive setup response
  raw_response = await ws.recv(decode=False)
  setup_response = json.loads(raw_response.decode("ascii"))

  # Send text message
  text_input = "What are popular LLMs?"
  display(Markdown(f"**Input:** {text_input}"))

  msg = {
      "client_content": {
          "turns": [{"role": "user", "parts": [{"text": text_input}]}],
          "turn_complete": True,
      }
  }

  await ws.send(json.dumps(msg))

  responses = []

  # Receive chunks of server response
  async for raw_response in ws:
      response = json.loads(raw_response.decode())
      server_content = response.pop("serverContent", None)
      if server_content is None:
          continue

      output_transcription = server_content.pop("outputTranscription", None)
      if output_transcription and output_transcription.get("text"):
          display(
              Markdown(f"**outputTranscription >** {output_transcription}")
          )
          responses.append(output_transcription["text"])

      # End of turn
      turn_complete = server_content.pop("turnComplete", None)
      if turn_complete:
          grounding_metadata = server_content.pop("groundingMetadata", None)
          if grounding_metadata is not None:
            grounding_chunks = grounding_metadata.pop("groundingChunks", None)
            if grounding_chunks is not None:
              for chunk in grounding_chunks:
                display(Markdown(f"**grounding_chunk >** {chunk}"))
          break

  # Print the server response
  display(Markdown(f"**Response >** {''.join(responses)}"))
```

### Python SDK

如需了解如何安装生成式 AI SDK，请参阅[安装库](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#install)：

```python
from google import genai
from google.genai import types
from google.genai.types import (Content, LiveConnectConfig, HttpOptions, Modality, Part,)
from IPython import display

MODEL = "MODEL_ID"

client = genai.Client(
  vertexai=True,
  project=PROJECT_ID,
  location=LOCATION
)

async with client.aio.live.connect(
  model=MODEL,
  config=LiveConnectConfig(
      response_modalities=[Modality.AUDIO],
      output_audio_transcription=types.AudioTranscriptionConfig(),
      tools=[TOOLS],
  ),
) as session:
  text_input = "\'What are core LLM techniques?\'"
  print("> ", text_input, "\n")
  await session.send_client_content(
      turns=Content(role="user", parts=[Part(text=text_input)])
  )

  async for message in session.receive():
      if (
          message.server_content
          and message.server_content.output_transcription
          and message.server_content.output_transcription.text
      ):
          transcript = message.server_content.output_transcription.text
          display.display(display.Markdown(transcript))
          continue
```

## 将 RAG Engine 用作上下文存储区

您可以将 RAG Engine 用作 Gemini Live API 的上下文存储区，以存储会话上下文，从而形成并检索与对话相关的过往上下文，并丰富当前上下文以便模型生成内容。您还可以利用此功能在不同的 Gemini Live API 会话之间共享上下文。

RAG 引擎支持存储会话上下文中以下形式的数据并为其编制索引：

- 文本
- 音频语音

### 创建 MemoryCorpus 类型语料库

如需存储会话上下文中的对话文本并为其编制索引，您必须创建 `MemoryCorpus` 类型的 RAG 语料库。您还必须在记忆语料库配置中指定一个 LLM 解析器，该解析器用于解析从 Gemini Live API 存储的会话上下文，以便为索引构建记忆内容。

此代码示例演示了如何创建语料库。不过，请先将变量替换为您的值。

```python
# Currently supports Google first-party embedding models
EMBEDDING_MODEL = YOUR_EMBEDDING_MODEL  # Such as "publishers/google/models/text-embedding-005"
MEMORY_CORPUS_DISPLAY_NAME = YOUR_MEMORY_CORPUS_DISPLAY_NAME
LLM_PARSER_MODEL_NAME = YOUR_LLM_PARSER_MODEL_NAME  # Such as "projects/{project_id}/locations/{location}/publishers/google/models/gemini-3.8-flash"

memory_corpus = rag.create_corpus(
   display_name=MEMORY_CORPUS_DISPLAY_NAME,
   corpus_type_config=rag.RagCorpusTypeConfig(
       corpus_type_config=rag.MemoryCorpus(
           llm_parser=rag.LlmParserConfig(
               model_name=LLM_PARSER_MODEL_NAME,
           )
       )
   ),
   backend_config=rag.RagVectorDbConfig(
       rag_embedding_model_config=rag.RagEmbeddingModelConfig(
           vertex_prediction_endpoint=rag.VertexPredictionEndpoint(
               publisher_model=EMBEDDING_MODEL
           )
       )
   ),
)
```

### 指定用于存储上下文的记忆语料库

将记忆语料库与 Gemini Live API 搭配使用时，您必须将记忆语料库指定为检索工具，然后将 `store_context` 设置为 `true`，以允许 Gemini Live API 存储会话上下文。

此代码示例演示了如何指定记忆语料库来存储上下文、请求 `AUDIO` 回答，以及从[输出音频转写](../../models/live-api/start-manage-session.md#enable-audio-transcription)中读取回复文本。`gemini-live-2.5-flash-native-audio`（而非 `gemini-3.8-live`）支持使用 `store_context=True` 存储会话上下文。在运行示例之前，请将占位符变量替换为您的值。

```python
from google import genai
from google.genai import types
from google.genai.types import (Content, LiveConnectConfig, HttpOptions, Modality, Part)
from IPython import display

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "YOUR_LOCATION"
TEXT_INPUT = "YOUR_TEXT_INPUT"
MODEL_ID = "gemini-live-2.5-flash-native-audio"
MODEL_NAME = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

client = genai.Client(
   vertexai=True,
   project=PROJECT_ID,
   location=LOCATION,
)

memory_store=types.VertexRagStore(
   rag_resources=[
       types.VertexRagStoreRagResource(
           rag_corpus=memory_corpus.name
       )
   ],
   store_context=True
)

async with client.aio.live.connect(
   model=MODEL_NAME,
   config=LiveConnectConfig(
       response_modalities=[Modality.AUDIO],
       output_audio_transcription=types.AudioTranscriptionConfig(),
       tools=[
           types.Tool(
               retrieval=types.Retrieval(vertex_rag_store=memory_store)
           )
       ],
   ),
) as session:
   text_input=TEXT_INPUT
   await session.send_client_content(
       turns=Content(role="user", parts=[Part(text=text_input)])
   )

   async for message in session.receive():
       if (
           message.server_content
           and message.server_content.output_transcription
           and message.server_content.output_transcription.text
       ):
           transcript = message.server_content.output_transcription.text
           display.display(display.Markdown(transcript))
           continue
```

## 后续步骤

- 如需详细了解 Gemini Enterprise Agent Platform 上的 RAG 引擎，请参阅 [RAG 引擎概览](rag-overview.md)。
- 如需详细了解 RAG API，请参阅 [RAG Engine API](../../reference/rest/v1/projects.locations.ragCorpora.md)。
- 如需管理 RAG 语料库，请参阅[语料库管理](manage-your-rag-corpus.md#corpus-management)。
- 如需管理 RAG 文件，请参阅[文件管理](manage-your-rag-corpus.md#file-management)。
- 如需了解如何使用 Vertex AI SDK 运行 Gemini Enterprise Agent Platform 任务上的 RAG 引擎，请参阅 [Python 版 RAG 快速入门](rag-quickstart.md)。
