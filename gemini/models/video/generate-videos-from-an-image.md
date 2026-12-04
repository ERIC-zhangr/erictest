---
title: "根据图片生成视频"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image?hl=zh-cn
---

您可以在 Gemini Enterprise Agent Platform 上使用 Gemini Omni 或 Veo，以现有图片作为第一帧生成新视频。您可以通过 [Gemini Enterprise Agent Platform Media Studio](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn) 或使用 [Agent Platform 视频生成 API](../../reference/rest/v1/projects.locations.endpoints/predict.md)，利用图帧生视频。

以下模型支持通过图片生成视频：

**Gemini Omni**

#### 点击即可展开支持的模型

- [`gemini-omni-1.2-flash`](../gemini/omni-1-2-flash.md)
- [`gemini-omni-1.1-flash-preview`](../gemini/omni-1-1-flash.md)
  预览版

**Veo**

#### 点击即可展开支持的模型

- [`veo-3.1-lite-generate-001`](../veo/3-1-generate.md#3.1-lite-generate-001-preview)
  预览版
- [`veo-3.1-generate-001`](../veo/3-1-generate.md#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](../veo/3-1-generate.md#3.1-fast-generate-001)

如需详细了解如何编写有效的文本提示词来生成视频，请参阅[视频生成提示词指南](video-gen-prompt-guide.md)。

[在 Colab 中试用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 准备工作

1. 为您的环境设置身份验证。

   选择标签页以了解您打算如何使用本页面上的示例：

   ### 控制台

   当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

   ### REST

   如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 使用 Gemini Omni 根据图片生成视频

借助 `gemini-omni-1.2-flash`，您可以生成时长为 3 到 15 秒的视频（预览版模型为 3 到 10 秒），指定 `generation_config.seed` 以获得可重现的结果，并附加自定义元数据[标签](../capabilities/add-labels-to-api-calls.md) (`labels`) 以整理请求和跟踪已出账单费用。

### REST

视频生成可能需要超过一分钟才能完成。您可以根据自己的工作流，从以下几种互动模式中进行选择：

- **同步：无状态**：将 `store` 设置为 `false`，以便在单个请求中生成视频，而无需在服务器上保留互动状态。
- **同步：有状态**：将 `store` 设置为 `true` 以持久保存互动状态，这样您就可以在稍后检索结果，或引用互动 ID 进行多轮视频编辑。
- **同步：有状态流式传输**：将 `store` 和 `stream` 都设置为 `true`，以便在模型生成思考过程时逐步接收这些思考过程，然后在单个 `step.delta` 事件 (`"type": "video"`) 中接收输出视频。
- **异步**：将 `background` 设置为 `true`，以便在后台运行视频生成，并在稍后使用互动 ID 检索结果。

存储的互动和异步互动最长会保留 7 天。

在 `response_format` 中配置 `"delivery": "uri"` 时，您还必须指定 `gcs_uri`。如果 `"delivery"` 为 `"uri"`，省略 `gcs_uri` 会返回 `400 INVALID_ARGUMENT` 错误。

一元响应会在 `steps[].content[].uri` 中返回 Cloud Storage URI，而流式响应会在 `delta.uri` 中返回该 URI。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"` 并省略 `gcs_uri`（当 `"delivery"` 为 `"inline"` 时，不支持 `gcs_uri`）。使用内嵌交付时，视频输出会作为 base64 编码的字节字符串与 `"mime_type": "video/mp4"` 一起在 `steps[].content[].data`（一元 `POST` 和 `GET`）或 `delta.data` (SSE `step.delta`) 中返回。与文本或音频增量不同，内嵌视频不会在多个 `step.delta` 事件中分块，每个生成的视频都会在一个 `step.delta` 事件中作为单个完整的 base64 载荷交付。

对于大型或高分辨率视频，请将 `"delivery": "uri"` 与 `gcs_uri` 搭配使用，以避免大型 HTTP 或单事件 SSE 响应载荷。

如需详细了解如何将 Gemini Omni 模型与 Interactions API 搭配使用，请参阅 [Interactions API](../../reference/models/interactions-api.md)。

### 同步：无状态

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_INPUT_URI`：一个字符串，表示包含输入媒体的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：（可选）一个字符串，表示输出视频的预期宽高比。如果未提供，系统会根据提示推断宽高比。
      接受的值如下：

  - `"16:9"`
  - `"9:16"`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `DURATION`：一个字符串，表示生成的视频文件的时长。允许的字符串是 `gemini-omni-1.2-flash` 介于 `3` 和 `15` 之间的整数（或预览模型介于 `3` 和 `10` 之间的整数），后跟“s”（表示秒）。例如 `"10s"` 或 `"15s"`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "MODEL_ID",
  "store": false,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_INPUT_URI",
      "mime_type": "image/png"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "image_to_video"
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer TOKEN" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回答包含一次互动，其中包括模型思考过程和输出视频。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    {
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4"
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

### 同步：有状态

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_INPUT_URI`：一个字符串，表示包含输入媒体的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：（可选）一个字符串，表示输出视频的预期宽高比。如果未提供，系统会根据提示推断宽高比。
      接受的值如下：

  - `"16:9"`
  - `"9:16"`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `DURATION`：一个字符串，表示生成的视频文件的时长。允许的字符串是 `gemini-omni-1.2-flash` 介于 `3` 和 `15` 之间的整数（或预览模型介于 `3` 和 `10` 之间的整数），后跟“s”（表示秒）。例如 `"10s"` 或 `"15s"`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": false,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT"
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_INPUT_URI",
          "mime_type": "image/png"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ]
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer TOKEN" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回答包含一次互动，其中包括模型思考过程和输出视频。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    {
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4"
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

    使用 `INTERACTION_ID` 获取生成的视频：

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `INTERACTION_ID`：请求中的互动 ID。

HTTP 方法和网址：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer TOKEN" \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell

执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```

响应采用类似于以下内容的格式：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    {
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4"
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，`model_output` 步骤会在 `steps[].content[].data` 中返回完整视频，作为 base64 编码的字节字符串，同时返回 `"mime_type": "video/mp4"`，而不是 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

### 同步：有状态流式传输

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_INPUT_URI`：一个字符串，表示包含输入媒体的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：（可选）一个字符串，表示输出视频的预期宽高比。如果未提供，系统会根据提示推断宽高比。
      接受的值如下：

  - `"16:9"`
  - `"9:16"`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `DURATION`：一个字符串，表示生成的视频文件的时长。允许的字符串是 `gemini-omni-1.2-flash` 介于 `3` 和 `15` 之间的整数（或预览模型介于 `3` 和 `10` 之间的整数），后跟“s”（表示秒）。例如 `"10s"` 或 `"15s"`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": true,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT"
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_INPUT_URI",
          "mime_type": "image/png"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ]
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer TOKEN" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回答包含一次互动，其中包括模型思考过程和输出视频。

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-flash-preview"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17812,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":415},"created":"2026-08-12T21:26:20Z","updated":"2026-08-12T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-flash-preview"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，视频 `step.delta` 事件会将 `delta.data` 中的视频字节作为 base64 编码字符串与 `"mime_type": "video/mp4"`（而非 `delta.uri`）一起返回：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```

与文本 (`"type": "text"`) 或音频 (`"type": "audio"`) 增量不同，内嵌视频不会跨多个 `step.delta` 事件进行分块。每个生成的视频都会作为一个完整的 base64 编码载荷，在一个 `step.delta` 事件 (`"type": "video"`) 中传送。请勿跨多个视频 `step.delta` 事件串联 `delta.data`。
 对于大型或高分辨率视频，请将 `"delivery": "uri"` 与 Cloud Storage 存储桶 (`gcs_uri`) 搭配使用，以避免产生大型单事件 SSE 载荷。

    使用带有 `?stream=true` 的 `INTERACTION_ID` 流式传输存储的互动和生成的视频：

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `INTERACTION_ID`：请求中的互动 ID。

HTTP 方法和网址：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer TOKEN" \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true"
```

#### PowerShell

执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true" | Select-Object -Expand Content
```

响应是服务器发送的事件 (SSE) 流，格式类似于以下内容：

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-1.2-flash"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17664,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":267},"created":"2026-08-12T21:33:08Z","updated":"2026-08-12T21:33:08Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，视频 `step.delta` 事件会将 `delta.data` 中的视频字节作为 base64 编码字符串与 `"mime_type": "video/mp4"`（而非 `delta.uri`）一起返回：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```

与文本 (`"type": "text"`) 或音频 (`"type": "audio"`) 增量不同，内嵌视频不会跨多个 `step.delta` 事件进行分块。每个生成的视频都会作为一个完整的 base64 编码载荷，在一个 `step.delta` 事件 (`"type": "video"`) 中传送。请勿跨多个视频 `step.delta` 事件串联 `delta.data`。
 对于大型或高分辨率视频，请将 `"delivery": "uri"` 与 Cloud Storage 存储桶 (`gcs_uri`) 搭配使用，以避免产生大型单事件 SSE 载荷。

### 异步

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_INPUT_URI`：一个字符串，表示包含输入媒体的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：（可选）一个字符串，表示输出视频的预期宽高比。如果未提供，系统会根据提示推断宽高比。
      接受的值如下：

  - `"16:9"`
  - `"9:16"`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `DURATION`：一个字符串，表示生成的视频文件的时长。允许的字符串是 `gemini-omni-1.2-flash` 介于 `3` 和 `15` 之间的整数（或预览模型介于 `3` 和 `10` 之间的整数），后跟“s”（表示秒）。例如 `"10s"` 或 `"15s"`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "MODEL_ID",
  "background": true,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_INPUT_URI",
      "mime_type": "image/png"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "image_to_video"
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer TOKEN" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

响应包含一个互动 ID，您将使用该 ID 获取生成的视频。

```
{
  "id":"INTERACTION_ID",
  "status":"in_progress",
  "object":"interaction"
}
```

    稍后，使用 `INTERACTION_ID` 获取生成的视频：

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `INTERACTION_ID`：请求中的互动 ID。

HTTP 方法和网址：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer TOKEN" \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell

执行以下命令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```

响应采用类似于以下内容的格式：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    {
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4"
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，`model_output` 步骤会在 `steps[].content[].data` 中返回完整视频，作为 base64 编码的字节字符串，同时返回 `"mime_type": "video/mp4"`，而不是 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

## 使用 Veo 根据图片生成视频

| 示例输入 | 示例输出 |
| --- | --- |
| 1. 输入图片1 ![钩织大象的输入 PNG 文件](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/ITV_elephant_base2.png?hl=zh-cn) 2. 文本提示：*大象自然地四处走动* | ![钩织大象的输出视频](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/ITV_elephant_output.gif?hl=zh-cn) |

1 根据以下提示生成的图片：A Crochet
elephant in intricate patterns walking on the savanna

您可以仅使用图片作为输入来生成新视频，也可以使用图片和描述性文本作为输入。以下示例展示了如何通过图片和文本生成视频的基本说明。

### 控制台

1. 在 Google Cloud 控制台中，依次前往 **Agent Platform > Media Studio** 页面。

   [Media Studio](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn)
2. 点击**视频**。
3. 在**任务**菜单中，选择**图生视频**。
4. 从**模型**菜单中，从显示的选项中选择一个模型。
5. 在**提示词框**中，输入描述要生成的视频的文本提示词。
6. 在**输入图片**部分中，点击**开始**，上传第一帧的图片。
7. 可选：点击**结束**，上传最后一帧的图片。
8. 可选：调整以下**参数**：

  - **宽高比**：选择 **16:9** 或 **9:16**。
  - **结果数量**：调整滑块或输入介于 **1** 和 **4** 之间的值。
  - **视频时长**：从菜单中选择视频时长。
  - **输出目录**：点击**浏览**以创建或选择一个 [Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/buckets?hl=zh-cn)来存储生成的文件。

9. 点击**运行**。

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
import time
from google import genai
from google.genai.types import GenerateVideosConfig, Image

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

operation = client.models.generate_videos(
    model="veo-3.1-generate-001",
    prompt="Extreme close-up of a cluster of vibrant wildflowers swaying gently in a sun-drenched meadow.",
    image=Image(
        gcs_uri="gs://cloud-samples-data/generative-ai/image/flowers.png",
        mime_type="image/png",
    ),
    config=GenerateVideosConfig(
        aspect_ratio="16:9",
        output_gcs_uri=output_gcs_uri,
    ),
)

while not operation.done:
    time.sleep(15)
    operation = client.operations.get(operation)
    print(operation)

if operation.response:
    print(operation.result.generated_videos[0].video.uri)

# Example response:
# gs://your-bucket/your-prefix
```

### Go

了解如何安装或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview?hl=zh-cn)。

如需了解详情，请参阅 [SDK 参考文档](https://pkg.go.dev/google.golang.org/genai)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
import (
	"context"
	"fmt"
	"io"
	"time"

	"google.golang.org/genai"
)

// generateVideoFromImage shows how to gen video from img.
func generateVideoFromImage(w io.Writer, outputGCSURI string) error {
	//outputGCSURI = "gs://your-bucket/your-prefix"
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	image := &genai.Image{
		GCSURI:   "gs://cloud-samples-data/generative-ai/image/flowers.png",
		MIMEType: "image/png",
	}

	config := &genai.GenerateVideosConfig{
		AspectRatio:  "16:9",
		OutputGCSURI: outputGCSURI,
	}

	modelName := "veo-3.0-generate-preview"
	prompt := "Extreme close-up of a cluster of vibrant wildflowers swaying gently in a sun-drenched meadow."
	operation, err := client.Models.GenerateVideos(ctx, modelName, prompt, image, config)
	if err != nil {
		return fmt.Errorf("failed to start video generation: %w", err)
	}

	// Polling until the operation is done
	for !operation.Done {
		time.Sleep(15 * time.Second)
		operation, err = client.Operations.GetVideosOperation(ctx, operation, nil)
		if err != nil {
			return fmt.Errorf("failed to get operation status: %w", err)
		}
	}

	if operation.Response != nil && len(operation.Response.GeneratedVideos) > 0 {
		videoURI := operation.Response.GeneratedVideos[0].Video.URI
		fmt.Fprintln(w, videoURI)
		return nil
	}

	// Example response:
	// gs://your-bucket/your-prefix/videoURI

	return fmt.Errorf("video generation failed or returned no results")
}
```

### Node.js

#### 安装

```
npm install @google/genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/js-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```gdscript
const {GoogleGenAI} = require('@google/genai');

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

async function generateVideo(
  outputGcsUri,
  projectId = GOOGLE_CLOUD_PROJECT,
  location = GOOGLE_CLOUD_LOCATION
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  let operation = await client.models.generateVideos({
    model: 'veo-3.1-fast-generate-001',
    prompt:
      'Extreme close-up of a cluster of vibrant wildflowers swaying gently in a sun-drenched meadow',
    image: {
      gcsUri: 'gs://cloud-samples-data/generative-ai/image/flowers.png',
      mimeType: 'image/png',
    },
    config: {
      aspectRatio: '16:9',
      outputGcsUri: outputGcsUri,
    },
  });

  while (!operation.done) {
    await new Promise(resolve => setTimeout(resolve, 15000));
    operation = await client.operations.get({operation: operation});
    console.log(operation);
  }

  if (operation.response) {
    console.log(operation.response.generatedVideos[0].video.uri);
  }
  return operation;
}
```

### Java

了解如何安装或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview?hl=zh-cn)。

如需了解详情，请参阅 [SDK 参考文档](https://central.sonatype.com/artifact/com.google.genai/google-genai)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
import com.google.genai.Client;
import com.google.genai.types.GenerateVideosConfig;
import com.google.genai.types.GenerateVideosOperation;
import com.google.genai.types.GenerateVideosResponse;
import com.google.genai.types.GeneratedVideo;
import com.google.genai.types.GetOperationConfig;
import com.google.genai.types.Image;
import com.google.genai.types.Video;
import java.util.concurrent.TimeUnit;

public class VideoGenWithImg {

  public static void main(String[] args) throws InterruptedException {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "veo-3.1-generate-001";
    String outputGcsUri = "gs://your-bucket/your-prefix";
    generateContent(modelId, outputGcsUri);
  }

  // Generates a video with an image and a text prompt.
  public static String generateContent(String modelId, String outputGcsUri)
      throws InterruptedException {
    // Client Initialization. Once created, it can be reused for multiple requests.
    try (Client client = Client.builder().location("global").vertexAI(true).build()) {

      GenerateVideosOperation operation =
          client.models.generateVideos(
              modelId,
              "Extreme close-up of a cluster of vibrant wildflowers"
                  + " swaying gently in a sun-drenched meadow.",
              Image.builder()
                  .gcsUri("gs://cloud-samples-data/generative-ai/image/flowers.png")
                  .mimeType("image/png")
                  .build(),
              GenerateVideosConfig.builder()
                  .aspectRatio("16:9")
                  .outputGcsUri(outputGcsUri)
                  .build());

      while (!operation.done().orElse(false)) {
        TimeUnit.SECONDS.sleep(15);
        operation =
            client.operations.getVideosOperation(operation, GetOperationConfig.builder().build());
      }

      String generatedVideoUri =
          operation
              .response()
              .flatMap(GenerateVideosResponse::generatedVideos)
              .flatMap(videos -> videos.stream().findFirst())
              .flatMap(GeneratedVideo::video)
              .flatMap(Video::uri)
              .orElseThrow(
                  () ->
                      new IllegalStateException(
                          "Could not get the URI from the generated video"));

      System.out.println("Generated video URI: " + generatedVideoUri);
      // Example response:
      // Generated video URI: gs://your-bucket/your-prefix/generated-video-123.mp4
      return generatedVideoUri;
    }
  }
}
```

### REST

如需详细了解 Veo API，请参阅以下内容：

- [方法： `endpoints.predict`](../../reference/rest/v1/projects.locations.endpoints/predict.md)
- [`VideoGenerationModelInstance`](../../reference/rest/Shared.Types/VideoGenerationModelInstance.md)
- [`VideoGenerationModelParams`](../../reference/rest/Shared.Types/VideoGenerationModelParams.md)
- [`VideoGenerationModelResult`](../../reference/rest/Shared.Types/VideoGenerationModelResult.md)

1. 使用以下命令发送视频生成请求。此请求会启动长时间运行的操作，并将输出存储到您指定的 Cloud Storage 存储桶。

   在使用任何请求数据之前，请先进行以下替换：

   HTTP 方法和网址：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```

   请求 JSON 正文：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
         "image": {
           "bytesBase64Encoded": "INPUT_IMAGE",
           "mimeType": "MIME_TYPE"
         }
       }
     ],
     "parameters": {
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT
       "resizeMode": "RESIZE_MODE"
     }
   }
   ```

   如需发送请求，请选择以下方式之一：

   #### curl

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
   ```

   #### PowerShell

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```

   此请求会返回包含唯一操作 ID 的完整操作名称。使用此完整操作名称轮询视频生成请求的状态。

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

  - `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
  - `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

    - **Veo 3.1:**`veo-3.1-generate-001`
    - **Veo 3.1:**`veo-3.1-fast-generate-001`

  - `TEXT_PROMPT`：用于指导视频生成的文本提示。
  - `INPUT_IMAGE`：表示输入图片的 base64 编码字符串。为获得最佳质量，我们建议输入图片的分辨率为 720p（1280 x 720 像素）或更高，宽高比为 16:9 或 9:16。上传图片时，其他宽高比或尺寸的图片可能会调整大小或进行中心剪裁。
  - `MIME_TYPE`：一个字符串，表示输入图片的 MIME 类型。仅支持以下 MIME 类型的图片：

    - `"image/jpeg"`
    - `"image/png"`

  - `OUTPUT_STORAGE_URI`：（可选）一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶。如果未提供，则回答中会返回视频字节。例如：`"gs://video-bucket/output/"`
  - `RESIZE_MODE`：表示要使用的调整大小模式的字符串。接受的值如下：

    - `"crop"`：裁剪视频以适应新大小。
    - `"pad"`：填充视频以适应新大小。

  - `RESPONSE_COUNT`：要生成的视频文件数量。可接受的值范围为 `1`-`4`。
  - `DURATION`：一个整数，表示生成的视频文件的时长。接受的值包括 `4`、`6` 或 `8`。默认值为 `8`。
  - **其他可选参数**

    根据您的应用场景，使用以下可选变量。在 `"parameters": {}` 对象中添加以下部分或全部参数。

    ```
    "parameters": {
      "aspectRatio": "ASPECT_RATIO",
      "negativePrompt": "NEGATIVE_PROMPT",
      "personGeneration": "PERSON_SAFETY_SETTING",
      // "resolution": RESOLUTION, // Veo 3 models only
      "sampleCount": RESPONSE_COUNT,
      "seed": SEED_NUMBER
    }
    ```

    - `ASPECT_RATIO`：（可选）一个字符串值，用于描述所生成视频的宽高比。您可使用以下值：

      默认值为 `"16:9"`

      - `"16:9"` 表示横向
      - `"9:16"` 表示纵向

    - `NEGATIVE_PROMPT`：（可选）一个字符串值，用于描述您想要阻止模型生成的内容。
    - `PERSON_SAFETY_SETTING`：（可选）一个字符串值，用于控制生成人物或人脸的安全设置。您可使用以下值：

      默认值为 `"allow_adult"`。

      - `"allow_adult"`：仅允许生成成人形象和人脸。
      - `"disallow"`：不生成人物或人脸。

    - `RESOLUTION`：（可选）用于控制生成的视频分辨率的字符串值。仅受 **Veo 3 模型**支持。您可使用以下值：

      默认值为 `"720p"`。

      - `"720p"`
      - `"1080p"`
      - `"4k"`（仅限 Veo 3.1 预览版模型）

    - `RESPONSE_COUNT`：可选。一个整数值，用于描述要生成的视频数量。可接受的值范围为 `1`-`4`。
    - `SEED_NUMBER`：可选。一个 uint32 值，模型使用该值生成确定性视频。通过在请求中指定种子编号而无需更改其他参数，可引导模型生成相同的视频。可接受的值范围为 `0`-`4294967295`。

2. 可选：检查长时间运行的视频生成操作的状态。

   在使用任何请求数据之前，请先进行以下替换：

   HTTP 方法和网址：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation
   ```

   请求 JSON 正文：

   ```
   {
     "operationName": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID"
   }
   ```

   如需发送请求，请选择以下方式之一：

   #### curl

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation"
   ```

   #### PowerShell

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation" | Select-Object -Expand Content
   ```

   此请求会返回有关操作的信息，包括操作是否仍在运行或已完成。

   #### 响应

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID",
     "done": true,
     "response": {
       "raiMediaFilteredCount": 0,
       "@type": "type.googleapis.com/cloud.ai.large_models.vision.GenerateVideoResponse",
       "videos": [
         {
           "gcsUri":"gs://BUCKET_NAME/TIMESTAMPED_FOLDER/sample_0.mp4",
           "mimeType": "video/mp4"
         }
       ]
     }
   }
   ```

  - `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
  - `MODEL_ID`：要使用的模型 ID。
  - `OPERATION_ID`：在原始生成视频请求中返回的唯一操作 ID。

## 后续步骤

- [视频生成提示指南](video-gen-prompt-guide.md)
- [生成视频的最佳实践](best-practice.md)
- [根据文本提示词生成视频](generate-videos-from-text.md)
- [通过视频的第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [根据参考内容生成视频](generate-videos-from-references.md)
- [延续镜头](extend-videos.md)
- [编辑视频](edit-videos.md)
- [提高视频分辨率](upscale-videos.md)
- [了解适用于视频生成的 Responsible AI 及使用指南](responsible-ai-and-usage-guidelines.md)
