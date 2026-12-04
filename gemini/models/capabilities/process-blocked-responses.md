---
title: "处理被屏蔽的回答"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses?hl=zh-cn
---

在与 Gemini Enterprise Agent Platform 上的 Gemini 互动时，您的请求（提示）或生成的回答可能会被内容过滤器屏蔽。本文档将指导您如何识别和处理这些被屏蔽的回答。

## 内容何时会被屏蔽？

内容过滤器屏蔽内容有以下两种情况：

- 输入提示被屏蔽。
- 模型回答被屏蔽。

下面几个部分介绍了如何处理每种情况。

### 输入提示被屏蔽

如果您的输入提示在发送到模型之前被内容过滤器屏蔽，则 API 响应会呈现以下特征：

- [`promptFeedback`](../../reference/rest/v1/GenerateContentResponse.md#PromptFeedback) 字段已填充。此字段包含有关提示被屏蔽的原因的信息。
- 未设置 [`candidates`](../../reference/rest/v1/GenerateContentResponse.md) 字段。

### 模型回答被屏蔽

如果模型生成了回答，但该回答被内容过滤器屏蔽，则 API 响应会呈现以下特征：

- 未设置 [`promptFeedback`](../../reference/rest/v1/GenerateContentResponse.md#PromptFeedback) 字段。
- [`candidates`](../../reference/rest/v1/GenerateContentResponse.md) 字段的设置具有以下特征：

  - 未设置 [`content`](../../reference/rest/v1/Content.md) 字段。
  - 系统会设置 [`finishReason`](../../reference/rest/v1/GenerateContentResponse.md#FinishReason) 字段，以指明停止生成回答的原因。

您可以通过检查 API 响应中的这些字段来确定内容被屏蔽的原因。

## 后续步骤

- 了解如何[配置内容过滤器](configure-safety-filters.md)。
