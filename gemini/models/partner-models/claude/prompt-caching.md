---
title: "提示缓存"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching?hl=zh-cn
---

Anthropic Claude 模型提供提示缓存，以便在多个请求中重复使用同一内容时缩短延迟时间并降低费用。发送查询时，您可以缓存输入的所有内容或特定部分，以便后续查询可以使用之前请求中缓存的结果。这样可以避免额外的计算和网络费用。缓存是 Google Cloud 项目独有的，不能供其他项目使用。

如需详细了解如何设计提示结构，请参阅 Anthropic [提示缓存](https://platform.claude.com/en/docs/build-with-claude/prompt-caching)文档。

## 数据处理

Anthropic 显式提示缓存是 Anthropic Claude 模型的一项功能。这些 Anthropic 模型的 Gemini Enterprise Agent Platform 产品/服务按 [Anthropic 文档](https://platform.claude.com/en/docs/build-with-claude/prompt-caching)中所述的方式运行。

提示缓存是一项可选功能。Claude 会计算请求的哈希值（指纹）以用于缓存键。系统仅针对启用了缓存的请求计算这些哈希值。

虽然提示缓存是 Claude 模型实现的一项功能，但从数据处理角度来看，Google 将这些哈希值视为一种“用户元数据”。这些数据会根据[Google Cloud隐私权声明](https://cloud.google.com/terms/cloud-privacy-notice?hl=zh-cn)被视为客户“服务数据”，而不是根据[云端数据处理附录（客户）](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)被视为“客户数据”。特别是，针对“客户数据”的额外保护措施不适用于这些哈希值。Google 不会将这些哈希值用于任何其他用途。

如果您想完全停用此提示缓存功能，并使其在特定 Google Cloud 项目中不可用，可以通过联系[客户服务](https://console.cloud.google.com/support/createcase/v2?hl=zh-cn)并提供相关项目编号来提出此请求。为项目停用显式缓存后，系统会拒绝来自启用了提示缓存的项目的请求。

## 使用提示缓存

您可以使用 [Anthropic Claude SDK](https://pypi.org/project/anthropic/) 或 Gemini Enterprise Agent Platform REST API 向 Gemini Enterprise Agent Platform 端点发送请求。

如需了解详情，请参阅[提示缓存的运作方式](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#how-prompt-caching-works)。

如需查看其他示例，请参阅 Anthropic 文档中的[提示缓存示例](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#prompt-caching-examples)。

当后续请求包含与第一个请求相同的文本、图片和 `cache_control` 参数时，系统会自动进行缓存。所有请求还必须在同一代码块中包含 `cache_control` 参数。

默认情况下，缓存的生命周期或存活时间 (TTL) 为 5 分钟。您可以通过在 `cache_control` 对象中设置 `"ttl": "1h"` 将 TTL 延长至一小时。每次访问缓存的内容时，系统都会刷新缓存生命周期。如需了解详情，请参阅[1 小时缓存时长](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#1-hour-cache-duration)。

以下模型不支持 1 小时的 TTL：Google Cloud 上的 Claude 3.7 Sonnet、Google Cloud 上的 Claude 3.5 Sonnet v2、Google Cloud 上的 Claude 3.5 Sonnet 和 Google Cloud 上的 Claude 3 Opus。

## 价格

提示缓存可能会影响结算费用。请注意：

- 生命周期为 5 分钟的缓存写入 token 费用比基础输入 Token 高 25%。
- 生命周期为 1 小时的缓存写入 token 的费用比基础输入 token 高 100%。
- 缓存读取 token 的费用比基础输入 token 低 90%。
- 常规输入和输出 token 按标准费率计费。

如需了解详情，请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn#anthropics-claude-models)页面。
