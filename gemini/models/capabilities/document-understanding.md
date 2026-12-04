---
title: "文档理解"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding?hl=zh-cn
---

> 如需查看文档理解示例，请在以下任一环境中运行“使用 Gemini 进行文档处理”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/document-processing/document_processing.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fdocument-processing%2Fdocument_processing.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fdocument-processing%2Fdocument_processing.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/document-processing/document_processing.ipynb)

您可以在 Gemini 请求中添加文档（PDF 和 TXT 文件），以执行涉及理解所含文档内容的任务。本页面介绍了如何使用 Google Cloud 控制台和 Agent Platform API，在 Gemini Enterprise Agent Platform 中向发送给 Gemini 的请求添加 PDF。

## 支持的模型

下表列出了支持文档理解的模型：

| 模型 | 媒体详情 | MIME 类型 |
| --- | --- | --- |
| - [Gemini Omni Flash](../gemini/omni-flash-preview.md) 预览版 - [Gemini Omni 1.2 Flash](../gemini/omni-1-2-flash.md) - [Gemini Omni 1.1 Flash](../gemini/omni-1-1-flash.md) 预览版 | - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限：50 MB - 通过控制台直接上传的每个文件的文件大小上限：7 MB | - `text/plain` |
| - [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) - [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) | - 每个提示的文件数量上限：128k 个 token 的上下文窗口支持的数量 - 每个文件的页数上限： 12.8 万个 token 的上下文窗口支持的页数 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） | - `application/pdf` - `text/plain` |
| - [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) - [Gemini 4 Neon](../gemini/4-neon.md) - [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) - [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) - [Gemini 4 Carbon](../gemini/4-carbon.md) | - 每个提示的文件数量上限： 3,000 个文档（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数： 560 - 适用于扫描版 PDF 的 OCR： 默认不使用 | - `application/pdf` - `text/plain` - `application/msword` - `application/vnd.openxmlformats-officedocument.wordprocessingml.document` - `application/vnd.openxmlformats-officedocument.wordprocessingml.template` - `application/vnd.oasis.opendocument.text` - `application/vnd.ms-powerpoint` - `application/vnd.openxmlformats-officedocument.presentationml.presentation` - `application/vnd.oasis.opendocument.presentation` - `application/vnd.ms-excel` - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` - `application/vnd.oasis.opendocument.spreadsheet` |
| - [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) - [Gemini 4 Argon](../gemini/4-argon.md) - [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) - [Gemini 3.8 Flash](../gemini/3-8-flash.md) - [Gemini 3.7 Flash](../gemini/3-7-flash.md) - [Gemini 3.6 Flash](../gemini/3-6-flash.md) - [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) - [Gemini 3.5 Flash](../gemini/3-5-flash.md) - [Gemini 3.1 Pro](../gemini/3-1-pro.md) 预览版 - [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) - [Gemini 3 Flash](../gemini/3-flash.md) 预览版 | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数： 560 - 适用于扫描版 PDF 的 OCR： 默认不使用 | - `application/pdf` - `text/plain` |
| - [Gemini 3.8 Live](../gemini/3-8-live.md) |  | - `text/plain` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md) - [Gemini 3 Pro Image](../gemini/3-pro-image.md) | - 每个提示的文件数量上限：65,536 个 token 的上下文窗口支持的数量 - 每个文件的页数上限： 65,536 个 token 的上下文窗口支持的页数 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Pro](../gemini/2-5-pro.md) - [Gemini 2.5 Flash](../gemini/2-5-flash.md) | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000（在未迁移的端点上为 1,000） - 内嵌部分大小上限： 256 MB（对于未迁移的端点，PDF 为 50 MiB，纯文本为 7 MiB） - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB（对于未迁移的端点，PDF 文件大小上限为 50 MiB，纯文本文件大小上限为 7 MiB） - 通过公开 HTTP 或 HTTPS 网址导入时，每个文件的文件大小上限： 15 MiB（对于未迁移端点上的纯文本，上限为 7 MiB） - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：1,000 - 内嵌部分大小上限： 256 MB（对于未迁移的端点，PDF 为 50 MiB，纯文本为 7 MiB） - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB（对于未迁移的端点，PDF 文件大小上限为 50 MiB，纯文本文件大小上限为 7 MiB） - 通过公开 HTTP 或 HTTPS 网址导入时，每个文件的文件大小上限： 15 MiB（对于未迁移端点上的纯文本，上限为 7 MiB） - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限：7 MB（总共 10 MB） | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Flash 图片](../gemini/2-5-flash-image.md) | - 每个提示的文件数量上限：3 - 每个文件的页数上限：3 - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限：50 MB (application/pdf) 或 7 MB (text/plain) - 通过控制台直接上传的每个文件的文件大小上限：7 MB | - `application/pdf` - `text/plain` |

1这是项目中所有请求的文档输入的 TPM 上限。对于其他模态，该 TPM 上限也适用。

配额指标为 `generate_content_document_input_per_base_model_id_and_resolution`。

如需查看 Gemini 模型支持的语言列表，请参阅 [Google 模型](../google-models.md)的模型信息。如需详细了解如何设计多模态提示，请参阅[设计多模态提示](design-multimodal-prompts.md)。如果您正在寻找一种直接在移动应用和 Web 应用中使用 Gemini 的方法，请参阅适用于 Swift、Android、Web、Flutter 和 Unity 应用的 [Firebase AI Logic 客户端 SDK](https://firebase.google.com/docs/ai-logic?hl=zh-cn)。

## API 端点和上下文窗口限制

标准 Gemini 3 及更高版本的模型在 `generateContent` 和 [Interactions API](interactions.md) 中，每个请求最多可接受 3,000 个图片和 PDF 文件（总和）、1,000 个音频文件或 10 个视频（如果包含纯文本文件，则多模态文件总数最多为 6,500 个）。未迁移的 Gemini 2.5 端点和 `gemini-3.1-pro-preview-customtools` 会强制执行旧版文件大小、PDF 页面（1,000 页）以及 HTTP 或 HTTPS 网址数量限制。实际请求限制还取决于 API 端点、文件来源和上下文窗口：

- **Interactions API 针对 Cloud Storage 文件的 URI 限制**：[Interactions API 请求](interactions/developer-guide.md#access-storage-files)支持每个模型互动请求最多包含 100 个不同的 Cloud Storage (`gs://`) URI，包括通过 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 请求支持 `gs://` URI，但不得超过模型项限制。
- **文件来源、内嵌部分和请求载荷限制**：从 Cloud Storage 引用的单个文件不能超过 2 GiB 减去 500 KiB，从公共 HTTP 或 HTTPS 网址引用的文件不能超过 15 MiB。在 `generateContent` 和 `streamGenerateContent` 上，对于标准 Gemini 3 及更高版本的模型，每个内嵌附件 (`inline_data`) 的大小不得超过 256 MB，并且压缩后的 HTTP 或 gRPC 请求载荷总大小不得超过 500 MiB（base64 编码会增加大约 33% 的大小开销）。在 Interactions API 上，对于同步或流式请求，压缩后的 HTTP 请求载荷不能超过 256 MiB；当 `service_tier` 设置为 `deferred`（这要求 `background` 和 `store` 均为 `true`）时，未压缩的请求不能超过 9.75 MiB。
- **上下文窗口**：请求中所有多模态输入和文本的词元总数不能超过模型的输入词元上限（标准 Gemini 3 及更高版本模型的上限为 1,048,576 个词元）。

## 在请求中添加文档

以下代码示例展示了如何在提示请求中添加 PDF 文件。此 PDF 文件示例适用于所有 Gemini 多模态模型。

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
model_id = "gemini-3.8-flash"

prompt = """
You are a highly skilled document summarization specialist.
Your task is to provide a concise executive summary of no more than 300 words.
Please summarize the given document for a general audience.
"""

pdf_file = Part.from_uri(
    file_uri="gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
    mime_type="application/pdf",
)

response = client.models.generate_content(
    model=model_id,
    contents=[pdf_file, prompt],
)

print(response.text)
# Example response:
# Here is a summary of the document in 300 words.
#
# The paper introduces the Transformer, a novel neural network architecture for
# sequence transduction tasks like machine translation. Unlike existing models that rely on recurrent or
# convolutional layers, the Transformer is based entirely on attention mechanisms.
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

	"google.golang.org/genai"
)

// generateTextWithPDF shows how to generate text using a PDF file input.
func generateTextWithPDF(w io.Writer) error {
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
			{Text: `You are a highly skilled document summarization specialist.
	Your task is to provide a concise executive summary of no more than 300 words.
	Please summarize the given document for a general audience.`},
			{FileData: &genai.FileData{
				FileURI:  "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
				MIMEType: "application/pdf",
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
	// "Attention Is All You Need" introduces the Transformer,
	// a groundbreaking neural network architecture designed for...
	// ...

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

public class TextGenerationWithPdf {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with PDF file input
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      String prompt =
          "You are a highly skilled document summarization specialist.\n"
              + " Your task is to provide a concise executive summary of no more than 300 words.\n"
              + " Please summarize the given document for a general audience";

      GenerateContentResponse response =
          client.models.generateContent(
              modelId,
              Content.fromParts(
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
                      "application/pdf"),
                  Part.fromText(prompt)),
              null);

      System.out.print(response.text());
      // Example response:
      // The document introduces the Transformer, a novel neural network architecture designed for
      // sequence transduction tasks, such as machine translation. Unlike previous dominant models
      // that rely on complex recurrent or convolutional neural networks, the Transformer proposes a
      // simpler, more parallelizable design based *solely* on attention mechanisms, entirely
      // dispensing with recurrence and convolutions...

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

  const prompt = `You are a highly skilled document summarization specialist.
    Your task is to provide a concise executive summary of no more than 300 words.
    Please summarize the given document for a general audience.`;

  const pdfFile = {
    fileData: {
      fileUri: 'gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf',
      mimeType: 'application/pdf',
    },
  };

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: [pdfFile, prompt],
  });

  console.log(response.text);

  // Example response:
  //  Here is a summary of the document in 300 words.
  //  The paper introduces the Transformer, a novel neural network architecture for
  //  sequence transduction tasks like machine translation. Unlike existing models that rely on recurrent or
  //  convolutional layers, the Transformer is based entirely on attention mechanisms.
  //  ...

  return response.text;
}
```

### C#

了解如何安装或更新 [C#](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview?hl=zh-cn)。

如需了解详情，请参阅 [SDK 参考文档](https://github.com/googleapis/dotnet-genai)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```objective-c
using Google.GenAI;
using Google.GenAI.Types;
using System;
using System.Collections.Generic;
using System.Threading.Tasks;

public class TextGenWithPdf
{
    public async Task<string> GenerateContent(
        string projectId = "your-project-id",
        string location = "global",
        string model = "gemini-2.5-flash")
    {
        await using var client = new Client(
            project: projectId,
            location: location,
            vertexAI: true,
            httpOptions: new HttpOptions { ApiVersion = "v1" });

        string prompt = @"
            You are a highly skilled document summarization specialist.
            Your task is to provide a concise executive summary of no more than 300 words.
            Please summarize the given document for a general audience.";

        var contents = new List<Content>
        {
            new Content
            {
                Role = "user",
                Parts = new List<Part>
                {
                    new Part
                    {
                        FileData = new FileData
                        {
                            FileUri = "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
                            MimeType = "application/pdf",
                        }
                    },
                    new Part { Text = prompt }
                }
            }
        };

        GenerateContentResponse response = await client.Models.GenerateContentAsync(model: model, contents: contents);

        string responseText = response.Candidates[0].Content.Parts[0].Text;
        Console.WriteLine(responseText);
        // Example response:
        // This paper introduces the Transformer, a novel neural network architecture designed
        // for processing sequences, such as those found in language translation. Traditionally,
        // such tasks have relied on complex recurrent or convolutional neural networks...
        return responseText;
    }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `FILE_URI`：要包含在提示中的文件的 URI 或网址。可接受的值包括：

  指定 `fileURI` 时，您还必须指定文件的媒体类型 (`mimeType`)。 如果启用了 VPC Service Controls，则不支持为 `fileURI` 指定媒体文件网址。

  如果您在 Cloud Storage 中没有 PDF 文件，则可以使用以下公开提供的文件：`gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf`，MIME 类型为 `application/pdf`。如需查看此 PDF，请[打开示例 PDF 文件](https://storage.googleapis.com/cloud-samples-data/generative-ai/pdf/2403.05530.pdf)。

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
   例如 `You are a very professional document summarization specialist. Please summarize the given       document.`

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
            "text": "This report presents Gemini 2.0 Pro.\n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.13273923,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08819004
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1046602,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.0996453
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.15987214,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.098946586
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.056966383,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.075721376
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 19882,
    "candidatesTokenCount": 336,
    "totalTokenCount": 20218
  }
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

## 设置可选模型参数

每个模型都有一组可设置的可选参数。如需了解详情，请参阅[内容生成参数](content-generation-parameters.md)。

## 文档 token 化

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

在 Gemini 3 模型中，文档 token 化使用可变序列长度，这取代了之前模型中使用的平移和扫描方法，从而提高了质量并缩短了延迟时间。

您可以为 PDF 输入指定媒体分辨率，这会影响文档如何进行 token 化以及每个文档使用多少个 token。您可以在 `generationConfig` 中设置 `media_resolution` 以应用于请求中的所有媒体，也可以为各个媒体部分设置它，这会覆盖顶级设置。

Gemini 3 模型支持以下分辨率：

- `MEDIA_RESOLUTION_HIGH`：1120 个 token（针对 PDF）
- `MEDIA_RESOLUTION_MEDIUM`：560 个 token（针对 PDF）
- `MEDIA_RESOLUTION_LOW`：PDF 每页 280 个 token
- `MEDIA_RESOLUTION_UNSPECIFIED`：560 个（针对 PDF）（默认值）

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

## PDF 文件最佳实践

使用 PDF 文件时，请遵循以下最佳实践和信息以获得最佳结果：

- 如果提示包含单个 PDF 文件，请将该 PDF 文件放在请求中的文本提示前面。
- 如果您的文档很长，请考虑将其拆分为多个 PDF 进行处理。
- 使用以文本形式呈现的 PDF 文件，而不是使用扫描图片中的文本。此格式可确保文本是机器可读的，与扫描的图片 PDF 相比，文本更易于模型修改、搜索和操作。在使用合同等包含大量文本的文档时，这样可以提供最佳结果。

## 限制

虽然多模态 Gemini 模型在许多多模态应用场景中表现出强大功能，但了解模型的限制非常重要：

- **空间推理**：模型在定位 PDF 中的文本或对象时并不精确。它们可能只返回对象数的近似值。
- **准确性**：模型在解读 PDF 文档中的手写文字时可能会产生幻觉。

## 后续步骤

- 了解如何[发送聊天提示请求](send-chat-prompts-gemini.md)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
