---
title: "跟踪类"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes?hl=zh-cn
---

Agent Platform SDK for Python 包含可帮助您监控可视化效果、测量结果和跟踪记录的类。这些类可以分为三类：

- 使用元数据跟踪机器学习 (ML) 工作流中的资源的类
- 用于 Agent Platform Experiments 的类
- 用于 Agent Platform Vertex AI TensorBoard 的类

以下主题简要介绍了用于在 Agent Platform SDK for Python 中跟踪和监控机器学习工作流的类。

## 元数据类

您可以使用 Python 版 Agent Platform SDK 创建 Gemini Enterprise Agent Platform ML Metadata，以帮助您跟踪和分析机器学习工作流中的元数据。如需了解详情，请参阅 [Gemini Enterprise Agent Platform ML Metadata 简介](../ml-metadata/introduction.md)。

### [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact?hl=zh-cn) {: id="artifact-class"}

[`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact?hl=zh-cn) 类表示 Gemini Enterprise Agent Platform 工件中的元数据。工件是机器学习工作流生成的离散实体或数据块。例如，工件可以是[数据集](../datasets/overview.md)或[模型](../training-overview.md)。如需了解详情，请参阅[跟踪执行和工件](../experiments/track-executions-artifacts.md)。

创建 [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact?hl=zh-cn) 资源时，您需要指定其架构。每种类型的工件都具有自己专有的架构。例如，`system.Dataset` 架构表示数据集，`system.Metrics` 架构表示评估指标。如需了解详情，请参阅[如何使用系统架构](../ml-metadata/system-schemas.md#how-to-use-system-schemas)。

以下示例代码展示了如何创建表示模型的 [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact?hl=zh-cn) 资源：

```python
model_artifact = aiplatform.Artifact.create(
        schema_title="system.Model",
        display_name=PREPROCESSED_DATASET_NAME,
        uri=PREPROCESSED_DATASET_URI,
)
```

### [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn)

[`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn) 类表示 Gemini Enterprise Agent Platform 执行中的元数据。执行是机器学习工作流中的一个步骤。例如，执行可以是数据处理、训练或模型评估。执行可能会使用工件（例如数据集），也可能会生成工件（例如模型）。

使用 [`aiplatform.start_execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_start_execution) 创建 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn) 资源。创建 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn) 资源后，使用相同的 [`aiplatform.start_execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_start_execution) 方法并将 `resume` 参数设置为 `True`，以恢复执行。

以下示例代码展示了如何创建 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn) 资源：

```python
with aiplatform.start_execution(schema_title='system.ContainerExecution',
                                display_name='trainer') as execution:
    execution.assign_input_artifacts([my_artifact])
    model = aiplatform.Artifact.create(uri='gs://my-uri', schema_title='system.Model')
    execution.assign_output_artifacts([model])
```

## Vertex AI Experiments 类

您可以使用 Agent Platform SDK for Python 在 Agent Platform 上创建和运行实验。可通过 Agent Platform 上的 Experiments 实验跟踪记录的指标和参数，以帮助您分析和优化机器学习工作流。如需了解详情，请参阅 [Agent Platform 上的实验简介](../experiments/intro-vertex-ai-experiments.md)。

如需详细了解如何使用 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn) 和 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn) 类，请尝试学习以下教程之一：

- [构建 Experiments on Agent Platform 沿袭以进行自定义训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/build_model_experimentation_lineage_with_prebuild_code.ipynb)
- [跟踪本地训练的模型的参数和指标](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)
- [通过 Agent Platform 上的实验比较各流水线运行](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)
- [开始使用 Agent Platform 上的实验功能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)

### [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn)

[`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn) 类表示 Gemini Enterprise Agent Platform 中的实验。使用各种不同的配置（例如各种输入工件和超参数）通过实验分析其[实验运行作业](../experiments/create-manage-exp-run.md)和[流水线运行作业](../pipelines/run-pipeline.md)。

您可以通过以下两种方式创建 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn) 资源：

1. 创建 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn) 的首选方法是在调用 [`aiplatform.init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_init) 时将实验的名称指定为一个参数：

   ```python
   # In a real world scenario it's likely you would specify more parameters
   # when you call aiplatform.init. This sample shows only how to use the
   # parameter used to create an Experiment.

   # Specify a name for the experiment
   EXPERIMENT_NAME = "your-experiment-name"

   # Create the experiment
   aiplatform.init(experiment=EXPERIMENT_NAME)
   ```
2. 您也可以通过调用 [`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn#google_cloud_aiplatform_Experiment_create) 来创建 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn)。[`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn#google_cloud_aiplatform_Experiment_create) 会创建 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn) 资源，但不会将其设置为全局环境。因此，您无法使用 [`aiplatform.start_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_start_run) 运行实验。以下示例代码展示了如何使用 [`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment?hl=zh-cn#google_cloud_aiplatform_Experiment_create) 创建实验，然后运行该实验：

   ```python
   # Specify a name for the experiment
   EXPERIMENT_NAME = "your-experiment-name"
   EXPERIMENT_RUN_NAME = "your-run"

   # Create the experiment
   experiment = aiplatform.Experiment.create(experiment_name=EXPERIMENT_NAME)
   experiment_run = aiplatform.ExperimentRun.create(EXPERIMENT_RUN_NAME, experiment=EXPERIMENT_NAME)
   ```

### [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn)

[`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn) 类表示实验的运行作业。

以下示例代码展示了如何创建和启动实验运行作业，然后用其获取有关实验的信息。如需删除实验运行作业，请引用 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn) 实例并对其调用 [`delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn#google_cloud_aiplatform_ExperimentRun_delete) 方法。

```python
# Specify your project name, location, experiment name, and run name
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
EXPERIMENT_NAME = "experiment-1"
RUN_NAME = "run-1"

# Create the experiment to run
aiplatform.init(experiment=EXPERIMENT_NAME,
                project=PROJECT_NAME,
                location=LOCATION)

# Create and run an ExperimentRun resource. Next, you can use it to get
# information about your experiment. For example, you can log parameters and
# metrics with specified key-value pairs.
with aiplatform.start_run(RUN_NAME):
     aiplatform.log_params({'learning_rate': 0.1, 'dropout_rate': 0.2})
     aiplatform.log_metrics({'accuracy': 0.9, 'recall': 0.8})

# Get a reference to the ExperimentRun resource, get the parameters logged to
# the run, get the summary metrics logged to the run, then delete it.
with aiplatform.start_run(RUN_NAME, resume=True) as run:
     run.get_params()
     run.get_metrics()
     run.delete()
```

## Vertex AI TensorBoard 类

Agent Platform SDK for Python 包含可对开源 [Vertex AI TensorBoard](https://www.tensorflow.org/tensorboard/get_started?hl=zh-cn) 代管版本使用的类。Vertex AI TensorBoard 是一种用于在机器学习工作流执行期间监控测量结果和可视化效果的工具。如需了解详情，请参阅 [Vertex AI TensorBoard 使用入门](../experiments/tensorboard-introduction.md)。

如需详细了解如何搭配 Vertex AI TensorBoard 使用 Agent Platform SDK for Python，请尝试学习以下笔记本教程之一：

- [使用 Cloud Profiler 分析模型训练性能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/custom_training_tensorboard_profiler.ipynb)
- [使用自定义容器进行 Vertex AI TensorBoard 自定义训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)。
- [使用预构建容器进行 Vertex AI TensorBoard 自定义训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
- [使用 HParams 信息中心进行 Vertex AI TensorBoard 超参数调节](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)
- [使用 Cloud Profiler 分析模型训练性能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
- [在通过预构建容器进行的自定义训练中使用 Cloud Profiler 来分析模型训练性能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

### [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard?hl=zh-cn)

[`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard?hl=zh-cn) 类表示用来存储 Vertex AI TensorBoard 实验的代管式资源。您需要先创建一个 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard?hl=zh-cn) 实例，然后才能直观呈现实验。您可以在一个 Google Cloud 项目中创建多个 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard?hl=zh-cn) 实例。

以下示例代码展示了如何创建 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard?hl=zh-cn) 实例：

```python
# Specify your project name, location, and the name of your Tensorboard
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
TENSORBOARD_NAME = "my-tensorboard"

aiplatform.init(project=PROJECT_NAME, location=LOCATION)

tensorboard = aiplatform.Tensorboard.create(
    display_name=TENSORBOARD_NAME,
    project=PROJECT_NAME,
    location=LOCATION,
)
```

### [`TensorboardExperiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardExperiment?hl=zh-cn)

[`TensorboardExperiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardExperiment?hl=zh-cn) 表示一组 [`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun?hl=zh-cn) 对象。[`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun?hl=zh-cn) 实例表示在 TensorBoard 中运行的训练作业的结果。

### [`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun?hl=zh-cn)

[`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun?hl=zh-cn) 类的实例会映射到在 TensorBoard 中运行的训练作业，并会指定一组超参数以及模型定义、数据集等信息。

### [`TensorboardTimeSeries`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardTimeSeries?hl=zh-cn)

[`TensorboardTimeSeries`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardTimeSeries?hl=zh-cn) 类表示在训练运行作业中生成的时序。

## 后续步骤

- 了解 [Agent Platform SDK](use-python-sdk.md)。
