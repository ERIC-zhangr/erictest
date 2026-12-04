---
title: "训练类"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/training-classes?hl=zh-cn
---

Agent Platform SDK 包含可在训练模型时使用的多个类。大多数训练类用于创建、训练和返回模型。使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn) 调整训练作业的超参数。使用
[`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn) 管理机器学习 (ML)
工作流，以便自动执行和监控机器学习系统。

以下主题简要介绍了 Agent Platform SDK 中每个训练相关类。

## 适用于结构化数据的 AutoML 训练类

Agent Platform SDK 包含以下可用于训练结构化 AutoML 模型的类。

### [`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob?hl=zh-cn)

[`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob?hl=zh-cn)
类使用 `AutoML` 训练方法来训练和运行预测模型。
对于大多数预测使用场景而言，`AutoML` 训练方法都是一个不错的选择。如果 `Seq2seq` 或 `Temporal fusion transformer` 训练方法（分别由 [`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob?hl=zh-cn) 和 [`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob?hl=zh-cn) 类提供）对您的使用场景效果不佳，那么 `AutoML` 很可能是最适合您的预测模型的训练方法。

如需查看演示如何使用 [`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob?hl=zh-cn) 的示例代码，请参阅 GitHub 上的[创建训练流水线预测示例](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_sample.py)。

### [`AutoMLTabularTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTabularTrainingJob?hl=zh-cn)

The [`AutoMLTabularTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTabularTrainingJob?hl=zh-cn) 类
表示创建、训练和返回 `AutoML` 表格模型的作业。
如需详细了解 Gemini Enterprise Agent Platform 以及如何训练表格模型，请参阅
[表格数据](../training-overview.md#automl-models)和[表格数据 概览](../tabular-data/overview.md)。

以下示例代码段演示了如何使用 Agent Platform SDK 创建和运行 `AutoML` 表格模型：

```python
dataset = aiplatform.TabularDataset('projects/my-project/location/us-central1/datasets/{DATASET_ID}')

job = aiplatform.AutoMLTabularTrainingJob(
  display_name="train-automl",
  optimization_prediction_type="regression",
  optimization_objective="minimize-rmse",
)

model = job.run(
    dataset=dataset,
    target_column="target_column_name",
    training_fraction_split=0.6,
    validation_fraction_split=0.2,
    test_fraction_split=0.2,
    budget_milli_node_hours=1000,
    model_display_name="my-automl-model",
    disable_early_stopping=False,
)
```

### [`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob?hl=zh-cn)

[`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob?hl=zh-cn)
类使用 `Seq2seq+` 训练方法来训练和运行预测模型。
`Seq2seq+` 训练方法非常适合进行实验。其算法更为简单，使用的搜索空间也比 `AutoML` 方法更小。如果您希望快速获得结果，并且您的数据集小于 1 GB，则 `Seq2seq+` 方法是一个不错的选择。

如需查看演示如何使用 [`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob?hl=zh-cn) 的示例代码，请参阅 GitHub 上的[创建训练流水线预测 Seq2seq 示例](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_seq2seq_sample.py)。

### [`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob?hl=zh-cn)

[`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob?hl=zh-cn) 类使用 Temporal Fusion Transformer (TFT) 训练方法来训练和运行预测模型。TFT 训练方法实现了基于注意力 (attention) 机制的深度神经网络 (DNN) 模型，使用多水平预测任务来生成预测。

如需查看演示如何使用 [`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob?hl=zh-cn) 的示例代码，请参阅 GitHub 上的[创建训练流水线预测 temporal fusion transformer 示例](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_tft_sample.py)。

### [`TimeSeriesDenseEncoderForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob?hl=zh-cn)

[`TimeSeriesDenseEncoderForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob?hl=zh-cn) 类使用时间序列密集编码器 (TiDE) 训练方法来训练和运行预测模型。TiDE 使用[多层感知器](https://arxiv.org/abs/2304.08424) (MLP) 来提供具有协变量和非线性依赖关系的线性模型预测速度。如需详细了解 TiDE，请参阅[深度长时预测的最新进展](https://research.google/blog/recent-advances-in-deep-long-horizon-forecasting/?hl=zh-cn)和这篇 [TiDE 博文](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-forecasting?hl=zh-cn)。

## 适用于非结构化数据的 AutoML 训练类

Agent Platform SDK 包含以下可用来训练非结构化图片模型的类：

### [`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob?hl=zh-cn)

可使用 [`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob?hl=zh-cn) 类
创建、训练和返回图片模型。如需详细了解如何在 Gemini Enterprise Agent Platform 中处理图片数据模型，请参阅
[图片数据](../training-overview.md#automl-models)。

如需查看如何使用
[`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob?hl=zh-cn)类的示例，请参阅
 [AutoML 图片 分类](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/migration/sdk-automl-text-classification-batch-prediction.ipynb)
笔记本中的教程。

## 自定义数据训练类

您可以使用 Agent Platform SDK 自动执行自定义训练工作流。如需了解如何使用 Gemini Enterprise Agent Platform 运行自定义训练
应用，请参阅 [自定义训练概览](../training/overview.md)。

Agent Platform SDK 包含三个可用于创建自定义训练流水线的类。训练流水线接受一个 Gemini Enterprise
Agent Platform 代管式数据集作为输入，并用其来训练模型。接下来，它会在训练作业完成后返回模型。这三个自定义训练流水线类会以不同的方式创建训练流水线。[`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn) 使用 Python 脚本；[`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn) 使用自定义容器；[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn) 则使用 Python 软件包和预构建容器。

[`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn) 类会创建自定义训练作业
但不会创建流水线。与自定义训练流水线不同，
[`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn) 类可以使用非
Gemini Enterprise Agent Platform 代管式数据集来训练模型，并且它不会返回
经过训练的模型。由于该类可接受不同类型的数据集作为输入并且不会返回经过训练的模型，因此相比自定义训练流水线，它自动化程度较低但灵活性较高。

### [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn)

可使用 [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn)
类在 Gemini Enterprise Agent Platform 中使用容器启动自定义训练流水线。

如需查看如何使用
[`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn)类的示例，
请参阅[通过使用自定义容器进行的 Gemini Enterprise Agent Platform Training 训练在 GPU 上进行针对 PyTorch 图片分类的多节点分布式 数据并行训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/multi_node_ddp_nccl_vertex_training_with_custom_container.ipynb)
笔记本中的教程。

### [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn)

可使用 [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn) 类在 Gemini Enterprise Agent Platform 中通过脚本启动
自定义训练作业。

训练作业比训练流水线更为灵活，因为您不必非要将数据加载到 Gemini Enterprise Agent Platform
代管式数据集中，系统亦不会在训练作业完成后注册对模型的引用版本。例如，您可能想要使用 [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn) 类及其
[`from_local_script`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn#google_cloud_aiplatform_CustomJob_from_local_script)
方法，以及一个用于从
[scikit-learn](https://scikit-learn.org/) 或
[TensorFlow](https://www.tensorflow.org/?hl=zh-cn)加载数据集的脚本。或者，您可能想要在将经过训练的模型注册到 Gemini Enterprise Agent Platform
之前对其进行分析或测试。

如需详细了解自定义训练作业（包括在提交自定义训练作业之前需满足的要求、自定义作业包含的内容以及 Python 代码示例），请参阅
[创建自定义训练作业](../training/create-custom-job.md#create_custom_job-python)。

由于 [`CustomJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn#google_cloud_aiplatform_CustomJob_run) 不会返回经过训练的模型，因此您需要使用一个脚本来将模型工件写入某个位置，例如某个 Cloud Storage 存储桶。如需了解详情，请参阅[导出经过训练的机器学习模型](../training/code-requirements.md#export)。

以下示例代码演示了如何使用示例工作器池规范创建和运行自定义作业。该代码会将经过训练的模型写入名为“artifact-
bucket”的 Cloud Storage 存储桶。

```json
# Create a worker pool spec that specifies a TensorFlow cassava dataset and
# includes the machine type and Docker image. The Google Cloud project ID
# is 'project-id'.
worker_pool_specs=[
     {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      },
      {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      }
]

# Use the worker pool spec to create a custom training job. The custom training
# job artifacts are stored in the Cloud Storage bucket
# named 'artifact-bucket'.
your_custom_training_job = aiplatform.CustomJob(
                                      display_name='multiworker-cassava-sdk',
                                      worker_pool_specs=worker_pool_specs,
                                      staging_bucket='gs://{artifact-bucket}')

# Run the training job. This method doesn't return the trained model.
my_multiworker_job.run()
```

### [`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn)

可使用
[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn)
类在
Gemini Enterprise Agent Platform 中使用 Python 软件包启动自定义训练流水线。

如需查看如何使用
[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn)
类的示例，请参阅[使用 Python 软件包、代管式 文本数据集和 TensorFlow Serving 容器](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/sdk/SDK_Custom_Training_Python_Package_Managed_Text_Dataset_Tensorflow_Serving_Container.ipynb)
笔记本中的教程。

### [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn)

可使用 [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn) 类在 Gemini Enterprise Agent Platform 中通过脚本启动
自定义训练流水线。

[如需查看如何使用 [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn)类的示例，请参阅 适用于在线预测的提供 解释的](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/explainable_ai/sdk_custom_image_classification_online_explain.ipynb)
自定义训练图片分类模型笔记本中的教程。

## 超参数训练类

Agent Platform SDK 包含一个可用于超参数调节的类。
超参数调节通过优化管理训练过程的变量（称为“超参数”）来最大限度地提高模型的预测准确率。
如需了解详情，请参阅[超参数调节概览](../training/hyperparameter-tuning-overview.md)。

### [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn)

可使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn) 类在训练应用中自动进行超参数调节。

如需了解如何使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn) 类创建和调优自定义训练模型，请参阅 GitHub 上的
[超参数调优](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/migration/sdk-hyperparameter-tuning.ipynb)教程。

如需了解如何使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn) 类对 TensorFlow 模型运行 Gemini Enterprise Agent Platform 超参数调节作业，请参阅 GitHub 上的
[对 TensorFlow 模型运行超参数调节](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)教程。

## 流水线训练类

流水线可在 Gemini Enterprise Agent Platform
中编排机器学习工作流。您可以使用流水线自动执行、监控和管理机器学习系统。如需详细了解 Gemini Enterprise Agent Platform 中的流水线，请参阅
[Agent Platform Pipelines 简介](../pipelines/introduction.md)。

### [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn)

可通过 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn) 类的实例来表示 Gemini Enterprise Agent Platform 流水线。

下面的教程用笔记本都演示了如何使用 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn) 类：

- 如需了解如何运行 [Kubeflow Pipelines (KFP)](https://www.kubeflow.org/docs/components/pipelines/) 流水线，请参阅
  [使用 KFP SDK 的流水线控制结构](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/control_flow_kfp.ipynb)教程。
- 如需了解如何使用 Gemini Enterprise Agent Platform 流水线训练 [scikit-learn](https://scikit-learn.org/stable/) 表格分类模型并创建批量预测作业，请参阅 GitHub 上的
  [使用 BigQuery 作为自定义表格分类模型的来源和目标来进行训练和批量预测](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_tabular_train_batch_pred_bq_pipeline.ipynb)教程。
- 如需了解如何构建 AutoML 图片分类模型和使用 Gemini Enterprise Agent Platform 流水线，请参阅
  [GitHub 上的使用 google-cloud-pipeline-components 的 AutoML 图片分类流水线](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_images.ipynb)教程。

如需查看更多教程用笔记本，请参阅 [Gemini Enterprise Agent Platform 笔记本教程](../tutorials/jupyter-notebooks.md)。

## 后续步骤

- 了解
  [Agent Platform SDK](use-python-sdk.md)。
