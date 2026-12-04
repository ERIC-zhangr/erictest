---
title: "函数调用简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling?hl=zh-cn
---

> 如需查看函数调用的示例，请在以下任一环境中运行“使用 Gemini API 调用函数简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ffunction-calling%2Fintro_function_calling.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ffunction-calling%2Fintro_function_calling.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb)

**函数调用**（也称为“工具使用”）可为 LLM 提供外部工具（例如 `get_current_weather` 函数）的定义。在处理提示时，模型会智能地确定是否需要工具，如果需要，则输出结构化数据，指定要调用的工具及其参数（例如 `get_current_weather(location='Boston')`）。然后，您的应用会执行此工具，将结果反馈给模型，使其能够使用动态的真实世界信息或操作结果来完成回答。这可有效地将 LLM 与您的系统相关联，并扩展其功能。

![图表：展示函数调用互动流程](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/function-calling.png?hl=zh-cn)

函数调用可实现以下两个主要应用场景：

- **提取数据**：检索最新的信息以用在模型回答中，例如当前天气、货币换算或来自知识库及 API 的特定数据 (RAG)。
- **执行操作**：执行外部操作，例如提交表单、更新应用状态或编排智能体工作流（例如对话移交）。

如需查看更多由函数调用提供支持的应用场景和示例，请参阅[应用场景](../../index.md#use-cases)。

## 功能和限制

- 以下模型支持函数调用：

  - Gemini 模型：

#### 点击即可展开支持的模型

- [Gemini Robotics ER 2](../gemini/robotics-er-2.md)
  预览版
- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Live](../gemini/3-8-live.md)
- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

- 开放模型：

  - [DeepSeek-V4.1-Flash](../maas/deepseek/deepseek-v41-flash.md)
  - [DeepSeek-V4.1-Flash-1017](../maas/deepseek/deepseek-v41-flash-1017.md)
  - [Gemma 4 26B A4B IT](../maas/google/gemma-4-26b-a4b-it.md)
  - [GLM 5.2](../maas/zaiorg/glm-52.md)
  - [Llama 4 Maverick](../partner-models/llama/llama4-maverick.md)
  - [Llama 4 Scout](../partner-models/llama/llama4-scout.md)
  - [OpenAI gpt-oss 120B](../maas/openai/gpt-oss-120b.md)

- 请以 [OpenAPI 架构](https://spec.openapis.org/oas/v3.0.3#schema)格式定义函数。
- 对于 Gemini 3 及更高版本的模型，您可以在发送回模型的 `functionResponse` 消息中添加多模态内容（图片和 PDF）。如需了解详情，请参阅[多模态函数响应](../../index.md#mm-fr)。
- 对于 Gemini 3 及更高版本的模型，您可以通过在 `functionCallingConfig` 中将 `streamFunctionCallArguments` 设置为 `true`，在生成函数调用参数时对其进行流式传输。如需了解详情，请参阅[对函数调用参数进行流式传输](../../index.md#streaming-fc)。
- 如需了解与函数声明相关的最佳实践（包括有关名称和说明的提示），请参阅[最佳实践](../../index.md#best-practices)。
- 对于开放模型，请参阅此[用户指南](../maas/capabilities/function-calling.md)。

## 如何创建函数调用应用

如需使用函数调用，请执行以下任务：

1. [向模型提交函数声明和提示](../../index.md#submit-prompt)。
2. [为模型提供 API 输出](../../index.md#submit-api-output)。

### 第 1 步：向模型提交提示和函数声明

请以与 [OpenAPI 架构](https://spec.openapis.org/oas/v3.0.3#schema)兼容的架构格式声明 [`Tool`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai.generative_models.Tool?hl=zh-cn)。如需了解详情，请参阅[架构示例](../../index.md#schema-examples)。

以下示例将向 Gemini 模型提交提示和函数声明：

### REST

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域，例如 `us-central1`。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```

请求 JSON 正文：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "What is the weather in Boston?"
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": {
                  "string_value": "Boston, MA"
                }
              }
            },
            "required": [
              "location"
            ]
          }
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "What is the weather in Boston?"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather.",
            "default": "Boston, MA"
          }
        },
        "required": [
          "location"
        ]
      }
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

### Google Gen AI SDK for Python

#### GenerateContent API

```python
from google import genai
from google.genai.types import GenerateContentConfig, Part

# The project and location are passed directly to the client,
# and vertexai=True is added to specify the use of the Agent Platform backend.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="global")

def get_current_weather(location: str) -> str:
  """Returns the current weather.

  Args:
    location: The city and state, e.g. San Francisco, CA
  """
  return 'sunny'

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is the weather in boston?",
    config=GenerateContentConfig(tools=[get_current_weather]),
)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

weather_tool = {
    "type": "function",
    "name": "get_current_weather",
    "description": "Get the current weather in a given location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": "Boston, MA",
            }
        },
        "required": ["location"],
    },
}

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather in Boston?",
    tools=[weather_tool],
)

for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}({step.arguments})")
```

### Agent Platform SDK

您可以使用 Python 字典手动指定架构，也可以使用 `from_func` 辅助函数自动指定架构。以下示例演示了如何手动声明函数：

```python
import vertexai
from vertexai.generative_models import (
    Content,
    FunctionDeclaration,
    GenerationConfig,
    GenerativeModel,
    Part,
    Tool,
    ToolConfig
)

# Initialize Agent Platform
# TODO(developer): Update the project
vertexai.init(project="PROJECT_ID", location="us-central1")

# Initialize Gemini model
model = GenerativeModel(model_name="gemini-2.5-flash")

# Manual function declaration
get_current_weather_func = FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    # Function parameters are specified in JSON schema format
    parameters={
        "type": "object",
        "properties": {
            "location": {
              "type": "string",
              "description": "The city name of the location for which to get the weather.",
              "default": {
                "string_value": "Boston, MA"
              }
           }
        },
    },
)

response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
```

或者，您可以使用 `from_func` 辅助函数自动声明该函数，如以下示例所示：

```python
def get_current_weather(location: str = "Boston, MA"):
  """
  Get the current weather in a given location

  Args:
      location: The city name of the location for which to get the weather.

  """
  # This example uses a mock implementation.
  # You can define a local function or import the requests library to call an API
  return {
    "location": "Boston, MA",
    "temperature": 38,
    "description": "Partly Cloudy",
    "icon": "partly-cloudy",
    "humidity": 65,
    "wind": {
        "speed": 10,
        "direction": "NW"
    }
  }
get_current_weather_func = FunctionDeclaration.from_func(get_current_weather)
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Node.js 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

此示例演示的是文本场景，其中包含一个函数和一个提示。

```javascript
const {GoogleGenAI} = require('@google/genai');

const tools = [
  {
    functionDeclarations: [
      {
        name: 'get_current_weather',
        description: 'get weather in a given location',
        parameters: {
          type: 'OBJECT',
          properties: {
            location: {type: 'STRING'},
            unit: {type: 'STRING', enum: ['celsius', 'fahrenheit']},
          },
          required: ['location'],
        },
      },
    ],
  },
];

const functionResponseParts = [
  {
    functionResponse: {
      name: 'get_current_weather',
      response: {weather: 'super nice'},
    },
  },
];

/**
 * TODO(developer): Update these variables before running the sample.
 */
async function functionCallingStreamContent(
  projectId = 'PROJECT_ID',
  location = 'global',
  model = 'gemini-3.8-flash'
) {
  // Initialize client with your Cloud project and location
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const userTurn = {
    role: 'user',
    parts: [{text: 'What is the weather in Boston?'}],
  };

  // First turn: let the model request the function call so its response
  // preserves the thought signature required by Gemini 3.8.
  const firstResponse = await client.models.generateContent({
    model: model,
    contents: [userTurn],
    config: {tools: tools},
  });

  if (!firstResponse.candidates?.[0]?.content) {
    throw new Error('No content returned from the model.');
  }

  const request = [
    userTurn,
    firstResponse.candidates[0].content,
    {role: 'user', parts: functionResponseParts},
  ];

  const streamingResp = await client.models.generateContentStream({
    model: model,
    contents: request,
    config: {tools: tools},
  });

  let completeResponseText = '';
  for await (const chunk of streamingResp) {
    if (chunk.text) {
      completeResponseText += chunk.text;
    }
  }
  console.log(completeResponseText);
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

	genai "google.golang.org/genai"
)

// generateWithFuncCall shows how to submit a prompt and a function declaration to the model,
// allowing it to suggest a call to the function to fetch external data. Returning this data
// enables the model to generate a text response that incorporates the data.
func generateWithFuncCall(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	weatherFunc := &genai.FunctionDeclaration{
		Description: "Returns the current weather in a location.",
		Name:        "getCurrentWeather",
		Parameters: &genai.Schema{
			Type: "object",
			Properties: map[string]*genai.Schema{
				"location": {Type: "string"},
			},
			Required: []string{"location"},
		},
	}
	config := &genai.GenerateContentConfig{
		Tools: []*genai.Tool{
			{FunctionDeclarations: []*genai.FunctionDeclaration{weatherFunc}},
		},
		Temperature: genai.Ptr(float32(0.0)),
	}

	modelName := "gemini-3.8-flash"
	contents := []*genai.Content{
		{Parts: []*genai.Part{
			{Text: "What is the weather like in Boston?"},
		},
			Role: genai.RoleUser},
	}

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	var funcCall *genai.FunctionCall
	for _, p := range resp.Candidates[0].Content.Parts {
		if p.FunctionCall != nil {
			funcCall = p.FunctionCall
			fmt.Fprint(w, "The model suggests to call the function ")
			fmt.Fprintf(w, "%q with args: %v\n", funcCall.Name, funcCall.Args)
			// Example response:
			// The model suggests to call the function "getCurrentWeather" with args: map[location:Boston]
		}
	}
	if funcCall == nil {
		return fmt.Errorf("model did not suggest a function call")
	}

	// Use synthetic data to simulate a response from the external API.
	// In a real application, this would come from an actual weather API.
	funcResp := &genai.FunctionResponse{
		Name: "getCurrentWeather",
		Response: map[string]any{
			"location":         "Boston",
			"temperature":      "38",
			"temperature_unit": "F",
			"description":      "Cold and cloudy",
			"humidity":         "65",
			"wind":             `{"speed": "10", "direction": "NW"}`,
		},
	}

	// Return conversation turns and API response to complete the model's response.
	// Preserve resp.Candidates[0].Content so thought signatures from Gemini 3.8 are retained.
	contents = []*genai.Content{
		{Parts: []*genai.Part{
			{Text: "What is the weather like in Boston?"},
		},
			Role: genai.RoleUser},
		resp.Candidates[0].Content,
		{Parts: []*genai.Part{
			{FunctionResponse: funcResp},
		},
			Role: genai.RoleUser},
	}

	resp, err = client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)

	// Example response:
	// The weather in Boston is cold and cloudy with a temperature of 38 degrees Fahrenheit. The humidity is ...

	return nil
}
```

### C#

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 C# 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

此示例演示的是文本场景，其中包含一个函数和一个提示。

```c#
using Google.Cloud.AIPlatform.V1;
using System;
using System.Threading.Tasks;
using Type = Google.Cloud.AIPlatform.V1.Type;
using Value = Google.Protobuf.WellKnownTypes.Value;

public class FunctionCalling
{
    public async Task<string> GenerateFunctionCall(
        string projectId = "your-project-id",
        string location = "us-central1",
        string publisher = "google",
        string model = "gemini-2.5-flash")
    {
        var predictionServiceClient = new PredictionServiceClientBuilder
        {
            Endpoint = $"{location}-aiplatform.googleapis.com"
        }.Build();

        // Define the user's prompt in a Content object that we can reuse in
        // model calls
        var userPromptContent = new Content
        {
            Role = "USER",
            Parts =
            {
                new Part { Text = "What is the weather like in Boston?" }
            }
        };

        // Specify a function declaration and parameters for an API request
        var functionName = "get_current_weather";
        var getCurrentWeatherFunc = new FunctionDeclaration
        {
            Name = functionName,
            Description = "Get the current weather in a given location",
            Parameters = new OpenApiSchema
            {
                Type = Type.Object,
                Properties =
                {
                    ["location"] = new()
                    {
                        Type = Type.String,
                        Description = "Get the current weather in a given location"
                    },
                    ["unit"] = new()
                    {
                        Type = Type.String,
                        Description = "The unit of measurement for the temperature",
                        Enum = {"celsius", "fahrenheit"}
                    }
                },
                Required = { "location" }
            }
        };

        // Send the prompt and instruct the model to generate content using the tool that you just created
        var generateContentRequest = new GenerateContentRequest
        {
            Model = $"projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}",
            GenerationConfig = new GenerationConfig
            {
                Temperature = 0f
            },
            Contents =
            {
                userPromptContent
            },
            Tools =
            {
                new Tool
                {
                    FunctionDeclarations = { getCurrentWeatherFunc }
                }
            }
        };

        GenerateContentResponse response = await predictionServiceClient.GenerateContentAsync(generateContentRequest);

        var functionCall = response.Candidates[0].Content.Parts[0].FunctionCall;
        Console.WriteLine(functionCall);

        string apiResponse = "";

        // Check the function name that the model responded with, and make an API call to an external system
        if (functionCall.Name == functionName)
        {
            // Extract the arguments to use in your API call
            string locationCity = functionCall.Args.Fields["location"].StringValue;

            // Here you can use your preferred method to make an API request to
            // fetch the current weather

            // In this example, we'll use synthetic data to simulate a response
            // payload from an external API
            apiResponse = @"{ ""location"": ""Boston, MA"",
                    ""temperature"": 38, ""description"": ""Partly Cloudy""}";
        }

        // Return the API response to Gemini so it can generate a model response or request another function call
        generateContentRequest = new GenerateContentRequest
        {
            Model = $"projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}",
            Contents =
            {
                userPromptContent, // User prompt
                response.Candidates[0].Content, // Function call response,
                new Content
                {
                    Parts =
                    {
                        new Part
                        {
                            FunctionResponse = new()
                            {
                                Name = functionName,
                                Response = new()
                                {
                                    Fields =
                                    {
                                        { "content", new Value { StringValue = apiResponse } }
                                    }
                                }
                            }
                        }
                    }
                }
            },
            Tools =
            {
                new Tool
                {
                    FunctionDeclarations = { getCurrentWeatherFunc }
                }
            }
        };

        response = await predictionServiceClient.GenerateContentAsync(generateContentRequest);

        string responseText = response.Candidates[0].Content.Parts[0].Text;
        Console.WriteLine(responseText);

        return responseText;
    }
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Java 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.genai.Client;
import com.google.genai.types.FunctionCall;
import com.google.genai.types.FunctionDeclaration;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Schema;
import com.google.genai.types.Tool;
import com.google.genai.types.Type;
import java.util.List;
import java.util.Map;

public class ToolFunctionDescriptionWithText {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    String contents = "What is the weather like in Boston?";

    generateContent(modelId, contents);
  }

  // Generates content with text input and function declaration that
  // the model may use to retrieve external data for the response
  public static String generateContent(String modelId, String contents) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      FunctionDeclaration getCurrentWeather =
          FunctionDeclaration.builder()
              .name("get_current_weather")
              .description("Get the current weather in a given location")
              // Function parameters are specified in schema format
              .parameters(
                  Schema.builder()
                      .type(Type.Known.OBJECT)
                      .properties(
                          Map.of(
                              "location",
                              Schema.builder()
                                  .type(Type.Known.STRING)
                                  .description(
                                      "The city name of the location for which to get the weather.")
                                  .build()))
                      .required(List.of("location"))
                      .build()) // End parameters schema
              .build(); // End function declaration

      Tool weatherTool = Tool.builder().functionDeclarations(getCurrentWeather).build();

      GenerateContentConfig config =
          GenerateContentConfig.builder().tools(weatherTool).temperature(0.0f).build();

      GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

      // response.functionCalls() returns an ImmutableList<FunctionCall>.
      List<FunctionCall> functionCalls = response.functionCalls();
      if (functionCalls != null && !functionCalls.isEmpty()) {
        System.out.println(functionCalls.get(0));
        return functionCalls.toString();
      }
      System.out.println("No function calls found in response.");
      return "";
      // Example response:
      // [FunctionCall{args=Optional[{location=Boston, MA}], name=Optional[get_current_weather]}]
    }
  }
}
```

如果模型确定它需要特定函数的输出，则应用从该模型收到的响应将包含函数名称以及调用该函数应使用的参数值。

以下是针对用户提示“波士顿的天气如何？”的模型响应示例。模型建议以参数 `Boston, MA` 调用 `get_current_weather` 函数。

```
candidates {
  content {
    role: "model"
    parts {
      function_call {
        name: "get_current_weather"
        args {
          fields {
            key: "location"
            value {
              string_value: "Boston, MA"
            }
          }
        }
      }
    }
  }
  ...
}
```

### 第 2 步：向模型提供 API 输出

调用外部 API，并将 API 输出传递回模型。

以下示例使用合成数据来模拟来自外部 API 的响应载荷，并将输出提交回模型：

### REST

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域，例如 `us-central1`。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```

请求 JSON 正文：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "What is the weather in Boston?"
      }
    },
    {
      "role": "model",
      "parts": [
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "Boston, MA"
            }
          }
        }
      ]
    },
    {
      "role": "user",
      "parts": [
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 20,
              "unit": "C"
            }
          }
        }
      ]
    }
  ],
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a specific location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather."
              }
            },
            "required": [
              "location"
            ]
          }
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `PREVIOUS_INTERACTION_ID`：第 1 步中返回的互动 ID。
- `CALL_ID`：第 1 步返回的 `function_call` 步骤的 `id`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "gemini-3.8-flash",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": [
    {
      "type": "function_result",
      "call_id": "CALL_ID",
      "name": "get_current_weather",
      "result": {
        "temperature": 20,
        "unit": "C"
      }
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a specific location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather."
          }
        },
        "required": [
          "location"
        ]
      }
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

### Google Gen AI SDK for Python

#### GenerateContent API

```python
from google.genai import types

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        types.Content(
            role="user",
            parts=[types.Part.from_text(text="What is the weather like in Boston?")],
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=[
                types.Part.from_function_response(
                    name="get_current_weather",
                    response={
                        "contents": {
                            "location": "Boston, MA",
                            "temperature": 38,
                            "description": "Partly Cloudy",
                        }
                    },
                )
            ],
        ),
    ],
    config=types.GenerateContentConfig(tools=[get_current_weather]),
)
print(response.text)
```

#### Interactions API

```python
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}")

        # Use synthetic data to simulate a response payload from an external API
        api_response = {
            "location": "Boston, MA",
            "temperature": 38,
            "description": "Partly Cloudy",
        }

        next_interaction = client.interactions.create(
            model="gemini-3.8-flash",
            previous_interaction_id=interaction.id,
            input=[
                {
                    "type": "function_result",
                    "call_id": step.id,
                    "name": step.name,
                    "result": api_response,
                }
            ],
        )
        print(next_interaction.output_text)
```

### Agent Platform SDK

```python
function_response_contents = []
function_response_parts = []

# Iterates through the function calls in the response in case there are parallel function call requests
for function_call in response.candidates[0].function_calls:
    print(f"Function call: {function_call.name}")

    # In this example, we'll use synthetic data to simulate a response payload from an external API
    if (function_call.args['location'] == "Boston, MA"):
      api_response = { "location": "Boston, MA", "temperature": 38, "description": "Partly Cloudy" }
    if (function_call.args['location'] == "San Francisco, CA"):
      api_response = { "location": "San Francisco, CA", "temperature": 58, "description": "Sunny" }

    function_response_parts.append(
        Part.from_function_response(
            name=function_call.name,
            response={"contents": api_response}
        )
    )
    # Add the function call response to the contents
    function_response_contents = Content(role="user", parts=function_response_parts)

# Submit the User's prompt, model's response, and API output back to the model
response = model.generate_content(
  [
    Content( # User prompt
      role="user",
      parts=[
          Part.from_text("What is the weather like in Boston?"),
      ],
    ),
    response.candidates[0].content,  # Function call response
    function_response_contents   # API output
  ],
  tools=[
    Tool(
      function_declarations=[get_current_weather_func],
    )
  ],
)
# Get the model summary response
print(response.text)
```

如需了解与 API 调用相关的最佳实践，请参阅[最佳实践 - API 调用](../../index.md#invoke-api-bp)。

如果模型提出了多个并行函数调用，应用必须将所有响应提供给模型。如需了解详情，请参阅[并行函数调用示例](../../index.md#parallel-samples)。

模型可能会确定在响应提示时需要另一个函数的输出。在这种情况下，应用从模型收到的响应将包含另一个函数名称和另一组参数值。

如果模型确定 API 响应足以回答用户的提示，则会创建自然语言回答并将其返回给应用。在这种情况下，应用必须将回答传递回用户。以下是自然语言回答的示例：

```
It is currently 38 degrees Fahrenheit in Boston, MA with partly cloudy skies.
```

## 包含思路的函数调用

> 如需查看有关如何使用思考特征的示例，请在以下任一环境中运行“思考特征简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fthinking%2Fintro_thought_signatures.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fthinking%2Fintro_thought_signatures.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb)

在启用[思考](../thinking.md)功能的情况下调用函数时，您需要从模型回答对象中获取 [`thought_signature`](../thinking/thought-signatures.md)，并在将函数执行结果发送回模型时一并返回该签名。例如：

### Python

#### GenerateContent API

```python
# Call the model with function declarations
# ...Generation config, Configure the client, and Define user prompt (No changes)

# Send request with declarations (using a thinking model)
response = client.models.generate_content(
  model="gemini-2.5-flash", config=config, contents=contents)

# See thought signatures
for part in response.candidates[0].content.parts:
  if not part.text:
    continue
  if part.thought and part.thought_signature:
    print("Thought signature:")
    print(part.thought_signature)
```

#### Interactions API

```python
# Send request with function declarations (using a thinking model)
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather in Boston?",
    tools=[weather_tool],
    generation_config={"thinking_summaries": "auto"},
)

# See thought summaries and signatures
for step in interaction.steps:
    if step.type == "thought":
        if step.summary:
            print("Thought summary:", step.summary[0].text)
        if step.signature:
            print("Thought signature:", step.signature)
```

查看思考签名并非必要操作，但您需要调整[第 2 步](../../index.md#invoke-api)，以便在返回函数执行结果的同时返回思考签名，从而使模型能够将这些思考内容纳入其最终回答中：

### Python

#### GenerateContent API

```python
# Create user friendly response with function result and call the model again
# ...Create a function response part (No change)

# Append thought signatures, function call and result of the function execution to contents
function_call_content = response.candidates[0].content
# Append the model's function call message, which includes thought signatures
contents.append(function_call_content)
contents.append(types.Content(role="user", parts=[function_response_part])) # Append the function response

final_response = client.models.generate_content(
    model="gemini-2.5-flash",
    config=config,
    contents=contents,
)

print(final_response.text)
```

#### Interactions API

```python
# Option 1 (Stateful): Pass previous_interaction_id so the server preserves thought steps automatically
final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    previous_interaction_id=interaction.id,
    input=[
        {
            "type": "function_result",
            "call_id": function_call_step.id,
            "name": function_call_step.name,
            "result": api_response,
        }
    ],
)

# Option 2 (Stateless): Append all steps from the previous turn (including thought steps and signatures)
steps = list(interaction.steps)
steps.append(
    {
        "type": "function_result",
        "call_id": function_call_step.id,
        "name": function_call_step.name,
        "result": api_response,
    }
)
final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=steps,
    tools=[weather_tool],
)

print(final_interaction.output_text)
```

返回思考签名时，请遵循以下准则：

- 模型会在回答的其他部分（例如函数调用或文本、文本或思考总结部分）中返回签名。在后续对话轮次中，将包含所有部分的完整回答返回给模型。
- 不要将包含一个签名的部分与另一个也包含签名的部分合并。特征不能串联在一起。
- 不要将包含签名的部分与不包含签名的部分合并。
  这会破坏签名所代表的思路的正确位置。

详细了解[思路签名](../thinking/thought-signatures.md)的限制和使用情况，以及[思考模型](../thinking.md)。

## 并行函数调用

对于“波士顿和旧金山的详细天气情况如何？”之类的提示，模型可能会提议进行多项并行函数调用。如需查看支持并行函数调用的模型列表，请参阅[支持的模型](../../index.md#features)。

当模型在单个回答中返回多个 `functionCall` 部分时，您必须在下一轮对话中将所有对应的 `functionResponse` 部分一起返回到单个 `Content` 对象中。请勿在不同的轮次中交错使用 `functionCall` 和 `functionResponse` 部分。

为确保每个 `functionResponse` 与正确的 `functionCall` 匹配，请在 `parts` 数组中返回 `functionResponse` 部分，其顺序与模型返回的 `functionCall` 部分完全相同，并将每个 `functionResponse.name` 设置为相应的 `functionCall.name`。此位置顺序适用于所有受支持的 Gemini 模型和 API 版本。

对于 Gemini 3 及更高版本的模型，API 还支持按以下优先级顺序将并行函数响应与函数调用进行匹配：

1. **按 `id`**：如果 `functionCall` 中填充了 `id`（Gemini 3 及更高版本的 `v1beta1` API 支持此功能），并且您在 `functionResponse` 中添加了匹配的 `id`，则无论 `parts` 数组中的顺序如何，API 都会将响应与具有相同 `id` 的调用进行匹配。`functionResponse.name` 仍必须与相应的 `functionCall.name` 匹配，否则请求会失败并显示 `400` 错误。
2. **按 `name` 和顺序**：如果未提供 `id`（例如在 `v1` API 中），则 API 会将每个 `functionResponse` 与具有相同 `name` 的不匹配 `functionCall` 进行匹配。当模型在单轮对话中多次并行调用同一函数名称时，系统会按照 `name` 响应在 `parts` 数组中出现的顺序依次进行匹配。

> 如需了解并行函数调用，请参阅端到端 Jupyter 笔记本教程[在 Gemini 中使用并行函数调用和多个函数响应](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/parallel_function_calling.ipynb)

### REST

此示例演示的是包含一个 `get_current_weather` 函数的场景。用户提示为“波士顿和旧金山的详细天气情况如何？”。该模型建议使用两个并行 `get_current_weather` 函数调用：一个使用参数 `Boston`，另一个使用参数 `San Francisco`。

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "get_current_weather",
              "args": {
                "location": "Boston"
              }
            }
          },
          {
            "functionCall": {
              "name": "get_current_weather",
              "args": {
                "location": "San Francisco"
              }
            }
          }
        ]
      },
      ...
    }
  ],
  ...
}
```

以下命令演示了如何向模型提供函数输出：

#### GenerateContent API

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域，例如 `us-central1`。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```

请求 JSON 正文：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "What is difference in temperature in Boston and San Francisco?"
      }
    },
    {
      "role": "model",
      "parts": [
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "Boston"
            }
          }
        },
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "San Francisco"
            }
          }
        }
      ]
    },
    {
      "role": "user",
      "parts": [
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 30.5,
              "unit": "C"
            }
          }
        },
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 20,
              "unit": "C"
            }
          }
        }
      ]
    }
  ],
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a specific location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather."
              }
            },
            "required": [
              "location"
            ]
          }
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

模型创建的自然语言回复类似于以下内容：

#### 响应

```
[
  {
    "candidates": [
      {
        "content": {
          "parts": [
            {
              "text": "The temperature in Boston is 30.5C and the temperature in San Francisco is 20C. The difference is 10.5C. \n"
            }
          ]
        },
        "finishReason": "STOP",
        ...
      }
    ]
    ...
  }
]
```

#### Interactions API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `PREVIOUS_INTERACTION_ID`：上一轮对话返回的互动 ID。
- `CALL_ID_1`：上一轮返回的第一个 `function_call` 步骤的 `id`。
- `CALL_ID_2`：上一轮返回的第二个 `function_call` 步骤的 `id`。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

请求 JSON 正文：

```
{
  "model": "gemini-3.8-flash",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": [
    {
      "type": "function_result",
      "call_id": "CALL_ID_1",
      "name": "get_current_weather",
      "result": {
        "temperature": 30.5,
        "unit": "C"
      }
    },
    {
      "type": "function_result",
      "call_id": "CALL_ID_2",
      "name": "get_current_weather",
      "result": {
        "temperature": 20,
        "unit": "C"
      }
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a specific location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather."
          }
        },
        "required": [
          "location"
        ]
      }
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

模型创建的自然语言回复类似于以下内容：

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
          "text": "The temperature in Boston is 30.5C and the temperature in San Francisco is 20C. The difference is 10.5C. \n"
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 118,
    "total_input_tokens": 90,
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 90
      }
    ],
    "total_output_tokens": 28,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 28
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```

### Python

此示例演示的是包含一个 `get_current_weather` 函数的场景。用户提示为“波士顿和旧金山的天气如何？”。

请将 `PROJECT_ID` 替换为您的 Google Cloud 项目 ID。

#### GenerateContent API

```python
import vertexai
from vertexai.generative_models import (
    Content,
    FunctionDeclaration,
    GenerationConfig,
    GenerativeModel,
    Part,
    Tool,
    ToolConfig
)

# Initialize Agent Platform
# TODO(developer): Update the project
vertexai.init(project="my-project", location="us-central1")

# Initialize Gemini model
model = GenerativeModel(model_name="gemini-2.5-flash")

# Manual function declaration
get_current_weather_func = FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    # Function parameters are specified in JSON schema format
    parameters={
        "type": "object",
        "properties": {
            "location": {
              "type": "string",
              "description": "The city name of the location for which to get the weather.",
              "default": {
                "string_value": "Boston, MA"
              }
          }
        },
    },
)

response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston and San Francisco?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
```

以下命令演示了如何向模型提供函数输出：

```python
function_response_contents = []
function_response_parts = []

# You can have parallel function call requests for the same function type.
# For example, 'location_to_lat_long("London")' and 'location_to_lat_long("Paris")'
# In that case, collect API responses in parts and send them back to the model

for function_call in response.candidates[0].function_calls:
    print(f"Function call: {function_call.name}")

    # In this example, we'll use synthetic data to simulate a response payload from an external API
    if (function_call.args['location'] == "Boston, MA"):
      api_response = { "location": "Boston, MA", "temperature": 38, "description": "Partly Cloudy" }
    if (function_call.args['location'] == "San Francisco, CA"):
      api_response = { "location": "San Francisco, CA", "temperature": 58, "description": "Sunny" }

    function_response_parts.append(
        Part.from_function_response(
            name=function_call.name,
            response={"contents": api_response}
        )
    )
    # Add the function call response to the contents
    function_response_contents = Content(role="user", parts=function_response_parts)

function_response_contents

response = model.generate_content(
    contents = [
        Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston and San Francisco?"),
          ],
        ),  # User prompt
        response.candidates[0].content,  # Function call response
        function_response_contents,  # Function response
    ],
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
# Get the model summary response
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

get_current_weather_tool = {
    "type": "function",
    "name": "get_current_weather",
    "description": "Get the current weather in a given location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": "Boston, MA",
            }
        },
        "required": ["location"],
    },
}

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather like in Boston and San Francisco?",
    tools=[get_current_weather_tool],
)
```

以下示例演示了如何向模型提供函数输出：

```python
function_results = []

# Collect API responses for each parallel function call step and send them back to the model
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}({step.arguments})")

        # Use synthetic data to simulate a response payload from an external API
        api_response = {}
        if step.arguments.get("location") in ("Boston", "Boston, MA"):
            api_response = {
                "location": "Boston, MA",
                "temperature": 38,
                "description": "Partly Cloudy",
            }
        elif step.arguments.get("location") in ("San Francisco", "San Francisco, CA"):
            api_response = {
                "location": "San Francisco, CA",
                "temperature": 58,
                "description": "Sunny",
            }

        function_results.append(
            {
                "type": "function_result",
                "call_id": step.id,
                "name": step.name,
                "result": api_response,
            }
        )

final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    previous_interaction_id=interaction.id,
    input=function_results,
)
print(final_interaction.output_text)
```

### Go

```go
import (
	"context"
	"errors"
	"fmt"
	"io"

	genai "google.golang.org/genai"
)

// generateWithParallelFunctionCalling shows how to execute multiple function calls in parallel
// and return their results to the model for generating a complete response.
func generateWithParallelFunctionCalling(w io.Writer) error {
	ctx := context.Background()

	// Initialize the unified GenAI client for Vertex AI.
	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
		Backend:     genai.BackendVertexAI,
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	funcName := "getCurrentWeather"
	funcDecl := &genai.FunctionDeclaration{
		Name:        funcName,
		Description: "Get the current weather in a given location",
		Parameters: &genai.Schema{
			Type: "object",
			Properties: map[string]*genai.Schema{
				"location": {
					Type: "string",
					Description: "The location for which to get the weather. " +
						"It can be a city name, a city name and state, or a zip code. " +
						"Examples: 'San Francisco', 'San Francisco, CA', '95616', etc.",
				},
			},
			Required: []string{"location"},
		},
	}

	config := &genai.GenerateContentConfig{
		Temperature: genai.Ptr(float32(0.0)),
		Tools: []*genai.Tool{
			{
				FunctionDeclarations: []*genai.FunctionDeclaration{funcDecl},
			},
		},
	}

	// Initialize the conversation history with the user prompt.
	prompt := "Get weather details in New Delhi and San Francisco?"
	contents := []*genai.Content{
		{
			Role: "user",
			Parts: []*genai.Part{
				{Text: prompt},
			},
		},
	}

	modelName := "gemini-3.8-flash"

	// First API call: The model determines it needs to call tools based on the prompt.
	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
		return errors.New("got empty response from model")
	}

	// Extract the parallel function call requests from the model's response.
	var functionCalls []*genai.FunctionCall
	for _, part := range resp.Candidates[0].Content.Parts {
		if part.FunctionCall != nil {
			functionCalls = append(functionCalls, part.FunctionCall)
			fmt.Fprintf(w, "Model suggests to call the function %q with args: %v\n", part.FunctionCall.Name, part.FunctionCall.Args)
		}
	}

	if len(functionCalls) == 0 {
		return errors.New("got no function call suggestions from model")
	}

	// Append the model's tool call request to the conversation history.
	contents = append(contents, resp.Candidates[0].Content)

	// Simulate external API responses. The SDK now directly accepts map[string]any.
	mockAPIResp1 := map[string]any{
		"location":         "New Delhi",
		"temperature":      "42",
		"temperature_unit": "C",
		"description":      "Hot and humid",
		"humidity":         "65",
	}

	mockAPIResp2 := map[string]any{
		"location":         "San Francisco",
		"temperature":      "36",
		"temperature_unit": "F",
		"description":      "Cold and cloudy",
		"humidity":         "N/A",
	}

	// Bundle the API responses into a single Content block as Parts.
	funcRespContent := &genai.Content{
		Role: "user",
		Parts: []*genai.Part{
			{
				FunctionResponse: &genai.FunctionResponse{
					Name:     funcName,
					Response: mockAPIResp1,
				},
			},
			{
				FunctionResponse: &genai.FunctionResponse{
					Name:     funcName,
					Response: mockAPIResp2,
				},
			},
		},
	}

	// Append the tool response to the conversation history
	contents = append(contents, funcRespContent)

	// Final API call: The model synthesizes the tool results into a natural language response.
	resp, err = client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil || len(resp.Candidates[0].Content.Parts) == 0 {
		return errors.New("got empty response from model")
	}

	for _, part := range resp.Candidates[0].Content.Parts {
		if part.Text != "" {
			fmt.Fprintln(w, part.Text)
		}
	}

	// Example response:
	// The weather in New Delhi is hot and humid with a temperature of 42 degrees Celsius. The weather in San Francisco is ...

	return nil
}
```

## 多模态函数响应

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

对于 Gemini 3 及更高版本的模型，您可以在发送给模型的函数响应部分中添加多模态内容。模型可以在下一轮对话中处理此多模态内容，从而生成更明智的回答。
函数响应中的多模态内容支持以下 MIME 类型：

- **图片**：`image/png`、`image/jpeg`、`image/webp`
- **文档**：`application/pdf`、`text/plain`

如需在函数响应中包含多模态数据，请将其作为嵌套在 `functionResponse` 部分内的一个或多个部分。每个多模态部分都必须包含 `inlineData` 或 `fileData`。如果您在结构化 `response` 字段中引用了多模态部分，则该字段必须包含唯一的 `displayName`。

您还可以使用 JSON 引用格式 `{"$ref": "<displayName>"}` 从 `functionResponse` 部分的结构化 `response` 字段中引用多模态部分。模型在处理响应时，会将引用替换为多模态内容。每个 `displayName` 只能在结构化 `response` 字段中引用一次。

以下示例展示了一条消息，其中包含名为 `get_image` 的函数的 `functionResponse`，以及一个包含图片数据的嵌套部分。`functionResponse` 的 `response` 字段引用了此图片部分：

### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

# This is a manual, two turn multimodal function calling workflow:

# 1. Define the function tool
get_image_declaration = types.FunctionDeclaration(
  name="get_image",
  description="Retrieves the image file reference for a specific order item.",
  parameters={
      "type": "object",
      "properties": {
          "item_name": {
              "type": "string",
              "description": "The name or description of the item ordered (e.g., 'green shirt')."
          }
      },
      "required": ["item_name"],
  },
)
tool_config = types.Tool(function_declarations=[get_image_declaration])

# 2. Send a message that triggers the tool
prompt = "Show me the green shirt I ordered last month."
response_1 = client.models.generate_content(
  model="gemini-3.5-flash",
  contents=[prompt],
  config=types.GenerateContentConfig(
      tools=[tool_config],
  )
)

# 3. Handle the function call
function_call = response_1.function_calls[0]
requested_item = function_call.args["item_name"]
print(f"Model wants to call: {function_call.name}")

# Execute your tool (e.g., call an API)
# (This is a mock response for the example)
print(f"Calling external tool for: {requested_item}")

function_response_data = {
  "image_ref": {"$ref": "dress.jpg"},
}

function_response_multimodal_data = types.FunctionResponsePart(
  file_data=types.FunctionResponseFileData(
    mime_type="image/png",
    display_name="dress.jpg",
    file_uri="gs://cloud-samples-data/generative-ai/image/dress.jpg",
  )
)

# 4. Send the tool's result back
# Append this turn's messages to history for a final response.
history = [
  types.Content(role="user", parts=[types.Part(text=prompt)]),
  response_1.candidates[0].content,
  types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
          name=function_call.name,
          response=function_response_data,
          parts=[function_response_multimodal_data]
        )
    ],
  )
]

response_2 = client.models.generate_content(
  model="gemini-3.5-flash",
  contents=history,
  config=types.GenerateContentConfig(
      tools=[tool_config],
      thinking_config=types.ThinkingConfig(include_thoughts=True)
  ),
)

print(f"\nFinal model response: {response_2.text}")
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# 1. Define the function tool
get_image_tool = {
    "type": "function",
    "name": "get_image",
    "description": "Retrieves the image file reference for a specific order item.",
    "parameters": {
        "type": "object",
        "properties": {
            "item_name": {
                "type": "string",
                "description": "The name or description of the item ordered (e.g., 'green shirt').",
            }
        },
        "required": ["item_name"],
    },
}

# 2. Send a message that triggers the tool
prompt = "Show me the green shirt I ordered last month."
interaction_1 = client.interactions.create(
    model="gemini-3.8-flash",
    input=prompt,
    tools=[get_image_tool],
)

# 3. Handle the function call and send multimodal content in the function result
for step in interaction_1.steps:
    if step.type == "function_call":
        requested_item = step.arguments.get("item_name")
        print(f"Model called: {step.name} for {requested_item}")

        interaction_2 = client.interactions.create(
            model="gemini-3.8-flash",
            previous_interaction_id=interaction_1.id,
            input=[
                {
                    "type": "function_result",
                    "call_id": step.id,
                    "name": step.name,
                    "result": [
                        {
                            "type": "image",
                            "uri": "gs://cloud-samples-data/generative-ai/image/dress.jpg",
                            "mime_type": "image/jpeg",
                        }
                    ],
                }
            ],
        )
        print(f"\nFinal model response: {interaction_2.output_text}")
```

### REST

```json
"contents": [
  ...,
  {
    "role": "user",
    "parts": [
      {
        "functionResponse": {
          "name": "get_image",
          "response": {
            "image_ref": {
              "$ref": "wakeupcat.jpg"
            }
          },
          "parts": [
            {
              "fileData": {
                "displayName": "wakeupcat.jpg",
                "mimeType": "image/jpeg",
                "fileUri": "gs://cloud-samples-data/vision/label/wakeupcat.jpg"
              }
            }
          ]
        }
      }
    ]
  }
]
```

## 对函数调用参数进行流式传输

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

对于 Gemini 3 及更高版本的模型，您可以请求在模型生成函数调用参数时对其进行流式传输，而不是等待生成完整的参数集。当需要调用函数时，这有助于减少感知到的延迟时间。

此功能具有以下限制：

- 此功能可同时在 `v1` 和 `v1beta1` API 版本中使用。

> **注意：**Gemini 3.1 Flash-Lite 不支持流式函数调用参数。

如需为函数调用参数启用流式传输，请在调用 `streamGenerateContent` 时，将 `toolConfig.functionCallingConfig` 内的 `streamFunctionCallArguments` 设置为 `true`。

启用 `streamFunctionCallArguments` 后，中间响应将包含一个具有 `partialArgs` 和 `willContinue` 字段的 `functionCall` 对象。`partialArgs` 包含生成的参数片段，`willContinue` 指示是否需要更多函数调用片段。

- `partialArgs`：一个 `PartialArg` 对象数组，每个对象包含：

  - `jsonPath`：一个 JSONPath 字符串，指示此片段在函数参数对象内的路径。路径可以指向参数（例如 `$.location`），也可以指向参数内的元素（如果参数是对象，例如 `$.location.latitude`）。
  - 片段的值，可以是 `numberValue`、`stringValue`、`boolValue` 或 `nullValue`。
  - `willContinue`：`partialArgs` 对象内的布尔值。当字符串值以块的形式进行流式传输，并且预计此参数会有更多块时，此字段仅对 `stringValue` 片段为 `true`。

- `willContinue`：`functionCall` 对象内的布尔值。如果为 `true`，则在后续的流式传输响应中，整个函数调用需要更多 `partialArgs`。如果为 `false` 或缺失，则表示这是当前函数调用的最终流式传输响应。

以下示例展示了流式传输的 `generateContent` 块序列，其中对单个函数调用的参数进行流式传输：

```json
{
  "parts": [
    {
      "functionCall": {
        "name": "controlLight",
        "partialArgs": [
          {
            "jsonPath": "$.brightness",
            "numberValue": 50
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {
        "partialArgs": [
          {
            "jsonPath": "$.colorTemperature",
            "stringValue": "warm",
            "willContinue": true
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {
        "partialArgs": [
          {
            "jsonPath": "$.colorTemperature"
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {}
    }
  ],
  "role": "model"
}
```

以下示例展示了如何针对“新德里和旧金山的温差是多少？”这一提示，通过多个回答对并行函数调用的参数进行流式传输：

```json
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "name": "get_current_weather",
          "willContinue": true
        },
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": "New Delhi",
            "willContinue": true
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": ""
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "name": "get_current_weather",
          "willContinue": true
        },
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": "San Francisco",
            "willContinue": true
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": ""
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
        }
      }]
    }
  }],
}
```

### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

get_weather_declaration = types.FunctionDeclaration(
  name="get_weather",
  description="Gets the current weather temperature for a given location.",
  parameters={
      "type": "object",
      "properties": {"location": {"type": "string"}},
      "required": ["location"],
  },
)
get_weather_tool = types.Tool(function_declarations=[get_weather_declaration])

for chunk in client.models.generate_content_stream(
  model="gemini-3.5-flash",
  contents="What's the weather in London and New York?",
  config=types.GenerateContentConfig(
      tools=[get_weather_tool],
      tool_config = types.ToolConfig(
          function_calling_config=types.FunctionCallingConfig(
              mode=types.FunctionCallingConfigMode.AUTO,
              stream_function_call_arguments=True,
          )
      ),
  ),
):
  function_call = chunk.function_calls[0]
  if function_call and function_call.name:
      print(f"{function_call.name}")
      print(f"will_continue={function_call.will_continue}")
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

get_weather_tool = {
    "type": "function",
    "name": "get_weather",
    "description": "Gets the current weather temperature for a given location.",
    "parameters": {
        "type": "object",
        "properties": {"location": {"type": "string"}},
        "required": ["location"],
    },
}

stream = client.interactions.create(
    model="gemini-3.8-flash",
    input="What's the weather in London and New York?",
    tools=[get_weather_tool],
    stream=True,
)

for event in stream:
    if event.event_type == "step.start" and event.step:
        if getattr(event.step, "type", None) == "function_call":
            print(f"Calling: {event.step.name}")
    elif event.event_type == "step.delta" and event.delta:
        if getattr(event.delta, "type", None) in ("arguments_delta", "arguments"):
            print(f"  args: {event.delta.arguments}")
        elif getattr(event.delta, "type", None) == "text" and getattr(event.delta, "text", None):
            print(event.delta.text, end="")
```

## 函数调用模式

您可以通过在 `function_calling_config` 中设置模式来控制模型如何使用提供的工具（函数声明）。

| 模式 | 说明 |
| --- | --- |
| `AUTO` | 默认模型行为。模型会根据上下文决定是预测函数调用还是以自然语言回答。这是最灵活的模式，建议在大多数场景中使用。 |
| `VALIDATED` | 模型会受到限制，只能预测函数调用或自然语言，并确保遵循函数架构。如果未提供 `allowed_function_names`，模型会从所有可用的函数声明中进行选择。如果提供了 `allowed_function_names`，模型会从一组允许的函数中进行选择。 从 Gemini 3 开始，此模式还会强制要求提供必需参数。 |
| `ANY` | 模型会受到限制，始终预测一个或多个函数调用，并确保遵循函数架构。如果未提供 `allowed_function_names`，模型会从所有可用的函数声明中进行选择。如果提供了 `allowed_function_names`，模型会从一组允许的函数中进行选择。 如果您需要针对每个提示都返回函数调用响应（如果适用），请使用此模式。 |
| `NONE` | *禁止*模型进行函数调用。这相当于发送不包含任何函数声明的请求。使用此模式可暂时停用函数调用，而无需移除工具定义。 |

### 强制函数调用

您可以强制模型仅预测函数调用，而不是允许模型在自然语言回答和函数调用之间进行选择。这称为“强制函数调用”。您还可以选择为模型提供一整套函数声明，但将其回答限制为其中一部分函数。

以下示例强制模型仅预测 `get_weather` 函数调用：

### Python

#### GenerateContent API

```python
response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_weather_func, some_other_function],
      )
    ],
    tool_config=ToolConfig(
        function_calling_config=ToolConfig.FunctionCallingConfig(
            # ANY mode forces the model to predict only function calls
            mode=ToolConfig.FunctionCallingConfig.Mode.ANY,
            # Allowed function calls to predict when the mode is ANY. If empty, any of
            # the provided function calls will be predicted.
            allowed_function_names=["get_weather"],
        )
    )
)
```

#### Interactions API

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather like in Boston?",
    tools=[get_weather_tool, some_other_tool],
    generation_config={
        "tool_choice": {
            "allowed_tools": {
                # "any" mode forces the model to predict only function calls
                "mode": "any",
                # Allowed function calls to predict when the mode is "any". If empty, any of
                # the provided function calls can be predicted.
                "tools": ["get_weather"],
            }
        },
    },
)
```

## 函数架构示例

函数声明与 [OpenAPI 架构](https://spec.openapis.org/oas/v3.0.3#schema)兼容。我们支持以下属性：`type`、`nullable`、`required`、`format`、`description`、`properties`、`items`、`enum`、`anyOf`、`$ref` 和 `$defs`。不支持其余属性。

#### 包含对象和数组参数的函数

以下示例使用 Python 字典声明了一个同时接收对象和数组参数作为输入的函数：

#### GenerateContent API

```python
extract_sale_records_func = FunctionDeclaration(
  name="extract_sale_records",
  description="Extract sale records from a document.",
  parameters={
      "type": "object",
      "properties": {
          "records": {
              "type": "array",
              "description": "A list of sale records",
              "items": {
                  "description": "Data for a sale record",
                  "type": "object",
                  "properties": {
                      "id": {"type": "integer", "description": "The unique id of the sale."},
                      "date": {"type": "string", "description": "Date of the sale, in the format of MMDDYY, e.g., 031023"},
                      "total_amount": {"type": "number", "description": "The total amount of the sale."},
                      "customer_name": {"type": "string", "description": "The name of the customer, including first name and last name."},
                      "customer_contact": {"type": "string", "description": "The phone number of the customer, e.g., 650-123-4567."},
                  },
                  "required": ["id", "date", "total_amount"],
              },
          },
      },
      "required": ["records"],
  },
)
```

#### Interactions API

```python
extract_sale_records_tool = {
    "type": "function",
    "name": "extract_sale_records",
    "description": "Extract sale records from a document.",
    "parameters": {
        "type": "object",
        "properties": {
            "records": {
                "type": "array",
                "description": "A list of sale records",
                "items": {
                    "description": "Data for a sale record",
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer", "description": "The unique id of the sale."},
                        "date": {"type": "string", "description": "Date of the sale, in the format of MMDDYY, e.g., 031023"},
                        "total_amount": {"type": "number", "description": "The total amount of the sale."},
                        "customer_name": {"type": "string", "description": "The name of the customer, including first name and last name."},
                        "customer_contact": {"type": "string", "description": "The phone number of the customer, e.g., 650-123-4567."},
                    },
                    "required": ["id", "date", "total_amount"],
                },
            },
        },
        "required": ["records"],
    },
}
```

#### 包含枚举参数的函数

以下示例使用 Python 字典声明了一个接收整数 `enum` 参数作为输入的函数：

#### GenerateContent API

```python
set_status_func = FunctionDeclaration(
  name="set_status",
  description="set a ticket's status field",
  # Function parameters are specified in JSON schema format
  parameters={
      "type": "object",
      "properties": {
        "status": {
          "type": "integer",
          "enum": [ "10", "20", "30" ],   # Provide integer (or any other type) values as strings.
        }
      },
  },
)
```

#### Interactions API

```python
set_status_tool = {
    "type": "function",
    "name": "set_status",
    "description": "set a ticket's status field",
    # Function parameters are specified in JSON schema format
    "parameters": {
        "type": "object",
        "properties": {
            "status": {
                "type": "integer",
                "enum": ["10", "20", "30"],  # Provide integer (or any other type) values as strings.
            }
        },
    },
}
```

#### 包含 ref 和 def 的函数

以下 JSON 函数声明使用了 `ref` 和 `defs` 属性：

#### GenerateContent API

```json
{
  "contents": ...,
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_customer",
          "description": "Search for a customer by name",
          "parameters": {
            "type": "object",
            "properties": {
              "first_name": { "ref": "#/defs/name" },
              "last_name": { "ref": "#/defs/name" }
            },
            "defs": {
              "name": { "type": "string" }
            }
          }
        }
      ]
    }
  ]
}
```

#### Interactions API

```json
{
  "input": ...,
  "tools": [
    {
      "type": "function",
      "name": "get_customer",
      "description": "Search for a customer by name",
      "parameters": {
        "type": "object",
        "properties": {
          "first_name": { "$ref": "#/$defs/name" },
          "last_name": { "$ref": "#/$defs/name" }
        },
        "$defs": {
          "name": { "type": "string" }
        }
      }
    }
  ]
}
```

请注意以下架构使用说明：

- 在 GenerateContent API OpenAPI 架构中，需指定 `ref` 和 `defs`，但不要使用 `$` 符号。Interactions API 使用标准 JSON 架构，其中包含 `$ref` 和 `$defs`。
- `ref` 必须引用 `defs` 的直接子级；不得使用外部引用。
- 嵌套架构的最大深度为 32。
- `defs`（自引用）中的递归深度限制为 2。

#### 包含数组参数的 `from_func`

以下代码示例声明了一个函数，该函数会对数组中的数字相乘，并使用 `from_func` 生成 `FunctionDeclaration` 架构。

```python
from typing import List

# Define a function. Could be a local function or you can import the requests library to call an API
def multiply_numbers(numbers: List[int] = [1, 1]) -> int:
  """
  Calculates the product of all numbers in an array.

  Args:
      numbers: An array of numbers to be multiplied.

  Returns:
      The product of all the numbers. If the array is empty, returns 1.
  """

  if not numbers:  # Handle empty array
      return 1

  product = 1
  for num in numbers:
      product *= num

  return product

multiply_number_func = FunctionDeclaration.from_func(multiply_numbers)

"""
multiply_number_func contains the following schema:

{'name': 'multiply_numbers',
  'description': 'Calculates the product of all numbers in an array.',
  'parameters': {'properties': {'numbers': {'items': {'type': 'INTEGER'},
    'description': 'list of numbers',
    'default': [1.0, 1.0],
    'title': 'Numbers',
    'type': 'ARRAY'}},
  'description': 'Calculates the product of all numbers in an array.',
  'title': 'multiply_numbers',
  'property_ordering': ['numbers'],
  'type': 'OBJECT'}}
"""
```

## 函数调用的最佳实践

为了提高使用函数调用时的效果，请遵循以下最佳实践：

### 撰写清晰而详尽的函数名称、参数说明和指令

- 函数名称应以字母或下划线开头，且只能包含 a-z、A-Z、0-9、下划线、英文句点或英文短划线字符，长度上限为 64 个字符。
- 在函数和参数说明中务必做到清晰明确。模型会根据这些信息选择正确的函数并提供适当的实参。例如，`book_flight_ticket` 函数的说明可以是 `book flight tickets after confirming users' specific requirements, such as time, departure, destination, party size and preferred airline`

### 使用强类型参数

如果参数值来自有限集，请添加 `enum` 字段，而不是将值集放入说明中。如果参数值始终是整数，请将类型设置为 `integer`，而不是 `number`。

### 工具选择

虽然模型可以使用任意数量的工具，但提供过多工具可能会增加选择不正确或次优工具的风险。为获得最佳效果，请尽量仅提供与上下文或任务相关的工具，最好将活跃工具集限制在 10-20 个以内。如果工具总数较多，请考虑根据对话上下文动态选择工具。

如果您提供通用、低级工具（例如 `bash`），模型可能会更频繁地使用该工具，但准确率较低。如果您提供特定的高级工具（例如 `get_weather`），模型将能够更准确地使用该工具，但该工具的使用频率可能不高。

### 使用系统说明

使用包含日期、时间或位置参数的函数时，请在系统说明中添加当前日期、时间或相关位置信息（例如城市和国家/地区）。这样可为模型提供必要的背景信息来准确处理请求，即使用户提示缺少详细信息也是如此。

### 提示工程

为获得最佳结果，请在用户提示前面加上以下详细信息：

- 模型的其他上下文，例如 `You are a flight API assistant to help with searching flights based on user preferences.`
- 有关如何及何时使用函数的详细信息或说明，例如 `Don't make assumptions on the departure or destination airports. Always use a future date for the departure or destination time.`
- 在用户查询不明确时询问澄清性问题的说明，例如 `Ask clarifying questions if not enough information is available.`

### 使用生成配置

对于温度参数，请使用 `0` 或其他较低值。这会指示模型生成置信度更高的结果并减少幻觉。

### 采用结构化输出

函数调用可与[结构化输出](../capabilities/control-generated-output.md)结合使用，让模型始终预测遵循特定架构的函数调用或输出，以便在模型未生成函数调用时，您也能收到格式一致的回答。

### 验证 API 调用

如果模型建议调用一个会发送订单、更新数据库或以其他方式产生重大后果的函数，请在执行之前先向用户验证该函数调用。

### 使用思路签名

为获得最佳结果，应始终将[思考特征](../thinking/thought-signatures.md)与函数调用结合使用。

## 价格

函数调用的价格取决于文本输入和输出中的字符数。如需了解详情，请参阅 [Gemini Enterprise Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)。

在本示例中，文本输入（提示）是指当前对话轮次的用户提示、当前对话轮次的函数声明以及对话历史记录。对话的历史记录包括查询、函数调用以及上一轮对话的函数回答。Gemini Enterprise Agent Platform 会将对话历史记录截断为 32,000 个字符。

文本输出（回答）是指当前对话轮次的函数调用和文本回答。

## 函数调用的应用场景

您可以使用函数调用执行以下任务：

| 使用场景 | 示例说明 | 示例链接 |
| --- | --- | --- |
| 与外部 API 集成 | 使用气象 API 获取天气信息 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 将地址转换为纬度/经度坐标 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |  |
| 使用货币兑换 API 进行货币转换 | [Codelab](https://codelabs.developers.google.com/codelabs/gemini-function-calling?hl=zh-cn) |  |
| 构建高级聊天机器人 | 回答客户关于产品和服务的问题 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 创建一个助理来回答有关公司财务和新闻的问题 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/use_case_company_news_and_insights.ipynb) |  |
| 结构和控制函数调用 | 从原始日志数据中提取结构化实体 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 从用户输入中提取单个或多个参数 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/function_calling_data_structures.ipynb) |  |
| 在函数调用中处理列表和嵌套数据结构 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/function_calling_data_structures.ipynb) |  |
| 处理函数调用行为 | 处理并行函数调用和响应 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/parallel_function_calling.ipynb) |
| 管理模型可以调用的时间和函数 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/forced_function_calling.ipynb) |  |
| 使用自然语言查询数据库 | 将自然语言问题转换为适用于 BigQuery 的 SQL 查询 | [示例应用](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/function-calling/sql-talk-app) |
| 多模态函数调用 | 使用图片、视频、音频和 PDF 作为输入来触发函数调用 | [笔记本教程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/multimodal_function_calling.ipynb) |

下面是一些其他用例：

- **解读语音指令**：创建与车载任务相对应的函数。例如，您可以创建用于开启电台或启动空调的函数。将用户语音指令的音频文件发送到模型，要求模型将音频转换为文字，并识别用户想要调用的功能。
- **根据环境触发器自动执行工作流**：创建用于表示可自动化的流程的函数。向模型提供来自环境传感器的数据，并要求模型解析和处理数据，以确定是否应激活一个或多个工作流。例如，一个模型可以处理仓库中的温度数据，并选择启用洒水器功能。
- **自动分配支持服务工单**：为模型提供支持服务工单、日志和内容感知规则。让模型处理所有这些信息，以确定应将工单分配给谁。调用一个函数，将工单分配给模型建议的人员。
- **从知识库中检索信息**：创建用于检索并汇总给定主题方面的学术文章的函数。使模型能够回答有关学术主题的问题，并为其答案提供引用。

## 后续步骤

- 请参阅 [API 参考文档：函数调用](../../reference/models/function-calling.md)。
