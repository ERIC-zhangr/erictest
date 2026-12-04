---
title: "BigQuery ML 组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/bigqueryml-component?hl=zh-cn
---

BigQuery ML 组件编排与 BigQuery ML 操作关联的任务。请参阅 [BigQuery ML 文档](https://docs.cloud.google.com/bigquery/docs/bqml-introduction?hl=zh-cn)。

## BigQuery ML 运算符

Google Cloud SDK 包含以下与 BigQuery ML 资源相关的操作函数：

- [`BigqueryCreateModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryCreateModelJobOp)
- [`BigqueryDetectAnomaliesModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryDetectAnomaliesModelJobOp)
- [`BigqueryDropModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryDropModelJobOp)
- [`BigqueryEvaluateModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryEvaluateModelJobOp)
- [`BigqueryExplainForecastModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExplainForecastModelJobOp)
- [`BigqueryExplainPredictModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExplainPredictModelJobOp)
- [`BigqueryExportModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExportModelJobOp)
- [`BigqueryForecastModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryForecastModelJobOp)
- [`BigqueryMLAdvancedWeightsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLAdvancedWeightsJobOp)
- [`BigqueryMLArimaCoefficientsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLArimaCoefficientsJobOp)
- [`BigqueryMLArimaEvaluateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLArimaEvaluateJobOp)
- [`BigqueryMLCentroidsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLCentroidsJobOp)
- [`BigqueryMLConfusionMatrixJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLConfusionMatrixJobOp)
- [`BigqueryMLFeatureImportanceJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLFeatureImportanceJobOp)
- [`BigqueryMLFeatureInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLFeatureInfoJobOp)
- [`BigqueryMLGlobalExplainJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLGlobalExplainJobOp)
- [`BigqueryMLPrincipalComponentInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLPrincipalComponentInfoJobOp)
- [`BigqueryMLPrincipalComponentsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLPrincipalComponentsJobOp)
- [`BigqueryMLRecommendJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLRecommendJobOp)
- [`BigqueryMLReconstructionLossJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLReconstructionLossJobOp)
- [`BigqueryMLRocCurveJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLRocCurveJobOp)
- [`BigqueryMLTrainingInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLTrainingInfoJobOp)
- [`BigqueryMLTrialInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLTrialInfoJobOp)
- [`BigqueryMLWeightsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLWeightsJobOp)
- [`BigqueryPredictModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryPredictModelJobOp)
- [`BigqueryQueryJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryQueryJobOp)

## API 参考文档

- 如需了解组件参考，请参阅 [BigQuery ML 组件的Google Cloud SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html)。
- [BigQuery ML API 参考文档](https://docs.cloud.google.com/bigquery/docs/reference/rest?hl=zh-cn)

## 教程

- [BigQuery ML 流水线组件使用入门](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage3/get_started_with_bqml_pipeline_components.ipynb)
- [训练和评估需求预测模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/pipelines/google_cloud_pipeline_components_bqml_pipeline_demand_forecasting.ipynb)

## 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技术支持联系人

如果您有任何疑问，请联系 [bqml-feedback@google.com](mailto:%20bqml-feedback@google.com)。
