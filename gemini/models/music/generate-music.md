---
title: "使用 Lyria 生成音乐"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/generate-music?hl=zh-cn
---

您可以使用 Lyria 根据提示生成新颖的音乐曲目。
支持的界面包括 Google Cloud 控制台和 Gemini API。

[试用 Lyria on Agent Platform (Agent Platform Studio)](https://console.cloud.google.com/vertex-ai/studio/media/music?hl=zh-cn)

### 准备工作

1. 为您的环境设置身份验证。

   选择标签页以了解您打算如何使用本页面上的示例：

   ### 控制台

   当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

   ### REST

   如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

### 控制台

1. 在 Google Cloud 控制台中，依次前往 **Agent Studio > 生成媒体** > **生成媒体**页面。

   [生成工作室](https://console.cloud.google.com/vertex-ai/studio/media/music?hl=zh-cn)
2. 点击**音乐**。
3. 从**任务**菜单中，选择**文本转音乐**。
4. 从**模型**菜单中，从列出的选项中选择一个模型。
5. 可选：在**输入资产**部分中，点击**添加**为此请求添加资产。
6. 在**提示词框**中，输入描述要生成的音乐的美式英语文本提示词。
7. 点击**运行**。

   生成的音频片段可供预览，并可下载为 WAV 文件。

### Lyria 3 REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `MODEL_ID`：表示要使用的模型 ID 的字符串。接受的值如下：

  - `lyria-3-clip-preview`
  - `lyria-3-pro-preview`

- `TEXT_PROMPT`：用于指导音乐生成的文本提示词。
- `IMAGE_URI`：可选：输入图片所在的 Cloud Storage URI。
- `IMAGE_DATABYTES`：可选：base64 编码的输入图片。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "MODEL_ID",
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
          "mime_type": "image/jpeg",
          "uri": "IMAGE_URI"
        },
        {
          "type": "image",
          "mime_type": "image/png",
          "data": "IMAGE_DATABYTES"
        }
      ]
    }
  ]
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

该请求会返回互动 ID、状态和生成的步骤。

```
{
  "id": "INTERACTION_ID",
  "status": "completed",
  "created": "CREATED_TIME",
  "updated": "UPDATE_TIME",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "LYRICS"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "DESCRIPTION"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "audio",
          "mime_type": "audio/mpeg",
          "data": "GENERATED_SONG_DATABYTES"
        }
      ]
    }
  ],
  "object": "interaction",
  "model": "lyria-3-pro-preview"
}
```

### Lyria 2 REST

使用 `predict` 方法发送音乐生成请求。响应将直接包含音频数据，如果响应为 JSON，则通常采用 base64 编码。

如需详细了解 `lyria-002` 模型请求，请参阅 [`lyria-002` 模型 API 参考文档](../../reference/models/lyria-music-generation.md)。

如需生成音乐，请向模型的 `predict` 端点发送 POST 请求。

**请求**：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002:predict \
  -d '{
    "instances": [
      {
        "prompt": "An uplifting and hopeful orchestral piece with a soaring string melody and triumphant brass.",
        "negative_prompt": " dissonant, minor key",
        "seed": 12345
      }
    ],
    "parameters": {
      // "sample_count": 1 // Use either seed or sample_count
    }
  }'
```

**响应**：

成功的请求会返回一个包含生成的音频数据的 JSON 对象。
其格式应类似于：

```json
{
  "predictions": [
    {
      "audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_1",
      "mimeType": "audio/wav"
    },
    {
      "audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_2",
      "mimeType": "audio/wav"
    }
  ],
  "deployedModelId": "xxxxxxxxxxxxxxx",
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002",
  "modelDisplayName": "Lyria 2"
}
```

然后，您需要对 `audioContent` (base64) 进行解码，以获取 WAV 音频文件。
每个片段的时长为 32.8 秒。

## 后续步骤

- 如需了解如何撰写有效的提示，请参阅 [Lyria 音乐生成提示指南](music-gen-prompt-guide.md)。
- 探索 [Lyria API 参考文档](../../reference/models/lyria-music-generation.md)。
- 探索 [Gemini Enterprise Agent Platform 上的其他生成式 AI 模型](../../models.md)。
