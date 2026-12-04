---
title: "Anthropic Claude 模型的配额"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas?hl=zh-cn
---

本页面介绍了 Gemini Enterprise Agent Platform 如何管理 Anthropic Claude 模型的配额。

## 概览

Agent Platform 上的 Anthropic Claude 模型使用以下配额系统之一：

- **[共享沿袭配额](../../../index.md#shared-lineage-quotas)**（2026 年 5 月 26 日之后发布的模型的全局和多区域端点）：

  - **Claude Fable 5 及更高版本**（`anthropic-claude-fable`，以及适用于快速模式的 `anthropic-claude-fable-fast`）
  - **Claude Opus 4.8 及更高版本** (`anthropic-claude-opus`)
  - **Claude Sonnet 5 及更高版本** (`anthropic-claude-sonnet`)
  - **Claude Haiku 5.5 及更高版本** (`anthropic-claude-haiku`)

- **[每个模型的配额](../../../index.md#per-model-quotas)**（2026 年 5 月 26 日之前发布的模型以及任何直接区域端点）：

  - **Claude Opus 4.7、4.6 和 4.5**：`claude-opus-4-7`、`claude-opus-4-6`、`claude-opus-4-5`
  - **Claude Sonnet 4.6**：`claude-sonnet-4-6`
  - **Claude Haiku 4.5**：`claude-haiku-4-5`

## 共享沿袭配额

2026 年 5 月 26 日之后发布的 Anthropic Claude 模型的全球和多区域端点使用共享模型系列配额。给定位置的**模型沿袭中的所有模型版本**共享一个配额限制。

例如，如果您通过全球端点在 Google Cloud 上调用 Anthropic 的 Claude Opus 4.8，则无论您调用的是哪个特定 Opus 版本，所有请求、输入词元和输出词元都会计入全球端点的同一 `anthropic-claude-opus` 配额存储桶。

全球端点和每个多区域端点的配额是独立的存储桶。全球端点上的用量不会消耗多区域端点上的配额，同样，多区域端点上的用量也不会消耗全球端点上的配额。

以下部分介绍了共享沿袭配额如何适用于全球端点和多区域端点。

### 全球端点

下表介绍了全局端点的指标：

| 指标 | 配额维度 |
| --- | --- |
| `global_online_prediction_requests_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `global_online_prediction_input_tokens_per_minute_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `global_online_prediction_output_tokens_per_minute_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |

### 多区域端点

下表介绍了多区域端点（例如 `us` 和 `eu`）的指标：

| 指标 | 配额维度 |
| --- | --- |
| `LOCATION_multi_region_online_prediction_requests_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `LOCATION_multi_region_online_prediction_input_tokens_per_minute_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `LOCATION_multi_region_online_prediction_output_tokens_per_minute_per_base_model` | `base_model`： - `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |

## 对应用的影响

- **添加新版谱系无需申请新的配额。**
  当模型沿袭的新版本（例如未来的 Sonnet 版本）在公共端点上发布时，它会共享现有的模型沿袭配额存储桶。您无需单独申请增加配额即可使用新版本。
- **混合版本会消耗相同的配额存储桶。**在同一模型谱系的多个版本之间分配的流量会从一个共享配额中提取。在沿袭级别（而非版本级别）规划容量。
- **快速模式使用单独的配额存储桶。**在全局和多区域端点上，对共享谱系模型发出的 `"speed": "fast"` 请求会从专用 `*-fast` 配额存储桶（例如 `anthropic-claude-fable-fast`）中提取。此存储桶与标准速度谱系配额隔离；请参阅[快速模式配额](fast-mode.md#quotas)。

## 查看和管理配额

如需查看当前的用量限额或申请提高配额，请前往Google Cloud 控制台中的[配额和系统限制](https://console.cloud.google.com/iam-admin/quotas?hl=zh-cn)页面。

如需过滤配额，请使用 `base_model` 的**模型沿袭**值，例如 `anthropic-claude-opus`。

## 模型级配额

2026 年 5 月 26 日之前发布的 Anthropic Claude 模型具有基于所用端点类型（区域、多区域或全球）的配额。配额在每分钟查询次数 (QPM) 和每分钟词元数 (TPM) 中指定。TPM 包括输入和输出词元。

为了保持整体服务性能和可接受的使用情况，配额上限可能会因账号而异，并且在某些情况下，访问可能会受到限制。在 Google Cloud 控制台的[配额和系统限制](https://console.cloud.google.com/quotas?hl=zh-cn)页面上查看项目的配额。您还必须拥有以下可用配额：

- **每分钟查询次数 (QPM)：**

  - 对于区域级端点：`online_prediction_requests_per_base_model`
  - 对于全球端点：`global_online_prediction_requests_per_base_model`
  - 对于美国多区域端点：
    `us_multi_region_online_prediction_requests_per_base_model`
  - 对于欧盟多区域端点：
    `eu_multi_region_online_prediction_requests_per_base_model`

- **每分钟 token 数 (TPM)：**

  如需查看哪些模型会单独统计输入和输出 token，请参阅[按模型和区域列出的配额](../../../index.md#quotas)。

  - 某些模型会同时统计输入和输出 token：

    - 区域级：`online_prediction_tokens_per_minute_per_base_model`
    - 全球：`global_online_prediction_tokens_per_minute_per_base_model`

  - 其他模型则分别统计输入和输出 token：

    - **输入 TPM：**

      - 区域：
        `online_prediction_input_tokens_per_minute_per_base_model`
      - 全球：
        `global_online_prediction_input_tokens_per_minute_per_base_model`
      - 美国多区域：
        `us_multi_region_online_prediction_input_tokens_per_minute_per_base_model`
      - 欧盟多区域：
        `eu_multi_region_online_prediction_input_tokens_per_minute_per_base_model`

    - **输出 TPM：**

      - 区域：
        `online_prediction_output_tokens_per_minute_per_base_model`
      - 全球：
        `global_online_prediction_output_tokens_per_minute_per_base_model`
      - 美国多区域：
        `us_multi_region_online_prediction_output_tokens_per_minute_per_base_model`
      - 欧盟多区域：
        `eu_multi_region_online_prediction_output_tokens_per_minute_per_base_model`

### 输入令牌

> **注意：**由于 Anthropic 的 Claude 模型采用复杂的 token 估算和退款系统，因此 Google Cloud 控制台[Quota](https://console.cloud.google.com/quotas?hl=zh-cn)页面上报告的 token 用量可能不准确。如需获取准确的 token 用量和结算信息，请使用以下方法之一：
>
>
> - [token 计数 API](count-tokens.md)。
> - [Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn) 中 Agent Platform 的 `token_count` 指标。

以下列表定义了可计入输入 TPM 配额的输入token。每个模型统计的输入 token 可能有所不同。如需查看模型会计数的输入 token，请参阅[按模型和区域列出的配额](../../../index.md#quotas)。

- **输入 token** 包括所有输入 token，包括缓存读取和缓存写入 token。
- **未缓存的输入 token** 仅包含未从缓存中读取的输入 token（缓存读取 token）。
- **缓存写入令牌**包括用于创建或更新缓存的令牌。

### 按模型和区域列出的配额

下表显示了每个区域中每个模型的默认配额和支持的上下文长度。

> **重要提示**：如果对美国的区域级可用 API 发出请求，则所有可用 Anthropic 模型的机器学习 (ML) 处理都会在美国进行；如果对欧洲的区域级可用 API 发出请求，则上述处理会在欧盟进行。

| 型号 | 区域 | 配额 | 上下文长度 |
| --- | --- | --- | --- |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 | `us (US multi-region)` | - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,500 - 输入 TPM：25,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,500,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 | `us (US multi-region)` | - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） | 1,000,000 |  |
| `global (global endpoint)` | - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 | `us (US multi-region)` |  |  |
| `eu (Europe multi-region)` |  |  |  |
| `global endpoint` |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 | `us (US multi-region)` | - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,500 - 输入 TPM：25,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,500,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 | `us (US multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,000 - 输入 TPM：20,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,000,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 5 | `us (US multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,000 - 输入 TPM：20,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,000,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Fable 5 | `us (US multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,000 - 输入 TPM：20,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,000,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 | `us (US multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,000 - 输入 TPM：10,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,000,000 | 1,000,000 |  |
| `global endpoint` | - QPM：2,000 - 输入 TPM：20,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,000,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 | `us (US multi-region)` | - QPM：400 - 输入 TPM：4,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：400,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：400 - 输入 TPM：4,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：400,000 | 1,000,000 |  |
| `global endpoint` | - QPM：800 - 输入 TPM：8,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：800,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 | `us-east5` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 1,000,000 |
| `europe-west1` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 1,000,000 |  |
| `asia-southeast1` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 1,000,000 |  |
| `global endpoint` | - QPM：400 - 输入 TPM：4,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：400,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 | `us-east5` | - QPM：1500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000 |
| `europe-west1` | - QPM：1800 - 输入 TPM：1,800,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：180,000 | 1,000,000 |  |
| `asia-southeast1` | - QPM：1500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000 |  |
| `global endpoint` | - QPM：1500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5 | `us-east5` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 200,000 |
| `europe-west1` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 200,000 |  |
| `asia-southeast1` | - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：200,000 | 200,000 |  |
| `global endpoint` | - QPM：400 - 输入 TPM：4,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：400,000 | 200,000 |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5 | `us-east5` | - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000（Beta 版），200,000（正式版） |
| `europe-west1` | - QPM：1,800 - 输入 TPM：1,800,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：180,000 | 1,000,000（Beta 版），200,000（正式版） |  |
| `asia-southeast1` | - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000（Beta 版），200,000（正式版） |  |
| `global endpoint` | - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 1,000,000（Beta 版），200,000（正式版） |  |
| Google Cloud 上的 Claude 3.7 Sonnet | `us-east5` | - QPM: 55 - TPM：500,000（[未缓存](use-claude.md#input)的输入和输出） | 200,000 |
| `europe-west1` | - QPM: 40 - TPM：300,000（[未缓存](use-claude.md#input)的输入和输出） | 200,000 |  |
| `global endpoint` | - QPM: 35 - TPM：300,000（[未缓存](use-claude.md#input)的输入和输出） | 200,000 |  |
| Google Cloud 上的 Claude 3.5 Sonnet v2 | `us-east5` | - QPM: 90 - TPM：540,000（输入和输出） | 200,000 |
| `europe-west1` | - QPM: 55 - TPM：330,000（输入和输出） | 200,000 |  |
| `global endpoint` | - QPM: 25 - TPM：140,000（输入和输出） | 200,000 |  |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 | `us (US multi-region)` | - QPM：1,500 - 输入 TPM：15,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,500,000 | 1,000,000 |
| `eu (Europe multi-region)` | - QPM：1,500 - 输入 TPM：15,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,500,000 | 1,000,000 |  |
| `global endpoint` | - QPM：3,000 - 输入 TPM：30,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：3,000,000 | 1,000,000 |  |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 | `us-east5` | - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 | 200,000 |
| `europe-west1` | - QPM：1,800 - 输入 TPM：1,800,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：180,000 | 200,000 |  |
| `global endpoint` | - QPM：2,500 - 输入 TPM：2,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：250,000 | 200,000 |  |
| Google Cloud 上的 Claude 3.5 Haiku | `us-east5` | - QPM: 80 - TPM：350,000（输入和输出） | 200,000 |
| `europe-west1` | - QPM: 90 - TPM：400,000（输入和输出） | 200,000 |  |
| Google Cloud 上的 Claude 3.5 Sonnet | `us-east5` | - QPM: 80 - TPM：350,000（输入和输出） | 200,000 |
| `europe-west1` | - QPM: 130 - TPM：600,000（输入和输出） | 200,000 |  |
| `asia-southeast1` | - QPM: 35 - TPM：150,000（输入和输出） | 200,000 |  |
| Google Cloud 上的 Claude 3 Opus | `us-east5` | - QPM：20 - TPM：105,000（输入和输出） | 200,000 |
| Google Cloud 上的 Claude 3 Haiku | `us-east5` | - QPM: 245 - TPM：600,000（输入和输出） | 200,000 |
| `europe-west1` | - QPM: 75 - TPM：181,000（输入和输出） | 200,000 |  |
| `asia-southeast1` | - QPM: 70 - TPM：174,000（输入和输出） | 200,000 |  |

如果要增加 Agent Platform 的任何配额，您可以使用 Google Cloud 控制台申请增加配额。如需详细了解配额，请参阅 [Cloud 配额概览](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。
