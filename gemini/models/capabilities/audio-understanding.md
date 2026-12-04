---
title: "音频理解（仅限语音）"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding?hl=zh-cn
---

> 如需查看音频理解示例，请在以下任一环境中运行“使用 Gemini 进行多模态情感分析”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/multimodal-sentiment-analysis/intro_to_multimodal_sentiment_analysis.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fmultimodal-sentiment-analysis%2Fintro_to_multimodal_sentiment_analysis.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fmultimodal-sentiment-analysis%2Fintro_to_multimodal_sentiment_analysis.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/multimodal-sentiment-analysis/intro_to_multimodal_sentiment_analysis.ipynb)

您可以向 Gemini 请求添加音频，以便执行涉及理解所含音频内容的任务。本页面介绍了如何使用Google Cloud 控制台和 Agent Platform API，在 Gemini Enterprise Agent Platform 中向发送给 Gemini 的请求添加音频。

## 支持的模型

下表列出了支持音频理解的模型：

| 模型 | 媒体详情 | MIME 类型 |
| --- | --- | --- |
| - [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) - [Gemini 4 Neon](../gemini/4-neon.md) - [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) - [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) - [Gemini 4 Carbon](../gemini/4-carbon.md) - [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) - [Gemini 4 Argon](../gemini/4-argon.md) - [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) - [Gemini 3.8 Flash](../gemini/3-8-flash.md) - [Gemini 3.7 Flash](../gemini/3-7-flash.md) - [Gemini 3.6 Flash](../gemini/3-6-flash.md) - [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) - [Gemini 3.5 Flash](../gemini/3-5-flash.md) - [Gemini 3.1 Pro](../gemini/3-1-pro.md) 预览版 - [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) - [Gemini 3 Flash](../gemini/3-flash.md) 预览版 | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |
| - [Gemini 3.8 Live](../gemini/3-8-live.md) | - 每个提示的音频文件数量上限：1 个音频流 - 所需的音频输入格式：原始 16 位 PCM 音频，采样率 16kHz，小端序 - 所需的音频输出格式：原始 16 位 PCM 音频，采样率 24kHz，小端序 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` - `audio/mpa` |
| - [Gemini 2.5 Pro](../gemini/2-5-pro.md) - [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) - [Gemini 2.5 Flash](../gemini/2-5-flash.md) | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 个（在未迁移的端点上最多 1 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |
| - [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md) | - 对话时长上限：默认时长为 10 分钟，[可延长](../live-api/start-manage-session.md#session-extension)。 - 所需的音频输入格式：原始 16 位 PCM 音频，采样率 16kHz，小端序 - 所需的音频输出格式：原始 16 位 PCM 音频，采样率 24kHz，小端序 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |

如需查看 Gemini 模型支持的语言列表，请参阅 [Google 模型](../google-models.md)的模型信息。如需详细了解如何设计多模态提示，请参阅[设计多模态提示](design-multimodal-prompts.md)。如果您正在寻找一种直接在移动应用和 Web 应用中使用 Gemini 的方法，请参阅适用于 Swift、Android、Web、Flutter 和 Unity 应用的 [Firebase AI Logic 客户端 SDK](https://firebase.google.com/docs/ai-logic?hl=zh-cn)。

## API 端点和上下文窗口限制

标准 Gemini 3 及更高版本的模型在 `generateContent` 和 [Interactions API](interactions.md) 中，每个请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则多模态文件总数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 会强制执行旧版文件大小、PDF 页面（1,000 页）以及 HTTP 或 HTTPS 网址数量限制。实际请求限制还取决于 API 端点、文件来源和上下文窗口：

- **Interactions API 针对 Cloud Storage 文件的 URI 限制**：[Interactions API 请求](interactions/developer-guide.md#access-storage-files)支持每个模型互动请求最多包含 100 个不同的 Cloud Storage (`gs://`) URI，包括通过 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 请求支持 `gs://` URI，但不得超过模型项限制。
- **文件来源、内嵌部分和请求载荷限制**：从 Cloud Storage 引用的单个文件不能超过 2 GiB 减去 500 KiB，从公共 HTTP 或 HTTPS 网址引用的文件不能超过 15 MiB。在 `generateContent` 和 `streamGenerateContent` 上，对于标准 Gemini 3 及更高版本的模型，每个内嵌附件 (`inline_data`) 的大小不得超过 256 MB，并且压缩后的 HTTP 或 gRPC 请求载荷总大小不得超过 500 MiB（base64 编码会增加大约 33% 的大小开销）。在 Interactions API 上，对于同步或流式请求，压缩后的 HTTP 请求载荷不能超过 256 MiB；当 `service_tier` 设置为 `deferred`（这要求 `background` 和 `store` 均为 `true`）时，未压缩的请求不能超过 9.75 MiB。
- **上下文窗口**：请求中所有多模态输入和文本的词元总数不能超过模型的输入词元上限（标准 Gemini 3 及更高版本模型的上限为 1,048,576 个词元）。

## 向请求添加音频

您可以在向 Gemini 发送的请求中添加音频文件。

### 单一音频

下面展示了如何使用音频文件来总结播客：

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

     Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示下一个所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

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

         <p>Maximum number of tokens that can be generated in the response. A token is
         approximately four characters. 100 tokens correspond to roughly 60-80 words.</p>

         <p>Specify a lower value for shorter responses and a higher value for potentially longer
         responses.</p></li>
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

   ### Cloud Storage

   选择存储桶，接着从存储桶选择您要导入的文件，然后点击**选择**。

   ### Google 云端硬盘

   1. 选择一个账号，并在您首次选择此选项时同意 Agent Studio 访问您的账号。您可以上传多个文件，但总大小不得超过 10 MB。单个文件的大小不能超过 7 MB。
   2. 点击要添加的文件。
   3. 点击**选择**。

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md#gemini-models)，则 token 会被截断，并且不会用于处理数据。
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
prompt = """
Provide a concise summary of the main points in the audio file.
"""
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        prompt,
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
            mime_type="audio/mpeg",
        ),
    ],
)
print(response.text)
# Example response:
# Here's a summary of the main points from the audio file:

# The Made by Google podcast discusses the Pixel feature drops with product managers Aisha Sheriff and De Carlos Love.  The key idea is that devices should improve over time, with a connected experience across phones, watches, earbuds, and tablets.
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

// generateWithAudio shows how to generate text using an audio input.
func generateWithAudio(w io.Writer) error {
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
			{Text: `Provide the summary of the audio file.
Summarize the main points of the audio concisely.
Create a chapter breakdown with timestamps for key sections or topics discussed.`},
			{FileData: &genai.FileData{
				FileURI:  "gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
				MIMEType: "audio/mpeg",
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
	// Here is a summary and chapter breakdown of the audio file:
	//
	// **Summary:**
	//
	// The audio file is a "Made by Google" podcast episode discussing the Pixel Feature Drops, ...
	//
	// **Chapter Breakdown:**
	//
	// *   **0:00 - 0:54:** Introduction to the podcast and guests, Aisha Sharif and DeCarlos Love.
	// ...

	return nil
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

  const prompt =
    'Provide a concise summary of the main points in the audio file.';

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [
      {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/audio/pixel.mp3',
          mimeType: 'audio/mpeg',
        },
      },
      {text: prompt},
    ],
  });

  console.log(response.text);

  // Example response:
  //  Here's a summary of the main points from the audio file:
  //  The Made by Google podcast discusses the Pixel feature drops with product managers Aisha Sheriff and De Carlos Love.  The key idea is that devices should improve over time, with a connected experience across phones, watches, earbuds, and tablets.

  return response.text;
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

public class TextGenerationWithGcsAudio {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with audio input
  public static String generateContent(String modelId) {
    // Client Initialization. Once created, it can be reused for multiple requests.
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
                      "gs://cloud-samples-data/generative-ai/audio/pixel.mp3", "audio/mpeg"),
                  Part.fromText("Provide a concise summary of the main points in the audio file.")),
              null);

      System.out.print(response.text());
      // Example response:
      // The audio features Google product managers Aisha Sharif and D. Carlos Love discussing Pixel
      // Feature Drops, emphasizing their role in continually enhancing devices across the entire
      // Pixel ecosystem...
      return response.text();
    }
  }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有音频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/audio/pixel.mp3`，MIME 类型为 `audio/mp3`。如需收听此音频，请[打开示例 MP3](https://storage.googleapis.com/cloud-samples-data/generative-ai/audio/pixel.mp3) 文件。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。标准版 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 张图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
  - **YouTube 视频网址：**YouTube 视频必须由您用于登录 Google Cloud 控制台的账号所拥有，或者是公开的。每个请求仅支持一个 YouTube 视频网址。

- `MIME_TYPE`：在 `fileUri` 字段中指定的文件的媒体类型。可接受的值包括：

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
- ```
  TEXT
  ```

   要包含在提示中的文本指令。例如，`Please provide a summary for the audio. Provide chapter titles, be concise and short, no       need to provide chapter summaries. Do not make up any information that is not part of the       audio and do not be verbose.`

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
            "text": "## Made By Google Podcast - Pixel Feature Drops \n\n**Chapter 1: Transformative Pixel Features**\n\n**Chapter 2: Importance of Feature Drops**\n\n**Chapter 3: January's Feature Drop Highlights**\n\n**Chapter 4: March's Feature Drop Highlights for Pixel Watch**\n\n**Chapter 5: March's Feature Drop Highlights for Pixel Phones**\n\n**Chapter 6: Feature Drop Expansion to Other Devices**\n\n**Chapter 7: Deciding Which Features to Include in Feature Drops**\n\n**Chapter 8: Importance of User Feedback**\n\n**Chapter 9: When to Expect March's Feature Drop**\n\n**Chapter 10: Stand-Out Features from Past Feature Drops** \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05470151,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07864238
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.050051305
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08678674,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.06108711
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.11899801,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.14706452
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 18883,
    "candidatesTokenCount": 150,
    "totalTokenCount": 19033
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

### 音频转写

下面展示了如何使用音频文件转写面试内容。如需为仅音频文件启用时间戳理解功能，请在 `GenerationConfig` 中启用 `audioTimestamp` 参数：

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

     Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示下一个所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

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

         <p>Maximum number of tokens that can be generated in the response. A token is
         approximately four characters. 100 tokens correspond to roughly 60-80 words.</p>

         <p>Specify a lower value for shorter responses and a higher value for potentially longer
         responses.</p></li>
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

   ### Cloud Storage

   选择存储桶，接着从存储桶选择您要导入的文件，然后点击**选择**。

   ### Google 云端硬盘

   1. 选择一个账号，并在您首次选择此选项时同意 Agent Studio 访问您的账号。您可以上传多个文件，但总大小不得超过 10 MB。单个文件的大小不能超过 7 MB。
   2. 点击要添加的文件。
   3. 点击**选择**。

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md#gemini-models)，则 token 会被截断，并且不会用于处理数据。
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
from google.genai.types import GenerateContentConfig, HttpOptions, Part

client = genai.Client(http_options=HttpOptions(api_version="v1"))
prompt = """
Transcribe the interview, in the format of timecode, speaker, caption.
Use speaker A, speaker B, etc. to identify speakers.
"""
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        prompt,
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
            mime_type="audio/mpeg",
        ),
    ],
    # Required to enable timestamp understanding for audio-only files
    config=GenerateContentConfig(audio_timestamp=True),
)
print(response.text)
# Example response:
# [00:00:00] **Speaker A:** your devices are getting better over time. And so ...
# [00:00:14] **Speaker B:** Welcome to the Made by Google podcast where we meet ...
# [00:00:20] **Speaker B:** Here's your host, Rasheed Finch.
# [00:00:23] **Speaker C:** Today we're talking to Aisha Sharif and DeCarlos Love. ...
# ...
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

// generateAudioTranscript shows how to generate an audio transcript.
func generateAudioTranscript(w io.Writer) error {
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
			{Text: `Transcribe the interview, in the format of timecode, speaker, caption.
Use speaker A, speaker B, etc. to identify speakers.`},
			{FileData: &genai.FileData{
				FileURI:  "gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
				MIMEType: "audio/mpeg",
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
	// 00:00:00, A: your devices are getting better over time.
	// 00:01:13, A: And so we think about it across the entire portfolio from phones to watch, ...
	// ...

	return nil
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

  const prompt = `Transcribe the interview, in the format of timecode, speaker, caption.
    Use speaker A, speaker B, etc. to identify speakers.`;

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [
      {text: prompt},
      {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/audio/pixel.mp3',
          mimeType: 'audio/mpeg',
        },
      },
    ],
    // Required to enable timestamp understanding for audio-only files
    config: {
      audioTimestamp: true,
    },
  });

  console.log(response.text);

  // Example response:
  // [00:00:00] **Speaker A:** your devices are getting better over time. And so ...
  // [00:00:14] **Speaker B:** Welcome to the Made by Google podcast where we meet ...
  // [00:00:20] **Speaker B:** Here's your host, Rasheed Finch.
  // [00:00:23] **Speaker C:** Today we're talking to Aisha Sharif and DeCarlos Love. ...
  // ...

  return response.text;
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
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Part;

public class TextGenerationTranscriptWithGcsAudio {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates transcript with audio input
  public static String generateContent(String modelId) {
    // Client Initialization. Once created, it can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      String prompt =
          "Transcribe the interview, in the format of timecode, speaker, caption.\n"
              + "Use speaker A, speaker B, etc. to identify speakers.";

      // Enable audioTimestamp to generate timestamps for audio-only files.
      GenerateContentConfig contentConfig =
          GenerateContentConfig.builder().audioTimestamp(true).build();

      GenerateContentResponse response =
          client.models.generateContent(
              modelId,
              Content.fromParts(
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/audio/pixel.mp3", "audio/mpeg"),
                  Part.fromText(prompt)),
              contentConfig);

      System.out.print(response.text());
      // Example response:
      // 00:00 - Speaker A: your devices are getting better over time. And so we think about it...
      // 00:14 - Speaker B: Welcome to the Made by Google Podcast, where we meet the people who...
      // 00:41 - Speaker A: So many features. I am a singer, so I actually think recorder...
      return response.text();
    }
  }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  当 `audioTimestamp` 设置为 `true` 时，每个 `Content` 回合最多可以包含 1 个音频或视频文件。

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有音频文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/audio/pixel.mp3`，MIME 类型为 `audio/mp3`。如需收听此音频，请[打开示例 MP3](https://storage.googleapis.com/cloud-samples-data/generative-ai/audio/pixel.mp3) 文件。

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
- ```
  TEXT
  ```

   要包含在提示中的文本指令。例如，`Can you transcribe this interview, in the format of timecode, speaker, caption.       Use speaker A, speaker B, etc. to identify speakers.`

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
  },
  "generationConfig": {
    "audioTimestamp": true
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
  },
  "generationConfig": {
    "audioTimestamp": true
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
            "text": "0:00 Speaker A: Your devices are getting better over time, and so we think
              about it across the entire portfolio from phones to watch to buds to tablet. We get
              really excited about how we can tell a joint narrative across everything.
              0:18 Speaker B: Welcome to the Made By Google Podcast, where we meet the people who
              work on the Google products you love. Here's your host, Rasheed.
              0:33 Speaker B: Today we're talking to Aisha and DeCarlos. They're both
              Product Managers for various Pixel devices and work on something that all the Pixel
              owners love. The Pixel feature drops. This is the Made By Google Podcast. Aisha, which
              feature on your Pixel phone has been most transformative in your own life?
              0:56 Speaker A: So many features. I am a singer, so I actually think recorder
              transcription has been incredible because before I would record songs I'd just like,
              freestyle them, record them, type them up. But now with transcription it works so well
              even deciphering lyrics that are jumbled. I think that's huge.
              ...
              Subscribe now wherever you get your podcasts to be the first to listen."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.043609526,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.06255973
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.022328783,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.04426588
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07107367,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.049405243
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10484337,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.13128456
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 18871,
    "candidatesTokenCount": 2921,
    "totalTokenCount": 21792
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

## 设置可选模型参数

每个模型都有一组可设置的可选参数。如需了解详情，请参阅[内容生成参数](../../reference/rest/v1/projects.locations.endpoints/generateContent.md)。

## 限制

虽然多模态 Gemini 模型在许多多模态应用场景中表现出强大功能，但了解模型的限制非常重要：

- **非语音声音识别**：支持音频的模型可能会在识别非语音声音时犯错。
- **仅音频的时间戳**：如需为仅音频文件准确生成时间戳，您必须在 `generation_config` 中配置 `audio_timestamp` 参数。

## 后续步骤

- 了解如何[发送聊天提示请求](send-chat-prompts-gemini.md)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
