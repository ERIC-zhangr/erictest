---
title: "将 OpenAI 库与 Gemini Enterprise Agent Platform 搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview?hl=zh-cn
---

> 如需查看使用 Chat Completions API 的示例，请在以下任一环境中运行“使用 OpenAI 库调用 Gemini”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fchat-completions%2Fintro_chat_completions_api.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fchat-completions%2Fintro_chat_completions_api.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)

Chat Completions API 可作为与 OpenAI 兼容的端点，旨在让您更轻松地使用 Python 和 REST 的 OpenAI 库在 Gemini Enterprise Agent Platform 上与 Gemini 进行交互。如果您已经在使用 OpenAI 库，则可以使用此 API 作为一种低成本方式，在调用 OpenAI 模型和 Agent Platform 托管模型之间切换，以比较输出、成本和可伸缩性，而无需更改现有代码。如果您尚未使用 OpenAI 库，我们建议您[使用 Google Gen AI SDK](../../start.md)。
如需迁移现有 OpenAI SDK 代码以使用 Google Gen AI SDK，请参阅[从 OpenAI SDK 迁移到 Google Gen AI SDK](migrate-code.md)。

## 支持的模型

Chat Completions API 同时支持 Gemini 模型和来自 Model Garden 的部分自行部署模型。

### Gemini 模型

以下模型支持 Chat Completions API：

#### 点击即可展开支持的模型

- [Gemini 4 Neon for cyber](../../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../../gemini/4-argon.md)
- [Gemini 3.8 Flash Cyber](../../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../../gemini/3-1-flash-lite.md)
- [Gemini 3 Flash](../../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../../gemini/2-5-flash.md)

### 来自 Model Garden 的自行部署模型

[Hugging Face 文本生成接口 (HF TGI)](https://huggingface.co/docs/text-generation-inference/en/index) 和 [Agent Platform Model Garden 预构建 vLLM](http://us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve) 容器支持 Chat Completions API。不过，并非部署到这些容器中的所有模型都支持 Chat Completions API。下表包含按容器列出的最常用受支持模型：

| HF TGI | vLLM |
| --- | --- |
| - [`gemma-2-9b-it`](https://huggingface.co/google/gemma-2-9b-it) - [`gemma-2-27b-it`](https://huggingface.co/google/gemma-2-27b-it) - [`Meta-Llama-3.1-8B-Instruct`](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct) - [`Meta-Llama-3-8B-Instruct`](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) - [`Mistral-7B-Instruct-v0.3`](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) - [`Mistral-Nemo-Instruct-2407`](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407) | - [Gemma](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/335?hl=zh-cn) - [Llama 2](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama2?hl=zh-cn) - [Llama 3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3?hl=zh-cn) - [Mistral-7B](https://console.cloud.google.com/agent-platform/publishers/mistral-ai/model-garden/mistral-7b?hl=zh-cn) - [Mistral Nemo](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-nemo?hl=zh-cn) |

## 支持的参数

对于 Google 模型，Chat Completions API 支持以下 OpenAI 参数。如需了解每个参数的说明，请参阅 OpenAI 有关[创建聊天补全](https://platform.openai.com/docs/api-reference/chat/create)的文档。
针对第三方模型的参数支持因模型而异。如需查看支持的参数，请参阅模型的文档。

| `messages` | - `System message` - `User message`：支持 `text` 和 `image_url` 类型。`image_url` 类型支持以 `"data:<MIME-TYPE>;base64,<BASE64-ENCODED-BYTES>"` 形式采用 Cloud Storage URI 或 base64 编码存储的图片。如需了解如何创建 Cloud Storage 存储桶并向其中上传文件，请参阅[探索对象存储](https://docs.cloud.google.com/storage/docs/discover-object-storage-console?hl=zh-cn)。 - `Assistant message` - `Tool message` - `Function message`：此字段已弃用，但仍受支持，以实现向后兼容性。 |
| --- | --- |
| `model` |  |
| `detail` | 对于 Gemini 3 之前的模型，`detail` 字段在所有消息和内容中必须保持一致（它是请求级字段）。对于 Gemini 3 及更高版本，这对应于部分级 `media_resolution`。如需了解详情，请参阅[媒体分辨率](../../../reference/rest/Shared.Types/Content.md#MediaResolution)。 |
| `max_completion_tokens` | `max_tokens` 的别名。 |
| `modalities` | 支持 `audio`、`image` 和 `text`。 |
| `max_tokens` |  |
| `n` |  |
| `frequency_penalty` |  |
| `presence_penalty` |  |
| `reasoning_effort` | 配置回答所用的时间和 token 数量。 - `low`: 1024 - `medium`: 8192 - `high`: 24576 由于回答中不包含思考过程，因此只能指定 `reasoning_effort` 或 `extra_body.google.thinking_config` 中的一个。 |
| `response_format` | - `json_object`：解释为将“application/json”传递给 Gemini API。 - `json_schema`。 不支持[完全递归的架构](https://platform.openai.com/docs/guides/structured-outputs#recursive-schemas-are-supported)。支持 `additional_properties`。 - `text`：解释为将“text/plain”传递给 Gemini API。 - 任何其他 MIME 类型都会按原样传递给模型，例如直接传递“application/json”。 |
| `seed` | 对应于 `GenerationConfig.seed`。 |
| `stop` |  |
| `stream` |  |
| `temperature` |  |
| `top_p` |  |
| `tools` | - `type` - `function` - `name` - `description` - `parameters`：使用 [OpenAPI 规范](https://spec.openapis.org/oas/v3.0.3#openapi-specification)指定参数。该字段与 OpenAPI 参数字段不同，后者被描述为 JSON 架构对象。如需了解 OpenAPI 和 JSON 架构的关键字有何差异，请参阅 [OpenAPI 指南](https://swagger.io/docs/specification/data-models/keywords/)。 |
| `tool_choice` | - `none` - `auto` - `required`：对应于 `FunctionCallingConfig` 中的 `ANY` 模式。 - `validated`：对应于 `FunctionCallingConfig` 中的 `VALIDATED` 模式。这是 Google 专有的。 |
| `web_search_options` | 对应于 `GoogleSearch` 工具。不支持任何子选项。 |
| `function_call` | 此字段已弃用，但仍受支持，以实现向后兼容性。 |
| `functions` | 此字段已弃用，但仍受支持，以实现向后兼容性。 |

如果您传递任何不受支持的参数，系统会忽略该参数。

### 多模态输入参数

Chat Completions API 支持部分多模态输入。

| `input_audio` | - `data:` 任何 URI 或有效的 blob 格式。我们支持所有 blob 类型，包括图片、音频和视频。`GenerateContent` 支持的任何内容（HTTP、Cloud Storage 等）均受支持。 - `format:` OpenAI 同时支持 `wav` (audio/wav) 和 `mp3` (audio/mp3)。使用 Gemini 时，支持所有有效的 MIME 类型。 |
| --- | --- |
| `image_url` | - `data:` 与 `input_audio` 一样，支持任何 URI 或有效的 blob 格式。 请注意，作为网址的 `image_url` 将默认为 image/* MIME 类型，而作为 blob 数据的 `image_url` 可用作任何多模态输入。 - `detail:` 与[媒体分辨率](../../capabilities/image-understanding.md#supported_models)类似，此参数用于确定请求中每张图片的最大token数。请注意，虽然 OpenAI 的字段是针对每张图片的，但 Gemini 会在整个请求中强制执行相同的细节级别，在单个请求中传递多个细节类型会引发错误。 |

一般来说，`data` 参数可以是 URI，也可以是 MIME 类型和采用 `"data:<MIME-TYPE>;base64,<BASE64-ENCODED-BYTES>"` 格式的 base64 编码字节的组合。如需查看 MIME 类型的完整列表，请参阅 [`GenerateContent`](../../../reference/rest/v1/projects.locations.endpoints/generateContent.md)。
如需详细了解 OpenAI 的 base64 编码，请参阅[其文档](https://platform.openai.com/docs/guides/images-vision#giving-a-model-images-as-input)。

如需了解用法，请参阅我们的[多模态输入示例](examples.md#multimodal-requests)。

### Gemini 专有参数

Gemini 支持多项 OpenAI 模型不具备的功能。
这些特征仍可作为参数传入，但必须包含在 `extra_content` 或 `extra_body` 中，否则会被忽略。

### `extra_body` 功能

添加 `google` 字段，以包含任何 Gemini 特有的 `extra_body` 功能。

```json
{
  ...,
  "extra_body": {
     "google": {
       ...,
       // Add extra_body features here.
     }
   }
}
```

| `safety_settings` | 这对应于 Gemini `SafetySetting`。 |
| --- | --- |
| `cached_content` | 这对应于 Gemini `generateContent.cached_content` 字段。 |
| `thinking_config` | 这对应于 Gemini `GenerationConfig.ThinkingConfig`。 |
| `thought_tag_marker` | 对于支持思考功能的模型，用于将模型的思考过程与回答分开。 如果未指定，则不会在模型的思考过程周围返回任何标记。如果存在，后续查询将移除思考标记，并根据上下文对思考内容进行适当标记。这有助于为后续查询保留适当的上下文。 |
| `stream_function_call_arguments` | 以 JSON 片段的形式流式传输函数调用参数。如需了解详情，请参阅[对函数调用参数进行流式传输](../../tools/function-calling.md#streaming-fc)。 |
| `tools` | 指定与 `GenerateContent` 类似的工具。如需了解详情，请参阅 [`Tool`](../../../reference/rest/Shared.Types/GeminiExample.md#Tool)。 |
| `media_resolution` | 指定与 `GenerateContent` 类似的请求级媒体分辨率。如需了解详情，请参阅 [`MediaResolution`](../../../reference/rest/Shared.Types/Content.md#MediaResolution)。 |

### `extra_content` 个功能

`extra_content` 可让您指定不应被忽略的 Gemini 特有内容。

添加 `google` 字段，以包含任何 Gemini 特有的 `extra_content` 功能。

```json
{
  ...,
  "extra_content": {
     "google": {
       ...,
       // Add extra_content features here.
     }
   }
}
```

| `thought` | 此字段明确标记某个字段是否为思考内容，并且优先级高于 `thought_tag_marker`。它有助于区分思考过程中的不同步骤，特别是在中间步骤可能会被误认为是最终回答的工具使用场景中。通过将输入的特定部分标记为思考，您可以引导模型将其视为内部推理，而不是面向用户的回答。 |
| --- | --- |
| `thought_signature` | 一个字节字段，提供思考签名以验证模型返回的思考内容。此字段与布尔值字段 `thought` 不同。如需了解详情，请参阅[思考签名](../../thinking/thought-signatures.md)。 |
| `parts` | 特定于工具消息，用于将多模态函数响应部分传回模型。 如需了解详情，请参阅 [`FunctionResponsePart`](../../../reference/rest/v1/Content.md#FunctionResponsePart) 和[多模态函数响应](../../tools/function-calling.md#mm-fr)。 |

## 后续步骤

- 详细了解如何使用与 OpenAI 兼容的语法进行[身份验证和凭证验证](auth-and-credentials.md)。
- 查看使用 OpenAI 兼容语法调用 [Chat Completions API](examples.md) 的示例。
- 查看使用 OpenAI 兼容语法调用 [Inference API](../../../reference/rest/v1/projects.locations.endpoints/generateContent.md) 的示例。
- 查看使用 OpenAI 兼容语法调用 [Function Calling API](../../../reference/models/function-calling.md#examples) 的示例。
- 详细了解 [Gemini API](../../../models.md)。
- 详细了解如何[迁移到最新的 Gemini 模型](../../migrate.md)。
- 如需迁移现有 OpenAI SDK 代码以使用 Google Gen AI SDK，请参阅[从 OpenAI SDK 迁移到 Google Gen AI SDK](migrate-code.md)。
