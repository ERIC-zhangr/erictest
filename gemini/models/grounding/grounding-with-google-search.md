---
title: "使用 Google 搜索建立依据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search?hl=zh-cn
---

本页面介绍了如何使用 Google 搜索引擎（使用公开可用的 Web 数据）的结果作为 Gemini 回答的依据。此外，还说明了回答中包含的搜索建议。

## 依托 Google 搜索进行接地

如果您想将模型与世界知识、各种主题或互联网上的最新信息相连接，请使用“依托 Google 搜索进行接地”功能。

> **重要提示：**如果您收到包含回答的 Google 搜索建议，则该回答是*接地结果*，受服务专用条款的[服务条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)部分中的“依托 Google 搜索进行接地”条款的约束。如需使用 Google 搜索建议，请参阅[使用 Google 搜索建议](../../index.md#use-google-search-suggestions)。

> **Web 发布商须知：**在 Gemini Enterprise Agent Platform 上使用 Google 搜索接地不会使用已禁止 Google-Extended 的网页接地。网站发布商可以[使用 robots.txt 文件管理内容是否纳入 Google-Extended](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers?hl=zh-cn#google-extended)。

如需详细了解 Gemini Enterprise Agent Platform 中的模型接地功能，请参阅[接地概览](overview.md)。

## 支持的模型

本部分列出了支持“依托搜索进行接地”的模型。

#### 点击即可展开支持的模型

- [Gemini Robotics ER 2](../gemini/robotics-er-2.md)
  预览版
- [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md)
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
- [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md)
- [Gemini 3 Pro Image](../gemini/3-pro-image.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

## 支持的语言

如需查看受支持的语言列表，请参阅[语言](../google-models.md#languages-gemini)。

## 使用“依托 Google 搜索进行接地”功能

按照以下说明借助公开提供的网络数据让模型接地。

### 注意事项

- 显示接地结果时，您必须显示关联的搜索建议。您可以根据[定价](https://cloud.google.com/model-garden/pricing?hl=zh-cn)页面上的条件选择不显示这些价格。如需了解详情，请参阅[使用 Google 搜索建议](../../index.md#use-google-search-suggestions)。
- 为了获得理想的结果，请使用 `1.0` 温度。如需详细了解如何设置此配置，请参阅模型参考文档中的 [Gemini API 请求正文](../../reference/models/inference.md#request_body)。
- “依托 Google 搜索进行接地”功能每天最多可处理 100 万个接地提示。如果您需要更多接地提示，请联系 [Google Cloud 支持团队](https://cloud.google.com/support-hub?hl=zh-cn)寻求帮助。
- **工具组合：**Gemini API 不支持在同一 `generateContent` 请求中将搜索工具（例如 `googleSearch`）与非搜索工具（例如函数调用或 Gemini Enterprise Agent Platform RAG Engine `retrieval` 工具）结合使用。
  仅当所有工具均为搜索工具时，方可支持多种工具。

> **重要提示：**如果您收到包含回答的搜索建议，则该回答是*接地结果*，受[服务专用条款的“服务条款”部分](https://cloud.google.com/terms/service-terms?hl=zh-cn)中的“依托 Google 搜索进行接地”条款的约束。如需详细了解如何使用 Google 搜索建议，请参阅[使用搜索建议](../../index.md#use-google-search-suggestions)。

您可以使用纬度和经度坐标，针对最终用户的特定地理位置自定义搜索结果。如需了解详情，请参阅 [Grounding API](../../reference/models/grounding.md)。

### 控制台

如需将“依托 Google 搜索进行接地”与 Agent Studio 搭配使用，请按照以下步骤操作：

1. 在 Google Cloud 控制台中，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt?hl=zh-cn)
2. 在侧边栏中的**模型设置**下，前往**接地**部分，然后开启 **Google 搜索**切换开关。
3. 在字段中输入提示，然后点击**提交**。

您的提示回答现在会使用“依托 Google 搜索进行接地”。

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
from google.genai.types import (
    GenerateContentConfig,
    GoogleSearch,
    HttpOptions,
    Tool,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="When is the next total solar eclipse in the United States?",
    config=GenerateContentConfig(
        tools=[
            # Use Google Search Tool
            Tool(
                google_search=GoogleSearch(
                    # Optional: Domains to exclude from results
                    exclude_domains=["domain.com", "domain2.com"]
                )
            )
        ],
    ),
)

print(response.text)
# Example response:
# 'The next total solar eclipse in the United States will occur on ...'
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

// generateWithGoogleSearch shows how to generate text using Google Search.
func generateWithGoogleSearch(w io.Writer) error {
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
			{Text: "When is the next total solar eclipse in the United States?"},
		},
			Role: genai.RoleUser},
	}
	config := &genai.GenerateContentConfig{
		Tools: []*genai.Tool{
			{GoogleSearch: &genai.GoogleSearch{ExcludeDomains: []string{"example.com", "example.org"}}},
		},
	}

	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	respText := resp.Text()

	fmt.Fprintln(w, respText)

	// Example response:
	// The next total solar eclipse in the United States will occur on March 30, 2033, but it will only ...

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
import com.google.genai.types.GoogleSearch;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Tool;

public class ToolsGoogleSearchWithText {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    generateContent(modelId);
  }

  // Generates content with Google Search tool
  public static String generateContent(String modelId) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      // Create a GenerateContentConfig and set Google Search tool
      GenerateContentConfig contentConfig =
          GenerateContentConfig.builder()
              .tools(Tool.builder().googleSearch(GoogleSearch.builder().build()).build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(
              modelId, "When is the next total solar eclipse in the United States?", contentConfig);

      System.out.print(response.text());
      // Example response:
      // The next total solar eclipse in the United States will occur on...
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

async function generateGoogleSearch(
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
    contents: 'When is the next total solar eclipse in the United States?',
    config: {
      tools: [
        {
          googleSearch: {},
        },
      ],
    },
  });

  console.log(response.text);

  // Example response:
  //    'The next total solar eclipse in United States will occur on ...'

  return response.text;
}
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。
      如需使用[全球端点](../../resources/locations.md#use_the_global_endpoint)，请清除端点名称中的相应位置，并将资源位置配置为全球。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `MODEL_ID`：多模态模型的模型 ID。
- `TEXT`：要包含在提示中的文本说明。
- `EXCLUDE_DOMAINS`：可选：不用于接地的网域列表。
- `LATITUDE`：可选：最终用户所在位置的纬度。例如，纬度 `37.7749` 表示旧金山。您可以使用 Google 地图或其他地理编码工具等服务获取纬度和经度坐标。
- `LONGITUDE`：可选：最终用户所在位置的经度。例如，经度 `-122.4194` 表示旧金山。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

请求 JSON 正文：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "TEXT"
    }]
  }],
  "tools": [{
    "googleSearch": {
      "exclude_domains": [ "domain.com", "domain2.com" ]
    }
  }],
  "toolConfig": {
    "retrievalConfig": {
      "latLng": {
        "latitude": LATITUDE,
        "longitude": LONGITUDE
      }
    }
  },
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The weather in Chicago this weekend, will be partly cloudy. The temperature will be between 49°F (9°C) and 55°F (13°C) on Saturday and between 51°F (11°C) and 56°F (13°C) on Sunday. There is a slight chance of rain on both days.\n"
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "webSearchQueries": [
          "weather in Chicago this weekend"
        ],
        "searchEntryPoint": {
          "renderedContent": "..."
        },
        "groundingChunks": [
          {
            "web": {
              "uri": "https://www.google.com/search?q=weather+in+Chicago,+IL",
              "title": "Weather information for locality: Chicago, administrative_area: IL",
              "domain": "google.com"
            }
          },
          {
            "web": {
              "uri": "...",
              "title": "weatherbug.com",
              "domain": "weatherbug.com"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "startIndex": 85,
              "endIndex": 214,
              "text": "The temperature will be between 49°F (9°C) and 55°F (13°C) on Saturday and between 51°F (11°C) and 56°F (13°C) on Sunday."
            },
            "groundingChunkIndices": [
              0
            ],
            "confidenceScores": [
              0.8662828
            ]
          },
          {
            "segment": {
              "startIndex": 215,
              "endIndex": 261,
              "text": "There is a slight chance of rain on both days."
            },
            "groundingChunkIndices": [
              1,
              0
            ],
            "confidenceScores": [
              0.62836814,
              0.6488607
            ]
          }
        ],
        "retrievalMetadata": {}
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 10,
    "candidatesTokenCount": 98,
    "totalTokenCount": 108,
    "trafficType": "ON_DEMAND",
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 10
      }
    ],
    "candidatesTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 98
      }
    ]
  },
  "modelVersion": "gemini-2.0-flash",
  "createTime": "2025-05-19T14:42:55.000643Z",
  "responseId": "b0MraIMFoqnf-Q-D66G4BQ"
}
```

## 依托 Google 图片搜索进行接地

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

借助“使用 Google 图片搜索建立依据”功能，模型可以在生成图片时，将从 Google 图片搜索中检索到的网页图片用作视觉背景。Google 图片搜索是现有“依托 Google 搜索进行接地”工具中的一种新搜索类型，与标准 Google 网页搜索并存。[Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) 和 [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) 的“使用 Google 图片搜索进行接地”功能目前处于[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)阶段。

### API 请求配置

如需启用 Google 图片搜索，请在 API 请求中配置 `googleSearch` 工具，并在 `searchTypes` 对象中指定 `imageSearch`。您可以单独使用 Google 图片搜索，也可以将其与 Google 网页搜索结合使用。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。如需使用[全球端点](../../resources/locations.md#use_the_global_endpoint)，请清除端点名称中的相应位置，并将资源位置配置为全球。
- `PROJECT_ID`：。
- `MODEL_ID`：多模态模型的模型 ID。
- `SEARCH_TERM`：图片的搜索字词。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

请求 JSON 正文：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
        "text": "SEARCH_TERM"
        }
      ]
    }
  ],
  "tools": [
    {
      "googleSearch": {
        "searchTypes": {
          "imageSearch": {},
          "webSearch": {}
        }
      }
    }
  ],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### 显示要求

将 Google 图片搜索与“依托 Google 搜索进行接地”搭配使用时，您必须遵守以下条件：

- **来源注明**：您必须提供指向包含来源图片的网页（“包含页面”，而非图片文件本身）的链接，且该链接必须能让用户识别为链接。
- **直接导航**：如果您还选择显示来源图片，则必须提供从来源图片到其所在来源网页的直接、一键式路径。任何其他延迟或阻碍最终用户访问来源网页的实现方式（包括但不限于任何多点击路径或使用中间图片查看器）均不被允许。

### 响应

对于使用图片搜索的有依据的回答，API 会提供清晰的归因和元数据，以便将其输出与经过验证的来源相关联。`groundingMetadata` 对象包含以下字段：

- **`imageSearchQueries`**：模型用于视觉上下文的特定查询（也称为“图片搜索”）。
- **`groundingChunks`**：包含检索到的
  结果的来源信息。对于图片来源，这些网址会作为重定向网址返回，并使用 `image` 分块类型。每个分块都包含 `image` 对象内的以下字段：

  - **`sourceUri`**：用于归因的网页网址（也称为“着陆页”）。
  - **`imageUri`**：直接图片网址。
  - **`title`**：来源网页的标题。
  - **`domain`**：来源网页的网域。

- **`groundingSupports`**：提供特定映射，将生成的内容与其在分块中的相关引用来源关联起来。
- **`searchEntryPoint`**：包含 Google 搜索条状标签，其中包含符合要求的 HTML 和 CSS，用于呈现 Google 搜索建议。

以下示例展示了响应中的 `groundingMetadata` 结构：

```json
{
  "groundingMetadata": {
    "groundingChunks": [
      {
        "image": {
          "sourceUri": "EXAMPLE_SOURCE_URI",
          "imageUri": "EXAMPLE_IMAGE_URI",
          "title": "Example source title",
          "domain": "example.com"
        }
      }
    ],
    "imageSearchQueries": [
      "example search query"
    ]
  }
}
```

## 理解回答

如果您的模型提示从 Agent Studio 或 API 成功使用“依托 Google 搜索进行接地”，则回答会包含带有来源链接（网址）的元数据。但是，有多种原因可能会导致此元数据无法提供，并且提示回答不会落地。这些原因包括模型回答中的来源相关性低或信息不完整。

## 文内引用

内嵌引用使用 API 返回的结构化 `grounding_metadata`，将生成的文本的特定片段链接到可验证的来源。

此功能支持所有接地方法，包括 Gemini Enterprise Agent Platform 上的 Google 搜索、Google 地图和 Agent Search，可提供在应用中显示准确、交互式引用所需的精确来源详细信息。

```python
response = client.models.generate_content(
   model="gemini-3.5-flash",
   contents="Where will the next FIFA World Cup be held?",
   config=types.GenerateContentConfig(
       tools=[types.Tool(google_search=types.GoogleSearch())],
   ),
)

display(Markdown(response.text))
print(response.candidates[0].grounding_metadata.grounding_chunks)
display(HTML(response.candidates[0].grounding_metadata.search_entry_point.rendered_content))
```

输出示例：

```
…

Citations:
Wikipedia. "2026 FIFA World Cup." Retrieved February 11, 2026. (https://en.wikipedia.org/wiki/2026_FIFA_World_Cup)
US Soccer Players. "2026 FIFA World Cup FAQ — Dates, Hosts, Tickets, Teams & More." (https://ussoccerplayers.com/2026-fifa-world-cup-faq)
Holafly. "2026 World Cup host cities and countries: Full list of stadiums." (https://travel.holafly.com/esims/2026-world-cup-host-cities/)
…
```

## 接地支持

必须显示接地支持，因为这有助于您验证发布方的回答，并为用户提供更多学习途径。

对来自网络来源的回答的接地支持应以内嵌和汇总形式显示。例如，请参阅下图，了解如何执行此操作。

![接地支持示例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/citations3.png?hl=zh-cn)

## 使用备用搜索引擎选项

使用“依托 Google 搜索进行接地”时，客户应用可以：

- 提供备用搜索引擎选项，
- 将其他搜索引擎设为默认选项，
- 显示自己或第三方的搜索建议或搜索结果，前提是：任何非 Google 结果都必须与 Google 的接地结果和搜索建议分开显示，并且显示方式不会让用户感到困惑或误以为这些结果来自 Google。

## 优势

将“依托 Google 搜索进行接地”作为工具使用时，可以完成以下需要规划、推理和思考的复杂提示和工作流：

- 您可以进行接地，以帮助确保回答基于最新、最准确的信息。
- 您可以从 Web 检索制品，以便进行分析。
- 您可以查找相关图片、视频或其他媒体，以协助进行多模态推理或任务生成。
- 您可以执行编码、技术问题排查和其他专业任务。
- 您可以查找特定于某个区域的信息，或协助准确翻译内容。
- 您可以找到相关网站进行浏览。

## 使用 Google 搜索建议

如果您收到包含接地结果的搜索建议，则必须在生产环境和应用中显示这些建议。根据[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)中的“依托 Google 搜索进行接地”搜索字词以及[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)页面上的条件，您可以省略这些内容。

显示搜索建议时，您必须显示接地回答的元数据中包含的搜索查询。回答包括：

- **`"content"`**：LLM 生成的回答。
- **`"webSearchQueries"`**：用于搜索建议的查询。

例如，在以下代码段中，Gemini 会回答 Google 搜索连接提示，该提示询问一种热带植物。

```json
"predictions": [
  {
    "content": "Monstera is a type of vine that thrives in bright indirect light…",
    "groundingMetadata": {
      "webSearchQueries": ["What's a monstera?"],
    }
  }
]
```

您可以使用 Google 搜索建议获取此输出并进行显示。

### 搜索建议的要求

显示搜索建议时，需满足以下要求：

| **要求** | **说明** |
| --- | --- |
| 正确做法 | - 在符合[显示要求](../../index.md#display-requirements)的同时，搜索建议将完全按照提供的内容显示，不会进行任何更改。 - 当您与搜索建议互动时，系统会直接将您带到“搜索结果”页 (SRP)。 |
| 错误做法 | - 在用户点按与 SRP 显示之间包含任何屏幕或其他步骤 - 在搜索建议或关联的接地 LLM 回答旁边显示任何其他搜索结果或建议。 |

#### 显示要求

以下是显示要求：

- 完全按照所提供的方式显示搜索建议，不对颜色、字体或外观进行任何修改。确保搜索建议按照以下模拟中指定的方式进行渲染，包括针对浅色和深色模式：

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/entrypoints-preview.png?hl=zh-cn)

- 每当显示接地回答时，其相应的 Google 搜索建议都应保持可见。
- 在品牌塑造方面，您必须严格遵循 Google 的指南（第三方使用 Google 品牌特征时适用），详见[欢迎访问我们的品牌资源中心](https://about.google/brand-resource-center/?hl=zh-cn)。
- 当您使用“依托 Google 搜索进行接地”时，系统会显示搜索建议内容信息条。包含搜索建议内容信息条的字段必须与 LLM 提供的基于事实回答宽度相同。

#### 点按时的行为

用户点按条状标签后，会直接前往条状标签中显示的搜索字词的对应 Google 搜索结果页 (SRP)。SRP 可以在应用内浏览器或单独的浏览器应用中打开。请务必不要以任何方式最小化、移除或遮挡 SRP 的显示内容。以下动画模拟展示了点按与 SRP 的交互。

#### 点按时的行为

![应用/桌面示例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/weather-chicago-3.gif?hl=zh-cn)

### 实现搜索建议的代码

当您使用 API 为搜索回答建立依据时，模型回答会在 `renderedContent` 字段中提供合规的 HTML 和 CSS 样式，您可以实现该字段以在应用中显示搜索建议。

> **注意：**API 响应中提供的 HTML 和 CSS 会自动适应您的设备设置，根据 `@media(prefers-color-scheme)` 所指示的您的偏好设置以浅色或深色模式显示。

此外，搜索建议之前称为*搜索入口点*。虽然您可能会在某些 API 字段中看到对“搜索入口点”的引用，但这两个术语都是指您在 API 响应中收到的当前搜索建议。

以下示例展示了如何使用 curl 将回答与搜索结果进行接地：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Why is the sky blue?"
      }
    },
    "tools": [
      {
        "googleSearch": {}
      }
    ]
  }'
```

## Gemini 3 的结算变化

在 Gemini 3 模型上使用“依托 Google 搜索进行接地”时，系统会针对 Gemini 生成并发送到 Google 搜索的每个搜索查询进行结算。一个提示可能会导致一个或多个搜索查询。

### 示例

此示例展示了可能需要付费的用户提示和搜索查询。

- 用户提示：*请介绍一下阿尔伯特·爱因斯坦的生平。*
- Gemini 可能会生成以下搜索查询：

  - 阿尔伯特·爱因斯坦的出生和早期教育
  - 阿尔伯特·爱因斯坦相对论
  - 阿尔伯特·爱因斯坦在美国的生活

在此示例中，这三个搜索查询会产生费用。

## 后续步骤

- 如需详细了解接地，请参阅[接地概览](overview.md)。
- 了解如何[发送聊天提示请求](../capabilities/send-chat-prompts-gemini.md)。
- 了解 [Responsible AI 最佳实践和 Gemini Enterprise Agent Platform 安全过滤条件](../responsible-ai.md)。
