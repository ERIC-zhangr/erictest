---
title: "依托 Exa Web Search 进行接地"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa?hl=zh-cn
---

[Exa](https://exa.ai/) 提供了一个搜索 API，可用于访问公开提供的 Web 数据，这些数据经过优化，可用于为大语言模型回答建立依据。本页面介绍了如何使用 Exa 为 Gemini 回答提供依据。

Gemini Enterprise Agent Platform 上的 Exa 网页搜索接地功能是一项单独的产品（如 Google Cloud 协议中所定义），可将 Gemini 模型连接到 [Exa 的搜索 API](https://exa.ai/docs/reference/search-api-guide) 提供的公开网页数据。

> **注意：**对于 Web 发布商，Gemini Enterprise Agent Platform 上使用 Exa 进行接地时会遵循“noindex”标记等停用信号。网站发布商可以按照 [Exa 文档](https://exa.ai/docs/reference/faqs#does-exa-have-a-crawler)中的说明管理其停用偏好设置。

## 使用场景

通过 Exa 建立依据，模型可以访问最新、相关的网络数据，从而提高准确性并减少幻觉。常见用例包括：

- **通用智能体和聊天机器人**：检索最新信息，生成更可靠的回答。
- **研究智能体**：跨多个来源开展深网研究。
- **编码智能体**：拉取最新的代码段、文档和技术参考资料。
- **语音智能体**：通过网络检索支持实时、低延迟的语音互动。
- **垂直领域专用智能体**：获取针对特定行业或知识垂直领域的最新领域特定信息。
- **数据丰富化**：使用当前网络上下文和元数据扩充内部数据集。
- **自动化工作流**：定期收集新闻、人员、公司或其他频繁更新的数据，用于内部或生产工作流。

**示例**

*2026 年超级碗的冠军是谁？*

| 无依据 | 带接地 |
| --- | --- |
| 我无法告诉你谁赢得了 2026 年超级碗，因为该赛事尚未举行。 | 2026 年 2 月 8 日，西雅图海鹰队在第 60 届超级碗比赛中以 29-13 的最终比分击败新英格兰爱国者队，夺得冠军。 **来源：**domain1.com、domain2.com、… |

## 支持的模型

本部分列出了支持“依托 Exa 网页搜索进行接地”的模型。

#### 点击即可展开支持的模型

- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

## 准备工作

如需使用 Grounding with Exa，您需要从 [Exa 网站](https://exa.ai/docs/reference/search-api-guide)获取 API 密钥。此 API 密钥用于向 Gemini 发送请求。

## 使用 Exa 将 Gemini 回答接地

使用 Google Gen AI SDK 或 REST API 请求 Gemini 提供接地回答。为实现最佳性能，我们建议您对可选参数使用默认设置，除非您严格要求使用非默认值。

在运行示例之前，请先完成[前提条件](../../index.md#before-you-begin)，包括获取 Exa API 密钥。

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

在运行示例之前，请先进行以下替换：

- `MODEL_ID`：要使用的[受支持模型](../../index.md#supported-models)的 ID，例如 `gemini-2.5-flash`。
- `TEXT`：要发送给模型的文本提示词。
- `API_KEY`：您的 Exa 网页搜索 API 密钥。
- `SEARCH_TYPE`：可选：要运行的 Exa 搜索类型。支持的值包括 `fast` 和 `instant`。 默认值为 `fast`，可提供全面的结果并缩短延迟时间，非常适合面向用户的搜索和交互式工作流。对于需要极低延迟的体验（例如聊天、语音代理和自动补全），请使用 `instant`；它会优先考虑速度而非搜索深度，从而最大限度地缩短响应时间。
- `EXCLUDE_DOMAINS`：可选：要从搜索结果中排除的网域列表。如果指定，则不会返回这些网域的结果。如需排除多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `INCLUDE_DOMAINS`：可选：要包含在搜索中的网域列表。如果指定，结果将仅来自这些网域。如需添加多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `MAX_CHARACTERS`（可选）：要为突出显示内容返回的最大字符数。控制每个网址返回的突出显示文本的总长度。
- `NUM_RESULTS`（可选）：用于接地的搜索结果数量上限。如果未指定，则默认为 `5`。

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="MODEL_ID",
    contents="TEXT",
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                exa_ai_search=types.ToolExaAiSearch(
                    # Required. Your API key for Exa web search.
                    api_key="API_KEY",
                    # Optional. Customize the search. Click a placeholder to
                    # enter a value, or remove the line to accept the default.
                    custom_configs={
                        "type": "SEARCH_TYPE",
                        "excludeDomains": ["EXCLUDE_DOMAINS"],
                        "includeDomains": ["INCLUDE_DOMAINS"],
                        "contents": {
                            "highlights": {
                                "maxCharacters": MAX_CHARACTERS,
                            },
                        },
                        "numResults": NUM_RESULTS,
                    },
                )
            )
        ],
    ),
)

print(response.text)

# The grounding metadata contains the web sources used to ground the response.
print(response.candidates[0].grounding_metadata.grounding_chunks)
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

在运行示例之前，请先进行以下替换：

- `MODEL_ID`：要使用的[受支持模型](../../index.md#supported-models)的 ID，例如 `gemini-2.5-flash`。
- `TEXT`：要发送给模型的文本提示词。
- `API_KEY`：您的 Exa 网页搜索 API 密钥。
- `SEARCH_TYPE`：可选：要运行的 Exa 搜索类型。支持的值包括 `fast` 和 `instant`。 默认值为 `fast`，可提供全面的结果并缩短延迟时间，非常适合面向用户的搜索和交互式工作流。对于需要极低延迟的体验（例如聊天、语音代理和自动补全），请使用 `instant`；它会优先考虑速度而非搜索深度，从而最大限度地缩短响应时间。
- `EXCLUDE_DOMAINS`：可选：要从搜索结果中排除的网域列表。如果指定，则不会返回这些网域的结果。如需排除多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `INCLUDE_DOMAINS`：可选：要包含在搜索中的网域列表。如果指定，结果将仅来自这些网域。如需添加多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `MAX_CHARACTERS`（可选）：要为突出显示内容返回的最大字符数。控制每个网址返回的突出显示文本的总长度。
- `NUM_RESULTS`（可选）：用于接地的搜索结果数量上限。如果未指定，则默认为 `5`。

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.Tool;
import com.google.genai.types.ToolExaAiSearch;
import java.util.List;
import java.util.Map;

public class ExaGroundingSample {
  public static void main(String[] args) {
    try (Client client = Client.builder().build()) {

      GenerateContentConfig config =
          GenerateContentConfig.builder()
              .tools(
                  Tool.builder()
                      .exaAiSearch(
                          ToolExaAiSearch.builder()
                              // Required. Your API key for Exa web search.
                              .apiKey("API_KEY")
                              // Optional. Customize the search. Click a
                              // placeholder to enter a value, or remove the
                              // entry to accept the default.
                              .customConfigs(
                                  Map.of(
                                      "type", "SEARCH_TYPE",
                                      "excludeDomains",
                                      List.of("EXCLUDE_DOMAINS"),
                                      "includeDomains",
                                      List.of("INCLUDE_DOMAINS"),
                                      "contents",
                                      Map.of(
                                          "highlights",
                                          Map.of(
                                              "maxCharacters",
                                              MAX_CHARACTERS)),
                                      "numResults", NUM_RESULTS))
                              .build())
                      .build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(
              "MODEL_ID", "TEXT", config);

      System.out.println(response.text());

      // The grounding metadata contains the web sources used to ground the response.
      System.out.println(
          response.candidates().get().get(0).groundingMetadata().get().groundingChunks().get());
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

在运行示例之前，请先进行以下替换：

- `MODEL_ID`：要使用的[受支持模型](../../index.md#supported-models)的 ID，例如 `gemini-2.5-flash`。
- `TEXT`：要发送给模型的文本提示词。
- `API_KEY`：您的 Exa 网页搜索 API 密钥。
- `SEARCH_TYPE`：可选：要运行的 Exa 搜索类型。支持的值包括 `fast` 和 `instant`。 默认值为 `fast`，可提供全面的结果并缩短延迟时间，非常适合面向用户的搜索和交互式工作流。对于需要极低延迟的体验（例如聊天、语音代理和自动补全），请使用 `instant`；它会优先考虑速度而非搜索深度，从而最大限度地缩短响应时间。
- `EXCLUDE_DOMAINS`：可选：要从搜索结果中排除的网域列表。如果指定，则不会返回这些网域的结果。如需排除多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `INCLUDE_DOMAINS`：可选：要包含在搜索中的网域列表。如果指定，结果将仅来自这些网域。如需添加多个网域，请将每个网域作为单独的带引号字符串添加到列表中（例如 `["example.com", "example.net"]`）。您最多可以指定 1,200 个网域。
- `MAX_CHARACTERS`（可选）：要为突出显示内容返回的最大字符数。控制每个网址返回的突出显示文本的总长度。
- `NUM_RESULTS`（可选）：用于接地的搜索结果数量上限。如果未指定，则默认为 `5`。

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
  model: 'MODEL_ID',
  contents: 'TEXT',
  config: {
    tools: [
      {
        exaAiSearch: {
          // Required. Your API key for Exa web search.
          apiKey: 'API_KEY',
          // Optional. Customize the search. Click a placeholder to enter a
          // value, or remove the line to accept the default.
          customConfigs: {
            type: 'SEARCH_TYPE',
            excludeDomains: ['EXCLUDE_DOMAINS'],
            includeDomains: ['INCLUDE_DOMAINS'],
            contents: {
              highlights: {
                maxCharacters: MAX_CHARACTERS,
              },
            },
            numResults: NUM_RESULTS,
          },
        },
      },
    ],
  },
});

console.log(response.text);

// The grounding metadata contains the web sources used to ground the response.
console.log(response.candidates[0].groundingMetadata.groundingChunks);
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。如需使用全球端点，请清除端点名称中的相应位置，并将资源位置配置为 `global`。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `MODEL_ID`：要使用模型的 ID。
- `TEXT`：要发送给模型的文本提示词。
- `API_KEY`：您的 Exa 网页搜索 API 密钥。
- `SEARCH_TYPE`：（可选）要运行的 Exa 搜索类型。支持的值包括 `fast` 和 `instant`。 默认值为 `fast`，可提供全面的结果并缩短延迟时间，非常适合面向用户的搜索和交互式工作流。对于需要极低延迟时间 的体验（例如对话、语音智能体和自动补全），请使用 `instant`；它会优先考虑速度而非搜索浏览页数，从而最大限度地缩短回答时间。
- `EXCLUDE_DOMAINS`：可选：要从搜索结果中排除的网域列表。如果指定，则不会返回这些网域的结果。
      您最多可以指定 1,200 个网域。
- `INCLUDE_DOMAINS`：可选：要包含在搜索中的网域列表。如果指定，结果将仅来自这些网域。
      您最多可以指定 1,200 个网域。
- `MAX_CHARACTERS`（可选）：要为突出显示内容返回的最大字符数。控制每个网址返回的突出显示文本的总长度。
- `NUM_RESULTS`（可选）：用于接地的搜索结果数量上限。如果未指定，则默认为 `5`。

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
    "exaAiSearch": {
        "api_key": "API_KEY",
        "customConfigs": {
            "type": "SEARCH_TYPE",
            "excludeDomains": ["EXCLUDE_DOMAINS"],
            "includeDomains": ["INCLUDE_DOMAINS"],
            "contents": {
                "highlights": {
                    "maxCharacters": MAX_CHARACTERS
                }
            },
            "numResults": NUM_RESULTS
        }
    }
}],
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
            "text": "The Seattle Seahawks won Super Bowl LX on February 8, 2026, defeating the New England Patriots with a final score of 29-13."
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "webSearchQueries": [
          "who won the last super bowl"
        ],
        "groundingChunks": [
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LX",
              "domain": "domain.com"
            }
          },
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LX Results",
              "domain": "domain.com"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "endIndex": 125,
              "text": "The Seattle Seahawks won Super Bowl LX on February 8, 2026, defeating the New England Patriots with a final score of 29-13."
            },
            "groundingChunkIndices": [
              0,
              1
            ]
          }
        ]
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 33,
    "candidatesTokenCount": 106,
    "totalTokenCount": 284,
    "billablePromptUsage": {
      "textCount": 142
    },
    "trafficType": "ON_DEMAND",
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 33
      }
    ],
    "candidatesTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 106
      }
    ],
    "toolUsePromptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 39
      }
    ],
    "toolUsePromptTokenCount": 39,
    "thoughtsTokenCount": 106
  },
  "modelVersion": "MODEL_VERSION",
  "createTime": "CREATE_TIME",
  "responseId": "RESPONSE_ID"
}
```

## 配额

默认配额为每分钟 200 个提示。如果您需要提高速率限制，请联系 [support@exa.ai](mailto:support@exa.ai) 和您的 Google 客户支持团队，并提供您的应用场景和要求。

## 结算

使用“依托 Exa 进行接地”功能会产生以下费用：

- **Gemini token 消耗量**：提示 token、思考 token、输出 token。如需了解详情，请参阅[价格](../../generative-ai/pricing.md)。
- **Gemini 的“利用数据进行接地”功能**：如需了解详情，请参阅[价格](../../generative-ai/pricing.md)。
- **使用 Exa 搜索 API 的价格**：如需了解详情，请参阅 [Exa 的价格页面](https://exa.ai/pricing)。
