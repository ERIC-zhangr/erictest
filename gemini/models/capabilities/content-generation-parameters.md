---
title: "内容生成参数"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters?hl=zh-cn
---

本页面显示了您可以在向模型发出的请求中设置的可选采样参数。每个模型的可用参数可能有所不同。如需了解详情，请参阅 [参考文档](../../reference/models/inference.md#generationconfig)。

## token 采样参数

本部分中的参数会影响模型从其词汇表中选择下一个 token 的方式。通过调整这些参数，您可以控制所生成文本的随机性和多样性。

> **警告：**对于 Gemini 3.6 Flash 及更高版本的模型，不支持 token 采样参数（`temperature`、`topP` 和 `topK`）的自定义值，如果设置了这些值，系统会忽略它们；而惩罚参数（`frequencyPenalty` 和 `presencePenalty`）的自定义值会返回错误。请从您的请求中移除这些参数。

### Top-K

Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。

对于 Gemini 3.5 Flash，`topK` 固定为 64，无法修改。

如需了解详情，请参阅 [`topK`](../../reference/models/inference.md#top-k)。

### Top-P

Top-P 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.3、0.2 和 0.1，并且 top-P 值为 `0.5`，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C，将其作为候选词元。

指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。

 如需了解详情，请参阅 [`topP`](../../reference/models/inference.md#top-p)。

### 温度

温度 (temperature) 在生成回复期间用于采样，在应用 `topP` 和 `topK` 时会生成回复。温度可以控制词元选择的随机性。
较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

 `1.0` 是建议的温度初始值。

较低的温度会产生可预测（但并非完全[确定性](https://medium.com/google-cloud/is-a-zero-temperature-deterministic-c4a7faef4d20)）的结果。如需了解详情，请参阅 [`temperature`](../../reference/models/inference.md#temperature)。

## 停止参数

通过本部分中的参数，您可以定义生成过程应停止的条件，从而精确控制模型生成的输出的长度和内容。

### 输出词元数上限

设置 [`maxOutputTokens`](../../reference/models/inference.md#maxOutputTokens) 以限制回答中生成的 token 数量。一个 token 约为 4 个字符，因此 100 个 token 大约对应 60-80 个字词。对于非思考模型，设置较低的值可限制回答的长度。

对于思考模型，`maxOutputTokens` 涵盖内部思考 Token 和可见输出 Token。如果思考过程耗尽了整个限额，模型会停止运行，并返回 `MAX_TOKENS` 结束原因，同时输出截断或空的结果。如需在不截断回答的情况下降低延迟时间或 token 用量，请降低思考级别或预算，而不是设置较低的 `maxOutputTokens` 值。如需了解详情，请参阅 [Token 限制](../thinking.md#token-limits)。

### 停止序列

在 [`stopSequences`](../../reference/models/inference.md#stopSequences) 中定义字符串，告知模型在回答中遇到其中一个字符串时，停止生成文本。如果某个字符串在回答中多次出现，则回答会在首次出现该字符串的位置截断。字符串区分大小写。

## token 惩罚参数

本部分中的参数可让您根据 token 在输出中的频率和存在情况，控制生成 token 的可能性。

> **警告：**Gemini 3.6 Flash 及更高版本的模型不支持 `frequencyPenalty` 和 `presencePenalty` 的自定义值，如果设置，则会返回错误。请从您的请求中移除这些参数。

### 频次惩罚

正值会惩罚生成的文本中反复出现的词元，从而降低重复内容概率。最小值为 `-2.0`。最大值为 `2.0`，但不包括该数值。
 如需了解详情，请参阅 [`GenerationConfig` 文档中的 `frequencyPenalty`](../../reference/rest/Shared.Types/GeminiExample.md#GenerationConfig)。

### 存在性惩罚

正值会惩罚已生成文本中已存在的词元，从而增加生成更多样化内容的概率。最小值为 `-2.0`。最大值为 `2.0`，但不包括该数值。
 如需了解详情，请参阅 [`GenerationConfig` 文档中的 `presencePenalty`](../../reference/rest/Shared.Types/GeminiExample.md#GenerationConfig)。

## 回答格式参数

通过本部分中的参数，您可以配置模型生成的输出的格式。

### 回答 MIME 类型

设置 [`responseMimeType`](../../reference/models/inference.md#responseMimeType) 以指定生成的候选文本的输出回答 MIME 类型。支持的值包括：

- `text/plain`（默认值）：纯文本输出。
- `application/json`：候选项中的 JSON 响应。
- `text/x.enum`：对于分类任务，输出响应 schema 中定义的枚举值。

指定适当的回答类型，以避免出现意外行为。例如，如果您需要 JSON 格式的回答，请指定 `application/json`，而不是 `text/plain`。

如需了解详情，请参阅 [`responseMimeType`](../../reference/models/inference.md#responseMimeType) 和[结构化输出](control-generated-output.md)。

## 高级参数

您可以使用这些参数在回答中返回有关 token 的更多信息，或控制回答的可变性。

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

### 候选数量

要返回的响应变体数量。 对于每个请求，您需要为所有候选词元的输出词元付费，但只需为输入词元支付一次费用。

指定多个候选项是适用于 `generateContent` 的预览版功能（不支持 `streamGenerateContent`）。

 如需了解详情，请参阅 [`candidateCount`](../../reference/models/inference.md#candidateCount)。

### 种子

当种子固定为特定值时，模型会尽最大努力为重复请求提供相同的回答。无法保证确定性输出。此外，更改模型或参数设置（例如温度）可能会导致回答发生变化，即使您使用相同的种子值也是如此。默认情况下，系统会使用随机种子值。
 如需了解详情，请参阅 [`seed`](../../reference/models/inference.md#seed)。

### 示例

以下示例展示了如何使用参数来调优模型的回答。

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
from google.genai.types import GenerateContentConfig, HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Why is the sky blue?",
    # See the SDK documentation at
    # https://googleapis.github.io/python-genai/genai.html#genai.types.GenerateContentConfig
    config=GenerateContentConfig(
        temperature=0,
        candidate_count=1,
        response_mime_type="application/json",
        top_p=0.95,
        top_k=20,
        seed=5,
        max_output_tokens=500,
        stop_sequences=["STOP!"],
        presence_penalty=0.0,
        frequency_penalty=0.0,
    ),
)
print(response.text)
# Example response:
# {
#   "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering. When ...
# }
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

// generateWithConfig shows how to generate text using a text prompt and custom configuration.
func generateWithConfig(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	modelName := "gemini-3.8-flash"
	contents := genai.Text("Why is the sky blue?")
	// See the documentation: https://pkg.go.dev/google.golang.org/genai#GenerateContentConfig
	config := &genai.GenerateContentConfig{
		Temperature:      genai.Ptr(float32(0.0)),
		CandidateCount:   int32(1),
		ResponseMIMEType: "application/json",
	}

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)
	// Example response:
	// {
	//   "explanation": "The sky is blue due to a phenomenon called Rayleigh scattering ...
	// }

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

  const config = {
    temperature: 0,
    candidateCount: 1,
    responseMimeType: 'application/json',
    topP: 0.95,
    topK: 20,
    seed: 5,
    maxOutputTokens: 500,
    stopSequences: ['STOP!'],
    presencePenalty: 0.0,
    frequencyPenalty: 0.0,
  };

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: 'Why is the sky blue?',
    config: config,
  });

  console.log(response.text);

  // Example response:
  // {
  //   "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering. When ...
  // }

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
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;

public class TextGenerationConfigWithText {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with text input and optional configurations
  public static String generateContent(String modelId) {
    // Client Initialization. Once created, it can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      // Set optional configuration parameters
      GenerateContentConfig contentConfig =
          GenerateContentConfig.builder()
              .temperature(0.0F)
              .candidateCount(1)
              .responseMimeType("application/json")
              .topP(0.95F)
              .topK(20F)
              .seed(5)
              .maxOutputTokens(500)
              .stopSequences("STOP!")
              .presencePenalty(0.0F)
              .frequencyPenalty(0.0F)
              .build();

      // Generate content using optional configuration
      GenerateContentResponse response =
          client.models.generateContent(modelId, "Why is the sky blue?", contentConfig);

      System.out.print(response.text());
      // Example response:
      // {
      //  "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering.
      // Sunlight, which appears white, is actually composed of all the colors of the rainbow...
      // }
      return response.text();
    }
  }
}
```

## 后续步骤

- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
- 了解[安全方面的系统说明](safety-system-instructions.md)。
- 了解[监控滥用行为](../abuse-monitoring.md)。
- 了解 [Responsible AI](../responsible-ai.md)。
