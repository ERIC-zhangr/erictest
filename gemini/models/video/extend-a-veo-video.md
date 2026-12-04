---
title: "使用 Veo 延长视频"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-a-veo-video?hl=zh-cn
---

您可以使用 Gemini Enterprise Agent Platform 上的 Veo 将视频延长到 1 到 30 秒之间。您可以使用 Google Cloud 控制台或 Agent Platform API 延长视频。

以下模型支持延长视频：

- [`veo-2.0-generate-exp`](../veo/2-0-generate.md#2.0-generate-exp)
  预览
- [`veo-2.0-generate-preview`](../veo/2-0-generate.md#2.0-generate-preview)
  预览
- [`veo-3.1-generate-preview`](../veo/3-1-generate.md#3.1-generate-preview)
  预览
- [`veo-3.1-fast-generate-preview`](../veo/3-1-generate.md#3.1-fast-generate-preview)
  预览
- [`veo-3.1-generate-001`](../veo/3-1-generate.md#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](../veo/3-1-generate.md#3.1-fast-generate-001)
- [`veo-3.1-lite-generate-001`](../veo/3-1-generate.md#3.1-lite-generate-001-preview)
  预览

如需了解如何编写有效的文本提示来生成视频，请参阅 [Veo 提示指南](video-gen-prompt-guide.md)。

## 准备工作

1. 为您的环境设置身份验证。

   选择标签页以了解您打算如何使用本页面上的示例：

   ### 控制台

   当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

   ### REST

   如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

   如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 限制

使用 Veo extend 时，输入视频存在以下限制：

- 输入文件必须为 MP4 格式。
- 时长必须介于 1 到 30 秒之间。
- 帧速率必须为每秒 24 帧。
- 分辨率必须为 720p、1080p 或 4k。
- 输入视频的宽高比可以是 9:16 或 16:9。

输出视频存在以下限制：

- 输出文件为 MP4 格式。
- 延长时长为 7 秒。
- 帧速率为每秒 24 帧。
- 分辨率可以是 720p、1080p 或 4k。
- 输出视频的宽高比可以是 9:16 或 16:9。

## 延长视频

以下示例展示了如何延长 Veo 视频：

### 控制台

1. 在 Google Cloud 控制台中，依次前往 **Agent Platform > Media Studio** 页面。

   [Media Studio](https://console.cloud.google.com/vertex-ai/studio/media/video?hl=zh-cn)
2. 点击**视频**。
3. 在**任务**菜单中，选择**视频扩展服务**。
4. 在**模型**菜单中，从显示的选项中选择一个模型。
5. 在**输入视频**部分，点击**添加**。
6. 在**提示**框中，输入描述要生成的视频的文本提示。
7. 可选：调整以下**参数**：

  - **结果数量**：调整滑块或输入介于 **1** 和 **4** 之间的值。
  - **视频时长**：从菜单中选择视频时长。
  - **输出目录**：点击**浏览**以创建或选择一个 [Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/buckets?hl=zh-cn)来存储生成的文件。

8. 点击**运行**。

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
from google.genai.types import GenerateVideosConfig, Video

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt="a butterfly flies in and lands on the flower",
    video=Video(
        uri="gs://cloud-samples-data/generative-ai/video/flower.mp4",
        mime_type="video/mp4",
    ),
    config=GenerateVideosConfig(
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
          "video": {
            "gcsUri": "PATH_TO_VIDEO",
            "mimeType": "video/mp4"
          }
       }
     ],
     "parameters": {
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT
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

  - `PROJECT_ID`：表示您的 Google Cloud 项目 ID 的字符串。
  - `MODEL_ID`：一个字符串，表示要使用的模型 ID。指定第一个或最后一个视频帧时，请使用以下选项之一：

    - **Veo 2: `veo-2.0-generate-001`**
    - **Veo 3: `veo-3.1-generate-001`**
    - **Veo 3: `veo-3.1-fast-generate-001`**

  - `TEXT_PROMPT`：用于指导视频生成的文本提示。
  - `PATH_TO_VIDEO`：一个字符串，表示您要延长的 Veo 视频的 Cloud Storage 路径。例如：`"gs://video-bucket/input/veo-video.mp4"`
  - `OUTPUT_STORAGE_URI`：（可选）一个字符串，表示用于存储输出视频的 Cloud Storage 存储桶。如果未提供，则回答中会返回视频字节。例如：`"gs://video-bucket/output/"`
  - `RESPONSE_COUNT`：要生成的视频文件数量。可接受的值范围为 `1`-`4`。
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

- [Gemini Enterprise Agent Platform 上的 Veo 提示指南](video-gen-prompt-guide.md)
- [Veo on Gemini Enterprise Agent Platform 最佳实践](best-practice.md)
- [使用 Gemini Enterprise Agent Platform 上的 Veo 根据文本提示生成视频](generate-videos-from-text.md)
- [使用 Gemini Enterprise Agent Platform 上的 Veo 根据图片生成视频](generate-videos-from-an-image.md)
- [使用 Gemini Enterprise Agent Platform 上的 Veo 通过视频的第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [了解适用于 Gemini Enterprise Agent Platform 上 Veo 的 Responsible AI 及使用指南](responsible-ai-and-usage-guidelines.md)
