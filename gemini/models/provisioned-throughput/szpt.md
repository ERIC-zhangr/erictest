---
title: "单可用区预配吞吐量"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt?hl=zh-cn
---

> **重要提示：**单可用区预配吞吐量**不**属于[《Gemini Enterprise Agent Platform 服务等级协议》中的 Gemini 在线推理 API](https://cloud.google.com/vertex-ai/generative-ai/sla?hl=zh-cn) 的“每月延迟时间目标达成率”SLO 涵盖的服务。

借助单可用区预配吞吐量功能，您可以在仅有一个[可用区](https://docs.cloud.google.com/docs/geography-and-regions?hl=zh-cn)的特定区域预留吞吐量。此选项可为需要进行机器学习处理的应用场景中的 Gemini 模型提供可预测的性能。

如需查看支持预配吞吐量的模型列表，请参阅[支持的模型](supported-models.md)。如需按区域查看模型可用性，请参阅[部署和端点](../../resources/locations.md)。如需查看支持机器学习处理的区域及模型的列表，请参阅[机器学习处理](../../resources/data-residency.md#ml-processing-google-models)。

## 单可用区预配吞吐量功能的特性

本部分概述了单可用区预配吞吐量功能的主要特性：

- **价格及计量单位与标准预配吞吐量保持一致**：单可用区预配吞吐量使用与标准[预配吞吐量](purchase-provisioned-throughput.md)相同的吞吐量计量单位 ([GSU](measure-provisioned-throughput.md#gsu-burndown-rate))、[价格](../../generative-ai/pricing.md#provisioned-throughput)和条款。
- **单可用区预配吞吐量支持区域内机器学习处理**：所有请求都在购买区域内处理，包括超出所购买吞吐量金额部分的流量。此部分流量将使用相应区域中的缓冲容量，按[随用随付费率](../../generative-ai/pricing.md#provisioned-throughput)计费。
- **您可以控制超额流量**：您可以像使用标准预配吞吐量一样，用相同的标头[控制溢出流量](use-provisioned-throughput.md#use-rest-api)。
- **您可以监控订单**：您可以使用现有的[预配吞吐量监控](use-provisioned-throughput.md#monitor_provisioned_throughput)功能来监控单可用区预配吞吐量订单。

## 限制

单可用区预配吞吐量存在以下局限性：

- 单可用区预配吞吐量**不**属于[《Gemini Enterprise Agent Platform 服务等级协议》中的 Gemini 在线推理 API](https://cloud.google.com/vertex-ai/generative-ai/sla?hl=zh-cn) 的“每月延迟时间目标达成率”SLO 涵盖的服务。
- 单可用区预配吞吐量未与[微调](../tuning.md)功能相集成，也不支持该功能。
- 在没有机器学习处理的区域，单可用区预配吞吐量的延迟可能高于标准预配吞吐量或随用随付模式。

## 购买单可用区预配吞吐量

如需获得购买单可用区预配吞吐量方面的帮助，请[与您的 Google Cloud 客户代表联系](https://cloud.google.com/contact?hl=zh-cn)。

## 后续步骤

- [购买标准预配吞吐量](purchase-provisioned-throughput.md)。
