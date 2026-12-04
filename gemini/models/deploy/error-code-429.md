---
title: "错误代码 429"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429?hl=zh-cn
---

如果您的请求数量超出分配用于处理请求的容量，则系统会返回错误代码 `429`。下表显示了每种类型的配额框架生成的错误消息：

| 配额框架 | 消息 |
| --- | --- |
| 随用随付 | `Resource exhausted, please try again later.` |
| 预配吞吐量 | `Too many requests. Exceeded the Provisioned Throughput.` |

使用预配吞吐量订阅时，您可以为特定的生成式 AI 模型预留一定量的吞吐量。如果您没有预配吞吐量订阅，并且应用没有可用的资源，则系统会返回错误代码 `429`。虽然您没有预留容量，但可以再次尝试提交请求。不过，该请求不会计入[服务等级协议 (SLA)](https://cloud.google.com/vertex-ai/generative-ai/sla?hl=zh-cn) 中所述的错误率。

对于已购买预配吞吐量的项目，Gemini Enterprise Agent Platform 会衡量项目的吞吐量，并预留所购买的吞吐量供项目实际使用。

对于标准预配吞吐量，如果您使用的吞吐量少于购买的吞吐量，则本可能以 `429` 返回的错误会以 `5XX` 返回，并计入 SLA 错误率。对于单可用区预配吞吐量，如果您使用的吞吐量少于购买的吞吐量，则与容量相关的 `429` 错误会被视为 `5XX`，但不会计入 SLA 错误率。当您超出购买的吞吐量时，额外的请求将按需处理，并按随用随付方式结算。

## 随用随付

在随用随付配额框架中，您可以通过以下方式来解决 `429` 错误：

- 尽可能使用[全球端点](../../resources/locations.md#global-endpoint)，而不是区域端点。
- 使用截断指数退避算法实现[重试策略](../retry-strategy.md)。
- 如果您的模型使用配额，您可以提交配额增加申请 (QIR)。如果您的模型使用[标准随用随付](../standard-paygo.md)，则平滑流量并减少较大峰值可能会有所帮助。
- 如果您的项目用量急剧增加，您可能会因加速限制而遇到 `429` 错误。为避免达到加速限制，请逐步增加流量并保持一致的使用模式。
- 订阅预配吞吐量，以实现更一致的服务等级。
  如需了解详情，请参阅[预配吞吐量](../provisioned-throughput.md)。
- 如需查看哪些秒数和哪些模型收到了 `429` 错误，请开启[推理请求元数据日志](../capabilities/inference-metadata-logging.md)并运行[错误率查询](../capabilities/inference-metadata-logging.md#query-errors)。

## 预配吞吐量

如需更正预配吞吐量产生的 429 错误，请执行以下操作：

- 使用[默认行为示例](../provisioned-throughput.md#default)，该示例不会在预测请求中设置标头。任何超额费用都会按需处理，并按随用随付方式结算。
- 增加预配吞吐量订阅中的 GSU 数量。
- 如需查看哪些秒数和哪些模型收到了 `429` 错误，请开启[推理请求元数据日志](../capabilities/inference-metadata-logging.md)并运行[错误率查询](../capabilities/inference-metadata-logging.md#query-errors)。如需查看哪些请求溢出，请运行[按分钟溢出查询](../capabilities/inference-metadata-logging.md#query-spillover)。

## 后续步骤

- 如需详细了解标准随用随付，请参阅[标准随用随付](../standard-paygo.md)。
- 如需详细了解预配吞吐量，请参阅[预配吞吐量](../provisioned-throughput.md)。
- 如需了解 Agent Platform 上生成式 AI 的配额和限制，请参阅[配额和系统限制](../quotas.md)。
- 如需详细了解 Google Cloud 配额和系统限制，请参阅 [Cloud 配额文档](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。
