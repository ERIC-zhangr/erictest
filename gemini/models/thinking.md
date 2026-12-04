---
title: "思考型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking?hl=zh-cn
---

思考模型会在返回回答之前生成内部“思考”过程。此功能可帮助模型执行复杂的多步规划、解决数学问题并生成准确的代码。

本页面介绍了如何：

- [配置思考级别和 token 预算](../index.md#configure-thinking)
- [查看思考总结](../index.md#thought-summaries)
- [使用思考签名在多轮对话中保留推理状态](../index.md#signatures)

## 支持的模型

以下模型支持思考功能：

#### 点击即可展开支持的模型

- [Gemini Robotics ER 2](gemini/robotics-er-2.md)
  预览版
- [Gemini Omni Flash](gemini/omni-flash-preview.md)
  预览版
- [Gemini Omni 1.2 Flash](gemini/omni-1-2-flash.md)
- [Gemini Omni 1.1 Flash](gemini/omni-1-1-flash.md)
  预览版
- [Gemini Nano Banana 2.1](gemini/nano-banana-2-1.md)
- [Gemini 4 Neon for cyber](gemini/4-neon.md#cyber)
- [Gemini 4 Neon](gemini/4-neon.md)
- [Gemini 4 Hydrogen](gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](gemini/4-argon.md#cyber)
- [Gemini 4 Argon](gemini/4-argon.md)
- [Gemini 3.8 Flash Cyber](gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](gemini/3-8-flash.md)
- [Gemini 3.7 Flash](gemini/3-7-flash.md)
- [Gemini 3.6 Flash](gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](gemini/3-5-flash.md)
- [Gemini 3.1 Pro](gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](gemini/3-1-flash-lite-image.md)
- [Gemini 3.1 Flash-Lite](gemini/3-1-flash-lite.md)
- [Gemini 3.1 Flash Image](gemini/3-1-flash-image.md)
- [Gemini 3 Pro Image](gemini/3-pro-image.md)
- [Gemini 3 Flash](gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](gemini/2-5-flash.md)

## 控制模型思考

在支持的 Gemini 模型中，思考功能默认处于启用状态。在 Agent Studio 中，您可以查看完整的思考过程以及生成的回答。

由于模型行为具有不确定性，因此无法保证每个请求都会触发思考过程。即使启用了思考功能，并且您设置了思考等级、思考预算或 `include_thoughts`，模型也可能会在不思考的情况下回答某些请求，并且不返回任何思考部分。您的应用必须能够处理不包含思考部分的响应。

思考过程的配置方式取决于模型版本：

- [Gemini 3 及更高版本的模型](../index.md#gemini-3-and-later-models)
- [Gemini 2.5 及更早版本的模型](../index.md#gemini-2-5-and-earlier-models)

### Gemini 3 及更高版本的模型

Gemini 3 模型使用 `thinking_level` 参数。此参数用于设置离散推理层级，以便您在延迟时间和推理深度之间进行优化。

### 控制台

1. 前往 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)，依次选择**新建 > 对话**，然后展开模型面板。

   [打开 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)
2. 在**模型设置**面板中，从**模型**菜单中选择一个受支持的模型。
3. 从**思考级别**下拉菜单中选择一个值。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="How does AI work?",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            # Options: MINIMAL, LOW, MEDIUM, HIGH, XHIGH
            thinking_level=types.ThinkingLevel.THINKING_LEVEL_VALUE
        )
    ),
)

print(response.text)
```

> **警告：**`thinking_budget` 参数已针对 Gemini 3 及更高版本的模型弃用。在 Gemini 4 模型上设置 `thinking_budget` 会返回 `400: INVALID_ARGUMENT` 错误，而在 Gemini 3 模型上使用它可能会导致间歇性 `400: INVALID_ARGUMENT` 错误。
>
>
>
>
> 在同一请求中同时指定 `thinking_level` 和 `thinking_budget` 会返回错误。使用 Gemini 3 及更高版本的模型时，请从请求中移除 `thinking_budget`，以避免这些错误。

#### 思考等级值

您可以将 `thinking_level` 设为以下某个值：

- **`MINIMAL`**：使用尽可能少的 token 进行思考。最适合不需要长时间推理的简单任务。`MINIMAL` 在多轮对话中需要[思考签名](thinking/thought-signatures.md)；如果省略，模型会返回 `400: INVALID_ARGUMENT` 错误。Gemini 4 模型不支持此功能。
- **`LOW`**：使用较少的思考 token，以更快地给出回答。最适合任务复杂度较低的高吞吐量应用。
- **`MEDIUM`**：在推理质量和延迟时间之间取得平衡。适用于中等复杂度的任务，这些任务可受益于中间推理步骤。
- **`HIGH`**：为需要深度推理、多步问题解决、正式代码验证或多轮工具执行的复杂提示使用高思考预算。
- **`XHIGH`**：为最难的数学、科学、形式化验证和长跨度软件工程任务分配最大思考能力。[Gemini 4 Neon](gemini/4-neon.md)、[Gemini 4 Neon for cyber](gemini/4-neon.md#cyber) 和 [Gemini 4 Hydrogen](gemini/4-hydrogen.md) 支持此功能。

#### 各模型支持的思考等级

下表按模型列出了支持的 `thinking_level` 值和默认配置：

| 模型 | 支持的 `thinking_level` 值 | 默认 |
| --- | --- | --- |
| [Gemini Robotics ER 2](gemini/robotics-er-2.md) 预览版 | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `HIGH` |
| [Gemini Nano Banana 2.1](gemini/nano-banana-2-1.md) | `MINIMAL`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 4 Neon for cyber](gemini/4-neon.md#cyber) | `LOW`、`MEDIUM`、`HIGH`、`XHIGH` | `HIGH` |
| [Gemini 4 Neon](gemini/4-neon.md) | `LOW`、`MEDIUM`、`HIGH`、`XHIGH` | `HIGH` |
| [Gemini 4 Hydrogen](gemini/4-hydrogen.md) | `LOW`、`MEDIUM`、`HIGH`、`XHIGH` | `HIGH` |
| [Gemini 4 Carbon for cyber](gemini/4-carbon.md#cyber) | `LOW`、`MEDIUM`、`HIGH` | `HIGH` |
| [Gemini 4 Carbon](gemini/4-carbon.md) | `LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 4 Argon Cyber Permissive](gemini/4-argon.md#cyber) | `LOW`、`MEDIUM`、`HIGH` | `HIGH` |
| [Gemini 4 Argon](gemini/4-argon.md) | `LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash Cyber](gemini/3-8-flash-cyber.md) | `LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash](gemini/3-8-flash.md) | `LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.7 Flash](gemini/3-7-flash.md) | `LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.6 Flash](gemini/3-6-flash.md) | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.5 Flash-Lite](gemini/3-5-flash-lite.md) | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `MINIMAL` |
| [Gemini 3.5 Flash](gemini/3-5-flash.md) | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `MEDIUM` |
| [Gemini 3.1 Pro](gemini/3-1-pro.md) 预览版 | `LOW`、`MEDIUM`、`HIGH` | `HIGH` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](gemini/3-1-flash-lite-image.md) | `MINIMAL`，`HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash-Lite](gemini/3-1-flash-lite.md) | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash Image](gemini/3-1-flash-image.md) | `MINIMAL`，`HIGH` | `MINIMAL` |
| [Gemini 3 Pro Image](gemini/3-pro-image.md) | `HIGH` | `HIGH` |
| [Gemini 3 Flash](gemini/3-flash.md) 预览版 | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH` | `HIGH` |

#### 图片生成模型

以下内容介绍了图片生成模型如何处理 `thinking_level`：

- **Gemini 3 Pro Image (Nano Banana Pro)**：始终在 `HIGH` 思考级别使用思考。您无法关闭此模型的思考功能，也无法降低其 `thinking_level`。
- **Gemini 3.1 Flash Image、Gemini 3.1 Flash-Lite Image 和 Gemini Nano Banana 2.1**：支持上表中列出的可配置 `thinking_level` 值。

在思考过程中，这些图片生成模型可以生成中间文本和图片思考。默认情况下，回答中会包含思考过程，这些思考过程会以标记为 `thought: true` 的 `Part` 对象形式呈现。使用 Gemini 3.1 Flash Image 和 Gemini 3.1 Flash-Lite Image 时，`MINIMAL` 级别（默认级别）的回答不包含中间图片思考过程。如需在不关闭思考功能的情况下从回答中省略中间思考部分，请在 `ThinkingConfig` 中将 `include_thoughts` 设置为 `false`（或在 REST 中将 `includeThoughts` 设置为 `false`）。如需在多轮图片编辑请求中保留推理上下文，请在后续轮次中传回先前回答中的 `thought_signature` 值。如需了解详情，请参阅[用于多轮图片编辑的思考签名](thinking/thought-signatures.md#multi-turn-image-editing)。

### Gemini 2.5 及更早版本的模型

> **注意：**请勿将 `thinking_level` 参数与 Gemini 2.5 及更早的模型搭配使用。如果存在此参数，您的请求将返回错误。

对于 Gemini 2.5 及更早版本的模型，请使用 `thinking_budget` 参数配置思考。此参数用于设置模型在内部推理过程中可使用的 token 数量的软性限制。

### 控制台

1. 前往 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)，然后依次选择**新建 > 对话**。

   [打开 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)
2. 在**模型设置**面板中，从**模型**菜单中选择一个受支持的模型。
3. 在**思考预算**选择器中，选择**手动**，然后使用滑块调整 token 数量上限。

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
from google.genai.types import GenerateContentConfig, ThinkingConfig

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="solve x^2 + 4x + 4 = 0",
    config=GenerateContentConfig(
        thinking_config=ThinkingConfig(
            thinking_budget=1024,  # Use `0` to turn off thinking
        )
    ),
)

print(response.text)
# Example response:
#     To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
#     **Method 1: Factoring**
#     1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
#     2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
#     ...
#     ...
#     All three methods yield the same solution. This quadratic equation has exactly one distinct solution (a repeated root).
#     The solution is **x = -2**.

# Token count for `Thinking`
print(response.usage_metadata.thoughts_token_count)
# Example response:
#     886

# Total token count
print(response.usage_metadata.total_token_count)
# Example response:
#     1525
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

```mysql
const {GoogleGenAI} = require('@google/genai');

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

async function generateWithThoughts(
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
    contents: 'solve x^2 + 4x + 4 = 0',
    config: {
      thinkingConfig: {
        thinkingBudget: 1024,
      },
    },
  });

  console.log(response.text);
  // Example response:
  //  To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
  //  **Method 1: Factoring**
  //  1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
  //  2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
  //  ...
  //  ...
  //  All three methods yield the same solution. This quadratic equation has exactly one distinct solution (a repeated root).
  //  The solution is **x = -2**.

  // Token count for `Thinking`
  console.log(response.usageMetadata.thoughtsTokenCount);
  // Example response:
  //  886

  // Total token count
  console.log(response.usageMetadata.totalTokenCount);
  // Example response:
  //  1525
  return response.text;
}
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

// generateThinkingBudgetContentWithText demonstrates how to generate text including the model's thought process.
func generateThinkingBudgetContentWithText(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	modelName := "gemini-3.8-flash"
	thinkingBudget := int32(1024) //Use `0` to turn off thinking
	contents := []*genai.Content{
		{
			Parts: []*genai.Part{
				{Text: "solve x^2 + 4x + 4 = 0"},
			},
			Role: "user",
		},
	}

	resp, err := client.Models.GenerateContent(ctx,
		modelName,
		contents,
		&genai.GenerateContentConfig{
			ThinkingConfig: &genai.ThinkingConfig{
				ThinkingBudget: &thinkingBudget,
			},
		},
	)
	if err != nil {
		return fmt.Errorf("generate content failed: %w", err)
	}

	if resp.UsageMetadata != nil {
		fmt.Fprintf(w, "Thoughts token count: %d\n", resp.UsageMetadata.ThoughtsTokenCount)
		//Example response:
		//  908
		fmt.Fprintf(w, "Total token count: %d\n", resp.UsageMetadata.TotalTokenCount)
		//Example response:
		//  1364
	}

	fmt.Fprintln(w, resp.Text())

	// Example response:
	//    To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
	//    **Method 1: Factoring**
	//    1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
	//    2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
	//    ...
	//    ...
	//    Both methods yield the same result.
	//    The solution to the equation $x^2 + 4x + 4 = 0$ is **$x = -2$**.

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
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.ThinkingConfig;

public class ThinkingBudgetWithTxt {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text controlling the thinking budget
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      GenerateContentConfig contentConfig =
          GenerateContentConfig.builder()
              .thinkingConfig(ThinkingConfig.builder().thinkingBudget(1024).build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(modelId, "solve x^2 + 4x + 4 = 0", contentConfig);

      System.out.println(response.text());
      // Example response:
      // To solve the equation $x^2 + 4x + 4 = 0$, we can use several methods:
      //
      // **Method 1: Factoring (Recognizing a Perfect Square Trinomial)**
      //
      // Notice that the left side of the equation is a perfect square trinomial. It fits the form
      // $a^2 + 2ab + b^2 = (a+b)^2$...
      // ...
      // The solution is $x = -2$.

      response
          .usageMetadata()
          .ifPresent(
              metadata -> {
                System.out.println("Token count for thinking: " + metadata.thoughtsTokenCount());
                System.out.println("Total token count: " + metadata.totalTokenCount());
              });
      // Example response:
      // Token count for thinking: Optional[885]
      // Total token count: Optional[1468]
      return response.text();
    }
  }
}
```

如果您未指定预算，模型会动态设置 token 预算，最多为 8,192 个 token。如需在 API 中明确启用动态预算，请将 `thinking_budget` 设置为 `-1`。

> **注意：**思考预算是一个*软性限制*。实际生成的思考 token 数量可能会略有不同。如果您的应用需要更低的延迟时间，请设置更低的预算或将预算设置为 `0`。

#### 各模型支持的思考预算

下表列出了每个模型的 token 数量下限、上限和默认限制：

| 模型 | 最低 token 数 | token 数上限 | 默认 |
| --- | --- | --- | --- |
| Gemini 2.5 Flash | 1 | 24,576 | 自动（最多 8,192 个 token） |
| Gemini 2.5 Pro | 128 | 32,768 | 自动（最多 8,192 个 token） |
| Gemini 2.5 Flash-Lite | 512 | 24,576 | 自动（最多 8,192 个 token） |

#### 关闭思考功能

您可以通过将 `thinking_budget` 设置为 `0`，为 Gemini 2.5 Flash 和 Gemini 2.5 Flash-Lite 关闭思考功能。虽然思考内容不会在回答中返回，但生成的文本可能仍会显示推理式输出。

您无法关闭 Gemini 2.5 Pro 的思考功能。

### token 数量上限

`max_output_tokens` 参数用于限制模型在回答中可生成的 token 总数，包括思考 token 和最终输出 token。设置 `max_output_tokens` 会强制执行硬性截止，而不会改变模型分配推理工作量 (`thinking_level`) 或预算 (`thinking_budget`) 的方式。

如果模型在思考过程中达到 `max_output_tokens`，生成过程会停止并返回 `finish_reason: MAX_TOKENS`，同时输出会被截断或为空。您需要为截止前生成的所有思考 token 付费。如需在不截断回答的情况下减少延迟时间或 token 用量，请降低 `thinking_level`（对于 Gemini 2.5，则为 `thinking_budget`），而不是降低 `max_output_tokens`。如需了解详情，请参阅[输出 token 数量上限](capabilities/content-generation-parameters.md#max-output-tokens)。

## 查看思考总结

*思考摘要*会显示中间推理步骤以及模型的最终回答。Gemini 2.5 及更高版本的模型支持思考总结。默认情况下，Gemini 3 Pro Image 等图片生成模型会返回中间文本和图片思考过程（每个 `Part` 上有 `thought: true`）。将 `include_thoughts` 设置为 `false` 即可忽略这些内容。如需了解详情，请参阅[图片生成模型](../index.md#image-generation-models)。

### 控制台

Agent Studio 中默认启用思考总结。如需查看总结性推理步骤，请展开**思考**面板。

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
from google.genai.types import GenerateContentConfig, ThinkingConfig

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.1-pro-preview",
    contents="solve x^2 + 4x + 4 = 0",
    config=GenerateContentConfig(
        thinking_config=ThinkingConfig(include_thoughts=True)
    ),
)

print(response.text)
# Example Response:
#     Okay, let's solve the quadratic equation x² + 4x + 4 = 0.
#     ...
#     **Answer:**
#     The solution to the equation x² + 4x + 4 = 0 is x = -2. This is a repeated root (or a root with multiplicity 2).

for part in response.candidates[0].content.parts:
    if part and part.thought:  # show thoughts
        print(part.text)
# Example Response:
#     **My Thought Process for Solving the Quadratic Equation**
#
#     Alright, let's break down this quadratic, x² + 4x + 4 = 0. First things first:
#     it's a quadratic; the x² term gives it away, and we know the general form is
#     ax² + bx + c = 0.
#
#     So, let's identify the coefficients: a = 1, b = 4, and c = 4. Now, what's the
#     most efficient path to the solution? My gut tells me to try factoring; it's
#     often the fastest route if it works. If that fails, I'll default to the quadratic
#     formula, which is foolproof. Completing the square? It's good for deriving the
#     formula or when factoring is difficult, but not usually my first choice for
#     direct solving, but it can't hurt to keep it as an option.
#
#     Factoring, then. I need to find two numbers that multiply to 'c' (4) and add
#     up to 'b' (4). Let's see... 1 and 4 don't work (add up to 5). 2 and 2? Bingo!
#     They multiply to 4 and add up to 4. This means I can rewrite the equation as
#     (x + 2)(x + 2) = 0, or more concisely, (x + 2)² = 0. Solving for x is now
#     trivial: x + 2 = 0, thus x = -2.
#
#     Okay, just to be absolutely certain, I'll run the quadratic formula just to
#     double-check. x = [-b ± √(b² - 4ac)] / 2a. Plugging in the values, x = [-4 ±
#     √(4² - 4 * 1 * 4)] / (2 * 1). That simplifies to x = [-4 ± √0] / 2. So, x =
#     -2 again – a repeated root. Nice.
#
#     Now, let's check via completing the square. Starting from the same equation,
#     (x² + 4x) = -4. Take half of the b-value (4/2 = 2), square it (2² = 4), and
#     add it to both sides, so x² + 4x + 4 = -4 + 4. Which simplifies into (x + 2)²
#     = 0. The square root on both sides gives us x + 2 = 0, therefore x = -2, as
#      expected.
#
#     Always, *always* confirm! Let's substitute x = -2 back into the original
#     equation: (-2)² + 4(-2) + 4 = 0. That's 4 - 8 + 4 = 0. It checks out.
#
#     Conclusion: the solution is x = -2. Confirmed.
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

```carbon
const {GoogleGenAI} = require('@google/genai');

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

async function generateWithThoughts(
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
    contents: 'solve x^2 + 4x + 4 = 0',
    config: {
      thinkingConfig: {
        includeThoughts: true,
      },
    },
  });

  console.log(response.text);
  // Example Response:
  //  Okay, let's solve the quadratic equation x² + 4x + 4 = 0.
  //  ...
  //  **Answer:**
  //  The solution to the equation x² + 4x + 4 = 0 is x = -2. This is a repeated root (or a root with multiplicity 2).

  for (const part of response.candidates[0].content.parts) {
    if (part && part.thought) {
      console.log(part.text);
    }
  }

  // Example Response:
  // **My Thought Process for Solving the Quadratic Equation**
  //
  // Alright, let's break down this quadratic, x² + 4x + 4 = 0. First things first:
  // it's a quadratic; the x² term gives it away, and we know the general form is
  // ax² + bx + c = 0.
  //
  // So, let's identify the coefficients: a = 1, b = 4, and c = 4. Now, what's the
  // most efficient path to the solution? My gut tells me to try factoring; it's
  // often the fastest route if it works. If that fails, I'll default to the quadratic
  // formula, which is foolproof. Completing the square? It's good for deriving the
  // formula or when factoring is difficult, but not usually my first choice for
  // direct solving, but it can't hurt to keep it as an option.
  //
  // Factoring, then. I need to find two numbers that multiply to 'c' (4) and add
  // up to 'b' (4). Let's see... 1 and 4 don't work (add up to 5). 2 and 2? Bingo!
  // They multiply to 4 and add up to 4. This means I can rewrite the equation as
  // (x + 2)(x + 2) = 0, or more concisely, (x + 2)² = 0. Solving for x is now
  // trivial: x + 2 = 0, thus x = -2.
  //
  // Okay, just to be absolutely certain, I'll run the quadratic formula just to
  // double-check. x = [-b ± √(b² - 4ac)] / 2a. Plugging in the values, x = [-4 ±
  // √(4² - 4 * 1 * 4)] / (2 * 1). That simplifies to x = [-4 ± √0] / 2. So, x =
  // -2 again – a repeated root. Nice.
  //
  // Now, let's check via completing the square. Starting from the same equation,
  // (x² + 4x) = -4. Take half of the b-value (4/2 = 2), square it (2² = 4), and
  // add it to both sides, so x² + 4x + 4 = -4 + 4. Which simplifies into (x + 2)²
  // = 0. The square root on both sides gives us x + 2 = 0, therefore x = -2, as
  //  expected.
  //
  // Always, *always* confirm! Let's substitute x = -2 back into the original
  // equation: (-2)² + 4(-2) + 4 = 0. That's 4 - 8 + 4 = 0. It checks out.
  //
  // Conclusion: the solution is x = -2. Confirmed.

  return response.text;
}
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

// generateContentWithThoughts demonstrates how to generate text including the model's thought process.
func generateContentWithThoughts(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	modelName := "gemini-3.8-flash"
	contents := []*genai.Content{
		{
			Parts: []*genai.Part{
				{Text: "solve x^2 + 4x + 4 = 0"},
			},
			Role: "user",
		},
	}

	resp, err := client.Models.GenerateContent(ctx,
		modelName,
		contents,
		&genai.GenerateContentConfig{
			ThinkingConfig: &genai.ThinkingConfig{
				IncludeThoughts: true,
			},
		},
	)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
		return fmt.Errorf("no content was generated")
	}

	// The response may contain both the final answer and the model's thoughts.
	// Iterate through the parts to print them separately.
	fmt.Fprintln(w, "Answer:")
	for _, part := range resp.Candidates[0].Content.Parts {
		if part.Text != "" && !part.Thought {
			fmt.Fprintln(w, part.Text)
		}
	}
	fmt.Fprintln(w, "\nThoughts:")
	for _, part := range resp.Candidates[0].Content.Parts {
		if part.Thought {
			fmt.Fprintln(w, part.Text)
		}
	}

	// Example response:
	//  Answer:
	//	Of course! We can solve this quadratic equation in a couple of ways.
	//
	//### Method 1: Factoring (the easiest method for this problem)
	//
	//1.  **Recognize the pattern.** The expression `x² + 4x + 4` is a perfect square trinomial. It fits the pattern `a² + 2ab + b² = (a + b)²`. In this case, `a = x` and `b = 2`.
	//
	//2.  **Factor the equation.**
	//    `x² + 4x + 4 = (x + 2)(x + 2) = (x + 2)²`
	//
	//3.  **Solve for x.** Now set the factored expression to zero:
	//    `(x + 2)² = 0`
	//
	//    Take the square root of both sides:
	//    `x + 2 = 0`
	//
	//    Subtract 2 from both sides:
	//    `x = -2`
	//
	//This type of solution is called a "repeated root" or a "double root" because the factor `(x+2)` appears twice.
	//
	//---
	//
	//### Method 2: Using the Quadratic Formula
	//
	//You can use the quadratic formula for any equation in the form `ax² + bx + c = 0`.
	//
	//The formula is: `x = [-b ± sqrt(b² - 4ac)] / 2a`
	//
	//1.  **Identify a, b, and c.**
	//    *   a = 1
	//    *   b = 4
	//    *   c = 4
	//
	//2.  **Plug the values into the formula.**
	//    `x = [-4 ± sqrt(4² - 4 * 1 * 4)] / (2 * 1)`
	//
	//3.  **Simplify.**
	//    `x = [-4 ± sqrt(16 - 16)] / 2`
	//    `x = [-4 ± sqrt(0)] / 2`
	//    `x = -4 / 2`
	//
	//4.  **Solve for x.**
	//    `x = -2`
	//Alright, the user wants to solve the quadratic equation `x² + 4x + 4 = 0`. My first instinct is to see if I can factor it; that's often the fastest approach if it works.  Looking at the coefficients, I see `a = 1`, `b = 4`, and `c = 4`.  Factoring is clearly the most direct path here. I need to find two numbers that multiply to 4 (c) and add up to 4 (b). Hmm, let's see… 1 and 4? Nope, that adds to 5.  2 and 2? Perfect!  2 times 2 is 4, and 2 plus 2 is also 4.
	//
	//So, `x² + 4x + 4` factors nicely into `(x + 2)(x + 2)`.  Ah, a perfect square trinomial! That's useful to note. Now, I can write the equation as `(x + 2)² = 0`.  Taking the square root of both sides gives me `x + 2 = 0`.  And finally, subtracting 2 from both sides, I get `x = -2`.  That's the solution.
	//
	//Just to be thorough, and maybe to offer an alternative explanation, let's verify this using the quadratic formula. It's `x = [-b ± √(b² - 4ac)] / 2a`. Plugging in my values:  `x = [-4 ± √(4² - 4 * 1 * 4)] / (2 * 1)`.  That simplifies to `x = [-4 ± √(16 - 16)] / 2`, or `x = [-4 ± 0] / 2`.  Therefore, `x = -2`. The discriminant being zero tells me I have exactly one real, repeated root.  Great. So, whether I factor or use the quadratic formula, the answer is the same.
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
import com.google.genai.types.Candidate;
import com.google.genai.types.Content;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.ThinkingConfig;

public class ThinkingIncludeThoughtsWithTxt {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-pro";
    generateContent(modelId);
  }

  // Generates text including thoughts in the response
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      GenerateContentConfig contentConfig =
          GenerateContentConfig.builder()
              .thinkingConfig(ThinkingConfig.builder().includeThoughts(true).build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(modelId, "solve x^2 + 4x + 4 = 0", contentConfig);

      System.out.println(response.text());
      // Example response:
      // We can solve the equation x² + 4x + 4 = 0 using a couple of common methods.
      //
      // ### Method 1: Factoring (The Easiest Method for this Problem)
      // **Recognize the pattern:** The pattern for a perfect square trinomial
      // is a² + 2ab + b² = (a + b)².
      // ...
      // ### Final Answer:
      // The solution is **x = -2**.

      // Get parts of the response and print thoughts
      response
          .candidates()
          .flatMap(candidates -> candidates.stream().findFirst())
          .flatMap(Candidate::content)
          .flatMap(Content::parts)
          .ifPresent(
              parts -> {
                parts.forEach(
                    part -> {
                      if (part.thought().orElse(false)) {
                        part.text().ifPresent(System.out::println);
                      }
                    });
              });
      // Example response:
      // Alright, let's break down this quadratic equation, x² + 4x + 4 = 0. My initial thought is,
      // "classic quadratic."  I'll need to find the values of 'x' that make this equation true. The
      // equation is in standard form, and since the coefficients are relatively small, I
      // immediately suspect that factoring might be the easiest route.  It's worth checking.
      //
      // First, I assessed what I had. *a* is 1, *b* is 4, and *c* is 4. I consider my toolkit.
      // Factoring is the likely first choice, then I can use the quadratic formula as a backup,
      // because that ALWAYS works, and I could use graphing. However, for this, factoring seems the
      // cleanest approach.
      //
      // Okay, factoring. I need two numbers that multiply to *c* (which is 4) and add up to *b*
      // (also 4).  I quickly run through the factor pairs of 4: (1, 4), (-1, -4), (2, 2), (-2, -2).
      //  Aha! 2 and 2 fit the bill. They multiply to 4 *and* add up to 4.  Therefore, I can rewrite
      // the equation as (x + 2)(x + 2) = 0.  That simplifies to (x + 2)² = 0. Perfect square
      // trinomial – nice and tidy. Seeing that pattern from the outset can save a step or two. Now,
      // to solve for *x*:  if (x + 2)² = 0, then x + 2 must equal 0.  Therefore, x = -2. Done.
      //
      // But, for the sake of a full explanation, let's use the quadratic formula as a second
      // method. It's a reliable way to double-check the answer, plus it's good practice.  I plug my
      // *a*, *b*, and *c* values into the formula: x = [-b ± √(b² - 4ac)] / (2a). That gives me  x
      // = [-4 ± √(4² - 4 * 1 * 4)] / (2 * 1). Simplifying under the radical, I get x = [-4 ± √(16 -
      // 16)] / 2. So, x = [-4 ± √0] / 2. The square root of 0 is zero, which is very telling!  When
      // the discriminant (b² - 4ac) is zero, you get one real solution, a repeated root. This means
      // x = -4 / 2, which simplifies to x = -2.  Exactly the same as before.
      //
      // Therefore, the answer is x = -2.  Factoring was the most straightforward route.  For
      // completeness, I showed the solution via the quadratic formula, too. Both approaches lead to
      // the same single solution.  This is a repeated root – a double root, if you will.
      //
      // And to be absolutely sure...let's check our answer! Substitute -2 back into the original
      // equation. (-2)² + 4(-2) + 4 = 4 - 8 + 4 = 0.  Yep, 0 = 0. The solution is correct.
      return response.text();
    }
  }
}
```

在以下情况下，回答可能会返回思考签名，但不包含思考摘要文本：

- **低复杂度请求**：请求所需的推理步骤极少。
- **已停用摘要**：未请求或已关闭思考摘要。
- **非文本模态**：对某些模态（例如图片分析）进行推理可能不会生成文本摘要。

您的应用必须妥善处理空或缺失的思考摘要字段，同时保留任何随附的思考签名。

## 思维签名

*思考签名*是模型内部推理状态的加密表示形式。它们可在多轮对话中保持上下文，尤其是在使用[函数调用](tools/function-calling.md)时。

为了在多轮互动中保留推理上下文，请将先前回答中返回的思考签名传回后续请求，无论配置的思考级别如何。

如果您使用的是官方 Google Gen AI SDK（Python、Node.js、Go 或 Java），则在使用标准对话会话或将完整回答对象附加到消息记录时，系统会自动管理思考签名。

如需了解实现模式、要求和示例，请参阅[思考签名](thinking/thought-signatures.md)。

## 价格

您需要为思考过程中生成的 token 付费。对于默认启用思考功能的模型（例如 Gemini 3 Pro 和 Gemini 2.5 Pro），这些思考 token 会计入您的可计费使用量。

如需了解完整的费率详情，请参阅[价格](../generative-ai/pricing.md)。

## 后续步骤

        指南

### [思考签名](thinking/thought-signatures.md)

了解如何使用思考签名在多轮和多步对话期间保留 Gemini 推理状态。

        指南

### [思考提示指南](thinking/prompting-guide.md)

探索专为 Gemini 思考模型量身定制的提示词工程技术和最佳实践。

        控制台

### [Google Cloud 控制台](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)

在 Google Cloud 控制台中亲自尝试向 Gemini 撰写提示词。
