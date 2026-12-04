---
title: "使用 ARIMA+ 进行预测"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview?hl=zh-cn
---

> 如需查看使用 ARIMA+ 训练模型的示例，
> 请在以下任一环境中运行“使用 Agent Platform 表格式工作流训练 BigQuery ML ARIMA_PLUS 模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/bqml_arima_plus.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftabular_workflows%2Fbqml_arima_plus.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftabular_workflows%2Fbqml_arima_plus.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/bqml_arima_plus.ipynb)

[BigQuery ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series?hl=zh-cn)
是一种单变量预测模型。[作为统计模型，其训练速度比基于神经网络的模型更快。](../forecasting/overview.md)如果您需要对模型训练进行多次快速迭代，或者需要以低成本的基准来衡量其他模型，我们建议您训练 BigQuery ML ARIMA_PLUS 模型。

与 [Prophet](../forecasting-prophet.md) 一样，BigQuery ML ARIMA_PLUS 会尝试将每个时序分解为趋势、季节和节假日，并使用这些模型的推理聚合来生成预测。但是，其中一个区别在于 BQML ARIMA+ 使用 ARIMA 对趋势组件进行建模，而 Prophet 尝试使用分段的逻辑或线性模型拟合曲线。

Google Cloud 提供用于训练 BigQuery ML ARIMA_PLUS 模型的流水线，以及用于从 BigQuery ML ARIMA_PLUS 模型获取批量推理的流水线。
两个流水线都是
[流水线组件](../../pipelines/introduction.md) (GCPC) 中的
[Google Cloud Gemini Enterprise Agent Platform Pipelines](../../pipelines/components-introduction.md) 实例。

## 后续步骤

- 详细了解 [BigQuery ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series?hl=zh-cn)。
- 了解[此工作流使用的服务账号](../tabular-workflows/service-accounts.md#arima)。
