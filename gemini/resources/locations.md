---
title: "部署和端点"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations?hl=zh-cn
---

本页面列出了 Gemini Enterprise Agent Platform 上 Google 和合作伙伴模型以及生成式 AI 功能支持的地区。

如需查看 Google 代理和代理基础设施功能支持的位置，请参阅[代理支持的位置](agent-locations.md)。

Agent Platform 上的 Google 及合作伙伴模型以及生成式 AI 功能以特定[区域级端点](https://cloud.google.com/about/locations?hl=zh-cn)和全球端点的形式公开。全球端点覆盖全球，与单区域相比，可提供更高的可用性和可靠性。

> **重要提示**：端点不保证数据驻留或区域内机器学习处理。如需了解数据驻留，请参阅[数据驻留](data-residency.md)。

## 指定端点

对于标准区域端点（例如 `us-central`）和全球端点：

### Python

```
# google-cloud-aiplatform >= 1.79.0 is required
import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(project='GOOGLE_CLOUD_PROJECT', location='GOOGLE_CLOUD_LOCATION')
```

### Python

```
client = genai.Client(
    enterprise=True,
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)
```

### REST

```
GOOGLE_CLOUD_PROJECT="GOOGLE_CLOUD_PROJECT"
GOOGLE_CLOUD_LOCATION="GOOGLE_CLOUD_LOCATION"
MODEL_ID="MODEL_ID"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/${GOOGLE_CLOUD_LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Explain how AI works in a few words."
      }
    }
  }'
```

> **注意：**使用全球端点时，请使用 `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent`，而不是以 `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com` 为前缀的服务端点。

### 多区域端点

多区域端点可确保服务对客户数据的机器学习处理保持在特定管辖边界内，例如美国或欧盟。

下表列出了多区域端点的主机名：

| 多区域 | 位置 | 主机名 |
| --- | --- | --- |
| 美国 | `us` | `https://aiplatform.us.rep.googleapis.com` |
| 欧盟 | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

### Python

> **注意：**智能体开发套件 (ADK) 智能体会自动使用在使用 `vertexai.init()` 初始化环境时或通过创建 `vertexai.Client()` 指定的位置。

```
import vertexai
from google.adk.agents import Agent

# Set the multi-region location on the client
client = vertexai.Client(
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)

# The agent will use this configuration
agent = Agent(
    model="gemini-3.5-flash",
    name='my_agent'
)
```

### Python

```
from google import genai

# location must be set to 'us' or 'eu' for multi-region routing
client = genai.Client(
    enterprise=True,
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)
```

### REST

```
GOOGLE_CLOUD_PROJECT="GOOGLE_CLOUD_PROJECT"
MODEL_ID="gemini-3.5-flash"
GOOGLE_CLOUD_LOCATION="GOOGLE_CLOUD_LOCATION" # Must be 'us' or 'eu'
# Explicitly use the .rep. hostname for multi-region endpoints
API_ENDPOINT="https://aiplatform.${GOOGLE_CLOUD_LOCATION}.rep.googleapis.com"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "${API_ENDPOINT}/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/${GOOGLE_CLOUD_LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Explain how AI works in a few words"
      }
    }
  }'
```

#### 与多区域端点的专用连接

多区域端点不支持专用 Google 访问通道。如果您尝试使用专用 Google 访问通道连接到多区域端点，则可能会遇到连接性问题、SSL/TLS 握手错误或证书不匹配警告。

如需建立与多区域端点的专用连接，请使用 [Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn)，这是一种Google Cloud 网络功能，可让您从虚拟私有云 (VPC) 网络内部以私密方式访问 Google 代管式服务。根据组织的合规性、安全性和流量管理要求，您可以选择直接端点连接或负载均衡器架构：

- **Private Service Connect 端点**：通过将 VPC 网络中的内部 IP 地址映射到目标多区域端点，提供直接连接。如需了解配置说明，请参阅[通过端点访问区域级和多区域级 Google API](https://docs.cloud.google.com/vpc/docs/access-regional-google-apis-endpoints?hl=zh-cn)。
- **Private Service Connect 后端**：使用具有 Private Service Connect 网络端点组 (NEG) 的负载均衡器，以实现高级流量管理、自定义 TLS 证书或政策强制执行。如需了解配置说明，请参阅 [Private Service Connect 后端简介](https://docs.cloud.google.com/vpc/docs/private-service-connect-backends?hl=zh-cn#multiregional-google-apis)和[创建 Private Service Connect 后端](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends?hl=zh-cn#neg-multiregional-api)。

如需查看受支持位置和主机名的完整列表，请参阅[区域和多区域服务端点](https://docs.cloud.google.com/vpc/docs/regional-service-endpoints?hl=zh-cn)。

## 全球端点

为请求选择全球端点可以提高整体可用性，并减少资源耗尽 (429) 错误。如果您有机器学习处理要求，请勿使用全球端点，因为在发出请求时，您无法控制或知道自己的机器学习处理请求会发送到哪个区域。

### 支持的模型

如需查看哪些模型支持全球端点，请查看以下表格中的**全球**标签页：

- [Google 模型端点位置](../index.md#google-models)
- [Google Cloud 合作伙伴模型端点位置](../index.md#genai-partner-models)
- [Google Cloud 开放模型端点位置](../index.md#genai-open-models)

### 限制

使用全球端点时，以下功能不可用：

- 调优
- Anthropic 和 OpenMaaS 模型的批量预测
- 检索增强生成 (RAG) 语料库（支持 RAG 请求）

只有以下模型支持将全球端点与预配吞吐量搭配使用：

#### 点击即可查看使用预配吞吐量时全球端点支持的模型

| 模型 | 支持的最新模型版本 |
| --- | --- |
| [Gemini 4 Neon](../models/gemini/4-neon.md) | `gemini-4-neon` |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) | `gemini-4-neon-cyber-permissive` |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) | `gemini-4-hydrogen` |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) | `gemini-4-carbon` |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) | `gemini-4-carbon-cyber-permissive` |
| [Gemini 4 Argon](../models/gemini/4-argon.md) | `gemini-4-argon` |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) | `gemini-4-argon-cyber-permissive` |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) | `gemini-3.8-flash-cyber` |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) | `gemini-3.8-flash` |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) | `gemini-omni-1.2-flash` |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 | `gemini-omni-1.1-flash-preview` |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) | `gemini-3.7-flash` |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) | `gemini-3.6-flash` |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) | `gemini-3.5-flash-lite` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) | `gemini-3.1-flash-lite-image` |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) | `gemini-3-pro-image` |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) | `gemini-nano-banana-2.1` |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) | `gemini-3.1-flash-image` |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) | `gemini-3.5-flash` |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) | `gemini-3.1-flash-lite` |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 | `gemini-3.1-pro-preview` |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 | `gemini-3-flash-preview` |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) | `gemini-2.5-pro` |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) | `gemini-2.5-flash-image` |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) | `gemini-2.5-flash` |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) | `gemini-2.5-flash-lite` |

## Google 模型端点位置

Agent Platform 中的 Google 模型适用于以下端点：

### 全球

|  | 全球 (global) |
| --- | --- |
| Gemini 模型 |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |
| 嵌入模型 |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |
| Embeddings for Multimodal |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |

### 多区域

|  | 美国多区域 (us) | 欧盟多区域 (eu) |
| --- | --- | --- |
| Gemini 模型 |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |
| 嵌入模型 |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |
| Embeddings for Multimodal |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |

### 美国

|  | 俄勒冈 (us-west1) | 拉斯维加斯 (us-west4) | 爱荷华 (us-central1) | 南卡罗来纳 (us-east1) | 北弗吉尼亚 (us-east4) | 哥伦布 (us-east5) | 达拉斯 (us-south1) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 模型 |  |  |  |  |  |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |  |  |  |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |  |  |  |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |  |  |  |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |  |  |  |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |  |  |  |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |  |  |  |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |  |  |  |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |  |  |  |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |  |  |  |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |  |  |  |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |  |  |  |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |  |  |  |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |  |  |  |  |  |
| 嵌入模型 |  |  |  |  |  |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |  |  |  |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |  |  |  |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |  |  |  |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |  |  |  |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |  |  |  |  |  |
| Embeddings for Multimodal |  |  |  |  |  |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |  |  |  |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |  |  |  |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |  |  |  |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |  |  |  |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |  |  |  |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |  |  |  |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |  |  |  |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |  |  |  |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |  |  |  |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |  |  |  |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |  |  |  |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |  |  |  |  |  |

### 美洲

|  | 蒙特利尔 (northamerica-northeast1) | 圣保罗 (southamerica-east1) |
| --- | --- | --- |
| Gemini 模型 |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |
| 嵌入模型 |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |
| Embeddings for Multimodal |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |

### 欧洲

|  | 伦敦 (europe-west2) | 比利时 (europe-west1) | 荷兰 (europe-west4) | 苏黎世 (europe-west6) | 法兰克福 (europe-west3) | 芬兰 (europe-north1) | 华沙 (europe-central2) | 米兰 (europe-west8) | 马德里 (europe-southwest1) | 巴黎 (europe-west9) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 模型 |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |  |  |  |  |  |  |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |  |  |  |  |  |  |  |  |
| 嵌入模型 |  |  |  |  |  |  |  |  |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |  |  |  |  |  |  |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |  |  |  |  |  |  |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |  |  |  |  |  |  |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |  |  |  |  |  |  |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |  |  |  |  |  |  |  |  |
| Embeddings for Multimodal |  |  |  |  |  |  |  |  |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |  |  |  |  |  |  |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |  |  |  |  |  |  |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |  |  |  |  |  |  |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |  |  |  |  |  |  |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |  |  |  |  |  |  |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |  |  |  |  |  |  |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |  |  |  |  |  |  |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |  |  |  |  |  |  |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |  |  |  |  |  |  |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |  |  |  |  |  |  |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |  |  |  |  |  |  |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |  |  |  |  |  |  |  |  |

### 亚太地区

|  | 孟买 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台湾 (asia-east1) | 东京 (asia-northeast1) | 悉尼 (australia-southeast1) | 首尔 (asia-northeast3) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 模型 |  |  |  |  |  |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |  |  |  |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |  |  |  |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |  |  |  |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |  |  |  |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |  |  |  |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |  |  |  |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |  |  |  |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |  |  |  |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |  |  |  |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |  |  |  |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |  |  |  |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |  |  |  |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |  |  |  |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |  |  |  |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |  |  |  |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |  |  |  |  |  |
| 嵌入模型 |  |  |  |  |  |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |  |  |  |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |  |  |  |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |  |  |  |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |  |  |  |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |  |  |  |  |  |
| Embeddings for Multimodal |  |  |  |  |  |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |  |  |  |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |  |  |  |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |  |  |  |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |  |  |  |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |  |  |  |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |  |  |  |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |  |  |  |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |  |  |  |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |  |  |  |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |  |  |  |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |  |  |  |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |  |  |  |  |  |

### 中东

|  | 特拉维夫 (me-west1) | 多哈 (me-central1) | 达曼 (me-central2) |
| --- | --- | --- | --- |
| Gemini 模型 |  |  |  |
| [Gemini 4 Neon](../models/gemini/4-neon.md) `(gemini-4-neon)` |  |  |  |
| [Gemini 4 Neon for cyber](../models/gemini/4-neon.md#cyber) `(gemini-4-neon-cyber-permissive)` |  |  |  |
| [Gemini 4 Hydrogen](../models/gemini/4-hydrogen.md) `(gemini-4-hydrogen)` |  |  |  |
| [Gemini 4 Carbon](../models/gemini/4-carbon.md) `(gemini-4-carbon)` |  |  |  |
| [Gemini 4 Carbon for cyber](../models/gemini/4-carbon.md#cyber) `(gemini-4-carbon-cyber-permissive)` |  |  |  |
| [Gemini 4 Argon](../models/gemini/4-argon.md) `(gemini-4-argon)` |  |  |  |
| [Gemini 4 Argon Cyber Permissive](../models/gemini/4-argon.md#cyber) `(gemini-4-argon-cyber-permissive)` |  |  |  |
| [Gemini 3.8 Live](../models/gemini/3-8-live.md) `(gemini-3.8-live)` |  |  |  |
| [Gemini 3.8 Flash Cyber](../models/gemini/3-8-flash-cyber.md) `(gemini-3.8-flash-cyber)` |  |  |  |
| [Gemini 3.8 Flash](../models/gemini/3-8-flash.md) `(gemini-3.8-flash)` |  |  |  |
| [Gemini Omni 1.2 Flash](../models/gemini/omni-1-2-flash.md) `(gemini-omni-1.2-flash)` |  |  |  |
| [Gemini Omni 1.1 Flash](../models/gemini/omni-1-1-flash.md) 预览版 `(gemini-omni-1.1-flash-preview)` |  |  |  |
| [Gemini 3.7 Flash](../models/gemini/3-7-flash.md) `(gemini-3.7-flash)` |  |  |  |
| [Gemini 3.6 Flash](../models/gemini/3-6-flash.md) `(gemini-3.6-flash)` |  |  |  |
| [Gemini 3.5 Flash-Lite](../models/gemini/3-5-flash-lite.md) `(gemini-3.5-flash-lite)` |  |  |  |
| [Gemini Omni Flash](../models/gemini/omni-flash-preview.md) 预览版 `(gemini-omni-flash-preview)` |  |  |  |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../models/gemini/3-1-flash-lite-image.md) `(gemini-3.1-flash-lite-image)` |  |  |  |
| [Gemini 3 Pro Image](../models/gemini/3-pro-image.md) `(gemini-3-pro-image)` |  |  |  |
| [Gemini Nano Banana 2.1](../models/gemini/nano-banana-2-1.md) `(gemini-nano-banana-2.1)` |  |  |  |
| [Gemini 3.1 Flash Image](../models/gemini/3-1-flash-image.md) `(gemini-3.1-flash-image)` |  |  |  |
| [Gemini 3.5 Flash](../models/gemini/3-5-flash.md) `(gemini-3.5-flash)` |  |  |  |
| [Gemini 3.1 Flash-Lite](../models/gemini/3-1-flash-lite.md) `(gemini-3.1-flash-lite)` |  |  |  |
| [Gemini 3.1 Pro](../models/gemini/3-1-pro.md) 预览版 `(gemini-3.1-pro-preview)` |  |  |  |
| [Gemini 3 Flash](../models/gemini/3-flash.md) 预览版 `(gemini-3-flash-preview)` |  |  |  |
| [Gemini 2.5 Pro](../models/gemini/2-5-pro.md) `(gemini-2.5-pro)` |  |  |  |
| [Gemini 2.5 Flash 图片](../models/gemini/2-5-flash-image.md) `(gemini-2.5-flash-image)` |  |  |  |
| [Gemini 2.5 Flash](../models/gemini/2-5-flash.md) `(gemini-2.5-flash)` |  |  |  |
| [Gemini 2.5 Flash-Lite](../models/gemini/2-5-flash-lite.md) `(gemini-2.5-flash-lite)` |  |  |  |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../models/gemini/2-5-flash-live-api.md) `(gemini-live-2.5-flash-native-audio)` |  |  |  |
| [虚拟试穿](../models/vto/virtual-try-on-001.md) `(virtual-try-on-001)` |  |  |  |
| [Gemini 3.5 Transcribe](../models/gemini/3-5-transcribe.md) `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |  |  |  |
| [Gemini 3.5 Live Translate](../models/gemini/3-5-live-translate.md) 预览版 `(['gemini-3.5-live-translate-preview'])` |  |  |  |
| [Gemini 3.8 Flash TTS](../models/gemini/3-8-flash-tts.md) `(gemini-3.8-flash-tts)` |  |  |  |
| [Gemini 3.8 Flash-Lite TTS](../models/gemini/3-8-flash-lite-tts.md) `(gemini-3.8-flash-lite-tts)` |  |  |  |
| [Gemini Robotics ER 2](../models/gemini/robotics-er-2.md) 预览版 `(gemini-robotics-er-2-preview)` |  |  |  |
| 嵌入模型 |  |  |  |
| [Gemini Embedding 2](../models/gemini/embedding-2.md) `(gemini-embedding-2)` |  |  |  |
| [Gemini 嵌入](../models/embeddings/get-text-embeddings.md) `(gemini-embedding-001)` |  |  |  |
| [Embeddings for Text (005)](../models/embeddings/get-text-embeddings.md) `(text-embedding-005)` |  |  |  |
| [Embeddings for Text (004)](../models/embeddings/get-text-embeddings.md) `(text-embedding-004)` |  |  |  |
| [Embeddings for Text（多语言）](../models/embeddings/get-text-embeddings.md) `(text-multilingual-embedding-002)` |  |  |  |
| Embeddings for Multimodal |  |  |  |
| Gemini Enterprise Agent Platform 模型上的 Veo |  |  |  |
| [Veo 3.1 Generate](../models/veo/3-1-generate.md#3.1-generate-001) `(veo-3.1-generate-001)` |  |  |  |
| [Veo 3.1 Fast Generate](../models/veo/3-1-generate.md#3.1-fast-generate-001) `(veo-3.1-fast-generate-001)` |  |  |  |
| [Veo 3.1 Lite Generate](../models/veo/3-1-generate.md#3.1-lite-generate-001-preview) 预览版 `(veo-3.1-lite-generate-001)` |  |  |  |
| Speech-to-Text 和 Text-to-Speech 模型 |  |  |  |
| [Chirp 3：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3?hl=zh-cn) `(chirp_3)` |  |  |  |
| [Chirp 3：高清语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd?hl=zh-cn) |  |  |  |
| [Chirp 3：即时自定义语音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice?hl=zh-cn) |  |  |  |
| [Chirp 2：转写](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2?hl=zh-cn) `(chirp_2)` |  |  |  |
| Gemini 2.5 Pro TTS `(gemini-2.5-pro-tts)` |  |  |  |
| Gemini 2.5 Flash TTS `(gemini-2.5-flash-tts)` |  |  |  |
| Gemini 2.5 Flash Lite 预览版 TTS 预览版 `(gemini-2.5-flash-lite-preview-tts)` |  |  |  |

## Google Cloud 合作伙伴模型端点位置

Google 会从您指定的区域处理请求。对于部分模型，Google 还提供全球端点，以提高整体可用性并降低错误率。全球端点的配额可以独立于区域级端点而单独计算，并且不支持数据驻留要求。如需了解详情，请参阅[以 MaaS 形式提供的 Agent Platform 合作伙伴模型](../models/partner-models/use-partner-models.md)。

Agent Platform 的合作伙伴模型端点在以下区域提供：

### 全球

|  | 全球 (global) |
| --- | --- |
| Anthropic 模型 |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |
| Mistral 模型 |  |
| Mistral Medium 3 |  |
| Mistral OCR (25.05) |  |
| Mistral Small 3.1 (25.03) |  |
| Mistral Large (24.07) |  |
| Codestral 2 |  |
| Codestral (24.05) |  |
| Grok 模型 |  |
| Grok 4.7 |  |
| Grok 4.6 |  |
| Grok 4.20（推理） |  |
| Grok 4.20（非推理） |  |

### 多区域

|  | 美国多区域 (us) | 欧盟多区域 (eu) |
| --- | --- | --- |
| Anthropic 模型 |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |
| Mistral 模型 |  |  |
| Mistral Medium 3 |  |  |
| Mistral OCR (25.05) |  |  |
| Mistral Small 3.1 (25.03) |  |  |
| Mistral Large (24.07) |  |  |
| Codestral 2 |  |  |
| Codestral (24.05) |  |  |
| Grok 模型 |  |  |
| Grok 4.7 |  |  |
| Grok 4.6 |  |  |
| Grok 4.20（推理） |  |  |
| Grok 4.20（非推理） |  |  |

### 美国

|  | 俄勒冈 (us-west1) | 拉斯维加斯 (us-west4) | 爱荷华 (us-central1) | 南卡罗来纳 (us-east1) | 北弗吉尼亚 (us-east4) | 哥伦布 (us-east5) | 达拉斯 (us-south1) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Anthropic 模型 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |  |  |  |  |  |
| Mistral 模型 |  |  |  |  |  |  |  |
| Mistral Medium 3 |  |  |  |  |  |  |  |
| Mistral OCR (25.05) |  |  |  |  |  |  |  |
| Mistral Small 3.1 (25.03) |  |  |  |  |  |  |  |
| Mistral Large (24.07) |  |  |  |  |  |  |  |
| Codestral 2 |  |  |  |  |  |  |  |
| Codestral (24.05) |  |  |  |  |  |  |  |
| Grok 模型 |  |  |  |  |  |  |  |
| Grok 4.7 |  |  |  |  |  |  |  |
| Grok 4.6 |  |  |  |  |  |  |  |
| Grok 4.20（推理） |  |  |  |  |  |  |  |
| Grok 4.20（非推理） |  |  |  |  |  |  |  |

### 美洲

|  | 蒙特利尔 (northamerica-northeast1) | 圣保罗 (southamerica-east1) |
| --- | --- | --- |
| Anthropic 模型 |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |
| Mistral 模型 |  |  |
| Mistral Medium 3 |  |  |
| Mistral OCR (25.05) |  |  |
| Mistral Small 3.1 (25.03) |  |  |
| Mistral Large (24.07) |  |  |
| Codestral 2 |  |  |
| Codestral (24.05) |  |  |
| Grok 模型 |  |  |
| Grok 4.7 |  |  |
| Grok 4.6 |  |  |
| Grok 4.20（推理） |  |  |
| Grok 4.20（非推理） |  |  |

### 欧洲

|  | 伦敦 (europe-west2) | 比利时 (europe-west1) | 荷兰 (europe-west4) | 苏黎世 (europe-west6) | 法兰克福 (europe-west3) | 芬兰 (europe-north1) | 华沙 (europe-central2) | 米兰 (europe-west8) | 马德里 (europe-southwest1) | 巴黎 (europe-west9) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Anthropic 模型 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |  |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |  |  |  |  |  |  |  |  |
| Mistral 模型 |  |  |  |  |  |  |  |  |  |  |
| Mistral Medium 3 |  |  |  |  |  |  |  |  |  |  |
| Mistral OCR (25.05) |  |  |  |  |  |  |  |  |  |  |
| Mistral Small 3.1 (25.03) |  |  |  |  |  |  |  |  |  |  |
| Mistral Large (24.07) |  |  |  |  |  |  |  |  |  |  |
| Codestral 2 |  |  |  |  |  |  |  |  |  |  |
| Codestral (24.05) |  |  |  |  |  |  |  |  |  |  |
| Grok 模型 |  |  |  |  |  |  |  |  |  |  |
| Grok 4.7 |  |  |  |  |  |  |  |  |  |  |
| Grok 4.6 |  |  |  |  |  |  |  |  |  |  |
| Grok 4.20（推理） |  |  |  |  |  |  |  |  |  |  |
| Grok 4.20（非推理） |  |  |  |  |  |  |  |  |  |  |

### 亚太地区

|  | 孟买 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台湾 (asia-east1) | 东京 (asia-northeast1) | 悉尼 (australia-southeast1) | 首尔 (asia-northeast3) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Anthropic 模型 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |  |  |  |  |  |
| Mistral 模型 |  |  |  |  |  |  |  |
| Mistral Medium 3 |  |  |  |  |  |  |  |
| Mistral OCR (25.05) |  |  |  |  |  |  |  |
| Mistral Small 3.1 (25.03) |  |  |  |  |  |  |  |
| Mistral Large (24.07) |  |  |  |  |  |  |  |
| Codestral 2 |  |  |  |  |  |  |  |
| Codestral (24.05) |  |  |  |  |  |  |  |
| Grok 模型 |  |  |  |  |  |  |  |
| Grok 4.7 |  |  |  |  |  |  |  |
| Grok 4.6 |  |  |  |  |  |  |  |
| Grok 4.20（推理） |  |  |  |  |  |  |  |
| Grok 4.20（非推理） |  |  |  |  |  |  |  |

### 中东

|  | 特拉维夫 (me-west1) | 多哈 (me-central1) | 达曼 (me-central2) |
| --- | --- | --- | --- |
| Anthropic 模型 |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku |  |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |  |
| Mistral 模型 |  |  |  |
| Mistral Medium 3 |  |  |  |
| Mistral OCR (25.05) |  |  |  |
| Mistral Small 3.1 (25.03) |  |  |  |
| Mistral Large (24.07) |  |  |  |
| Codestral 2 |  |  |  |
| Codestral (24.05) |  |  |  |
| Grok 模型 |  |  |  |
| Grok 4.7 |  |  |  |
| Grok 4.6 |  |  |  |
| Grok 4.20（推理） |  |  |  |
| Grok 4.20（非推理） |  |  |  |

## Google Cloud 开放模型端点位置

Google 会从您指定的区域处理请求。对于部分模型，Google 还提供全球端点，以提高整体可用性并降低错误率。全球端点的配额可以独立于区域级端点而单独计算，并且不支持数据驻留要求。如需了解详情，请参阅[以 MaaS 形式提供的 Agent Platform 开放模型](../models/maas/use-open-models.md)。

Agent Platform 的开放模型端点在以下区域提供：

### 全球

|  | 全球 (global) |
| --- | --- |
| Deepseek 模型 |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |
| Google 模型 |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |
| ZAI.org 模型 |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |
| OpenAI 模型 |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |
| Llama 模型 |  |
| Llama 4 Maverick 17B-128E |  |
| Llama 4 Scout 17B-16E |  |

### 多区域

|  | 美国多区域 (us) | 欧盟多区域 (eu) |
| --- | --- | --- |
| Deepseek 模型 |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |
| Google 模型 |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |
| ZAI.org 模型 |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |
| OpenAI 模型 |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |
| Llama 模型 |  |  |
| Llama 4 Maverick 17B-128E |  |  |
| Llama 4 Scout 17B-16E |  |  |

### 美国

|  | 俄勒冈 (us-west1) | 拉斯维加斯 (us-west4) | 爱荷华 (us-central1) | 南卡罗来纳 (us-east1) | 北弗吉尼亚 (us-east4) | 哥伦布 (us-east5) | 达拉斯 (us-south1) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Deepseek 模型 |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |  |  |  |  |  |
| Google 模型 |  |  |  |  |  |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |  |  |  |  |  |
| ZAI.org 模型 |  |  |  |  |  |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |  |  |  |  |  |
| OpenAI 模型 |  |  |  |  |  |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |  |  |  |  |  |
| Llama 模型 |  |  |  |  |  |  |  |
| Llama 4 Maverick 17B-128E |  |  |  |  |  |  |  |
| Llama 4 Scout 17B-16E |  |  |  |  |  |  |  |

### 美洲

|  | 蒙特利尔 (northamerica-northeast1) | 圣保罗 (southamerica-east1) |
| --- | --- | --- |
| Deepseek 模型 |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |
| Google 模型 |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |
| ZAI.org 模型 |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |
| OpenAI 模型 |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |
| Llama 模型 |  |  |
| Llama 4 Maverick 17B-128E |  |  |
| Llama 4 Scout 17B-16E |  |  |

### 欧洲

|  | 伦敦 (europe-west2) | 比利时 (europe-west1) | 荷兰 (europe-west4) | 苏黎世 (europe-west6) | 法兰克福 (europe-west3) | 芬兰 (europe-north1) | 华沙 (europe-central2) | 米兰 (europe-west8) | 马德里 (europe-southwest1) | 巴黎 (europe-west9) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Deepseek 模型 |  |  |  |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |  |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |  |  |  |  |  |  |  |  |
| Google 模型 |  |  |  |  |  |  |  |  |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |  |  |  |  |  |  |  |  |
| ZAI.org 模型 |  |  |  |  |  |  |  |  |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |  |  |  |  |  |  |  |  |
| OpenAI 模型 |  |  |  |  |  |  |  |  |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |  |  |  |  |  |  |  |  |
| Llama 模型 |  |  |  |  |  |  |  |  |  |  |
| Llama 4 Maverick 17B-128E |  |  |  |  |  |  |  |  |  |  |
| Llama 4 Scout 17B-16E |  |  |  |  |  |  |  |  |  |  |

### 亚太地区

|  | 孟买 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台湾 (asia-east1) | 东京 (asia-northeast1) | 悉尼 (australia-southeast1) | 首尔 (asia-northeast3) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Deepseek 模型 |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |  |  |  |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |  |  |  |  |  |
| Google 模型 |  |  |  |  |  |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |  |  |  |  |  |
| ZAI.org 模型 |  |  |  |  |  |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |  |  |  |  |  |
| OpenAI 模型 |  |  |  |  |  |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |  |  |  |  |  |
| Llama 模型 |  |  |  |  |  |  |  |
| Llama 4 Maverick 17B-128E |  |  |  |  |  |  |  |
| Llama 4 Scout 17B-16E |  |  |  |  |  |  |  |

### 中东

|  | 特拉维夫 (me-west1) | 多哈 (me-central1) | 达曼 (me-central2) |
| --- | --- | --- | --- |
| Deepseek 模型 |  |  |  |
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-1017-maas)` |  |  |  |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn) 预览版 `(deepseek-v4.1-flash-maas)` |  |  |  |
| Google 模型 |  |  |  |
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn) 实验版 `(gemma-4-26b-a4b-it-maas)` |  |  |  |
| ZAI.org 模型 |  |  |  |
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn) 预览版 `(glm-5.2-maas)` |  |  |  |
| OpenAI 模型 |  |  |  |
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn) `(gpt-oss-120b-maas)` |  |  |  |
| Llama 模型 |  |  |  |
| Llama 4 Maverick 17B-128E |  |  |  |
| Llama 4 Scout 17B-16E |  |  |  |
