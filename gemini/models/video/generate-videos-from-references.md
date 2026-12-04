---
title: "根据参考内容生成视频"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references?hl=zh-cn
---

您可以在 Gemini Enterprise Agent Platform 上使用 Gemini Omni 或 Veo，通过参考图片或视频来引导视频生成。

以下模型支持参考图片：

**Gemini Omni**

借助 Gemini Omni，您可以使用参考图片或视频，在生成视频时为模型提供额外的输入。

#### 点击即可展开支持的模型

- [`gemini-omni-flash-preview`](../gemini/omni-flash-preview.md)
  预览版
- [`gemini-omni-1.2-flash`](../gemini/omni-1-2-flash.md)
- [`gemini-omni-1.1-flash-preview`](../gemini/omni-1-1-flash.md)
  预览版

**Veo**

借助 Veo，您可以使用参考主题图片来指导生成的视频。您最多可以提供三张同一人物、角色或产品的图片。Veo 会在输出视频中保留主体的外观。

#### 点击即可展开支持的模型

- [`veo-3.1-generate-001`](../veo/3-1-generate.md#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](../veo/3-1-generate.md#3.1-fast-generate-001)

如需详细了解如何编写有效的文本提示词来生成视频，请参阅[视频生成提示词指南](video-gen-prompt-guide.md)。

[在 Colab 中试用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 准备工作

1. 为您的环境设置身份验证。

   选择标签页以了解您打算如何使用本页面上的示例：

   ### 控制台

   当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

   ### Python

   如需在本地开发环境中使用本页面上的 Python 示例，请安装并初始化 gcloud CLI，然后使用您的用户凭证设置应用默认凭据。

   1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。
   2. 如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
   3. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用的是 Cloud Shell，则无需执行此操作。

      如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

   ### REST

   如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 使用 Gemini Omni 和参考内容生成视频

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
- `CLOUD_STORAGE_IMAGE_URI`：一个字符串，表示包含输入图片的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：表示图片 MIME 类型的字符串。接受的值如下：

  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`

- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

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
      "text": "TEXT_PROMPT Use the image(s) as references to
      generate the video."
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_IMAGE_URI",
      "mime_type": "IMAGE_MIME"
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
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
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
- `CLOUD_STORAGE_IMAGE_URI`：一个字符串，表示包含输入图片的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：表示图片 MIME 类型的字符串。接受的值如下：

  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`

- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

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
          "text": "TEXT_PROMPT Use the image(s) as references to generate the video."
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_IMAGE_URI",
          "mime_type": "IMAGE_MIME"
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
- `CLOUD_STORAGE_IMAGE_URI`：一个字符串，表示包含输入图片的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：表示图片 MIME 类型的字符串。接受的值如下：

  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`

- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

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
          "text": "TEXT_PROMPT Use the image(s) as references to generate the video."
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_IMAGE_URI",
          "mime_type": "IMAGE_MIME"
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
- `CLOUD_STORAGE_IMAGE_URI`：一个字符串，表示包含输入图片的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：表示图片 MIME 类型的字符串。接受的值如下：

  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`

- `CLOUD_STORAGE_VIDEO_URI`：一个字符串，表示包含输入视频的 Cloud Storage 存储桶。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：表示视频 MIME 类型的字符串。接受的值如下：

  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`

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
      "text": "TEXT_PROMPT Use the image(s) as references to
      generate the video."
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_IMAGE_URI",
      "mime_type": "IMAGE_MIME"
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
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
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

## 使用 Veo 和素材资源图片生成视频

执行以下操作：

### 控制台

1. 在 Google Cloud 控制台中，依次前往 **Agent Platform > Agent Platform Studio** 页面。

   [前往 Agent Platform Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=video?hl=zh-cn)
2. 点击**生成媒体**。
3. 点击**视频**。
4. 在**任务**菜单中，选择**参考图生视频（主体）**。
5. 在**模型**菜单中，从可用选项中选择一个模型。

   > **注意：**使用主体图片时，`veo-3.1-generate-001` 仅返回 8 秒的视频。
6. 在**主体图片**部分中，点击**添加**。

   系统会显示一个文件选择对话框。选择计算机上的一到三张图片进行上传。
7. 可选：在**参数**部分中，调整以下设置：

  - **宽高比**：选择 **16:9** 或 **9:16**。
  - **结果数量**：调整滑块或输入介于 **1** 和 **4** 之间的值。
  - **视频时长**：选择 **8**、**6** 或 **4** 秒。
  - **输出分辨率**：选择以下选项之一：

    - **720p**
    - **1080p**
    - **4k**

8. 可选：在**安全**部分，选择以下**人物生成**设置之一：

  - **允许（仅限成人）**：默认值。仅生成成人人物或人脸。不生成青少年或儿童人物或人脸。
  - **不允许**：不生成人物或人脸。

9. 可选：在**高级选项**部分中，输入用于随机生成视频的**种子**值。
10. 在**提示词框**中，输入描述要生成的视频的文本提示词。
11. 点击**运行**。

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
from google.genai.types import GenerateVideosConfig, Image, VideoGenerationReferenceImage

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt="A person walks in carrying a vase full of flowers and places the vase on a kitchen table.",
    config=GenerateVideosConfig(
        reference_images=[
            VideoGenerationReferenceImage(
                image=Image(
                    gcs_uri="gs://cloud-samples-data/generative-ai/image/vase.png",
                    mime_type="image/png",
                ),
                reference_type="asset",
            ),
        ],
        aspect_ratio="9:16",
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
         // The following fields can be repeated for up to three total
         // images.
         "referenceImages": [
           {
             "image": {
               "bytesBase64Encoded": "BASE64_ENCODED_IMAGE",
               "mimeType": "IMAGE_MIME_TYPE"
             },
             "referenceType": "asset"
           }
         ]
       }
     ],
     "parameters": {
       "aspectRatio":, "ASPECT_RATIO,
       "durationSeconds": 8,
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT,
       "resolution": "VIDEO_RESOLUTION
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
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `MODEL_ID`：表示要使用的模型 ID 的字符串。支持以下模型：

    - `veo-3.1-generate-001`
    - `veo-3.1-fast-generate-001`

  - `TEXT_PROMPT`：用于指导视频生成的文本提示。
  - `BASE64_ENCODED_IMAGE`：经过 base64 字节编码的主题图片。您可以重复使用此字段和 `mimeType` 来指定最多三张主题图片。
  - `IMAGE_MIME_TYPE`：输入图片的 MIME 类型。仅支持下列类型之一：

    您可以重复使用此字段和 `bytesBase64Encoded` 来指定最多三张主题图片。

    - `image/jpeg`
    - `image/png`

  - `ASPECT_RATIO`：可选：所生成视频的宽高比。仅支持下列类型之一：

    默认值为 `"16:9"`。

    - `"16:9"`
    - `"9:16"`

  - `OUTPUT_STORAGE_URI`：可选：用于存储输出视频的 Cloud Storage 存储桶。如果未提供，则回答中会返回以 Base64 字节编码的视频。例如：`gs://video-bucket/output/`。
  - `RESPONSE_COUNT`：您要生成的视频文件数量。接受的整数值：1-4。
  - `VIDEO_RESOLUTION`：（可选）生成的视频的分辨率。仅支持下列类型之一：

    默认值为 `"720p"`。

    - `"720p"`
    - `"1080p"`
    - `"4k"`（仅限 `veo-3.1-generate-001`）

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
- [根据文本生成视频](generate-videos-from-text.md)
- [根据图片生成视频](generate-videos-from-an-image.md)
- [通过视频的第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [延续镜头](extend-videos.md)
- [编辑视频](edit-videos.md)
- [提高视频分辨率](upscale-videos.md)
- [了解适用于 Veo on Gemini Enterprise Agent Platform 的 Responsible AI 及使用指南](responsible-ai-and-usage-guidelines.md)
