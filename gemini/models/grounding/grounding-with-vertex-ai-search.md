---
title: "依托 Agent Search 进行接地"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search?hl=zh-cn
---

本页面介绍如何使用通过 Agent Search 获得的数据来提供接地回答。

## 利用您的数据让 Gemini 接地

如果您想进行检索增强生成 (RAG)，请将模型关联到您的网站数据或文档集，然后[依托 Agent Search 进行接地](../../index.md#prerequisites)。

利用数据接地最多支持 10 个 Agent Search 数据源，并且可以与[依托 Google 搜索进行接地](grounding-with-google-search.md)相结合。

## 支持的模型

本部分列出了支持利用数据接地的模型。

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

## 前提条件

在利用自己的数据将模型输出接地之前，请先执行以下操作：

1. 在 Google Cloud 控制台中，前往 **IAM** 页面，然后搜索 `discoveryengine.servingConfigs.search` 权限，这是接地服务正常运行所必需的权限。

   [进入 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)

   如需获得使用 Agent Search 建立接地所需的权限，请让您的管理员为您授予以下 IAM 角色：

   如需详细了解 IAM，请参阅 [IAM 角色和权限](https://docs.cloud.google.com/gemini/enterprise/docs/access-control?hl=zh-cn)。

  - 如需读取所有 Discovery Engine 资源：**Discovery Engine Viewer** (`roles/discoveryengine.viewer`)。
  - 如需读取和写入所有 Discovery Engine 资源并创建 Agent Search 实例，请使用 **Discovery Engine Editor** (`roles/discoveryengine.editor`)。

2. [启用 AI Applications](../../index.md#enable) 并激活该 API。
3. [创建 AI Applications 数据源](../../index.md#create-data-store)和应用。

   如需了解详情，请参阅[智能体搜索简介](https://docs.cloud.google.com/generative-ai-app-builder/docs/enterprise-search-introduction?hl=zh-cn)。

### 启用 AI Applications

如需使用 Agent Search 来为回答提供依据，您必须按照以下步骤激活 Agent Search 搜索服务：

1. 在 Google Cloud 控制台中，前往 **AI Applications** 页面。

   [前往 AI Applications](https://console.cloud.google.com/gen-app-builder/engines?hl=zh-cn)
2. 可选：查看[数据使用条款](https://cloud.google.com/retail/data-use-terms?hl=zh-cn)。

AI Applications 在 `global` 位置或 `eu` 和 `us` 多区域提供。如需了解详情，请参阅 [AI Applications 位置](https://docs.cloud.google.com/generative-ai-app-builder/docs/locations?hl=zh-cn#multi_regions)。

### 在 AI Applications 中创建数据存储区

如需在 AI Applications 中创建数据存储区，您可以选择利用网站数据或文档来接地。

### 网站

1. 在 Google Cloud 控制台中打开[**创建数据存储区**](https://console.cloud.google.com/gen-app-builder/data-stores/create?hl=zh-cn)页面。
2. 在**网站内容**框中，点击**选择**。
   系统会显示**为数据存储区指定网站**窗格。
3. 如果未勾选**高级网站索引编制**，请勾选**高级网站索引编制**复选框以将其开启。系统会显示
   **配置数据存储区**窗格。
4. 在**指定要编制索引的网址格式**部分中，执行以下操作：

  - 添加**要包含的网站**的网址。
  - 可选：添加要排除的**网站**的网址。

5. 点击**继续**。
6. 在**配置数据存储区**窗格中，

  1. 从**数据存储区的位置**列表中选择一个值。
  2. 在**您的数据存储区名称**字段中输入一个名称。系统会生成 ID。在利用数据存储区生成接地回答时，请使用此 ID。如需了解详情，请参阅[利用数据存储区生成接地回答](../../index.md#generate-grounded-responses-with-data-store)。
  3. 点击**创建**。

### 文档

1. 在 Google Cloud 控制台中打开[**创建数据存储区**](https://console.cloud.google.com/gen-app-builder/data-stores/create?hl=zh-cn)页面。
2. 在 **Cloud Storage** 框中，点击**选择**。
   系统会显示**从 Cloud Storage 导入数据**窗格。
3. 在**非结构化文档（PDF、HTML、TXT 等）**部分中，选择**非结构化文档（PDF、HTML、TXT 等）**。
4. 选择**同步频率**选项。
5. 选择**选择您要导入的文件夹或文件**选项，然后在相应字段中输入路径。
6. 点击**继续**。系统会显示
   **配置数据存储区**窗格。
7. 在**配置数据存储区**窗格中，

  1. 从**数据存储区的位置**列表中选择一个值。
  2. 在**您的数据存储区名称**字段中输入一个名称。系统会生成 ID。
  3. 如需为文档选择解析和分块选项，请展开**文档处理选项**部分。如需详细了解不同的解析器，请参阅[解析文档](https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents?hl=zh-cn#parsing)。
  4. 点击**创建**。

8. 点击**创建**。

## 利用数据存储区生成接地回答

按照以下说明利用您的数据让模型接地。最多支持 10 个数据存储区。

如果您不知道数据存储区 ID，请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往 **AI Applications** 页面，然后在导航菜单中点击**数据存储区**。

   [前往“数据存储区”页面](https://console.cloud.google.com/gen-app-builder/data-stores?hl=zh-cn)
2. 点击您的数据存储区的名称。
3. 在数据存储区的**数据**页面上，获取数据存储区 ID。

### 控制台

如需在Google Cloud 控制台中使用 Agent Studio 利用 Agent Search 让模型输出接地，请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt?hl=zh-cn)
2. 如需开启接地功能，请按以下步骤操作：

  1. 在侧边栏中的**模型设置**下，选择您的模型。
  2. 前往**接地**部分，然后开启**您的数据**切换开关。系统会显示配置窗格。

3. 在字段中输入提示，然后点击**提交**。您的提示回答会利用 Agent Search 接地。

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
    VertexAISearch,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your Agent Search data store details
DATASTORE_PATH = "projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID"

tool = Tool(
    retrieval=Retrieval(
        vertex_ai_search=VertexAISearch(
            datastore=DATASTORE_PATH
        )
    )
)

response = client.models.generate_content(
    model="gemini-2.5-flash",  # Or another supported model
    contents="What information can you find about topic X in the provided documents?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

如需使用 Agent Platform API 测试文本提示词，请向发布方模型端点发送 POST 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。
      如需使用 [`global` 端点](../../resources/locations.md#use_the_global_endpoint)，请清除端点名称中的相应位置，并将资源位置配置为 `global`。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `MODEL_ID`：多模态模型的模型 ID。
- `PROMPT`：要发送给模型的提示。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

请求 JSON 正文：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "PROMPT"
    }]
  }],
  "tools": [{
    "retrieval": {
      "vertexAiSearch": {
        "datastore": projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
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
            "text": "You can make an appointment on the website https://dmv.gov/"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        "..."
      ],
      "groundingMetadata": {
        "retrievalQueries": [
          "How to make appointment to renew driving license?"
        ],
        "groundingChunks": [
          {
            "retrievedContext": {
              "uri": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AXiHM.....QTN92V5ePQ==",
              "title": "dmv"
            }
          }
        ],
        "groundingSupport": [
          {
            "segment": {
              "startIndex": 25,
              "endIndex": 147
            },
            "segment_text": "ipsum lorem ...",
            "supportChunkIndices": [1, 2],
            "confidenceScore": [0.9541752, 0.97726375]
          },
          {
            "segment": {
              "startIndex": 294,
              "endIndex": 439
            },
            "segment_text": "ipsum lorem ...",
            "supportChunkIndices": [1],
            "confidenceScore": [0.9541752, 0.9325467]
          }
        ]
      }
    }
  ],
  "usageMetadata": {
    "..."
  }
}
```

## 理解回答

这两个 API 的回答都包含 LLM 生成的文本，称为候选回答。如果您的模型提示成功接地到数据源，则回答会包含接地元数据，用于标识回答中源自数据的部分。但是，有多种原因可能会导致此元数据无法提供，并且提示回答不会接地。这些原因包括模型回答中的来源相关性低或信息不完整。

以下是输出数据的细分：

- **角色**：指示接地回答的发送者。由于回答始终包含接地的文本，因此角色始终为 `model`。
- **文本**：由 LLM 生成的有依据的回答。
- **接地元数据**：有关接地来源的信息，包含以下元素：

  - **接地块**：来自索引且支持回答的结果列表。
  - **接地支持**：回答中有关特定声明的信息，可用于显示引用：
  - **片段**：模型回答中由接地块证实的部分。
  - **接地块索引**：接地块列表中与相应声明对应的接地块的索引。
  - **置信度得分**：一个介于 0 到 1 之间的数字，表示声明在所提供的接地块集中的接地程度。不适用于 Gemini 2.5 及更高版本。

## 后续步骤

- 如需了解如何发送聊天提示请求，请参阅[多轮聊天](../capabilities/send-chat-prompts-gemini.md)。
- 如需了解 Responsible AI 最佳实践和 Agent Platform 的安全过滤器，请参阅[安全最佳实践](../responsible-ai.md)。
