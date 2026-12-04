---
title: "将模型部署到 Cloud TPU 虚拟机"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu?hl=zh-cn
---

Google Cloud 提供对称为[张量处理单元 (TPU)](https://docs.cloud.google.com/tpu/docs/intro-to-tpu?hl=zh-cn) 的定制机器学习加速器的访问权限。TPU 经过优化，可以加快机器学习模型的训练和推理速度，非常适合包括自然语言处理、计算机视觉和语音识别在内的各种应用。

本页面介绍了如何将模型部署到[单主机](https://docs.cloud.google.com/tpu/docs/tpus-in-gke?hl=zh-cn#single-host) Cloud TPU v5e、v6e 或 TPU7x 中，以便在 Gemini Enterprise Agent Platform 中进行在线推理。

> **注意：**多主机部署目前为公开预览版。如需了解详情，请参阅[通过 Saxml，在 Gemini Enterprise Agent Platform 上使用多主机 Cloud TPU 应用 Llama 3 开放模型](serve-llama3-with-saxml-tpu.md)。

仅支持 [Cloud TPU v5e、v6e](https://docs.cloud.google.com/tpu/docs/tpu-inference?hl=zh-cn) 和 [TPU7x](https://docs.cloud.google.com/tpu/docs/tpu7x?hl=zh-cn)（`tpu7x-standard-4t` 机器类型）。不支持其他 Cloud TPU 世代。

如需了解 Cloud TPU v5e、v6e 和 TPU7x 在哪些位置可用，请参阅[位置](../general/locations.md#region_considerations)。

## 导入模型

如需在 Cloud TPU 上进行部署，您必须[将模型导入 Agent Platform](../model-registry/import-model.md)，并将其配置为使用以下容器之一：

- [预构建的优化 TensorFlow 运行时容器](optimized-tensorflow-runtime.md) `nightly` 版本，或者 `2.15` 版或更高版本
- [预构建的 PyTorch TPU 容器](pre-built-containers.md#pytorch) `2.1` 版或更高版本
- 您自己的支持 TPU 的自定义容器

### 预构建的优化 TensorFlow 运行时容器

如需在 Cloud TPU 上导入和运行 [TensorFlow `SavedModel`](https://www.tensorflow.org/guide/saved_model?hl=zh-cn)，模型必须针对 TPU 进行优化。如果 TensorFlow `SavedModel` 尚未针对 TPU 进行优化，您可以自动优化模型。为此，请导入模型，然后 Gemini Enterprise Agent Platform 会使用自动分区算法优化未优化的模型。此优化并不适用于所有模型。如果优化失败，您必须手动优化模型。

以下示例代码演示了如何使用自动分区功能进行自动模型优化：

```python
  model = aiplatform.Model.upload(
      display_name='TPU optimized model with automatic partitioning',
      artifact_uri="gs://model-artifact-uri",
      serving_container_image_uri="us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-15:latest",
      serving_container_args=[
      ]
  )
```

> **注意**： **安全最佳实践**：当您指定的 `artifact_uri` 未设置为 Cloud Storage (`gs://`) 位置时，您必须将 `staging_bucket` 参数设置为 Cloud Storage 位置，以帮助确保完全隔离资源。

如需详细了解如何导入模型，请参阅[将模型导入 Agent Platform](../model-registry/import-model.md)。

### 预构建的 PyTorch 容器

在 Cloud TPU 上导入和运行 PyTorch 模型的说明与导入和运行 PyTorch 模型的说明相同。

例如，[适用于 Cloud TPU v5e 推理的 TorchServe](https://docs.cloud.google.com/tpu/docs/v5e-inference?hl=zh-cn#torchserve)演示了如何使用 Torch Model Archiver 将 Densenet 161 模型打包到模型制品中。然后，将模型制品上传到 Cloud Storage 文件夹，并上传您的模型，如下所示：

```python
model = aiplatform.Model.upload(
    display_name='DenseNet TPU model from SDK PyTorch 2.1',
    artifact_uri="gs://model-artifact-uri",
    serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-1:latest",
    serving_container_args=[],
    serving_container_predict_route="/predictions/model",
    serving_container_health_route="/ping",
    serving_container_ports=[8080]
)
```

> **注意**： **安全最佳实践**：当您指定的 `artifact_uri` 未设置为 Cloud Storage (`gs://`) 位置时，您必须将 `staging_bucket` 参数设置为 Cloud Storage 位置，以帮助确保完全隔离资源。

如需了解详情，请参阅[导出 PyTorch 的模型制品](../training/exporting-model-artifacts.md#pytorch)以及有关[使用预构建的容器提供 PyTorch 模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)的教程笔记本。

### 自定义容器

对于自定义容器，您的模型不必是 TensorFlow 模型，但必须针对 TPU 进行优化。如需了解如何生成针对 TPU 优化的模型，请参阅以下通用机器学习框架的指南：

- [TensorFlow](https://www.tensorflow.org/guide/tpu?hl=zh-cn)
- [PyTorch](https://github.com/pytorch/xla)
- [JAX/SAX](serve-gemma-with-saxml-tpu.md)

如需了解如何在 Cloud TPU v5e 上提供使用 JAX、TensorFlow 或 PyTorch 训练的模型，请参阅 [Cloud TPU v5e 推理](https://docs.cloud.google.com/tpu/docs/v5e-inference?hl=zh-cn#inference-on-lite-pods)。

确保您的自定义容器满足[自定义容器要求](custom-container-requirements.md)。

您必须[提高锁定内存限制](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/tpus?hl=zh-cn#privileged-mode)，以便驱动程序可以通过直接内存访问 (DMA) 与 TPU 芯片进行通信。例如：

### 命令行

```bash
ulimit -l 68719476736
```

### Python

```python
import resource

resource.setrlimit(
    resource.RLIMIT_MEMLOCK,
    (
        68_719_476_736_000,  # soft limit
        68_719_476_736_000,  # hard limit
    ),
  )
```

然后，请参阅[使用自定义容器进行推理](use-custom-container.md)，了解如何导入具有自定义容器的模型。如果您要实现预处理或后处理逻辑，请考虑使用[自定义推理例程](custom-prediction-routines.md)。

## 创建端点

为 Cloud TPU 创建端点的说明与创建任何端点的说明相同。

例如，以下命令会创建 [`endpoint`](../../reference/rest/v1/projects.locations.endpoints.md) 资源：

```python
endpoint = aiplatform.Endpoint.create(display_name='My endpoint')
```

响应包含新端点的 ID，您将在后续步骤中使用该 ID。

如需详细了解如何创建端点，请参阅[将模型部署到端点](../general/deployment.md#deploy_a_model_to_an_endpoint)。

## 部署模型

将模型部署到 Cloud TPU 的说明与部署任何模型的说明相同，除了指定以下受支持的 Cloud TPU 机器类型之一：

| 机器类型 | TPU 芯片数量 |
| --- | --- |
| `tpu7x-standard-4t` | 4 |
| `ct6e-standard-1t` | 1 |
| `ct6e-standard-4t` | 4 |
| `ct6e-standard-8t` | 8 |
| `ct5lp-hightpu-1t` | 1 |
| `ct5lp-hightpu-4t` | 4 |
| `ct5lp-hightpu-8t` | 8 |

机器类型中内置了 TPU 加速器。您无需指定加速器类型或加速器数量。

例如，以下命令通过调用 [`deployModel`](../../reference/rest/v1/projects.locations.endpoints/deployModel.md) 部署模型：

```python
machine_type = 'ct5lp-hightpu-1t'

deployed_model = model.deploy(
    endpoint=endpoint,
    deployed_model_display_name='My deployed model',
    machine_type=machine_type,
    traffic_percentage=100,
    min_replica_count=1
    sync=True,
)
```

> **注意**：目前不支持使用 TPU 进行部署的[自动扩缩](../general/deployment.md#scaling)。对于已部署的模型，系统始终使用 `minReplicaCount` 并忽略 `maxReplicaCount`。

如需了解详情，请参阅[将模型部署到端点](../general/deployment.md#deploy_a_model_to_an_endpoint)。

## 获取在线推理结果

从 Cloud TPU 获取在线推理结果的说明与[获取在线推理结果](get-online-predictions.md)的说明相同。

例如，以下命令通过调用 [`predict`](../../reference/rest/v1/projects.locations.endpoints/predict.md) 发送在线推理请求：

```python
deployed_model.predict(...)
```

对于自定义容器，请参阅自定义容器的[推理请求和响应要求](custom-container-requirements.md#inference)。

## 保障容量

对于大多数区域，`TPU v5e, v6e, and TPU7x cores per region`
[自定义模型部署配额](../quotas.md#serving)为 0。在部分区域，配额会受到限制。

如需申请增加配额，请参阅[申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。

## 价格

TPU 机器类型按小时计费，与 Vertex Prediction 中的所有其他机器类型一样。如需了解详情，请参阅[预测价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction-prices)。

## 后续步骤

- 了解如何[获取在线推理结果](get-online-predictions.md)
