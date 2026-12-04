---
title: "编辑视频"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos?hl=zh-cn
---

您可以使用 Gemini Omni 模型，通过 Google Cloud 控制台或 Agent Platform API 编辑视频。

以下模型支持编辑视频：

#### 点击即可展开支持的模型

- [`gemini-omni-flash-preview`](../gemini/omni-flash-preview.md)
  预览版
- [`gemini-omni-1.2-flash`](../gemini/omni-1-2-flash.md)
- [`gemini-omni-1.1-flash-preview`](../gemini/omni-1-1-flash.md)
  预览版

如需了解如何编写有效的文本提示词来生成视频，请参阅[视频生成提示词指南](video-gen-prompt-guide.md)。

[在 Colab 中试用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 准备工作

1. 为您的环境设置身份验证。

   选择标签页以了解您打算如何使用本页面上的示例：

   ### 控制台

   当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

   ### REST

   如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 使用 Gemini Omni 编辑视频

如需使用 Gemini Omni 编辑视频，请提供输入视频以及描述编辑内容的文本提示词。输入视频时长必须与输出视频时长一致（`gemini-omni-1.2-flash` 为 3 到 15 秒，预览版模型为 3 到 10 秒，输入视频时长上限为 15 秒）。借助 `gemini-omni-1.2-flash`，您还可以在 `input` 数组中添加最多两张可选参考图片 (`"type": "image"`) 来指导编辑后的视频，指定 `generation_config.seed` 以获得可重现的结果，并附加自定义元数据[标签](../capabilities/add-labels-to-api-calls.md) (`labels`) 来整理请求和跟踪已出账单费用。

### REST

视频生成可能需要超过一分钟才能完成。您可以根据自己的工作流，从多种互动模式中进行选择：

- **同步：无状态**：将 `store` 设置为 `false`，以便在单个请求中生成视频，而无需在服务器上保留互动状态。
- **同步：有状态**：将 `store` 设置为 `true` 以持久保存互动状态，这样您就可以稍后检索结果或引用互动 ID 进行多轮视频编辑。
- **同步：有状态流式传输**：将 `store` 和 `stream` 都设置为 `true`，以便在模型生成思考过程时逐步接收这些思考过程，然后在单个 `step.delta` 事件 (`"type": "video"`) 中接收输出视频。
- **异步**：将 `background` 设置为 `true`，以便在后台运行视频生成，并在稍后使用互动 ID 检索结果。

存储的互动和异步互动最长会保留 7 天。

在 `response_format` 中配置 `"delivery": "uri"` 时，您还必须指定 `gcs_uri`。如果 `"delivery"` 为 `"uri"`，省略 `gcs_uri` 会返回 `400 INVALID_ARGUMENT` 错误。

一元响应会在 `steps[].content[].uri` 中返回 Cloud Storage URI，而流式响应会在 `delta.uri` 中返回该 URI。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"` 并省略 `gcs_uri`（当 `"delivery"` 为 `"inline"` 时，不支持 `gcs_uri`）。使用内嵌传送时，视频输出会作为 base64 编码的字节字符串与 `"mime_type": "video/mp4"` 一起在 `steps[].content[].data`（一元 `POST` 和 `GET`）或 `delta.data` (SSE `step.delta`) 中返回。与文本或音频增量不同，内嵌视频不会在多个 `step.delta` 事件中分块，每个生成的视频都会在一个 `step.delta` 事件中作为单个完整的 base64 载荷传送。

对于大型或高分辨率视频，请将 `"delivery": "uri"` 与 `gcs_uri` 搭配使用，以避免大型 HTTP 或单事件 SSE 响应载荷。

如需详细了解如何将 Gemini Omni 模型与 Interactions API 搭配使用，请参阅 [Interactions API](../../reference/models/interactions-api.md)。

### 同步：无状态

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
  - `"gemini-omni-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。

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
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
  "model":"gemini-omni-1.2-flash",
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
  - `"gemini-omni-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。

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
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
  "model":"gemini-omni-1.2-flash",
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

使用内嵌交付（`"delivery": "inline"`，省略 `gcs_uri`）时，`model_output` 步骤会在 `steps[].content[].data` 中返回完整视频，作为 `"mime_type": "video/mp4"` 旁边的 base64 编码字节字符串，而不是 `uri`：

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
  - `"gemini-omni-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。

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
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17812,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":415},"created":"2026-08-12T21:26:20Z","updated":"2026-08-12T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，视频 `step.delta` 事件会返回 `delta.data` 中的视频字节，作为 base64 编码的字符串，以及 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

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

响应是服务器发送的事件 (SSE) 流，其格式类似于以下内容：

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

使用内嵌传送（`"delivery": "inline"`，省略 `gcs_uri`）时，视频 `step.delta` 事件会返回 `delta.data` 中的视频字节，作为 base64 编码的字符串，以及 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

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
  - `"gemini-omni-flash-preview"`

- `TEXT_PROMPT`：用于指导视频生成的文本提示。
- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

- `OUTPUT_RESOLUTION`：

  可选：表示视频输出分辨率的字符串。如果未提供，则输出默认为 720p。

  `gemini-omni-1.2-flash` 和 `gemini-omni-1.1-flash-preview` 支持以下值：

  `gemini-omni-flash-preview` 仅支持 `"720p"`。

  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`

- `CLOUD_STORAGE_OUTPUT_URI`：一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶（例如 `"gs://video-bucket/output/"`）。当 `delivery` 设置为 `"uri"` 时，此参数是必需的。如需改为在回答中以内嵌方式返回视频字节，请设置 `"delivery": "inline"`，并从 `response_format` 中省略 `gcs_uri`。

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
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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

使用内嵌交付（`"delivery": "inline"`，省略 `gcs_uri`）时，`model_output` 步骤会在 `steps[].content[].data` 中返回完整视频，作为 `"mime_type": "video/mp4"` 旁边的 base64 编码字节字符串，而不是 `uri`：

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

## 后续步骤

- [视频生成提示指南](video-gen-prompt-guide.md)
- [生成视频的最佳实践](best-practice.md)
- [根据文本提示词生成视频](generate-videos-from-text.md)
- [根据图片生成视频](generate-videos-from-an-image.md)
- [使用视频的第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [根据参考内容生成视频](generate-videos-from-references.md)
- [延续镜头](extend-videos.md)
- [提高视频分辨率](upscale-videos.md)
- [了解适用于 Veo on Gemini Enterprise Agent Platform 的 Responsible AI 及使用指南](responsible-ai-and-usage-guidelines.md)
