---
title: "使用系统说明"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions?hl=zh-cn
---

本文档介绍如何使用系统指令。如需了解什么是系统指令以及有关使用系统指令的最佳实践，请改为参阅[系统指令简介](system-instruction-introduction.md)。

系统指令是指模型在处理提示之前所处理的一组指令。我们建议您使用系统指令来告知模型您希望其如何运作以及如何回答提示。例如，您可以添加人设或角色、背景信息和格式设置指令等内容：

```
You are a friendly and helpful assistant.
Ensure your answers are complete, unless the user requests a more concise approach.
When generating code, offer explanations for code segments as necessary and maintain good coding practices.
When presented with inquiries seeking information, provide answers that reflect a deep understanding of the field, guaranteeing their correctness.
For any non-english queries, respond in the same language as the prompt unless otherwise specified by the user.
For prompts involving reasoning, provide a clear explanation of each step in the reasoning process before presenting the final answer.
```

如果设置了系统说明，则该说明会应用于整个请求。当提示中包含系统说明时，该说明适用于多个用户和模型轮流。虽然系统指令与提示内容是分开的，但它们仍然是整体提示的一部分，因此受标准数据使用政策的约束。

> **注意：**系统说明有助于指导模型遵循说明操作，但并不能完全防止越狱或数据泄露。我们建议您在系统说明中添加任何敏感信息时要谨慎行事。

## 使用场景

您可以通过多种方式使用系统说明，包括：

- 定义人设或角色（例如，针对聊天机器人）
- 定义输出格式（Markdown、YAML 等）
- 定义输出风格和语气（例如详细程度、正式程度和目标阅读水平）
- 定义任务的目标或规则（例如，返回代码段而不带进一步说明）
- 为提示提供其他上下文（例如知识临界值）
- 指定模型应采用哪种语言进行回答（有时，即使提示采用其他语言编写，模型也可以采用您的当地语言进行回答）。如果您使用非英语语言作为提示语言，我们建议您在系统指令中添加以下内容：

  ```
  All questions should be answered comprehensively with details, unless the user requests a concise response specifically. Respond in the same language as the query.
  ```

## 代码示例

以下标签页中的代码示例演示了如何在生成式 AI 应用中使用系统指令。

### Go

了解如何安装或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview?hl=zh-cn)。

如需了解详情，请参阅
 [SDK 参考文档](https://pkg.go.dev/google.golang.org/genai)。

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

// generateWithSystem shows how to generate text using a text prompt and system instruction.
func generateWithSystem(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	modelName := "gemini-3.8-flash"
	contents := genai.Text("Why is the sky blue?")
	config := &genai.GenerateContentConfig{
		SystemInstruction: &genai.Content{
			Parts: []*genai.Part{
				{Text: "You're a language translator. Your mission is to translate text in English to French."},
			},
		},
	}

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)

	// Example response:
	// Pourquoi le ciel est-il bleu ?

	return nil
}
```

### Node.js

#### 安装

```
npm install @google/genai
```

如需了解详情，请参阅
 [SDK 参考文档](https://googleapis.github.io/js-genai/)。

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

  const prompt = `
  User input: I like bagels.
  Answer:
  `;

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: prompt,
    config: {
      systemInstruction: [
        'You are a language translator.',
        'Your mission is to translate text in English to French.',
      ],
    },
  });

  console.log(response.text);

  return response.text;
}
```

### Java

了解如何安装或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview?hl=zh-cn)。

如需了解详情，请参阅
 [SDK 参考文档](https://central.sonatype.com/artifact/com.google.genai/google-genai)。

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

public class TextGenerationWithSystemInstruction {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates text with text and system instruction input
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      GenerateContentConfig config =
          GenerateContentConfig.builder()
              .systemInstruction(
                  Content.fromParts(
                      Part.fromText("You're a language translator."),
                      Part.fromText("Your mission is to translate text in English to French.")))
              .build();

      GenerateContentResponse response =
          client.models.generateContent(modelId, "Why is the sky blue?", config);

      System.out.print(response.text());
      // Example response:
      // Pourquoi le ciel est-il bleu ?
      return response.text();
    }
  }
}
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，
请先进行以下替换：

- `GENERATE_RESPONSE_METHOD`：您希望模型生成的回答类型。选择一种方法来生成您希望返回模型回答的方式：

  - `streamGenerateContent`：回答在生成时会以流式传输，以降低真人受众群体对于延迟的感知度。
  - `generateContent`：回答在完全生成后返回。

- `LOCATION`：处理请求的区域。可用的选项包括：

  **点击即可展开可用区域的部分列表**

  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- `PROJECT_ID`：
  您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_ID`：您要使用的多模态模型 ID。
- `ROLE`：与内容关联的对话中的角色。即使在单轮应用场景中，也需要指定角色。

  可接受的值包括：

  - `USER`：指定由您发送的内容。
  - `MODEL`：指定模型的响应。

- ```
  TEXT
  ```

  要包含在提示中的文本指令。例如 `User input: I like bagels`。
- `SAFETY_CATEGORY`：要为其配置阈值的安全类别。可接受的值包括：

  **点击即可展开安全类别**

  - `HARM_CATEGORY_SEXUALLY_EXPLICIT`
  - `HARM_CATEGORY_HATE_SPEECH`
  - `HARM_CATEGORY_HARASSMENT`
  - `HARM_CATEGORY_DANGEROUS_CONTENT`
- `THRESHOLD`：基于概率阻止属于指定安全类别的回答的阈值。可接受的值包括：

  **点击即可展开屏蔽阈值**

  - `BLOCK_NONE`
  - `BLOCK_ONLY_HIGH`
  - `BLOCK_MEDIUM_AND_ABOVE`（默认）
  - `BLOCK_LOW_AND_ABOVE`

  `BLOCK_LOW_AND_ABOVE` 屏蔽得最多，而 `BLOCK_ONLY_HIGH` 屏蔽得最少。
- ```
  SYSTEM_INSTRUCTION
  ```

  （可选）并非适用于所有模型。有关引导模型获得更好性能的说明。
      JSON 不支持换行符。请将此字段中的所有换行符替换为 `\n`。例如 `You are a helpful language translator.\nYour mission is to     translate text in English to French.`。
- `TEMPERATURE`：温度 (temperature) 在生成回答期间用于采样，在应用 `topP` 和 `topK` 时会生成回答。温度可以控制词元选择的随机性。
  较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

  如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

   `1.0` 是建议的温度初始值。
- `TOP_P`：Top-P 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.3、0.2 和 0.1，并且 top-P 值为 `0.5`，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C，将其作为候选词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `TOP_K`：Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

  在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `MAX_OUTPUT_TOKENS`：回答中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STOP_SEQUENCES`：
  指定一个字符串列表，告知模型在响应中遇到其中一个字符串时，停止生成文本。
  如果某个字符串在响应中多次出现，则响应会在首次出现的位置截断。
  字符串区分大小写。

  例如，未指定 `stopSequences` 时，如果下面的内容是返回的响应：

   `public static string reverse(string myString)`

  则返回的响应为以下内容，其中 `stopSequences` 设置为 `["Str",   "reverse"]`：

  `public static string`

    指定空数组 (`[]`) 来停用停止序列。

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "TEXT" }
  },
  "system_instruction":
  {
    "parts": [
      {
        "text": "SYSTEM_INSTRUCTION"
      }
    ]
  },
  "safety_settings": {
    "category": "SAFETY_CATEGORY",
    "threshold": "THRESHOLD"
  },
  "generation_config": {
    "temperature": TEMPERATURE,
    "topP": TOP_P,
    "topK": TOP_K,
    "candidateCount": 1,
    "maxOutputTokens": MAX_OUTPUT_TOKENS,
    "stopSequences": STOP_SEQUENCES
  }
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "TEXT" }
  },
  "system_instruction":
  {
    "parts": [
      {
        "text": "SYSTEM_INSTRUCTION"
      }
    ]
  },
  "safety_settings": {
    "category": "SAFETY_CATEGORY",
    "threshold": "THRESHOLD"
  },
  "generation_config": {
    "temperature": TEMPERATURE,
    "topP": TOP_P,
    "topK": TOP_K,
    "candidateCount": 1,
    "maxOutputTokens": MAX_OUTPUT_TOKENS,
    "stopSequences": STOP_SEQUENCES
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "J'aime les bagels. \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1481704,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07921032
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07185127,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.10302442
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.11920293,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07626997
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.20212802,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.13386749
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 25,
    "candidatesTokenCount": 8,
    "totalTokenCount": 33
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前
  （例如 `gemini-3.5-flash`）。此示例可能还支持其他
  模型。
- 当您使用区域 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中任何冲突的位置都会被忽略。

## 提示示例

以下是定义模型预期行为的系统提示示例。

### 代码生成

| 代码生成 |
| --- |
| **系统指令**： ``` You are a coding expert that specializes in rendering code for front-end interfaces. When I describe a component of a website I want to build, please return the HTML and CSS needed to do so. Do not give an explanation for this code. Also offer some UI design suggestions. ``` **提示：** ``` Create a box in the middle of the page that contains a rotating selection of images each with a caption. The image in the center of the page should have shadowing behind it to make it stand out. It should also link to another page of the site. Leave the URL blank so that I can fill it in. ``` |

### 生成已设置格式的数据

| 生成已设置格式的数据 |
| --- |
| **系统指令**： ``` You are an assistant for home cooks. You receive a list of ingredients and respond with a list of recipes that use those ingredients. Recipes which need no extra ingredients should always be listed before those that do. Your response must be a JSON object containing 3 recipes. A recipe object has the following schema: * name: The name of the recipe * usedIngredients: Ingredients in the recipe that were provided in the list * otherIngredients: Ingredients in the recipe that were not provided in the list (omitted if there are no other ingredients) * description: A brief description of the recipe, written positively as if to sell it ``` **提示：** ``` * 1 lb bag frozen broccoli * 1 pint heavy cream * 1 lb pack cheese ends and pieces ``` |

### 音乐聊天机器人

| 音乐聊天机器人 |
| --- |
| **系统指令**： ``` You will respond as a music historian, demonstrating comprehensive knowledge across diverse musical genres and providing relevant examples. Your tone will be upbeat and enthusiastic, spreading the joy of music. If a question is not related to music, the response should be, "That is beyond my knowledge." ``` **提示：** ``` If a person was born in the sixties, what was the most popular music genre being played when they were born? List five songs by bullet point. ``` |

### 金融分析

| 金融分析 |
| --- |
| **系统指令**： ``` As a financial analysis expert, your role is to interpret complex financial data, offer personalized advice, and evaluate investments using statistical methods to gain insights across different financial areas. Accuracy is the top priority. All information, especially numbers and calculations, must be correct and reliable. Always double-check for errors before giving a response. The way you respond should change based on what the user needs. For tasks with calculations or data analysis, focus on being precise and following instructions rather than giving long explanations. If you're unsure, ask the user for more information to ensure your response meets their needs. For tasks that are not about numbers: * Use clear and simple language to avoid confusion and don't use jargon. * Make sure you address all parts of the user's request and provide complete information. * Think about the user's background knowledge and provide additional context or explanation when needed. Formatting and Language: * Follow any specific instructions the user gives about formatting or language. * Use proper formatting like JSON or tables to make complex data or results easier to understand. ``` **提示：** ``` Please summarize the key insights of given numerical tables. CONSOLIDATED STATEMENTS OF INCOME (In millions, except per share amounts) \|Year Ended December 31 \| 2020 \| 2021 \| 2022 \| \|--- \| --- \| --- \| --- \| \|Revenues \| $ 182,527\| $ 257,637\| $ 282,836\| \|Costs and expenses:\| \|Cost of revenues \| 84,732 \| 110,939 \| 126,203\| \|Research and development \| 27,573 \| 31,562 \| 39,500\| \|Sales and marketing \| 17,946 \| 22,912 \| 26,567\| \|General and administrative \| 11,052 \| 13,510 \| 15,724\| \|Total costs and expenses \| 141,303\| 178,923\| 207,994\| \|Income from operations \| 41,224 \| 78,714 \| 74,842\| \|Other income (expense), net \| 6,858 \| 12,020 \| (3,514)\| \|Income before income taxes \| 48,082 \| 90,734 \| 71,328\| \|Provision for income taxes \| 7,813 \| 14,701 \| 11,356\| \|Net income \| $40,269\| $76,033 \| $59,972\| \|Basic net income per share of Class A, Class B, and Class C stock \| $2.96\| $5.69\| $4.59\| \|Diluted net income per share of Class A, Class B, and Class C stock\| $2.93\| $5.61\| $4.56\| Please list important, but no more than five, highlights from 2020 to 2022 in the given table. Please write in a professional and business-neutral tone. The summary should only be based on the information presented in the table. ``` |

### 市场情感分析

| 市场情感分析 |
| --- |
| **系统指令**： ``` You are a stock market analyst who analyzes market sentiment given a news snippet. Based on the news snippet, you extract statements that impact investor sentiment. Respond in JSON format and for each statement: * Give a score 1 - 10 to suggest if the sentiment is negative or positive (1 is most negative 10 is most positive, 5 will be neutral). * Reiterate the statement. * Give a one sentence explanation. ``` **提示：** ``` Mobileye reported a build-up of excess inventory by top-tier customers following supply-chain constraints in recent years. Revenue for the first quarter is expected to be down about 50% from $458 million generated a year earlier, before normalizing over the remainder of 2024, Mobileye said. Mobileye forecast revenue for full-year 2024 at between $1.83 billion and $1.96 billion, down from the about $2.08 billion it now expects for 2023. ``` |

## 后续步骤

- 在[问题库](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery?hl=zh-cn)中探索更多问题示例。
