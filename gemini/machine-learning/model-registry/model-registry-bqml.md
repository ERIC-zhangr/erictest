---
title: "BigQuery ML 和 Model Registry"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-registry-bqml?hl=zh-cn
---

[BigQuery ML](https://docs.cloud.google.com/bigquery/docs/bqml-introduction?hl=zh-cn) 是一项 Google Cloud
服务，可让您使用标准 SQL 查询在
BigQuery ML 中创建和执行机器学习模型。借助 Gemini
Enterprise Agent Platform，您可以在统一平台中使用预训练和自定义工具。在 Model Registry 中注册
BigQuery ML 模型后，您可以将它们与其他机器学习模型一起管理，以进行版本控制、评估和部署。

借助此集成，您可以选择要注册到 Model Registry 的 BigQuery ML 模型。注册 BigQuery ML 模型后，您可以将
BigQuery ML 模型部署到端点以进行在线推理。

如需了解如何将 BigQuery ML 模型与
Gemini Enterprise Agent Platform Model Registry 集成，请参阅
[在 Gemini Enterprise Agent Platform 中管理 BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex?hl=zh-cn)。

## 限制

- 您无法注册
  [远程模型](https://docs.cloud.google.com/bigquery/docs/bqml-introduction?hl=zh-cn#remote_models)。
- 以下模型可以在 Model Registry 中注册，但不能在 Agent Platform 中部署：

  - [导入的 XGBoost 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost?hl=zh-cn)
  - [`ARIMA_PLUS` 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series?hl=zh-cn)
  - [`ARIMA_PLUS_XREG` 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series?hl=zh-cn)
