---
title: "启用 Cloud Profiler 以调试模型训练性能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler?hl=zh-cn
---

> 如需查看如何分析模型训练性能的示例，
> 请在以下某个环境中运行“使用 Cloud Profiler 在使用预构建容器的自定义训练中分析模型训练性能”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

本页面介绍了如何启用
[Cloud Profiler](https://github.com/googleapis/python-aiplatform/tree/main/google/cloud/aiplatform/training_utils/cloud_profiler)
，以便为无服务器训练作业调试模型训练性能。

训练模型的计算开销可能很大。性能分析器可以帮助您了解训练操作的资源消耗情况，从而使您可以监控和优化模型训练性能。利用这些信息，您可以精确地找出并解决性能瓶颈，以更快的速度、更低的费用训练模型。

## 准备工作

- 确保您使用的是 TensorFlow 2.4 或更高版本。
- 安装 [Agent Platform SDK](https://github.com/googleapis/python-aiplatform)
  并使用 `cloud_profiler` 插件。在本地 Docker 容器中，运行以下命令：

  ```
  pip install google-cloud-aiplatform[cloud_profiler]
  ```
- 您必须具有一个 Vertex AI TensorBoard 实例。如需查看相关说明，请参阅[创建 Vertex AI TensorBoard 实例](../experiments/tensorboard-setup.md#create-tensorboard-instance)。
- 您必须具有一个服务账号，其具有 `roles/storage.admin` 和 `roles/aiplatform.user` 角色。如需查看相关说明，请参阅[创建具有所需权限的服务账号](../experiments/tensorboard-setup.md#create-service-account)。
- 您必须具有 Cloud Storage 存储桶才能存储 Vertex AI TensorBoard 日志。如需查看相关说明，请参阅[创建 Cloud Storage 存储桶以存储 Vertex AI TensorBoard 日志](../experiments/tensorboard-setup.md#create_storage_bucket)。

## 启用 Profiler

如需为训练作业启用 Profiler，请将以下内容添加到训练脚本中：

1. 在顶级导入中添加 `cloud_profiler` 导入：

   ```python
   from google.cloud.aiplatform.training_utils import cloud_profiler
   ```
2. 通过添加以下代码初始化 `cloud_profiler` 插件：

   ```python
   cloud_profiler.init()
   ```

#### 示例

下面是一个训练脚本示例：

```python
#!/usr/bin/env python

import tensorflow as tf
import argparse
import os
from google.cloud.aiplatform.training_utils import cloud_profiler
import time

"""Train an mnist model and use cloud_profiler for profiling."""

def _create_model():
    model = tf.keras.models.Sequential(
        [
            tf.keras.layers.Flatten(input_shape=(28, 28)),
            tf.keras.layers.Dense(128, activation="relu"),
            tf.keras.layers.Dropout(0.2),
            tf.keras.layers.Dense(10),
        ]
    )
    return model

def main(args):
    strategy = None
    if args.distributed:
        strategy = tf.distribute.MultiWorkerMirroredStrategy()

    mnist = tf.keras.datasets.mnist

    (x_train, y_train), (x_test, y_test) = mnist.load_data()
    x_train, x_test = x_train / 255.0, x_test / 255.0

    if args.distributed:
        strategy = tf.distribute.MultiWorkerMirroredStrategy()
        with strategy.scope():
            model = _create_model()
            model.compile(
                optimizer="adam",
                loss=tf.keras.losses.sparse_categorical_crossentropy,
                metrics=["accuracy"],
            )
    else:
        model = _create_model()
        model.compile(
            optimizer="adam",
            loss=tf.keras.losses.sparse_categorical_crossentropy,
            metrics=["accuracy"],
        )

    # Initialize the profiler.
    cloud_profiler.init()

    # Use AIP_TENSORBOARD_LOG_DIR to update where logs are written to.
    tensorboard_callback = tf.keras.callbacks.TensorBoard(
        log_dir=os.environ["AIP_TENSORBOARD_LOG_DIR"], histogram_freq=1
    )

    model.fit(
        x_train,
        y_train,
        epochs=args.epochs,
        verbose=0,
        callbacks=[tensorboard_callback],
    )
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--epochs", type=int, default=100, help="Number of epochs to run model."
    )
    parser.add_argument(
        "--distributed", action="store_true", help="Use MultiWorkerMirroredStrategy"
    )
    args = parser.parse_args()
    main(args)
```

## 访问性能分析器信息中心

将训练脚本配置为启用 Profiler 后，[使用 Vertex AI TensorBoard 实例运行训练脚本](../experiments/tensorboard-training.md#create_custom_training_job)。

在训练脚本中，确保以下配置：

- 将 `BASE_OUTPUT_DIR:` 设置为您要在其中存储训练脚本生成的 Vertex AI TensorBoard 日志的 Cloud Storage 存储桶。
- 将 `'serviceAccount':` 设置为您使用 `roles/storage.admin` 和 `roles/aiplatform.user` 角色创建的服务账号。
- 将 `'tensorboard':` 设置为要用于此训练作业的 Vertex AI TensorBoard 实例的完全限定名称。完全限定的名称采用以下格式：

  ```
  projects/PROJECT_NUMBER_OR_ID/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID
  ```

您可以通过两种方式从 Google Cloud 控制台访问 Profiler 信息中心：

- 从“自定义作业”页面。
- 在“实验”页面。

#### 通过“自定义作业”页面访问 Profiler 信息中心

即使训练作业处于**已完成**状态，您也可以使用此方法访问 Profiler 信息中心。

1. 在 Google Cloud 控制台中，前往**训练**页面上的**自定义作业**标签页。

   [转到**自定义作业**](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)
2. 点击您刚刚创建的训练作业的名称，以转到作业详情页面。
3. 点击**打开 TensorBoard**。
4. 点击**性能分析**标签页。

#### 通过“实验”页面访问 Profiler 信息中心

仅当训练作业处于**正在运行**状态时，您才能使用此方法访问 Profiler 信息中心。

1. 在 Google Cloud 控制台中，前往 Vertex AI Experiments 页面。

   [前往 Vertex AI Experiments](https://console.cloud.google.com/agent-platform/experiments?hl=zh-cn)
2. 选择刚创建的训练作业的区域。
3. 点击训练作业名称旁边的**打开 TensorBoard**。
4. 点击**性能分析**标签页。

## 捕获性能剖析会话

如需捕获性能剖析会话，您的训练作业必须处于**正在运行**状态。在 Vertex AI TensorBoard 实例的**性能分析**标签页中，执行以下步骤：

1. 点击**捕获性能剖析文件**。
2. 在**配置文件服务网址或 TPU 名称**字段中，输入：

   ```
   workerpool0-0
   ```
3. 对于**地址类型**，选择 **IP 地址**。
4. 点击 **Capture**。

## 笔记本

> 如需查看如何分析模型训练性能的示例，请在您选择的环境中运行以下笔记本：
>
>
>
> - “使用 Cloud Profiler 分析模型训练性能”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
> - “使用 Cloud Profiler 在使用预构建容器的自定义训练中分析模型训练性能”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

## 后续步骤

- 请参阅 [TensorFlow Profiler 文档](https://www.tensorflow.org/guide/profiler?hl=zh-cn)，了解性能分析器工具以及如何使用它们来优化模型性能。
