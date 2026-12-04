---
title: "图片理解"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding?hl=zh-cn
---

> 如需查看图片理解示例，请在以下任一环境中运行“使用 Gemini API 实现多模态应用场景简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/intro_multimodal_use_cases.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fintro_multimodal_use_cases.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fintro_multimodal_use_cases.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/intro_multimodal_use_cases.ipynb)

您可以向 Gemini 请求添加图片，以便执行涉及理解所含图片内容的任务。本页面介绍了如何使用Google Cloud 控制台和 Agent Platform API，在 Gemini Enterprise Agent Platform 中向发送给 Gemini 的请求添加图片。

## 支持的模型

下表列出了支持图片理解的模型：

| 模型 | 媒体详情 | MIME 类型 |
| --- | --- | --- |
| - [虚拟试穿](../vto/virtual-try-on-001.md) | - 每个提示的图片数量上限：2 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 7 MB - 每个提示的输出图片数量上限：4 - 支持的宽高比：与输入图片相同 - 支持的分辨率：与输入图片相同 | - `image/png` - `image/jpeg` |
| - [Gemini Omni Flash](../gemini/omni-flash-preview.md) 预览版 | - 每个提示的图片数量上限：10 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：20 GiB - 支持的宽高比：16:9、9:16 - 支持的分辨率：720p | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini Omni 1.2 Flash](../gemini/omni-1-2-flash.md) - [Gemini Omni 1.1 Flash](../gemini/omni-1-1-flash.md) 预览版 | - 每个提示的图片数量上限：10 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 20 MB - Google Cloud Storage 中每个文件的文件大小上限： 30 MB | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) - [Gemini 4 Neon](../gemini/4-neon.md) - [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) - [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) - [Gemini 4 Carbon](../gemini/4-carbon.md) | - 每个提示的图片数量上限：3,000（图片和文档总和） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数： 1,120 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) - [Gemini 4 Argon](../gemini/4-argon.md) - [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) - [Gemini 3.8 Flash](../gemini/3-8-flash.md) - [Gemini 3.7 Flash](../gemini/3-7-flash.md) - [Gemini 3.6 Flash](../gemini/3-6-flash.md) - [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) - [Gemini 3.5 Flash](../gemini/3-5-flash.md) - [Gemini 3.1 Pro](../gemini/3-1-pro.md) 预览版 - [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) - [Gemini 3 Flash](../gemini/3-flash.md) 预览版 | - 每个提示的图片数量上限：3,000（图片和 PDF 合计） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数： 1,120 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.8 Live](../gemini/3-8-live.md) | - 标准输入分辨率：768 x 768 - 自定义头像参考图片的最低分辨率： 704 x 1280（纵向）或 1280 x 704（横向） | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md) | - 每个提示的图片数量上限：14 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 每个提示的输出图片数量上限：受限于 4,096 个输出 token - 支持的宽高比：1:1、1:4、4:1、1:8、8:1、2:3、3:2、3:4、4:3、4:5、5:4、9:16、16:9、21:9 - 支持的分辨率：1K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) | - 每个提示的图片数量上限：14 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 每个提示的输出图片数量上限：受限于 32,768 个输出 token - 支持的宽高比：1:1、3:2、2:3、3:4、1:4、4:1、4:3、4:5、5:4、1:8、8:1、9:16、16:9、21:9 - 支持的分辨率：512、1K、2K、4K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) - [Gemini 3 Pro Image](../gemini/3-pro-image.md) | - 每个提示的图片数量上限：14 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 每个提示的输出图片数量上限：受限于 32,768 个输出 token - 支持的宽高比：1:1、3:2、2:3、3:4、1:4、4:1、4:3、4:5、5:4、1:8、8:1、9:16、16:9、21:9 - 支持的分辨率：1K、2K、4K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Pro](../gemini/2-5-pro.md) - [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) - [Gemini 2.5 Flash](../gemini/2-5-flash.md) | - 每个提示的图片数量上限：3,000（图片和 PDF 合计；在未迁移的区域级、经过调优或 Model Armor 端点上，最多可包含 10 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB（在未迁移的端点上为 30 MiB） - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减 500 KiB（在未迁移的端点上为 30 MiB） - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md) | - 每个提示的图片数量上限：3,000 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 7 MB - Google Cloud Storage 中每个文件的文件大小上限： 30 MB | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Flash 图片](../gemini/2-5-flash-image.md) | - 每个提示的图片数量上限：3 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 7 MB - Google Cloud Storage 中每个文件的文件大小上限： 30 MB - 每个提示的输出图片数量上限：10 - 支持的宽高比：1:1、3:2、2:3、3:4、4:3、4:5、5:4、9:16、16:9 和 21:9 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |

如需查看 Gemini 模型支持的语言列表，请参阅 [Google 模型](../google-models.md)的模型信息。如需详细了解如何设计多模态提示，请参阅[设计多模态提示](design-multimodal-prompts.md)。如果您正在寻找一种直接在移动应用和 Web 应用中使用 Gemini 的方法，请参阅适用于 Swift、Android、Web、Flutter 和 Unity 应用的 [Firebase AI Logic 客户端 SDK](https://firebase.google.com/docs/ai-logic?hl=zh-cn)。

## API 端点和上下文窗口限制

标准 Gemini 3 及更高版本的模型在 `generateContent` 和 [Interactions API](interactions.md) 中，每个请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则多模态文件总数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 会强制执行旧版文件大小、PDF 页面（1,000 页）以及 HTTP 或 HTTPS 网址数量限制。实际请求限制还取决于 API 端点、文件来源和上下文窗口：

- **Interactions API 针对 Cloud Storage 文件的 URI 限制**：[Interactions API 请求](interactions/developer-guide.md#access-storage-files)支持每个模型互动请求最多包含 100 个不同的 Cloud Storage (`gs://`) URI，包括通过 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 请求支持 `gs://` URI，但不得超过模型项限制。
- **文件来源、内嵌部分和请求载荷限制**：从 Cloud Storage 引用的单个文件不能超过 2 GiB 减去 500 KiB，从公共 HTTP 或 HTTPS 网址引用的文件不能超过 15 MiB。在 `generateContent` 和 `streamGenerateContent` 上，对于标准 Gemini 3 及更高版本的模型，每个内嵌附件 (`inline_data`) 的大小不得超过 256 MB，并且压缩后的 HTTP 或 gRPC 请求载荷总大小不得超过 500 MiB（base64 编码会增加大约 33% 的大小开销）。在 Interactions API 上，对于同步或流式请求，压缩后的 HTTP 请求载荷不能超过 256 MiB；当 `service_tier` 设置为 `deferred`（这要求 `background` 和 `store` 均为 `true`）时，未压缩的请求不能超过 9.75 MiB。
- **上下文窗口**：请求中所有多模态输入和文本的词元总数不能超过模型的输入词元上限（标准 Gemini 3 及更高版本模型为 1,048,576 个词元）。对于标准 Gemini 3 及更高版本的模型，在默认的高分辨率（每张图片 1,120 个 token）下，1,048,576 个 token 的上下文窗口最多可容纳 936 张图片，除非您将 `media_resolution` 设置为 `medium`（每张图片 560 个 token）或 `low`（每张图片 280 个 token）。

## 向请求添加图片

您可以在向 Gemini 发送的请求中添加单张图片或多张图片。

### 单张图片

以下各个标签页中的示例代码展示了标识图片中内容的不同方式。此示例适用于所有多模态 Gemini 模型。

### 控制台

如需使用 Google Cloud 控制台发送多模态提示，请执行以下操作：

1. 在 Google Cloud 控制台的“智能体平台”部分，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal?hl=zh-cn)
2. 点击**打开自由格式模式**。
3. 可选：配置模型和参数：

  - **模型**：选择一个模型。
  - **区域**：选择您要使用的区域。
  - **温度**：使用滑块或文本框输入温度值。

    温度 (temperature) 在生成回复期间用于采样，在应用 `topP` 和 `topK` 时会生成回复。温度可以控制词元选择的随机性。
    较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

    如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

     `1.0` 是建议的温度初始值。
  - **输出 token 限制**：使用滑块或文本框输入输出上限值。

    回复中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

    指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
  - **添加停止序列**：可选。输入停止序列，即包含空格的一系列字符。如果模型遇到停止序列，则回答生成会停止。停止序列不包含在回答中，您最多可以添加五个停止序列。

4. 可选：如需配置高级参数，请点击**高级**，然后按如下方式进行配置：

   #### 点击即可展开高级配置

   - **Top-K**：使用滑块或文本框输入 top-K 值。
      （Gemini 1.5 不支持）。

     Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

     指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
   - **Top-P**：使用滑块或文本框输入 top-P 值。
           系统会按照概率从最高到最低的顺序选择词元，直到所选词元的概率总和等于 top-P 的值。如需获得数量最小的变量结果，请将 top-P 设置为 `0`。
   - **回答数量上限**：使用滑块或文本框输入要生成的回答数量的值。
   - **流式回答**：启用此选项可在生成回答时输出回答。
   - **安全过滤器阈值**：选择您看到可能有害的回答的可能性的阈值。
   - **启用接地**：多模态提示不支持接地。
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

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md)，则 token 会被截断，并且不会用于处理数据。
6. 在**提示**窗格中输入文本提示。
7. 可选：如需查看 **Token ID 到文本**和 **Token ID**，请点击**提示**窗格中的 **token 数量**。

   > **注意：**不支持媒体 token。
8. 点击**提交**。
9. 可选：如需将提示保存到**我的提示**，请点击 save_alt **保存**。
10. 可选：如需获取提示的 Python 代码或 curl 命令，请点击 code **获取代码**。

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
        "What is shown in this image?",
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/image/scones.jpg",
            mime_type="image/jpeg",
        ),
    ],
)
print(response.text)
# Example response:
# The image shows a flat lay of blueberry scones arranged on parchment paper. There are ...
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

// generateWithTextImage shows how to generate text using both text and image input
func generateWithTextImage(w io.Writer) error {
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
			{Text: "What is shown in this image?"},
			{FileData: &genai.FileData{
				// Image source: https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg
				FileURI:  "gs://cloud-samples-data/generative-ai/image/scones.jpg",
				MIMEType: "image/jpeg",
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
	// The image shows an overhead shot of a rustic, artistic arrangement on a surface that ...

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

async function generateContent(
  projectId = GOOGLE_CLOUD_PROJECT,
  location = GOOGLE_CLOUD_LOCATION
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const image = {
    fileData: {
      fileUri: 'gs://cloud-samples-data/generative-ai/image/scones.jpg',
      mimeType: 'image/jpeg',
    },
  };

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [image, 'What is shown in this image?'],
  });

  console.log(response.text);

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

public class TextGenerationWithTextAndImage {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with text and image input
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
                  Part.fromText("What is shown in this image?"),
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/image/scones.jpg", "image/jpeg")),
              null);

      System.out.print(response.text());
      // Example response:
      // The image shows a flat lay of blueberry scones arranged on parchment paper. There are ...
      return response.text();
    }
  }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

您可以添加存储在 Cloud Storage 中的图片，也可以使用 base64 编码的图片数据。

### Cloud Storage 中的图片

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有图片文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/image/scones.jpg`，MIME 类型为 `image/jpeg`。如需查看此图片，请[打开示例图片](https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg)文件。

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
   例如 `What is shown in this image?`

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
            "text": " The image shows a table with a cup of coffee, a bowl of blueberries, and a plate of scones with blueberries on it. There are also pink flowers on the table."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07276838
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.026155617,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07172113
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.04304285,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.037608635
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08803312,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09203286
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 265,
    "candidatesTokenCount": 35,
    "totalTokenCount": 300
  }
}
```

### Base64 图片数据

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。输入支持的区域。如需查看受支持的区域的完整列表，请参阅[可用位置](../../machine-learning/general/locations.md#available-regions)。

  **点击即可展开可用区域的部分列表**

  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- ```
  B64_BASE_IMAGE
  ```

  要在提示中包含内嵌的图片、PDF 或视频的 [base64 编码](../../tutorials/base64-encode.md)。添加媒体内嵌时，您还必须指定数据的媒体类型 (`mimeType`)。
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
   例如，`What is shown in this image?`。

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
        "inlineData": {
          "data": "B64_BASE_IMAGE",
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
        "inlineData": {
          "data": "B64_BASE_IMAGE",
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
            "text": " The image shows a table with a cup of coffee, a bowl of blueberries, and a plate of scones with blueberries on it. There are also pink flowers on the table."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07276838
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.026155617,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07172113
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.04304285,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.037608635
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08803312,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09203286
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 265,
    "candidatesTokenCount": 35,
    "totalTokenCount": 300
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

### 多张图片

以下各个标签页展示了在提示请求中添加多张图片的不同方式。每个示例接受以下两组输入：

- 热门城市地标的图片
- 图片的媒体类型
- 图片中指示城市和地标的文本

该示例还接受第三张图片和媒体类型，但不接受文本。该示例会返回一个文本回答，指明第三张图片中的城市和地标。

这些图片示例适用于所有多模态 Gemini 模型。

### 控制台

如需使用 Google Cloud 控制台发送多模态提示，请执行以下操作：

1. 在 Google Cloud 控制台的“智能体平台”部分，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal?hl=zh-cn)
2. 点击**打开自由格式模式**。
3. 可选：配置模型和参数：

  - **模型**：选择一个模型。
  - **区域**：选择您要使用的区域。
  - **温度**：使用滑块或文本框输入温度值。

    温度 (temperature) 在生成回复期间用于采样，在应用 `topP` 和 `topK` 时会生成回复。温度可以控制词元选择的随机性。
    较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

    如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

     `1.0` 是建议的温度初始值。
  - **输出 token 限制**：使用滑块或文本框输入输出上限值。

    回复中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

    指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
  - **添加停止序列**：可选。输入停止序列，即包含空格的一系列字符。如果模型遇到停止序列，则回答生成会停止。停止序列不包含在回答中，您最多可以添加五个停止序列。

4. 可选：如需配置高级参数，请点击**高级**，然后按如下方式进行配置：

   #### 点击即可展开高级配置

   - **Top-K**：使用滑块或文本框输入 top-K 值。
      （Gemini 1.5 不支持）。

     Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

     在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

     指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
   - **Top-P**：使用滑块或文本框输入 top-P 值。
           系统会按照概率从最高到最低的顺序选择词元，直到所选词元的概率总和等于 top-P 的值。如需获得数量最小的变量结果，请将 top-P 设置为 `0`。
   - **回答数量上限**：使用滑块或文本框输入要生成的回答数量的值。
   - **流式回答**：启用此选项可在生成回答时输出回答。
   - **安全过滤器阈值**：选择您看到可能有害的回答的可能性的阈值。
   - **启用接地**：多模态提示不支持接地。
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

      文件缩略图会显示在**提示**窗格中。 系统还会显示 token 总数。如果提示数据超过 [token 限制](../google-models.md)，则 token 会被截断，并且不会用于处理数据。
6. 在**提示**窗格中输入文本提示。
7. 可选：如需查看 **Token ID 到文本**和 **Token ID**，请点击**提示**窗格中的 **token 数量**。

   > **注意：**不支持媒体 token。
8. 点击**提交**。
9. 可选：如需将提示保存到**我的提示**，请点击 save_alt **保存**。
10. 可选：如需获取提示的 Python 代码或 curl 命令，请点击 code **获取代码**。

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

# Read content from GCS
gcs_file_img_path = "gs://cloud-samples-data/generative-ai/image/scones.jpg"

# Read content from a local file
with open("test_data/latte.jpg", "rb") as f:
    local_file_img_bytes = f.read()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        "Generate a list of all the objects contained in both images.",
        Part.from_uri(file_uri=gcs_file_img_path, mime_type="image/jpeg"),
        Part.from_bytes(data=local_file_img_bytes, mime_type="image/jpeg"),
    ],
)
print(response.text)
# Example response:
# Okay, here's the list of objects present in both images:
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
	"os"

	genai "google.golang.org/genai"
)

// generateWithMultiImg shows how to generate text using multiple image inputs.
func generateWithMultiImg(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	// TODO(Developer): Update the path to file (image source:
	//   https://storage.googleapis.com/cloud-samples-data/generative-ai/image/latte.jpg )
	imageBytes, err := os.ReadFile("./latte.jpg")
	if err != nil {
		return fmt.Errorf("failed to read image: %w", err)
	}

	contents := []*genai.Content{
		{Parts: []*genai.Part{
			{Text: "Write an advertising jingle based on the items in both images."},
			{FileData: &genai.FileData{
				// Image source: https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg
				FileURI:  "gs://cloud-samples-data/generative-ai/image/scones.jpg",
				MIMEType: "image/jpeg",
			}},
			{InlineData: &genai.Blob{
				Data:     imageBytes,
				MIMEType: "image/jpeg",
			}},
		}},
	}
	modelName := "gemini-3.8-flash"

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)

	// Example response:
	// Okay, here's an advertising jingle inspired by the blueberry scones, coffee, flowers, chocolate cake, and latte:
	//
	// (Upbeat, jazzy music)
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

async function generateContent(
  projectId = GOOGLE_CLOUD_PROJECT,
  location = GOOGLE_CLOUD_LOCATION
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const image1 = {
    fileData: {
      fileUri: 'gs://cloud-samples-data/generative-ai/image/scones.jpg',
      mimeType: 'image/jpeg',
    },
  };

  const image2 = {
    fileData: {
      fileUri: 'gs://cloud-samples-data/generative-ai/image/fruit.png',
      mimeType: 'image/png',
    },
  };

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [
      image1,
      image2,
      'Generate a list of all the objects contained in both images.',
    ],
  });

  console.log(response.text);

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
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;

public class TextGenerationWithMultiImage {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    // Content from Google Cloud Storage
    String gcsFileImagePath = "gs://cloud-samples-data/generative-ai/image/scones.jpg";
    String localImageFilePath = "resources/latte.jpg";
    generateContent(modelId, gcsFileImagePath, localImageFilePath);
  }

  // Generates text with multiple images
  public static String generateContent(
      String modelId, String gcsFileImagePath, String localImageFilePath) throws IOException {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      // Read content from a local file.
      byte[] localFileImgBytes = Files.readAllBytes(Paths.get(localImageFilePath));

      GenerateContentResponse response =
          client.models.generateContent(
              modelId,
              Content.fromParts(
                  Part.fromText("Generate a list of all the objects contained in both images"),
                  Part.fromBytes(localFileImgBytes, "image/jpeg"),
                  Part.fromUri(gcsFileImagePath, "image/jpeg")),
              null);

      System.out.print(response.text());
      // Example response:
      // Okay, here's the list of objects present in both images:
      //
      // **Image 1 (Scones):**
      //
      // *   Scones
      // *   Plate
      // *   Jam/Preserve
      // *   Cream/Butter
      // *   Table/Surface
      // *   Napkin/Cloth (possibly)
      //
      // **Image 2 (Latte):**
      //
      // *   Latte/Coffee cup
      // *   Saucer
      // *   Spoon
      // *   Table/Surface
      // *   Foam/Latte art
      //
      // **Objects potentially in both (depending on interpretation and specific items):**
      //
      // *   Plate/Saucer (both are serving dishes)
      // *   Table/Surface
      return response.text();
    }
  }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `FILE_URI1`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有图片文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png`，MIME 类型为 `image/png`。如需查看此图片，请[打开示例图片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark1.png)文件。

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

   为简单起见，此示例对所有三张输入图片都使用相同的媒体类型。
- `TEXT1`：要包含在提示中的文本说明。
   例如 `city: Rome, Landmark: the Colosseum`
- `FILE_URI2`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有图片文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark2.png`，MIME 类型为 `image/png`。如需查看此图片，请[打开示例图片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark2.png)文件。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
  - **YouTube 视频网址：**YouTube 视频必须由您用于登录 Google Cloud 控制台的账号所拥有，或者是公开的。每个请求仅支持一个 YouTube 视频网址。

- `TEXT2`：要包含在提示中的文本说明。
   例如 `city: Beijing, Landmark: Forbidden City`
- `FILE_URI3`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有图片文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark3.png`，MIME 类型为 `image/png`。如需查看此图片，请[打开示例图片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark3.png)文件。

  - **Cloud Storage 存储桶 URI：**对象必须可公开读取，或者位于发送请求的同一 Google Cloud 项目中。
  - **HTTP 网址：**文件网址必须可公开读取，且每个文件的大小不得超过 15 MiB。
        标准 Gemini 3 及更高版本的模型每次请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则总文件数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 将 HTTP 或 HTTPS 网址限制为每个请求 10 张图片、1 个音频文件或 1 个视频。
  - **YouTube 视频网址：**YouTube 视频必须由您用于登录 Google Cloud 控制台的账号所拥有，或者是公开的。每个请求仅支持一个 YouTube 视频网址。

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
          "fileUri": "FILE_URI1",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT1"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI2",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT2"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI3",
          "mimeType": "MIME_TYPE"
        }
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
          "fileUri": "FILE_URI1",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT1"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI2",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT2"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI3",
          "mimeType": "MIME_TYPE"
        }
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
            "text": "city: Rio de Janeiro, Landmark: Christ the Redeemer statue \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05340333,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08740791
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.13050689,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.10338596
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05399884,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09947021
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10576342,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.066934206
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 791,
    "candidatesTokenCount": 14,
    "totalTokenCount": 805
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中的任何冲突位置都会被忽略。

## 设置可选模型参数

每个模型都有一组可设置的可选参数。如需了解详情，请参阅[内容生成参数](content-generation-parameters.md)。

## 图片词元化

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

在 Gemini 3 模型中，图片词元化使用可变序列长度，这取代了之前模型中使用的平移和扫描方法，从而提高了质量并缩短了延迟时间。

您可以为图片和 PDF 输入指定媒体分辨率，这会影响图片的词元化方式以及每张图片使用的 token 数量。
您可以在 `generationConfig` 中设置 `media_resolution`，以将 `low`、`medium` 或 `high` 分辨率应用于请求中的所有媒体，也可以为各个媒体部分设置分辨率，这会覆盖顶级设置。`ultra_high` 分辨率只能针对单独的媒体部分进行设置。

Gemini 3 模型支持以下分辨率：

- `MEDIA_RESOLUTION_ULTRA_HIGH`：图片为 2,240 个 token
- `MEDIA_RESOLUTION_HIGH`：图片和 PDF 为 1,120 个 token
- `MEDIA_RESOLUTION_MEDIUM`：图片和 PDF 为 560 个 token
- `MEDIA_RESOLUTION_LOW`：图片和 PDF 为 280 个 token
- `MEDIA_RESOLUTION_UNSPECIFIED`：图片为 1,120 个 token，PDF 为 560 个 token（默认）

以下 token 数适用于 Gemini 3 Pro Image：

- 输入图片：每张图片 560 个 token
- 输出图片：

  - 1K 分辨率：每张图片 1,120 个 token（默认）
  - 2K 分辨率：每张图片 1,120 个 token
  - 4K 分辨率：每张图片 2,000 个 token

对于 Gemini 3 之前的模型，每张图片都会使用平移和扫描功能进行处理，费用为 258 个 token。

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

使用图片时，请遵循以下最佳实践和信息以获得最佳结果。

- 如果您想要检测图片中的文本，则使用包含单张图片的提示可生成比包含多张图片的提示更好的结果。
- 如果提示包含单张图片，请将该图片放在请求中的文本提示前面。
- 如果您的提示包含多张图片，并且您希望稍后在提示中引用这些图片，或者希望模型在模型回答中引用这些图片，则在图片之前为每张图片提供索引会有所帮助。对于索引，请使用 `a` `b` `c` 或 `image 1` `image 2` `image 3`。以下是在提示中使用已编入索引的图片的示例：

  ```
  image 1
  image 2
  image 3

  Write a blogpost about my day using image 1 and image 2. Then, give me ideas
  for tomorrow based on image 3.
  ```
- 使用分辨率更高的图片；这样可生成更好的结果。
- 在提示中添加一些示例。
- 请先将图片旋转到适当方向，然后再将其添加到提示中。
- 避免使用模糊的图片。

## 限制

虽然多模态 Gemini 模型在许多多模态应用场景中表现出强大功能，但了解模型的限制非常重要：

- **内容审核**：模型拒绝对违反我们安全政策的图片提供回答。
- **空间推理**：模型在定位图片中的文本或对象时并不精确。它们可能只返回对象数的近似值。
- **医疗用途**：模型不适合解读医学图片（例如 X 光片和 CT 扫描），也不适合提供医学建议。
- **人物识别**：模型不应用于识别图片中并非名人的人。
- **准确率**：模型在解读低画质、旋转或分辨率极低的图片时可能会产生幻觉或出错。在解读图片文档中的手写文本时，模型也可能会产生幻觉。

## 后续步骤

- 了解如何[发送聊天提示请求](send-chat-prompts-gemini.md)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
