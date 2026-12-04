---
title: "批量预测组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component?hl=zh-cn
---

> 如需了解详情，请在以下某个环境中运行“了解如何使用预构建的流水线组件训练自定义模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fcustom_model_training_and_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fcustom_model_training_and_batch_prediction.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)

借助 `BatchPredictionJob` 资源，您可以运行异步预测请求。直接从 `model` 资源请求批量预测。您无需将模型部署到 `endpoint`。对于支持批量预测和在线预测的数据类型，您可以使用批量预测。如果您不需要立即响应并且希望使用单个请求处理累积数据，这会非常有用。

如需进行批量预测，请为 Gemini Enterprise Agent Platform 指定输入源和输出位置以存储预测结果。输入和输出取决于使用的 `model` 类型。例如，AutoML 图片模型类型的批量预测需要输入 [JSON 行](https://jsonlines.org/)文件和存储输出的 Cloud Storage 存储桶的名称。如需详细了解批量预测，请参阅[获取批量预测](../predictions/get-batch-predictions.md)。

您可以使用 [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp) 组件通过 Gemini Enterprise Agent Platform Pipelines 访问此资源。

## API 参考文档

- 如需查看组件参考文档，请参阅[批量预测组件的Google Cloud SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html)。
- 如需了解 Agent Platform API 参考文档，请参阅 [`BatchPredictionJob` 资源](../../reference/rest/v1/projects.locations.batchPredictionJobs.md)页面。

## 教程

- [使用预构建的 Google Cloud 流水线组件进行自定义训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)

### 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

### 技术支持联系人

如果您有任何疑问，请联系 [kubeflow-pipelines-components@google.com](mailto:%20kubeflow-pipelines-components@google.com)。
