---
title: "Gemini Enterprise Agent Platform Pipelines 中的资源加标签功能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-label-propagation?hl=zh-cn
---

Agent Platform Pipelines 可能会自动将流水线运行作业中的标签传播到通过 Google Cloud 流水线组件生成的资源，也可能会要求您为生成的资源加标签，具体取决于组件类型、资源和 Google Cloud 流水线组件 SDK 版本。对于用户定义的组件，您需要编写组件代码以通过环境变量来关联标签。如需了解详情，请参阅[通过用户定义的组件生成的资源](../../index.md#user_defined_components)。

## 具有自动加标签功能的资源

无论使用的是哪一个 Google Cloud 流水线组件 SDK 版本，Agent Platform Pipelines 都会自动为以下资源加标签：

### `CustomJob` 资源

Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到 [`CustomJob`](customjob-component.md) 资源。所有版本的 Google Cloud 流水线组件 SDK 中的以下组件都支持此功能：

- [`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp)
- [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component)
- [`ForecastingValidationOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingValidationOp)
- [`ForecastingPrepareDataForTrainOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPrepareDataForTrainOp)

## 流水线组件 SDK v1.0.31 或更高版本中具有自动加标签功能的资源 Google Cloud

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动为以下资源加标签：

### `BatchPredictionJob` 资源

如果您使用 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过 [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp) 组件生成的 `BatchPredictionJob` 资源。 Google Cloud

### Gemini Enterprise `endpoint` 资源

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过 [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp) 组件生成的 Gemini Enterprise API `endpoint` 资源。

### `HyperparameterTuningJob` 资源

如果您使用 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过 [`HyperparameterTuningJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/hyperparameter_tuning_job.html#v1.hyperparameter_tuning_job.HyperparameterTuningJobRunOp) 组件生成的 `HyperparameterTuningJob` 资源。 Google Cloud

### Gemini Enterprise API 数据集资源

如果您使用 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过以下 [Gemini Enterprise API 组件](dataset-component.md) 生成的 Gemini Enterprise API 数据集资源： Google Cloud

- [`ImageDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetCreateOp)
- [`TabularDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetCreateOp)
- [`TextDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetCreateOp)
- [`TimeSeriesDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetCreateOp)
- [`VideoDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.VideoDatasetCreateOp)

### Google Cloud BigQuery 作业资源

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过任何 [BigQuery ML 组件](gcpc-list.md#bqml_components) 生成的 Google Cloud BigQuery 作业资源。

### Google Cloud Managed Service for Apache Spark 作业资源

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过任何 [Managed Service for Apache Spark components](gcpc-list.md#dataproc_sl_components) 生成的 Google Cloud Managed Service for Apache Spark 作业资源。

### `TrainingPipeline` 和 `Model` 资源

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过以下 [AutoML 组件](gcpc-list.md#experimental_automl_components)生成的 `TrainingPipeline` 和 `Model` 资源：

- [`AutoMLImageTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLImageTrainingJobRunOp)
- [`AutoMLTextTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTextTrainingJobRunOp)
- [`AutoMLVideoTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLVideoTrainingJobRunOp)
- [`AutoMLForecastingTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLForecastingTrainingJobRunOp)

### Google Cloud BigQuery 表资源

如果您使用 Google Cloud 流水线组件 SDK v1.0.31 或更高版本，Agent Platform Pipelines 会自动将流水线运行作业中的标签传播到通过 [`ForecastingPreprocessingOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPreprocessingOp) 组件生成的 BigQuery 表资源 Google Cloud 。

## 不具有自动加标签功能的资源

无论使用的是哪一个 Google Cloud 流水线组件 SDK 版本，Agent Platform Pipelines 都不会自动为以下资源加标签：

### Google Cloud Dataflow 资源

Agent Platform Pipelines 不会自动为 [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 组件生成的 Dataflow 资源加标签。您可以通过在代码中添加相关指令来为此类资源加标签。

使用以下代码示例将流水线运行作业中的结算标签传播到使用 [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 组件生成的任何 Google Cloud Dataflow 资源：

```python
  import argparse
  import apache_beam as beam
  ...
  def run(argv=None):
    parser = argparse.ArgumentParser()
    # Don't add `--labels` to the argument list, so that they will be passed to the pipeline_options
    parser.add_argument('--input', …)
    parser.add_argument('--output', …)
  ...
    known_args, pipeline_args = parser.parse_known_args(argv)
    pipeline_options = PipelineOptions(pipeline_args)
    with beam.Pipeline(options=pipeline_options) as p:
```

### 通过用户定义的组件生成的资源

Agent Platform Pipelines 不会自动为通过用户定义的组件生成的 Google Cloud 资源加标签。您可以通过在代码中添加相关指令来检索环境变量 `VERTEX_AI_PIPELINES_RUN_LABELS` 中的标签，并将这些标签关联到在运行时使用组件生成的 Google Cloud 资源。

环境变量 `VERTEX_AI_PIPELINE_RUN_LABELS` 包含 JSON 格式的标签，它们是一些键值对。

例如：`{ "label1_key": "label1_value", "label2_key": "label2_value", ...}`

如果您使用的是 Agent Platform SDK for Python，请在组件代码中使用以下代码示例，将环境变量中的标签传播到通过组件生成的新资源：

```python
import os
import json
from google.cloud import aiplatform

aiplatform.init(
  project='PROJECT_ID',
  location='LOCATION'
)

aiplatform.RESOURCE.create(
  ...
  json.loads(os.getenv("VERTEX_AI_PIPELINES_RUN_LABELS"))
)
```

替换以下内容：

- `PROJECT_ID`：包含流水线运行的 Google Cloud 项目。
- `LOCATION`：流水线运行的位置。
- `RESOURCE`：通过组件生成的 Google Cloud 资源，例如 `CustomJob` 或 `Model`。

如果要使用 Python 来解析环境变量，则也可使用 `gcp_labels_util.attach_system_labels` 实用程序。只有在您有权访问 Google Cloud 流水线组件库并且使用的是 Python 时，才能使用此实用程序。如需了解详情，请参阅 [GitHub 中的实用函数源代码](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/container/v1/gcp_launcher/utils/gcp_labels_util.py)。

## 不支持加标签功能的资源

Agent Platform Pipelines 不支持将结算标签传播到以下资源：

### ML Metadata 资源

ML Metadata 资源是在存储区级层计费的。您无法使用结算标签来了解资源级费用。

### Cloud Storage 资源

Agent Platform Pipelines 不会将结算标签传播到 Cloud Storage 资源，例如 Cloud Storage 存储分区。

## 后续步骤

- [了解流水线运行作业的费用](understand-pipeline-cost-labels.md)
