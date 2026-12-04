---
title: "Agent Platform 中代理支持的地区"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations?hl=zh-cn
---

本页面列出了 Gemini Enterprise Agent Platform 中 Google 代理和代理基础设施功能支持的地理位置。

智能体基础架构功能支持的位置可为所选位置中的数据（包括智能体源代码、部署包、会话记录、记忆库条目和元数据）提供[静态数据驻留](data-residency.md#data-at-rest)。当智能体调用基础模型或生成式 AI 服务时，机器学习处理支持由为该模型配置的[位置和端点](locations.md)决定。

如需详细了解区域和可用区，请参阅[地理位置和区域](https://docs.cloud.google.com/docs/geography-and-regions?hl=zh-cn)。

下表列出的可用区、区域和多区域支持以下代理基础设施功能：

- [运行时](../build/runtime.md)
- [会话](../scale/sessions.md)
- [Agent Platform Memory Bank](../scale/memory-bank.md)
- [沙盒](../scale/sandbox.md)（[代码执行](../scale/sandbox/code-execution-overview.md)、[shell 执行](../scale/sandbox/shell-sandbox-quickstart.md)、[Agent Platform 计算机使用](../scale/sandbox/computer-use.md)和[自定义容器映像](../scale/sandbox/custom-containers.md)）
- [Agent Gateway](../scale/runtime/agent-gateway-runtime-deploy.md)

| 区域 | 位置 | 支持的版本 |
| --- | --- | --- |
| `us-east1` | 南卡罗来纳 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `us-east4` | 北弗吉尼亚 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `us-west1` | 俄勒冈 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `us-central1` | 爱荷华 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west1` | 比利时 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west2` | 伦敦 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west3` | 法兰克福 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west4` | 荷兰 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west6` | 苏黎世 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-west8` | 米兰 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `europe-southwest1` | 马德里 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-east1` | 台湾 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-east2†` | 香港 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-northeast1` | 东京 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-northeast3†` | 首尔 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-south1` | 孟买 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-southeast1` | 新加坡 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `asia-southeast2*†` | 雅加达 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `australia-southeast2*` | 墨尔本 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `me-west1` | 特拉维夫 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `northamerica-northeast1` | 蒙特利尔 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `northamerica-northeast2*` | 多伦多 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |
| `southamerica-east1` | 圣保罗 | `v1` 支持正式版功能。`v1beta1` 支持预览版功能。 |

* 此区域不支持记忆库。

† 此区域不支持 Agent Gateway。

## 多区域和全球端点

[Memory Bank](../scale/memory-bank.md)、[会话](../scale/sessions.md)、[运行时](../build/runtime.md)和[代码执行](../scale/sandbox/code-execution-overview.md)支持多区域端点。记忆库和会话也支持全球端点。对于全球请求，请将位置设置为 `global`。对于多区域请求，请将位置设置为 `us` 或 `eu`。

> **注意：**如果您的记忆库或会话配置为使用全球端点，则无法使用 CMEK。Cloud Key Management Service 要求加密密钥位于固定的地理数据驻留边界内。由于全球区域没有物理地理边界，因此无法加密本地化的区域级或多区域级资源。

> **注意：**如果您的运行时配置为使用多区域端点，则无法使用 CMEK。

### 支持的智能体

以下 Google 代理支持使用全球端点。

- [CodeMender](../agents/codemender.md)（预览版）
- [Gemini Deep Research 智能体](../agents/google/deep-research.md)（预览版）
