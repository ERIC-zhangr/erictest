---
title: "模型版本和生命周期"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions?hl=zh-cn
---

本文档定义了与 Google Cloud Gemini Enterprise Agent Platform 上正式发布的 Gemini 和嵌入模型的生命周期阶段和重要日期相关的关键术语。此外，它还会为您提供模型的建议升级，并为您指明可用的迁移路径。

## 最新可用模型

下表列出了正式版 (GA) 模型及其弃用日期。虽然停用时间可能会延长，但不会提前到所列日期之前。

> **注意：**这些表格中不包含预览版模型。每个预览版模型的文档页面都会列出其版本 ID 和发布日期。如需详细了解可用的预览版模型，请参阅 [Google 模型](google-models.md)页面的“预览版”部分。

### 模型在发布后至少 12 个月内可用

下表列出了在首次发布后至少 12 个月内可用的模型：

### Gemini 模型

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`gemini-4-argon`](gemini/4-argon.md) | 2026 年 10 月 13 日 | 2027 年 10 月 13 日或之后 | |
| [`gemini-3.8-live`](gemini/3-8-live.md) | 2026 年 9 月 24 日 | 2027 年 9 月 25 日或之后 | |
| [`gemini-3.8-flash`](gemini/3-8-flash.md) | 2026 年 9 月 2 日 | 2027 年 9 月 2 日或之后 | |
| [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md) | 2026 年 7 月 21 日 | 2027 年 7 月 21 日或之后 | |
| [`gemini-3.5-flash`](gemini/3-5-flash.md) | 2026 年 5 月 19 日 | 2027 年 5 月 19 日或之后 | |
| [`gemini-3.1-flash-lite`](gemini/3-1-flash-lite.md) | 2026 年 5 月 7 日 | 2027 年 5 月 7 日或之后 | |
| [`gemini-2.5-pro`](gemini/2-5-pro.md) | 2025 年 6 月 17 日 | 2026 年 10 月 20 日 | [`gemini-3.8-flash`](gemini/3-8-flash.md) 或 [`gemini-3.5-flash`](gemini/3-5-flash.md) |
| [`gemini-2.5-flash`](gemini/2-5-flash.md) | 2025 年 6 月 17 日 | 2026 年 10 月 20 日 | [`gemini-3.8-flash`](gemini/3-8-flash.md) 或 [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md) |
| [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) | 2025 年 7 月 22 日 | 2026 年 10 月 20 日 | [`gemini-3.8-flash`](gemini/3-8-flash.md) 或 [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md) 或 [Gemma 4](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma4?hl=zh-cn) |
| [`gemini-live-2.5-flash-native-audio`](gemini/2-5-flash-live-api.md) | 2025 年 12 月 12 日 | 2026 年 12 月 13 日 | [`gemini-3.8-live`](gemini/3-8-live.md) |

### Gemini 图片模型

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`gemini-3.1-flash-lite-image`](gemini/3-1-flash-lite-image.md) | 2026 年 6 月 23 日 | 2027 年 6 月 28 日或之后 | |
| [`gemini-3-pro-image`](gemini/3-pro-image.md) | 2026 年 5 月 28 日 | 2027 年 5 月 28 日或之后 | |
| [`gemini-3.1-flash-image`](gemini/3-1-flash-image.md) | 2026 年 5 月 28 日 | 2027 年 5 月 28 日或之后 | |
| [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) | 2025 年 10 月 2 日 | 2027 年 3 月 15 日 | [`gemini-3.1-flash-lite-image`](gemini/3-1-flash-lite-image.md) |

### Gemini Omni 模型

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`gemini-omni-1.2-flash`](gemini/omni-1-2-flash.md) | 2026 年 11 月 5 日 | 2027 年 11 月 5 日或之后 | |

### Veo 模型

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`veo-3.1-generate-001`](veo/3-1-generate.md#3.1-generate-001) | 2025 年 11 月 17 日 | 2027 年 5 月 4 日或之后 | [`gemini-omni-1.2-flash`](gemini/omni-1-2-flash.md) |
| [`veo-3.1-fast-generate-001`](veo/3-1-generate.md#3.1-fast-generate-001) | 2025 年 11 月 17 日 | 2027 年 5 月 4 日或之后 | [`gemini-omni-1.2-flash`](gemini/omni-1-2-flash.md) |

### 嵌入模型

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`gemini-embedding-2`](gemini/embedding-2.md) | 2026 年 4 月 22 日 | | |
| [`gemini-embedding-001`](embeddings/get-text-embeddings.md) | 2025 年 5 月 20 日 | 不早于 2028 年 5 月 20 日 | |
| [`text-embedding-005`](embeddings/get-text-embeddings.md) | 2024 年 11 月 18 日 | 2027 年 4 月 1 日 | |
| [`text-embedding-004`](embeddings/get-text-embeddings.md) | 2024 年 5 月 14 日 | 2027 年 4 月 1 日 | |
| [`text-multilingual-embedding-002`](embeddings/get-text-embeddings.md) | 2024 年 5 月 14 日 | 2027 年 4 月 1 日 | |
| [`multimodalembedding@001`](embeddings/get-multimodal-embeddings.md) | 2024 年 2 月 12 日 | 2027 年 4 月 1 日 | |

### 可用期较短的模型

短期可用模型会保持活跃状态，直到发布替换模型并宣布弃用日期。当我们安排模型停用时，会在下表中发布一个固定日期，让您至少有 45 天的时间进行迁移。即使在发布替代模型后，模型仍会保持有效状态，直到我们宣布其弃用日期。

下表列出了可按较短期限购买的模型：

| 模型 ID | 发布日期 | 弃用日期 | 替换模型的 ID |
| --- | --- | --- | --- |
| [`gemini-4-neon`](gemini/4-neon.md) | 2026 年 11 月 18 日 | 未公布弃用日期 | |
| [`gemini-4-neon-cyber-permissive`](gemini/4-neon.md#cyber) | 2026 年 11 月 23 日 | 未公布弃用日期 | |
| [`gemini-4-hydrogen`](gemini/4-hydrogen.md) | 2026 年 11 月 12 日 | 未公布弃用日期 | |
| [`gemini-4-carbon`](gemini/4-carbon.md) | 2026 年 11 月 10 日 | 未公布弃用日期 | |
| [`gemini-4-carbon-cyber-permissive`](gemini/4-carbon.md#cyber) | 2026 年 11 月 10 日 | 未公布弃用日期 | |
| [`gemini-4-argon-cyber-permissive`](gemini/4-argon.md#cyber) | 2026 年 10 月 13 日 | 未公布弃用日期 | |
| [`gemini-3.8-flash-cyber`](gemini/3-8-flash-cyber.md) | 2026 年 9 月 16 日 | 未公布弃用日期 | |
| [`gemini-3.7-flash`](gemini/3-7-flash.md) | 2026 年 8 月 13 日 | 2027 年 1 月 28 日 | [`gemini-4-hydrogen`](gemini/4-hydrogen.md) |
| [`gemini-3.6-flash`](gemini/3-6-flash.md) | 2026 年 7 月 21 日 | 2027 年 1 月 28 日 | [`gemini-4-hydrogen`](gemini/4-hydrogen.md) |
| [`gemini-nano-banana-2.1`](gemini/nano-banana-2-1.md) | 2026 年 10 月 6 日 | 未公布弃用日期 | |

### 停用的模型

#### 下表列出了已弃用的模型（点击可展开）

| 模型 ID | 发布日期 | 弃用日期 | 推荐的升级 |
| --- | --- | --- | --- |
| `veo-3.0-generate-001` | 2025 年 7 月 29 日 | 2026 年 6 月 30 日 | [`veo-3.1-generate-001`](veo/3-1-generate.md#3.1-generate-001) |
| `veo-3.0-fast-generate-001` | 2025 年 7 月 29 日 | 2026 年 6 月 30 日 | [`veo-3.1-fast-generate-001`](veo/3-1-generate.md#3.1-fast-generate-001) |
| `veo-2.0-generate-001` | 2025 年 5 月 27 日 | 2026 年 6 月 30 日 | [`veo-3.1-generate-001`](veo/3-1-generate.md#3.1-generate-001) |
| `imagen-4.0-generate-001` | 2025 年 8 月 14 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagen-4.0-ultra-generate-001` | 2025 年 8 月 14 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagen-3.0-generate-002` | 2025 年 1 月 29 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagen-3.0-generate-001` | 2024 年 12 月 10 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagegeneration@006` | 2024 年 3 月 27 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagegeneration@005` | 2023 年 11 月 22 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagegeneration@004` |  | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagegeneration@003` |  | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `imagegeneration@002` | 2023 年 8 月 17 日 | 2026 年 6 月 30 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |
| `gemini-2.0-flash` | 2025 年 2 月 5 日 | 2026 年 6 月 1 日 | [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md) |
| `gemini-2.0-flash-lite` | 2025 年 2 月 25 日 | 2026 年 6 月 1 日 | [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md) |
| `gemini-1.5-pro-001` | 2024 年 5 月 24 日 | 2025 年 5 月 24 日 | [`gemini-2.5-flash`](gemini/2-5-flash.md) |
| `gemini-1.5-pro-002` | 2024 年 9 月 24 日 | 2025 年 9 月 24 日 | [`gemini-2.5-flash`](gemini/2-5-flash.md) |
| `gemini-1.5-flash-001` | 2024 年 5 月 24 日 | 2025 年 5 月 24 日 | [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) |
| `gemini-1.5-flash-002` | 2024 年 9 月 24 日 | 2025 年 9 月 24 日 | [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) |
| `textembedding-gecko@003*` | 2023 年 12 月 12 日 | 2025 年 5 月 24 日 | [`gemini-embedding-001`](embeddings/get-text-embeddings.md) |
| `textembedding-gecko-multilingual@001` | 2023 年 11 月 2 日 | 2025 年 5 月 24 日 | [`gemini-embedding-001`](embeddings/get-text-embeddings.md) |
| `gemini-1.0-pro-001` | 2024 年 2 月 15 日 | 2025 年 4 月 21 日 | [`gemini-2.5-flash`](gemini/2-5-flash.md) |
| `gemini-1.0-pro-002` | 2024 年 4 月 9 日 | 2025 年 4 月 21 日 | [`gemini-2.5-flash`](gemini/2-5-flash.md) |
| `gemini-1.0-pro-vision-001` | 2024 年 2 月 15 日 | 2025 年 4 月 21 日 | [`gemini-2.5-flash`](gemini/2-5-flash.md) |
| `text-bison` | 2023 年 5 月 | 2025 年 4 月 21 日 | [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) |
| `chat-bison` | 2023 年 5 月 | 2025 年 4 月 21 日 | [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) |
| `code-gecko` | 2023 年 5 月 | 2025 年 4 月 21 日 | [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md) |
| `textembedding-gecko@002` | 2023 年 11 月 2 日 | 2025 年 4 月 21 日 | [`gemini-embedding-001`](embeddings/get-text-embeddings.md) |
| `textembedding-gecko@001` | 2023 年 6 月 7 日 | 2025 年 4 月 21 日 | [`gemini-embedding-001`](embeddings/get-text-embeddings.md) |
| `imagetext` | 2023 年 6 月 7 日 | 2025 年 9 月 24 日 | [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md) |

## 迁移到最新的可用模型

如需了解如何迁移到最新的稳定版模型，请参阅[迁移到最新的 Gemini 模型](migrate.md)。本指南提供了一组迁移步骤，旨在最大限度地降低模型迁移中涉及的一些潜在风险，并帮助您以最佳方式使用新模型。

不过，如果您没有时间按照指南操作，而只是需要快速解决因模型达到弃用日期而导致的错误，请执行以下操作：

1. 更新您的应用，使其指向推荐的升级。
2. 测试所有关键任务功能，确保一切按预期运行。
3. 像往常一样部署更新。

## 后续步骤

        资源

### [部署和端点位置](../resources/locations.md)

了解 Agent Platform 中模型的部署和端点位置。
