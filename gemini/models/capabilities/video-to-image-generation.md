---
title: "使用 Gemini 从视频生成图片"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-to-image-generation?hl=zh-cn
---

> **预览**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受[《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品条款”约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业用途，或向第三方披露生成的输出，并可以按照[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

> 如需查看使用 Gemini 从视频生成图片的示例，请在以下任一环境中运行“Gemini Enterprise Agent Platform 中的 Gemini Nano Banana 2.1 图片生成”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_nano_banana_2_1_image_gen.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_nano_banana_2_1_image_gen.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)

您可以使用 Gemini 从视频中生成图片，这对于为视频创建缩略图非常有用。支持的界面包括 Google Cloud 控制台和 Agent Platform API。

以下 Gemini 模型支持根据视频生成图片：

#### 点击即可展开支持的模型

- [`gemini-nano-banana-2.1`](../gemini/nano-banana-2-1.md)
- [`gemini-3.1-flash-lite-image`](../gemini/3-1-flash-lite-image.md)
- [`gemini-3.1-flash-image`](../gemini/3-1-flash-image.md)
- [`gemini-3-pro-image`](../gemini/3-pro-image.md)

## 根据视频生成图片

以下内容介绍了如何使用 Agent Studio 或 API 根据视频生成图片。

如需详细了解提示的最佳实践，请参阅[设计多模态提示](design-multimodal-prompts.md#fundamentals)。

### 控制台

如需使用 Gemini 从视频生成图片，请执行以下操作：

1. 在 Google Cloud 控制台的“Agent Platform”部分，依次前往 **Agent Studio** > **图片**。

   [前往 Vertex AI Studio](https://console.cloud.google.com/agent-platform/generative/multimodal;mode=prompt?hl=zh-cn)
2. 在**模型设置**中，选择一个显示的模型。
3. 在**提示**文本区域中，点击添加 **添加**按钮，然后选择视频文件的来源：

   ### 上传

   选择您要上传的文件，然后点击**打开**。您可以上传不超过 7 MiB 的内嵌视频文件（或不超过 50 MiB 的暂存到 Cloud Storage 的视频文件）。

   ### 通过网址

   输入要使用的文件的网址，然后点击**插入**。

   ### YouTube

   输入您要使用的 YouTube 视频的网址，然后点击**插入**。

   您可以使用任何公开视频或由您用于登录 Google Cloud 控制台的账号所拥有的视频。

   ### Cloud Storage

   选择存储桶，接着从存储桶选择您要导入的文件，然后点击**选择**。

   ### Google 云端硬盘

   1. 选择一个账号，并在您首次选择此选项时同意 Vertex AI Studio 访问您的账号。您可以上传多个文件，但总大小不得超过 10 MB。单个文件的大小不能超过 7 MB。
   2. 点击要添加的文件。
   3. 点击**选择**。

      文件缩略图会显示在**提示**窗格中。 此时还会显示词元总数。如果提示数据超过 token 限制，则 token 会被截断，并且不会用于处理数据。
4. 在**提示**文本区域中，撰写要生成的图片的说明。
5. 点击**提示** (send) 按钮。

Gemini 会根据您的说明生成图片。此过程需要几秒钟，但可能会相对较慢，具体取决于容量。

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
from google.genai.types import GenerateContentConfig, Part
from PIL import Image
from io import BytesIO

client = genai.Client()

# A video on 'The ABCs of agent building'
video = "https://www.youtube.com/watch?v=rjoMZyxncUI"

response = client.models.generate_content(
    model="gemini-nano-banana-2.1",
    contents=[
        Part.from_uri(
            file_uri=video,
            mime_type="video/mp4"
        ),
        "Generate an infographic of the topics covered in this video."
    ],
    config=GenerateContentConfig(response_modalities=["IMAGE"]),
)
for part in response.candidates[0].content.parts:
    if part.inline_data:
        image = Image.open(BytesIO((part.inline_data.data)))
        image.save("output_folder/video-image.png")
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有视频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/video/animals.mp4`，MIME 类型为 `video/mp4`。要观看此视频，请[打开示例 MP4 文件](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4)。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。对 `gemini-3.1-flash-image` 的请求每次最多接受 14 张图片或 10 个视频。
  - **YouTube 视频网址：**YouTube 视频必须由您用于登录 Google Cloud 控制台的账号所拥有，或者是公开的。每个请求仅支持一个 YouTube 视频网址。

- `MIME_TYPE`：在 `data` 或 `fileUri` 字段中指定的文件的媒体类型。可接受的值包括：

  **点击即可展开 MIME 类型**

  - `application/pdf`
  - `audio/mpeg`
  - `audio/mp3`
  - `audio/wav`
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `text/plain`
  - `video/mov`
  - `video/mpeg`
  - `video/mp4`
  - `video/mpg`
  - `video/avi`
  - `video/wmv`
  - `video/mpegps`
  - `video/flv`
- `TEXT`：要包含在提示中的文本说明。
   例如，`What is in the video?`

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent" | Select-Object -Expand Content
```

以下是一个示例响应：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "inlineData": {
              "mimeType": "image/png",
              "data": "IMAGE_BASE64_BYTES"
            }
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 350,
    "candidatesTokenCount": 258,
    "totalTokenCount": 608
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

## 接下来怎么做？

如需详细了解 Gemini 图片生成功能，请参阅以下链接：

- [使用 Gemini 编辑图片](gemini-edit-images.md)
- [Gemini 图片生成最佳实践](gemini-image-generation-best-practices.md)
- [Gemini 图片生成和 Responsible AI](gemini-image-responsible-ai.md)
