---
title: "视频理解"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding?hl=zh-cn
---

> 如需查看视频理解示例，请在以下任一环境中运行“使用 Gemini 分析 YouTube 视频”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/video-analysis/youtube_video_analysis.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fvideo-analysis%2Fyoutube_video_analysis.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fvideo-analysis%2Fyoutube_video_analysis.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/video-analysis/youtube_video_analysis.ipynb)

您可以向 Gemini 请求添加视频，以便执行涉及理解所含视频内容的任务。本页面介绍了如何使用 Google Cloud 控制台和 Agent Platform API，在 Gemini Enterprise Agent Platform 中向发送给 Gemini 的请求添加视频。

## 支持的模型

下表列出了支持视频理解的模型：

| 模型 | 媒体详情 | MIME 类型 |
| --- | --- | --- |
| - [Gemini Omni Flash](../gemini/omni-flash-preview.md) 预览版 | - 视频时长上限（包含音频）：10 秒 - 视频时长上限（不含音频）：10 秒 - 每个提示的视频数量上限：3 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Omni 1.2 Flash](../gemini/omni-1-2-flash.md) | - 视频时长上限（包含音频）：15 秒 - 视频时长上限（不含音频）：15 秒 - 输入视频时长上限（视频理解）：10 分钟 - 输入视频时长上限（编辑）：15 秒 - 输入视频时长上限（扩展）： 任意时长（最多使用最后 10 秒） - 输入视频时长上限（放大）：15 秒 - 输出视频时长（生成和编辑）：3 到 15 秒（第一帧和最后一帧为 3 到 10 秒） - 输出视频时长（扩展）：3 到 10 秒（串接到输入视频的最后 30 秒） - 每个提示的视频数量上限：3 - 支持的宽高比：16:9、9:16 - 支持的分辨率：360p、720p、1080p、4k | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Omni 1.1 Flash](../gemini/omni-1-1-flash.md) 预览版 | - 视频时长上限（包含音频）：10 秒 - 视频时长上限（不含音频）：10 秒 - 每个提示的视频数量上限：3 - 支持的宽高比：16:9、9:16 - 支持的分辨率：360p、720p、1080p、4k | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) - [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) | - 每个提示的输入视频文件数量上限：10 - 每个提示的 YouTube 网址数量上限：1 - 视频时长上限（不含音频）：12.8 万个 token 的上下文窗口支持的时长（约 25 分钟）。 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) - [Gemini 4 Neon](../gemini/4-neon.md) - [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) - [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) - [Gemini 4 Carbon](../gemini/4-carbon.md) - [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) - [Gemini 4 Argon](../gemini/4-argon.md) - [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) - [Gemini 3.8 Flash](../gemini/3-8-flash.md) - [Gemini 3.7 Flash](../gemini/3-7-flash.md) - [Gemini 3.6 Flash](../gemini/3-6-flash.md) - [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) - [Gemini 3.5 Flash](../gemini/3-5-flash.md) - [Gemini 3.1 Pro](../gemini/3-1-pro.md) 预览版 - [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) - [Gemini 3 Flash](../gemini/3-flash.md) 预览版 | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 每帧的默认分辨率 token 数： 70 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 3.8 Live](../gemini/3-8-live.md) | - 标准输入分辨率：768 x 768 (1 FPS) - 实时虚拟形象的最低输出分辨率： 704 x 1280（纵向）或 1280 x 704（横向），24 FPS | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md) | - 每个提示的输入视频文件数量上限：10 - 每个提示的 YouTube 网址数量上限：1 - 视频时长上限（不含音频）：65,536 个 token 的上下文窗口支持的时长（约 12 分钟）。 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 2.5 Pro](../gemini/2-5-pro.md) - [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) - [Gemini 2.5 Flash](../gemini/2-5-flash.md) | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10（在未迁移的端点上最多 1 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md) | - 标准分辨率：768 x 768 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |

如需查看 Gemini 模型支持的语言列表，请参阅 [Google 模型](../google-models.md)的模型信息。如需详细了解如何设计多模态提示，请参阅[设计多模态提示](design-multimodal-prompts.md)。如果您正在寻找一种直接在移动应用和 Web 应用中使用 Gemini 的方法，请参阅适用于 Swift、Android、Web、Flutter 和 Unity 应用的 [Firebase AI Logic 客户端 SDK](https://firebase.google.com/docs/ai-logic?hl=zh-cn)。

## API 端点和上下文窗口限制

标准 Gemini 3 及更高版本的模型在 `generateContent` 和 [Interactions API](interactions.md) 中，每个请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则多模态文件总数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 会强制执行旧版文件大小、PDF 页面（1,000 页）以及 HTTP 或 HTTPS 网址数量限制。实际请求限制还取决于 API 端点、文件来源和上下文窗口：

- **Interactions API 针对 Cloud Storage 文件的 URI 限制**：[Interactions API 请求](interactions/developer-guide.md#access-storage-files)支持每个模型互动请求最多包含 100 个不同的 Cloud Storage (`gs://`) URI，包括通过 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 请求支持 `gs://` URI，但不得超过模型项限制。
- **文件来源、内嵌部分和请求载荷限制**：从 Cloud Storage 引用的单个文件不能超过 2 GiB 减去 500 KiB，从公共 HTTP 或 HTTPS 网址引用的文件不能超过 15 MiB。在 `generateContent` 和 `streamGenerateContent` 上，对于标准 Gemini 3 及更高版本的模型，每个内嵌附件 (`inline_data`) 的大小不得超过 256 MB，并且压缩后的 HTTP 或 gRPC 请求载荷总大小不得超过 500 MiB（base64 编码会增加大约 33% 的大小开销）。在 Interactions API 上，对于同步或流式请求，压缩后的 HTTP 请求载荷不能超过 256 MiB；当 `service_tier` 设置为 `deferred`（这要求 `background` 和 `store` 均为 `true`）时，未压缩的请求不能超过 9.75 MiB。
- **上下文窗口**：请求中所有多模态输入和文本的词元总数不能超过模型的输入词元上限（标准 Gemini 3 及更高版本模型的上限为 1,048,576 个词元）。

## 向请求添加视频

您可以在向 Gemini 发送的请求中添加单个或多个视频，并且视频可以包含音频。

### 单个视频

以下各个标签页中的示例代码展示了标识视频中内容的不同方式。此示例适用于所有多模态 Gemini 模型。

### 控制台

如需使用 Google Cloud 控制台发送多模态提示，请执行以下操作：

1. 在 Google Cloud 控制台的“智能体平台”部分，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal?hl=zh-cn)
2. 点击**创建提示**。
3. 可选：配置模型和参数：

  - **模型**：选择一个模型。

4. 可选：如需配置高级参数，请点击**高级**，然后按如下方式进行配置：

   #### 点击即可展开高级配置

   - **Top-K**：使用滑块或文本框输入 top-K 值。

     top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

     指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
   - **Top-P**：使用滑块或文本框输入 top-P 值。
           系统会按照概率从最高到最低的顺序选择词元，直到所选词元的概率总和等于 top-P 的值。如需获得数量最小的变量结果，请将 top-P 设置为 `0`。
   - **回答数量上限**：使用滑块或文本框输入要生成的回答数量的值。
   - **流式回答**：启用此选项可在生成回答时输出回答。
   - **安全过滤器阈值**：选择您看到可能有害的回答的可能性的阈值。
   - **启用接地**：多模态提示不支持接地。
   - **区域**：选择您要使用的区域。
   - **温度**：使用滑块或文本框输入温度值。

     ```bash session

     The temperature is used for sampling during response generation, which occurs when topP
     and topK are applied. Temperature controls the degree of randomness in token selection.
     Lower temperatures are good for prompts that require a less open-ended or creative response, while
     higher temperatures can lead to more diverse or creative results. A temperature of 0
     means that the highest probability tokens are always selected. In this case, responses for a given
     prompt are mostly deterministic, but a small amount of variation is still possible.

     If the model returns a response that's too generic, too short, or the model gives a fallback
     response, try increasing the temperature. If the model enters infinite generation, increasing the
     temperature to at least 0.1 may lead to improved results. 1.0 is the
     recommended starting value for temperature.
     </li>
       <li>**Output token limit**: Use the slider or textbox to enter a value for
         the max output limit.

     Maximum number of tokens that can be generated in the response. A token is
     approximately four characters. 100 tokens correspond to roughly 60-80 words.

     Specify a lower value for shorter responses and a higher value for potentially longer
     responses.
     </li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```
5. 点击**插入媒体**，然后为文件选择一个来源。

   ### 上传

   选择您要上传的文件，然后点击**打开**。

   ### 通过网址

   输入要使用的文件的网址，然后点击**插入**。

   ### YouTube

   > **预览**
   >
   >
   >
   >
   > 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
   >
   >  非正式版功能“按原样”提供，可能只能获得有限的支持。
   >
   >  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

   输入您要使用的 YouTube 视频的网址，然后点击**插入**。

   您可以使用任何公开视频或由您用于登录 Google Cloud 控制台的账号所拥有的视频。

   ### Cloud Storage

   选择存储桶，接着从存储桶选择您要导入的文件，然后点击**选择**。

   ### Google 云端硬盘

   1. 选择一个账号，并在您首次选择此选项时同意 Agent Studio 访问您的账号。您可以上传多个文件，但总大小不得超过 10 MB。单个文件的大小不能超过 7 MB。
   2. 点击要添加的文件。
   3. 点击**选择**。

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md)，则 token 会被截断，并且不会用于处理数据。
6. 在**提示**窗格中输入文本提示。
7. 可选：如需查看 **Token ID 到文本**和 **Token ID**，请点击**提示**窗格中的 **token 数量**。

   > **注意：**不支持媒体 token。
8. 点击**提交**。
9. 可选：如需将提示保存到**我的提示**，请点击 save_alt **保存**。
10. 可选：如需获取提示对应的 Python 代码或 curl 命令，请点击 code **使用代码构建 > 获取代码**。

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
from google.genai.types import HttpOptions, Part

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
            mime_type="video/mp4",
        ),
        "What is in the video?",
    ],
)
print(response.text)
# Example response:
# The video shows several people surfing in an ocean with a coastline in the background. The camera ...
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

	genai "google.golang.org/genai"
)

// generateWithMuteVideo shows how to generate text using a video with no sound as the input.
func generateWithMuteVideo(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	modelName := "gemini-3.8-flash"
	contents := []*genai.Content{
		{Parts: []*genai.Part{
			{Text: "What is in the video?"},
			{FileData: &genai.FileData{
				FileURI:  "gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
				MIMEType: "video/mp4",
			}},
		},
			Role: genai.RoleUser},
	}

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)

	// Example response:
	// The video shows several surfers riding waves in an ocean setting. The waves are ...

	return nil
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
import com.google.genai.types.Content;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Part;

public class TextGenerationWithMuteVideo {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with mute video input
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      GenerateContentResponse response =
          client.models.generateContent(
              modelId,
              Content.fromParts(
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
                      "video/mp4"),
                  Part.fromText("What is in this video?")),
              null);

      System.out.print(response.text());
      // Example response:
      // This video features **surfers in the ocean**.
      //
      // The main focus is on **one individual who catches and rides a wave**, executing various
      // turns and maneuvers as the wave breaks and dissipates into whitewater...
      return response.text();
    }
  }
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

async function generateText(
  projectId = GOOGLE_CLOUD_PROJECT,
  location = GOOGLE_CLOUD_LOCATION
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [
      {
        role: 'user',
        parts: [
          {
            fileData: {
              mimeType: 'video/mp4',
              fileUri:
                'gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4',
            },
          },
          {
            text: 'What is in the video?',
          },
        ],
      },
    ],
    config: {
      mediaResolution: 'MEDIA_RESOLUTION_LOW',
    },
  });

  console.log(response.text);

  // Example response:
  // The video shows several people surfing in an ocean with a coastline in the background. The camera ...

  return response.text;
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有视频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/video/animals.mp4`，MIME 类型为 `video/mp4`。要观看此视频，请[打开示例 MP4 文件](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4)。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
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
   例如 `What is in the video?`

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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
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
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您应该会收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "This video is a commercial for Google Photos, featuring animals taking selfies
              with the Google Photos app. The commercial plays on the popularity of media in which
              animals act like humans, especially their use of technology. The commercial also
              highlights the app's ability to automatically back up photos."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.053601142,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.053799648
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06278921,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07850098
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.090253234,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.058453236
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1647851,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09285216
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 28916,
    "candidatesTokenCount": 61,
    "totalTokenCount": 28977
  }
}
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有视频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/video/animals.mp4`，MIME 类型为 `video/mp4`。要观看此视频，请[打开示例 MP4 文件](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4)。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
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
   例如 `What is in the video?`

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您应该会收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "id": "INTERACTION_ID",
  "model": "gemini-3.8-flash",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "This video is a commercial for Google Photos, featuring animals taking selfies with the Google Photos app. The commercial plays on the popularity of media in which animals act like humans, especially their use of technology. The commercial also highlights the app's ability to automatically back up photos."
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 28977,
    "total_input_tokens": 28916,
    "input_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28910
      },
      {
        "modality": "text",
        "tokens": 6
      }
    ],
    "total_output_tokens": 61,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 61
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

### 带音频的视频

下面展示了如何总结包含音频的视频文件，并返回带有时间戳的章节。此示例适用于所有支持带音频视频的多模态 Gemini 模型。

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
from google.genai.types import HttpOptions, Part

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
            mime_type="video/mp4",
        ),
        "What is in the video?",
    ],
)
print(response.text)
# Example response:
# The video shows several people surfing in an ocean with a coastline in the background. The camera ...
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有视频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/video/pixel8.mp4`，MIME 类型为 `video/mp4`。要观看此视频，请[打开示例 MP4 文件](https://storage.googleapis.com/cloud-samples-data/generative-ai/video/pixel8.mp4)。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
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
- `TEXT`
  要包含在提示中的文本说明。
   例如 `Provide a description of the video. The description should also contain anything       important which people say in the video.`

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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-flash:generateContent"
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
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

您应该会收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The video opens with a shot of a train traveling over a bridge in the night. \n
              \nThe scene changes to a woman walking in the streets of Tokyo. She says "My name is
              Saeko. I am a photographer in Tokyo. Tokyo has many faces. The city at night
              is totally different from what you see during the day. The new Pixel has a feature
              called "Video Boost". In low light, it activates "Night Sight" to make the quality
              even better." \n\nShe then uses her phone to take several photos of different parts of
              the city including a street with a lot of shops, a small alleyway, and a small
              restaurant. She says "Sancha is where I used to live when I first moved to Tokyo. I
              have a lot of great memories here. Oh, I like this." \n\nShe smiles and says
              "Beautiful".\n\nThe video ends with the woman standing in a different part of the
              city. She says "Next, I came to Shibuya." The scene shows the famous Shibuya crossing
              in the night. \n\nThe video features a woman showcasing the camera features of the
              Google Pixel phone while walking around the streets of Tokyo. She mentions "Night
              Sight" and "Video Boost" features. \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.053601142,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.053799648
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06278921,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07850098
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.090253234,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.058453236
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1647851,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09285216
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 28916,
    "candidatesTokenCount": 61,
    "totalTokenCount": 28977
  }
}
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有视频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/video/pixel8.mp4`，MIME 类型为 `video/mp4`。要观看此视频，请[打开示例 MP4 文件](https://storage.googleapis.com/cloud-samples-data/generative-ai/video/pixel8.mp4)。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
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
- `TEXT`
  要包含在提示中的文本说明。
   例如 `Provide a description of the video. The description should also contain anything       important which people say in the video.`

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您应该会收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "id": "INTERACTION_ID",
  "model": "gemini-3.8-flash",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "The video opens with a shot of a train traveling over a bridge in the night.\n\nThe scene changes to a woman walking in the streets of Tokyo. She says \"My name is Saeko. I am a photographer in Tokyo. Tokyo has many faces. The city at night is totally different from what you see during the day. The new Pixel has a feature called 'Video Boost'. In low light, it activates 'Night Sight' to make the quality even better.\"\n\nShe then uses her phone to take several photos of different parts of the city including a street with a lot of shops, a small alleyway, and a small restaurant. She says \"Sancha is where I used to live when I first moved to Tokyo. I have a lot of great memories here. Oh, I like this.\"\n\nShe smiles and says \"Beautiful\".\n\nThe video ends with the woman standing in a different part of the city. She says \"Next, I came to Shibuya.\" The scene shows the famous Shibuya crossing in the night.\n\nThe video features a woman showcasing the camera features of the Google Pixel phone while walking around the streets of Tokyo. She mentions \"Night Sight\" and \"Video Boost\" features.\n"
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 28977,
    "total_input_tokens": 28916,
    "input_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28900
      },
      {
        "modality": "text",
        "tokens": 16
      }
    ],
    "total_output_tokens": 61,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 61
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

### 控制台

如需使用 Google Cloud 控制台发送多模态提示，请执行以下操作：

1. 在 Google Cloud 控制台的“智能体平台”部分，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal?hl=zh-cn)
2. 点击**创建提示**。
3. 可选：配置模型和参数：

  - **模型**：选择一个模型。

4. 可选：如需配置高级参数，请点击**高级**，然后按如下方式进行配置：

   #### 点击即可展开高级配置

   - **Top-K**：使用滑块或文本框输入 top-K 值。

     top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

     指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
   - **Top-P**：使用滑块或文本框输入 top-P 值。
           系统会按照概率从最高到最低的顺序选择词元，直到所选词元的概率总和等于 top-P 的值。如需获得数量最小的变量结果，请将 top-P 设置为 `0`。
   - **回答数量上限**：使用滑块或文本框输入要生成的回答数量的值。
   - **流式回答**：启用此选项可在生成回答时输出回答。
   - **安全过滤器阈值**：选择您看到可能有害的回答的可能性的阈值。
   - **启用接地**：多模态提示不支持接地。
   - **区域**：选择您要使用的区域。
   - **温度**：使用滑块或文本框输入温度值。

     ```bash session

     The temperature is used for sampling during response generation, which occurs when topP
     and topK are applied. Temperature controls the degree of randomness in token selection.
     Lower temperatures are good for prompts that require a less open-ended or creative response, while
     higher temperatures can lead to more diverse or creative results. A temperature of 0
     means that the highest probability tokens are always selected. In this case, responses for a given
     prompt are mostly deterministic, but a small amount of variation is still possible.

     If the model returns a response that's too generic, too short, or the model gives a fallback
     response, try increasing the temperature. If the model enters infinite generation, increasing the
     temperature to at least 0.1 may lead to improved results. 1.0 is the
     recommended starting value for temperature.
     </li>
       <li>**Output token limit**: Use the slider or textbox to enter a value for
         the max output limit.

     Maximum number of tokens that can be generated in the response. A token is
     approximately four characters. 100 tokens correspond to roughly 60-80 words.

     Specify a lower value for shorter responses and a higher value for potentially longer
     responses.
     </li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```
5. 点击**插入媒体**，然后为文件选择一个来源。

   ### 上传

   选择您要上传的文件，然后点击**打开**。

   ### 通过网址

   输入要使用的文件的网址，然后点击**插入**。

   ### YouTube

   > **预览**
   >
   >
   >
   >
   > 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
   >
   >  非正式版功能“按原样”提供，可能只能获得有限的支持。
   >
   >  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

   输入您要使用的 YouTube 视频的网址，然后点击**插入**。

   您可以使用任何公开视频或由您用于登录 Google Cloud 控制台的账号所拥有的视频。

   ### Cloud Storage

   选择存储桶，接着从存储桶选择您要导入的文件，然后点击**选择**。

   ### Google 云端硬盘

   1. 选择一个账号，并在您首次选择此选项时同意 Agent Studio 访问您的账号。您可以上传多个文件，但总大小不得超过 10 MB。单个文件的大小不能超过 7 MB。
   2. 点击要添加的文件。
   3. 点击**选择**。

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md)，则 token 会被截断，并且不会用于处理数据。
6. 在**提示**窗格中输入文本提示。
7. 可选：如需查看 **Token ID 到文本**和 **Token ID**，请点击**提示**窗格中的 **token 数量**。

   > **注意：**不支持媒体 token。
8. 点击**提交**。
9. 可选：如需将提示保存到**我的提示**，请点击 save_alt **保存**。
10. 可选：如需获取提示对应的 Python 代码或 curl 命令，请点击 code **使用代码构建 > 获取代码**。

## 自定义视频处理

您可以在 Gemini for Google Cloud API 中通过设置剪辑间隔或提供自定义帧速率选段来自定义视频处理。

> **提示**：虽然所有模型均支持视频剪辑和每秒帧数 (FPS) 设置，但 2.5 系列模型的质量明显更高。

### 设置剪辑间隔

您可以通过指定包含开始和结束偏移量的 [`videoMetadata`](../../reference/rest/v1/Content.md#VideoMetadata) 来剪辑视频。

### 设置自定义帧速率

您可以通过向 `videoMetadata` 传递 `fps` 实参来设置自定义帧速率选段。

默认情况下，系统会按 1 每秒帧数 (FPS) 的速率从视频中提取选段。对于长视频，您可能需要设置较低的 FPS（低于 1）。这对于偏静态的视频（例如讲座）尤其有用。如果您想在快速变化的画面中捕捉更多细节，则可考虑设置更高的 FPS 值。

## 智能体视频理解

**智能体视频理解**使模型能够动态浏览视频内容，而无需静态处理每一帧。与静态处理相比，智能体视频理解使用的 token 更少，并且可以提高回答质量。这可以降低长视频工作负载的费用并加快响应速度。

您可以在同一请求中对不同的视频使用智能体视频理解和静态处理。例如，如果您有长视频（例如一小时的讲座）和短视频内容（例如 YouTube Shorts），则可以对长视频使用智能体视频理解功能，以定位与上下文相关的信息，并对短视频内容使用静态处理，以实现帧级精度。

在对话的各轮中，必须保留视频上下文：

- **Interactions API**：默认情况下，使用 `previous_interaction_id` 时，有状态互动会自动保留视频上下文。对于无状态请求（不使用 `previous_interaction_id` 时），响应中会包含对视频上下文进行编码的 `steps`；您必须将这些步骤传递到下一轮对话中，以保留上下文。
- **GenerateContent API**：您必须在每个后续请求中传递完整的对话历史记录（之前的所有 `contents` 轮对话），以保留上下文。

如果在后续对话中省略了视频上下文，模型将无法在不重新处理视频的情况下回答有关视频的问题。

### 支持的模型和文件类型

以下模型支持智能体视频理解：

#### 点击即可展开支持的模型

- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)

使用智能体视频理解功能时，您可以使用以下来源：

- YouTube 网址
- Cloud Storage URI
- Base64 编码的内嵌视频文件

### 何时使用智能体视频理解

将智能体视频理解 (`media_processing = "AGENTIC"`) 用于以下工作负载：

- **长视频问答和搜索**：在长达数小时的讲座、会议、录制内容或视频教程中提出针对性问题或查找特定事件，而无需以全分辨率对每一帧进行词元化。
- **精细视觉检查**：放大较长视频中的特定时间戳或视觉细节（例如阅读屏幕上的小文字、幻灯片或记分牌变化）。
- **多视频比较**：在单个请求中比较多个视频。您可以在同一请求中为每个视频使用不同的处理模式。
- **视频赋能的智能体**：构建能够对视频内容进行推理并支持多轮对话的智能体。视频上下文会在多轮对话中保留，无需重新处理。
- **针对长视频工作负载的费用优化**：对于只有部分片段与提示相关的长视频应用，可减少其 token 消耗。

在以下情况下，请保留默认的静态处理 (`media_processing = "STATIC"`)：

- **处理短视频片段**：对于短视频，静态处理可避免多步工具导航开销，并且通常使用更少的 token，延迟时间也更短。
- **统一的全视频处理**：您的工作负载需要对整个片段进行统一的逐帧分析，而不是对特定片段进行有针对性的检查。

### 使用智能体视频理解

您可以通过在 Interactions API 中设置 `"processing": "agentic"` 或在 GenerateContent API 中设置 [`media_processing = "AGENTIC"`](../../reference/models/inference.md#parts) 来启用智能体视频理解功能：

### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

# Example: Controlling media_processing explicitly
video_part = types.Part(
  file_data=types.FileData(
      file_uri="gs://my-bucket-name/sports_clip.mp4",
      mime_type="video/mp4",
  ),
  media_processing="agentic" # Options: "agentic", "static"
)

response = client.models.generate_content(
  model="gemini-3.7-flash",
  contents=[
      video_part,
      "Analyze the player's footwork right before the shot."
  ]
)
print(response.text)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Example: Controlling video processing explicitly
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "video",
            "uri": "gs://my-bucket-name/sports_clip.mp4",
            "mime_type": "video/mp4",
            "processing": "agentic",  # Options: "agentic", "static"
        },
        {
            "type": "text",
            "text": "Analyze the player's footwork right before the shot.",
        },
    ],
    generation_config={
        "thinking_level": "medium",
    },
)
print(interaction.output_text)
```

### REST

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "contents": [
    {
      "role": "USER",
      "parts": [
        {
          "fileData": {
            "mimeType": "video/mp4",
            "fileUri": "gs://my-bucket/lecture.mp4"
          },
          "mediaProcessing": "AGENTIC"
        },
        {
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingLevel": "MEDIUM"
  }
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.7-flash:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "contents": [
    {
      "role": "USER",
      "parts": [
        {
          "fileData": {
            "mimeType": "video/mp4",
            "fileUri": "gs://my-bucket/lecture.mp4"
          },
          "mediaProcessing": "AGENTIC"
        },
        {
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingLevel": "MEDIUM"
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.7-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "mime_type": "video/mp4",
          "uri": "gs://my-bucket/lecture.mp4",
          "processing": "agentic"
        },
        {
          "type": "text",
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generation_config": {
    "thinking_level": "medium"
  }
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "mime_type": "video/mp4",
          "uri": "gs://my-bucket/lecture.mp4",
          "processing": "agentic"
        },
        {
          "type": "text",
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generation_config": {
    "thinking_level": "medium"
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

> 智能体视频理解功能仅在 `v1beta1` 中提供，在 `v1` 中不提供。

对于所有受支持的模型，智能体视频理解功能默认设置为 `STATIC` 或处于停用状态。

## 调整媒体分辨率

您可以调整 [`MediaResolution`](../../reference/rest/Shared.Types/MediaResolution.md)，以在处理视频时使用更少的 token。

## 设置可选模型参数

每个模型都有一组可设置的可选参数。如需了解详情，请参阅[内容生成参数](content-generation-parameters.md)。

## 视频 token 化

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

在 Gemini 3 中，视频词元化可使用可变序列长度，取代之前模型中使用的平移和扫描方法，从而提高质量并缩短延迟时间。

您可以为视频输入指定媒体分辨率，这会影响视频的词元化方式以及每个视频使用的 token 数量。
您可以在 `generationConfig` 中设置 `media_resolution` 以应用于请求中的所有媒体，也可以为各个媒体部分设置它，这会覆盖顶级设置。视频的默认分辨率为每帧 70 个 token。

Gemini 3 模型支持以下分辨率：

- `MEDIA_RESOLUTION_HIGH`：每帧 280 个 token
- `MEDIA_RESOLUTION_MEDIUM`：每帧 70 个 token
- `MEDIA_RESOLUTION_LOW`：每帧 70 个 token
- `MEDIA_RESOLUTION_UNSPECIFIED`：每帧 70 个 token（默认）

对于 Gemini 3 之前的模型，每帧词元化方式为：默认分辨率下每帧 258 个 token，低分辨率下每帧 66 个 token。

此代码示例演示了如何调整 `media_resolution`：

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
  model="gemini-3.1-pro-preview",
  contents=[
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
              mime_type="image/jpeg",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_HIGH
          ),
      ),
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
              mime_type="video/mp4",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_LOW
          ),
      ),
      "When does the image appear in the video? What is the context?",
  ],
)
print(response.text)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "image",
            "uri": "gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
            "mime_type": "image/png",
            "resolution": "high",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "video",
            "uri": "gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
            "mime_type": "video/mp4",
            "resolution": "low",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "text",
            "text": "When does the image appear in the video? What is the context?",
        },
    ],
)
print(interaction.output_text)
```

## 最佳做法

使用视频时，请遵循以下最佳实践和信息以获得最佳结果：

- 如果提示包含单个视频，请将该视频放在文本提示前面。
- 如果需要对包含音频的视频进行时间戳本地化，请让模型以“时间戳格式”中所述格式生成时间戳。

对于 Gemini 3 模型，还请考虑以下事项：

- 对于需要精细时间分析（例如快速动作理解或高速动作追踪）的视频，请使用更高的每秒帧数 (FPS) 采样率。

## 限制

虽然多模态 Gemini 模型在许多多模态应用场景中表现出强大功能，但了解模型的限制非常重要：

- **内容审核**：模型拒绝对违反我们安全政策的视频提供回答。
- **非语音声音识别**：支持音频的模型可能会在识别非语音声音时犯错。

## 有关视频技术方面的详细信息

- **File API 处理**：使用 File API 时，视频的采样率为 1 每秒帧数 (FPS)，音频的处理速率则为 1Kbps（单声道）。每秒都会添加时间戳。

  - 为了改进推理，这些速率将来可能会发生变化。

- **时间戳格式**：在提示中引用视频中的特定时刻时，时间戳格式取决于视频的以每秒帧数 (FPS) 表示的采样率：

  - **对于采样率低于或等于 1 FPS 的视频**：请使用 `MM:SS` 格式，其中前两位数表示分钟，后两位数表示秒。如果偏移量超过 1 小时，请使用 `H:MM:SS` 格式。
  - **对于采样率高于 1 FPS 的视频**：请使用 `MM:SS.sss` 格式；如果偏移量超过 1 小时，请使用 `H:MM:SS.sss` 格式，具体如下所述：

    - 第一位数表示小时。
    - 第二组的两位数表示分钟。
    - 第三组的两位数表示秒。
    - 最后三位数表示亚秒。

- **最佳做法**：

  - 为获得最佳效果，每个提示请求仅使用一个视频。
  - 如果将文本与单个视频相结合，请在 `contents` 数组中将文本提示放在视频部分之后。
  - 请注意，如果采样率为 1 FPS，快速动作序列可能会丢失细节。如有必要，可以考虑放慢此类片段的播放速度。

## 后续步骤

- 了解如何[发送聊天提示请求](send-chat-prompts-gemini.md)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
