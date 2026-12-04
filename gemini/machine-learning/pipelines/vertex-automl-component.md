---
title: "Gemini Enterprise Agent Platform AutoML 组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/vertex-automl-component?hl=zh-cn
---

AutoML `TrainingPipeline` 资源会编排与训练 AutoML 模型关联的任务。此资源始终执行训练任务，并且还可以从 Gemini Enterprise Agent Platform (`Dataset`) 导出数据（后者成为训练输入），将模型上传到 Gemini Enterprise Agent Platform 并评估模型。如需了解 Agent Platform 中的 AutoML 训练，请参阅 [AutoML 训练文档](../training-overview.md#automl)。如需了解与数据集相关的 Google Cloud 流水线组件，请参阅[数据集组件](dataset-component.md)。

Google Cloud SDK 包括以下与 AutoML 模型和工作流相关的操作函数：

**与 AutoML 预测相关的 Operator**

- [`ProphetTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/forecasting.html#v1.automl.forecasting.ProphetTrainerOp)

**与 AutoML 表格式模型相关的 Operator**

- [`CvTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.CvTrainerOp)
- [`EnsembleOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.EnsembleOp)
- [`FinalizerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.FinalizerOp)
- [`InfraValidatorOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.InfraValidatorOp)
- [`SplitMaterializedDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.SplitMaterializedDataOp)
- [`Stage1TunerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.Stage1TunerOp)
- [`StatsAndExampleGenOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.StatsAndExampleGenOp)
- [`TrainingConfiguratorAndValidatorOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.TrainingConfiguratorAndValidatorOp)
- [`TransformOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.TransformOp)

**与 AutoML `model` 资源创建相关的 Operator**

- [`AutoMLForecastingTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLForecastingTrainingJobRunOp)
- [`AutoMLImageTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLImageTrainingJobRunOp)
- [`AutoMLTabularTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTabularTrainingJobRunOp)
- [`AutoMLTextTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTextTrainingJobRunOp)

[详细了解如何训练和使用您自己的 AutoML 模型](../training-overview.md#automl)。

## API 参考文档

- 如需查看 AutoML 组件参考文档，请参阅[适用于 AutoML 组件的Google Cloud SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html)。
- 如需查看 Agent Platform API 参考文档，请参阅以下 API 参考文档页面：

  - [`Dataset` 资源](../../reference/rest/v1/projects.locations.datasets.md)
  - [`TrainingPipeline` 资源](../../reference/rest/v1/projects.locations.trainingPipelines.md)

## 教程

- [了解如何使用 Google Cloud 流水线组件借助 Gemini Enterprise Agent Platform AutoML 训练图片分类模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_images.ipynb)
- [了解如何使用 Google Cloud 流水线组件借助表格数据和 Gemini Enterprise Agent Platform AutoML 训练分类模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/automl_tabular_classification_beans.ipynb)
- [了解如何使用 Google Cloud 流水线组件借助表格数据和 Gemini Enterprise Agent Platform AutoML 训练线性回归模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_tabular.ipynb)
- [了解如何使用 Google Cloud 流水线组件借助 Gemini Enterprise Agent Platform AutoML 训练文本分类模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_text.ipynb)
- [了解如何使用 Google Cloud 流水线组件来上传和部署模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_model_train_upload_deploy.ipynb)

## 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

### 技术支持联系人

如果您有任何疑问，请联系 [kubeflow-pipelines-components@google.com](mailto:%20kubeflow-pipelines-components@google.com)。
