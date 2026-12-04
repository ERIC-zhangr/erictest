---
title: "Agent Platform 中的模型评估"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction?hl=zh-cn
---

> **注意**： Agent Platform 为预测性 AI 和生成式 AI 模型提供模型评估指标。本页面简要介绍了适用于预测性 AI 模型的评估服务。如需评估生成式 AI 模型，请参阅 [生成式 AI 评估服务 概览](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview?hl=zh-cn)。

借助推理 AI 评估服务，您可以评估模型在具体应用场景中的性能。您也可以将评估视为一种用来实现对模型性能的可观测性的方法。Agent Platform 提供的模型评估可以多种方式应用于典型的机器学习工作流：

- 您可以在训练模型后，先查看模型评估指标，然后再部署模型。比较多个模型的评估指标，有助于您决定要部署哪个模型。
- 您还可以在将模型部署到生产环境后，定期使用新的传入数据评估模型。如果评估指标指示模型性能下降，您需考虑重新训练模型。此过程称为“持续评估”。

如何解读和使用这些指标取决于您的业务需求和模型训练所要解决的问题。例如，假正例的容忍度可能低于假负例，反之亦然。这些问题决定您在迭代模型时应关注的指标。

预测性 AI 模型评估服务提供的一些关键指标包括：

- [精度](https://developers.google.com/machine-learning/glossary?hl=zh-cn#precision)
- [召回率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#recall)
- [AuPRC](https://developers.google.com/machine-learning/glossary?hl=zh-cn#pr-auc-area-under-the-pr-curve)
- [混淆矩阵](https://developers.google.com/machine-learning/glossary?hl=zh-cn#confusion-matrix)

> **注意**： 本页面介绍的模型评估服务与
> 在[AutoML 训练](../training-overview.md#automl)期间自动生成的评估指标是彼此独立的。

## 特性

如需使用 Agent Platform 评估模型，您需要经过训练的模型、批量推理输出和标准答案数据集。以下是使用 Agent Platform 的典型模型评估工作流：

1. 训练模型。您可以通过 AutoML 或自定义训练在 Gemini Enterprise Agent Platform 中执行此操作。
2. 对模型运行批量推理作业以生成推理结果。
3. 准备“标准答案”数据，即由人工确定的“正确标记”数据。标准答案通常是您在模型训练过程中使用的测试数据集。
4. 在模型上运行评估作业，以对批量推理结果与标准答案数据相对比获得的准确率进行评估。
5. 分析评估作业生成的指标。
6. 迭代模型，看看是否可以提高模型的准确率。您可以针对多个模型或模型版本运行多个评估作业，并比较这些作业的结果。

您可以通过多种方式在 Agent Platform 中运行模型评估：

- 通过
  Google Cloud 控制台中的 Gemini Enterprise Agent Platform Model Registry 创建评估。
- 将 Agent Platform 的模型评估用作 Gemini Enterprise Agent Platform Pipelines 的
  [流水线组件](../pipelines/model-evaluation-component.md)。您可以创建流水线运行和模板，以便在自动 MLOps 工作流中包含模型评估。

  您可以单独运行[模型评估组件](../pipelines/model-evaluation-component.md#without-batch)，或者使用
  其他流水线组件（如[批量推理 组件](../pipelines/batchprediction-component.md)）。

Agent Platform 支持对以下模型类型进行评估：

### 映像

### 分类

您可以从以下 Cloud Storage 位置查看和下载架构文件：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation?hl=zh-cn)

- **AuPRC**：[精确率/召回率 (PR) 曲线下的面积](https://developers.google.com/machine-learning/glossary?hl=zh-cn#pr-auc-area-under-the-pr-curve)，亦称为平均精度。此值的范围在 0 到 1 之间，值越大表示模型质量越高。
- **对数损失函数**：模型推理结果与目标值之间的交叉熵。此值的范围在零到无穷大之间，值越小表示模型质量越高。
- **置信度阈值**：用于确定要返回的推理结果的置信度得分。模型会返回不低于此值的推理结果。如果提高置信度阈值，精确率会相应地提高，但召回率会降低。
  Agent Platform 以不同的阈值返回置信度指标
  以显示阈值如何影响
  [精确率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#precision)
  和
  [召回率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#recall)。
- **召回率**：对于有关此类别的推理，模型
  正确预测出此类别的推理结果所占的比例。也称为*真正例率*。
- **精确率**：在模型生成的分类推理中，正确推理结果所占的比例。
- **混淆矩阵**：[混淆矩阵](https://developers.google.com/machine-learning/glossary?hl=zh-cn#confusion-matrix)显示模型正确预测结果的频率。如果预测结果不正确，矩阵会改为显示模型预测的内容。混淆矩阵可帮助您了解模型“混淆”两个结果的出现位置。

### 表格

### 分类

您可以从以下 Cloud Storage 位置查看和下载架构文件：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation?hl=zh-cn)

- **AuPRC**：[精确率/召回率 (PR) 曲线下的面积](https://developers.google.com/machine-learning/glossary?hl=zh-cn#pr-auc-area-under-the-pr-curve)，亦称为平均精度。此值的范围在 0 到 1 之间，值越大表示模型质量越高。
- **AuROC**：[接收者操作特征曲线下的面积](https://developers.google.com/machine-learning/glossary?hl=zh-cn#auc-area-under-the-roc-curve)。此值的范围在 0 到 1 之间，值越大表示模型质量越高。
- **对数损失函数**：模型推理结果与目标值之间的交叉熵。此值的范围在零到无穷大之间，值越小表示模型质量越高。
- **置信度阈值**：用于确定要返回的推理结果的置信度得分。模型会返回不低于此值的推理结果。如果提高置信度阈值，精确率会相应地提高，但召回率会降低。
  Agent Platform 以不同的阈值返回置信度指标
  以显示阈值如何影响
  [精确率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#precision)
  和
  [召回率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#recall)。
- **召回率**：对于有关此类别的推理，模型
  正确预测出此类别的推理结果所占的比例。也称为*真正例率*。
- **Top-1 召回率**：指针对每个样本，仅考虑那个具有最高推理得分且该得分不低于置信度阈值的标签时，所计算出的召回率（真正例率）。
- **精确率**：在
  模型
  生成的分类推理中，正确推理结果所占的比例。
- **Top-1 精确率**：指针对每个样本，仅考虑那个具有最高推理得分且该得分不低于置信度阈值的标签时，所计算出的精确率。
- **F1 得分**：精确率和召回率的调和平均数。F1 是一个很实用的指标，当您希望在精确率和召回率之间取得平衡，而类别分布又不均匀时，该指标会非常有帮助。
- **F1 得分为 1**：召回率为 1 且精确率为 1 时的调和平均数。
- **混淆矩阵**：[混淆矩阵](https://developers.google.com/machine-learning/glossary?hl=zh-cn#confusion-matrix)显示模型正确预测结果的频率。如果预测结果不正确，矩阵会改为显示模型预测的内容。混淆矩阵可帮助您了解模型“混淆”两个结果的出现位置。
- **真负例计数**：模型正确预测负类别的次数。
- **真正例计数**：模型正确预测正类别的次数。
- **假负例计数**：模型错误预测负类别的次数。
- **假正例计数**：模型错误预测正类别的次数。
- **假正例率**：不正确预测结果占所有预测结果的比例。
- **Top-1 假正例率**：指针对每个样本，仅考虑那个具有最高推理得分且该得分不低于置信度阈值的标签时，所计算出的假正例率。
- **模型特征归因**：

  Agent Platform 显示每个特征对模型的影响程度。这些值是以每个特征的百分比形式提供的：百分比越高，特征对模型训练的影响就越大。应查看此信息，以确保所有最重要的特征对您的数据和业务问题都有所帮助。

### 回归

您可以从以下 Cloud Storage 位置查看和下载架构文件：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation?hl=zh-cn)

- **MAE**：平均绝对误差 (MAE) 指的是目标值与预测值之间的平均绝对差。此指标的范围在零到无穷大之间；值越小表示模型质量越高。
- **RMSE**：均方根误差是目标值与预测值之间的平均平方差的平方根。RMSE 对离群值比 MAE 更敏感，因此如果您担心大的误差，那么 RMSE 可能是一个更有用的评估指标。
  与 MAE 类似，值越小表示模型质量越高（0 表示完美的预测模型）。
- **RMSLE**：均方根对数误差指标与 RMSE 类似，不同的是它使用预测值和实际值加 1 的自然对数。RMSLE 对低估的推理结果的罚分比对高估的推理结果的罚分更重。如果您不希望对较大推理值的误差罚分比对较小推理值的更重，则该指标也是一个很好的选择。此指标的范围在零到无穷大之间；值越小表示模型质量越高。只有当所有标签值和预测值均为非负值时，才会返回 RMSLE 评估指标。
- **r^2**：r 平方 (r^2) 是标签值与预测值之间的皮尔逊相关系数的平方，该指标的范围介于 0 到 1 之间。值越大，表示越接近回归线。
- **MAPE**：平均绝对百分比误差 (MAPE) 指的是标签与预测值之间的平均绝对百分比差。该指标的范围介于 0 到无穷大之间；值越低表示模型质量越高。
  如果目标列包含任何为 0 的值，则 MAPE 不会显示。在这种情况下，MAPE 未经定义。
- **模型特征归因**：

  Agent Platform 显示每个特征对模型的影响程度。这些值是以每个特征的百分比形式提供的：百分比越高，特征对模型训练的影响就越大。应查看此信息，以确保所有最重要的特征对您的数据和业务问题都有所帮助。

### 预测

您可以从以下 Cloud Storage 位置查看和下载架构文件：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation?hl=zh-cn)

- **MAE**：平均绝对误差 (MAE) 指的是目标值与预测值之间的平均绝对差。此指标的范围在零到无穷大之间；值越小表示模型质量越高。
- **RMSE**：均方根误差是目标值与预测值之间的平均平方差的平方根。RMSE 对离群值比 MAE 更敏感，因此如果您担心大的误差，那么 RMSE 可能是一个更有用的评估指标。
  与 MAE 类似，值越小表示模型质量越高（0 表示完美的预测模型）。
- **RMSLE**：均方根对数误差指标与 RMSE 类似，不同的是它使用预测值和实际值加 1 的自然对数。RMSLE 对低估的推理结果的罚分比对高估的推理结果的罚分更重。如果您不希望对较大推理值的误差罚分比对较小推理值的更重，则该指标也是一个很好的选择。此指标的范围在零到无穷大之间；值越小表示模型质量越高。只有当所有标签值和预测值均为非负值时，才会返回 RMSLE 评估指标。
- **r^2**：r 平方 (r^2) 是标签值与预测值之间的皮尔逊相关系数的平方，该指标的范围介于 0 到 1 之间。值越大，表示越接近回归线。
- **MAPE**：平均绝对百分比误差 (MAPE) 指的是标签与预测值之间的平均绝对百分比差。该指标的范围介于 0 到无穷大之间；值越低表示模型质量越高。
  如果目标列包含任何为 0 的值，则 MAPE 不会显示。在这种情况下，MAPE 未经定义。
- **WAPE**：加权绝对百分比误差 (WAPE) 指的是模型预测的值与观察到的值之间的总体差值。与 RMSE 相比，WAPE 更侧重于总体差异而非单个差异，而这些差异在很大程度上受较低或间歇性值的影响。值越小表示模型质量越高。
- **RMSPE**：均方根误差百分比 (RMPSE) 将 RMSE 显示为实际值的百分比，而不是绝对值。值越小表示模型质量越高。
- **分位数**：百分比分位数，表示观察到的值将低于预测值的概率。例如，在 0.5 分位数处，观察到的值预计低于预测值的概率为 50%。
- **观察到的分位数**：对于给定分位数，显示小于预测值的真实值的百分比。
- **弹力 Pinball 损失**：特定分位数的弹力 Pinball 损失。值越低，表示给定分位数处模型的质量越高。

## 笔记本教程

### AutoML：表格

> 如需了解详情，
> 请在您选择的环境中运行以下笔记本：
>
>
>
> - “：评估 AutoML 表格分类模型的批量预测结果”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_classification_model_evaluation.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)
> - “ 流水线：评估 AutoML 表格回归模型的批量预测结果”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_regression_model_evaluation.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)

### 自定义训练：表格

> 如需了解详情，
> 请在您选择的环境中运行以下笔记本：
>
>
>
> - “ 流水线：评估自定义表格分类模型的 BatchPrediction 结果”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_classification_model_evaluation.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)
> - “ 流水线：评估自定义表格回归模型的批量预测结果”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_regression_model_evaluation.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)

### Gemini Enterprise Agent Platform Model Registry

> 如需了解详情，
> 运行“使用入门：将自定义模型评估导入 ”笔记本，请在以下任一环境中运行：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/get_started_with_custom_model_evaluation_import.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fget_started_with_custom_model_evaluation_import.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fget_started_with_custom_model_evaluation_import.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/get_started_with_custom_model_evaluation_import.ipynb)

## 后续步骤

- 了解如何[使用 Agent Platform 执行模型评估](using-model-evaluation.md)。
