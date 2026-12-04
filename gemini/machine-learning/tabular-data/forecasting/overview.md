---
title: "使用 AutoML 进行预测"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview?hl=zh-cn
---

> 如需查看示例，了解如何创建、训练并使用 AutoML 时序预测模型进行批量预测，请在以下任一环境中运行“用于批量预测的 表格预测模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_forecasting_batch.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_forecasting_batch.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb)

**预测**模型可预测一系列值。例如，作为零售商，您可能希望预测未来 3 个月的产品每日需求，以便提前备妥适当数量的商品库存。

## 创建预测模型并进行推理的工作流

在 Agent Platform 中创建预测模型的过程如下：

| 步骤 | 说明 |
| --- | --- |
| 1. [准备用于预测模型的表格训练数据](prepare-data.md) | 准备用于预测模型训练的表格训练数据。 |
| 2. [创建用于训练预测模型的数据集](create-dataset.md) | 创建新数据集并将准备好的训练数据与该数据集关联。 |
| 3. [训练预测模型](train-model.md) | 使用数据集在 Gemini Enterprise Agent Platform 中训练预测模型。 |
| 4. [评估模型](evaluate-model.md) | 针对推理准确率评估新训练的预测模型。 |
| 5. [获取预测模型的推理结果](get-predictions.md) | 从预测模型请求批量推理。 |

使用 AutoML 进行预测时，不支持在线推理。如果您想要从预测模型请求在线推理，请使用[预测表格工作流](../tabular-workflows/forecasting.md)。
