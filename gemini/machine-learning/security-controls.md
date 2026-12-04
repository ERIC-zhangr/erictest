---
title: "机器学习服务的安全控制措施"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/security-controls?hl=zh-cn
---

Gemini Enterprise Agent Platform 实施了 Google Cloud 安全控制措施，可帮助保护您的模型和训练数据。Gemini Enterprise Agent Platform 中的生成式 AI 功能不支持某些安全控制措施。下表列出了可用于 Gemini Enterprise Agent Platform 机器学习功能的安全控制措施。

|  | [数据驻留（静态）1](../index.md#drz1) | [客户管理的加密密钥 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek?hl=zh-cn) | [VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn) | [Access Transparency (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview?hl=zh-cn) |
| --- | --- | --- | --- | --- |
| Gemini Enterprise Agent Platform | ✔ | ✔ | ✔ | ✔ |
| RAG 引擎 |  |  | ✔ |  |
| Vector Search | ✔ |  | ✔ |  |

1Gemini Enterprise Agent Platform 上的 Vertex AI Feature Store 和 Vertex Data Labeling 不符合静态数据承诺。

如需详细了解数据驻留，请展开[一般服务条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#panel0-1)，然后阅读 **1. 数据位置**。

## 了解详情

- 详细了解[生成式 AI 安全控制](../models/security-controls.md)。
