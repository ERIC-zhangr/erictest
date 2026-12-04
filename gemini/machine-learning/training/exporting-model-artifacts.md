---
title: "导出模型制品以进行推理和说明"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供
[预构建容器](../predictions/pre-built-containers.md)
，以便使用以下
机器学习 (ML) 框架训练的模型进行推理和说明：

- TensorFlow
- PyTorch
- XGBoost
- scikit-learn

如需使用这些预构建容器之一，您必须将模型保存为符合预构建容器要求的一个或多个模型制品。 无论您的模型制品是否是在 Agent Platform 上创建的，这些要求都适用。

如果您使用
[自定义容器来进行推理](../predictions/use-custom-container.md)，则
无需遵守本页面中的要求，但仍然可以将其用作
准则。

## 导出到预构建容器的框架专属要求

根据[您打算用于推理的机器学习框架](../predictions/pre-built-containers.md)，您必须以不同格式导出模型制品。以下部分介绍了每个机器学习框架可接受的模型格式。

### TensorFlow

如果您[使用 TensorFlow 训练模型](pre-built-containers.md#tensorflow)，请将模型导出为[TensorFlow SavedModel 目录](https://www.tensorflow.org/guide/saved_model?hl=zh-cn)。

您可以通过多种方法从 TensorFlow 训练代码中导出 SavedModel。以下列表介绍了适用于各种 TensorFlow API 的多种不同方式：

- 如果您使用 Keras 进行训练，请[使用 `tf.keras.Model.save` 导出 SavedModel](https://www.tensorflow.org/guide/keras/save_and_serialize?hl=zh-cn#whole-model_saving_loading)。
- 如果您使用 Estimator 进行训练，请[使用 `tf.estimator.Estimator.export_saved_model` 导出 SavedModel](https://www.tensorflow.org/guide/estimator?hl=zh-cn#savedmodels_from_estimators)。
- 否则，[请使用 `tf.saved_model.save`](https://www.tensorflow.org/guide/saved_model?hl=zh-cn#saving_a_custom_model) 或 [请使用 `tf.compat.v1.saved_model.SavedModelBuilder`](https://www.tensorflow.org/api_docs/python/tf/compat/v1/saved_model/builder?hl=zh-cn)。

  如果您未使用 Keras 或 Estimator，则请务必在导出 SavedModel 时[使用 `serve` 标记和 `serving_default` 签名，以确保 Agent Platform 可以使用您的 模型制品来进行推理。](https://www.tensorflow.org/tfx/serving/serving_basic?hl=zh-cn#train_and_export_tensorflow_model)Keras 和 Estimator
  会自动处理这个问题。详细了解如何[在导出期间指定签名](https://www.tensorflow.org/guide/saved_model?hl=zh-cn#specifying_signatures_during_export)。

如需使用此制品进行推理，请使用与您用于训练的 TensorFlow 版本匹配的[用于推理的预构建容器](../predictions/pre-built-containers.md#tensorflow)创建 `Model`。

#### 适用于 Vertex Explainable AI 的 TensorFlow

如果您想从使用 TensorFlow 预构建容器来进行推理的 `Model` [获取说明](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn)，请阅读[导出适用于 Vertex Explainable AI 的 TensorFlow 模型的其他要求](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/tensorflow?hl=zh-cn#exporting)。

#### 为 TensorFlow 启用服务器端请求批处理

如果要为使用 TensorFlow 预构建容器进行推理的 `Model` 启用请求批处理，请在 `saved_model.pb` 文件所在的 Cloud Storage 目录中添加 config/batching_parameters_config。如需配置批处理配置文件，请参阅 [TensorFlow 的官方文档](https://www.tensorflow.org/tfx/serving/serving_config?hl=zh-cn#batching_configuration)。

### PyTorch

您必须将模型制品打包到模型归档 (`.mar`) 文件中。此归档文件必须包含一个处理程序脚本（[默认](https://pytorch.org/serve/#default-handlers)或[自定义](https://pytorch.org/serve/custom_service.html)），用于定义模型如何处理推理请求。对于更高级的工作流，您应考虑使用自定义容器，而不是依赖预构建的 PyTorch 服务映像。

预构建的 PyTorch 映像要求归档命名为 `model.mar`，因此请确保在创建归档时将模型名称设置为“model”。

如需了解如何优化使用 TorchServe 提供的 PyTorch 模型的内存用量、延迟时间或吞吐量，请参阅 [PyTorch 性能指南](https://github.com/pytorch/serve/blob/master/docs/performance_guide.md)。

### XGBoost

如果您使用 [XGBoost 预构建容器](pre-built-containers.md#xgboost)来训练模型，则可以通过以下方式导出训练的模型：

- 使用 [`xgboost.Booster` 的 `save_model` 方法](https://xgboost.readthedocs.io/en/latest/python/python_api.html#xgboost.Booster.save_model)导出名为 `model.bst` 的文件。
- 使用 [`joblib` 库](https://joblib.readthedocs.io/en/latest/index.html)导出名为 `model.joblib` 的文件。

模型工件的文件名必须与其中一个选项完全匹配。

以下示例展示了如何训练和导出模型：

> **注意** ：这些示例假定您在
>  Agent Platform 上训练模型，并使用[`AIP_MODEL_DIR` Agent Platform 设置的 环境变量](code-requirements.md#environment-variables)。

### xgboost.Booster

```python
import os

from google.cloud import storage
from sklearn import datasets
import xgboost as xgb

digits = datasets.load_digits()
dtrain = xgb.DMatrix(digits.data, label=digits.target)
bst = xgb.train({}, dtrain, 20)

artifact_filename = 'model.bst'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
bst.save_model(local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

### joblib

```python
import os

from google.cloud import storage
from sklearn import datasets
import joblib
import xgboost as xgb

digits = datasets.load_digits()
dtrain = xgb.DMatrix(digits.data, label=digits.target)
bst = xgb.train({}, dtrain, 20)

artifact_filename = 'model.joblib'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
joblib.dump(bst, local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

如需使用此制品进行推理，请使用与您用于训练的 XGBoost 版本匹配的[用于推理的预构建容器](../predictions/pre-built-containers.md#xgboost)创建 `Model`。

### scikit-learn

如果您[使用 `scikit-learn` 预构建模型来训练模型](pre-built-containers.md#scikit-learn)，则可以使用 [`joblib` 库](https://joblib.readthedocs.io/en/latest/index.html)导出名为 `model.joblib` 的文件。

模型工件的文件名必须与其中一个选项完全匹配。您可以导出标准 scikit-learn Estimator 或 [scikit-learn 流水线](https://scikit-learn.org/stable/modules/compose.html)。

以下示例展示了如何训练和导出模型：

> **注意** ：这些示例假定您在
>  Agent Platform 上训练模型，并使用[`AIP_MODEL_DIR` Agent Platform 设置的 环境变量](code-requirements.md#environment-variables)。

### joblib

```python
import os

from google.cloud import storage
from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier
import joblib

digits = datasets.load_digits()
classifier = RandomForestClassifier()
classifier.fit(digits.data, digits.target)

artifact_filename = 'model.joblib'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
joblib.dump(classifier, local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

如需使用此制品进行推理，请使用与您用于训练的 scikit-learn 版本匹配的[用于推理的预构建容器](../predictions/pre-built-containers.md#scikit-learn)创建 `Model`。

## 后续步骤

- 了解在 Agent Platform 上执行
  无服务器训练时必须要考虑的训练[代码](code-requirements.md)的其他要求。
- 了解如何[创建自定义 `TrainingPipeline` 资源](create-training-pipeline.md) 以运行自定义
  训练代码并根据生成的模型制品创建 `Model`。
- 了解如何[从 Cloud Storage 中的模型制品导入 `Model`](../model-registry/import-model.md)
  。这适用于您使用 [资源](create-custom-job.md)或 [`HyperparameterTuningJob`资源](using-hyperparameter-tuning.md)创建的模型制品，以及在 Agent Platform 外训练的模型制品。`CustomJob`
