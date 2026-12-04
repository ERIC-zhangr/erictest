---
title: "Hello 自定义训练：训练自定义图片分类模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training?hl=zh-cn
---

> 如需了解详情，请在您选择的环境中运行以下笔记本：
>
>
>
> - “使用 训练和部署自定义图片分类模型以进行批量预测。”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-batch.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-batch.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
> - “使用 训练和部署自定义图片分类模型以进行在线预测。”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

本页面介绍如何在 Agent Platform 上运行 TensorFlow Keras 训练应用。该特定模型会训练可按类型对花卉进行分类的图片分类模型。

本教程包含多个页面：

1. [设置项目和环境](../image-classification-custom.md)。
2. 训练自定义图片分类模型。
3. [提供自定义图片分类模型的预测结果](serving.md)。
4. [清理项目](cleanup.md)。

每个页面均假定您已经按照本教程中之前页面的说明操作。

本文档的其余部分假定您使用的是您在[本教程的第一页](../image-classification-custom.md)中创建的 Cloud Shell 环境。如果原始的 Cloud Shell 会话不再处于打开状态，您可以执行以下操作来返回该环境：

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)
2. 在 Cloud Shell 会话中，运行以下命令：

   ```bash
   cd hello-custom-sample
   ```

## 运行自定义训练流水线

本部分介绍如何使用您上传到 Cloud Storage 的训练软件包来运行 Agent Platform 自定义训练流水线。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练流水线**页面。

   [转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)
2. 点击 **add_box 创建**以打开**训练新模型**窗格。
3. 在**选择训练方法**步骤中，执行以下操作：

   点击**继续**。

  1. 在**数据集**下拉列表中，选择**无代管式数据集**。此特定训练应用从 [TensorFlow 数据集](https://www.tensorflow.org/datasets/?hl=zh-cn)库（而非代管式 Agent Platform 数据集）加载数据。
  2. 确保选择**自定义训练（高级）**。

4. 在**模型详细信息**步骤的**名称**字段中，输入 `hello_custom`。点击**继续**。
5. 在**训练容器**步骤中，为 Agent Platform 提供使用您上传到 Cloud Storage 的训练软件包所需的信息：

   点击**继续**。

  1. 选择**预构建的容器**。
  2. 在**模型框架**下拉列表中，选择 **TensorFlow**。
  3. 在**模型框架版本**下拉列表中，选择 **2.3**。
  4. 在**软件包位置**字段中，输入 `cloud-samples-data/ai-platform/hello-custom/hello-custom-sample-v1.tar.gz`。
  5. 在 **Python 模块**字段中，输入 `trainer.task`。`trainer` 是 tarball 压缩文件中的 Python 软件包的名称，`task.py` 包含您的训练代码。因此，`trainer.task` 是您希望代理平台运行的模块的名称。
  6. 在**模型输出目录**字段中，点击**浏览**。在**选择文件夹**窗格中执行以下操作：

     确认该字段的值为 `gs://BUCKET_NAME/output`，其中 `BUCKET_NAME` 是 Cloud Storage 存储桶的名称。

     此值会在 [`baseOutputDirectory` API 字段](../../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)中传递给 Agent Platform，该字段设置训练应用在其运行时可以访问的几个环境变量。

     例如，当您将此字段设置为 `gs://BUCKET_NAME/output` 时，Agent Platform 会将 `AIP_MODEL_DIR` 环境变量设置为 `gs://BUCKET_NAME/output/model`。训练结束时，Agent Platform 会使用 `AIP_MODEL_DIR` 目录中的所有工件来创建模型资源。

     详细了解[此字段设置的环境变量](../../training/code-requirements.md#environment-variables)。

    1. 导航到您的 Cloud Storage 存储桶。
    2. 点击**创建新文件夹 create_new_folder**。
    3. 将新文件夹命名为 `output`。 然后，点击**创建**。
    4. 点击**选择**。

6. 在可选的**超参数**步骤中，确保清除**启用超参数调节**复选框。本教程不使用超参数调节。点击**继续**。
7. 在**计算和价格**步骤中，为自定义训练作业分配资源：

   请勿为本教程添加任何加速器或工作器池。点击 **Continue**。

  1. 在**地区**下拉列表中，选择 **us-central1（爱荷华州）**。
  2. 在**机器类型**下拉列表中，从**标准**部分选择 **n1-standard-4**。

8. 在**预测容器**步骤中，为 Agent Platform 提供执行预测所需的信息：

  1. 选择**预构建的容器**。
  2. 在**预构建容器设置**部分，执行以下操作：

    1. 在**模型框架**下拉列表中，选择 **TensorFlow**。
    2. 在**模型框架版本**下拉列表中，选择 **2.3**。
    3. 在**加速器类型**下拉列表中，选择**无**。
    4. 确认**模型目录**字段的值为 `gs://BUCKET_NAME/output`，其中 `BUCKET_NAME` 是 Cloud Storage 存储桶的名称。这与您在上一步中提供的**模型输出目录**值匹配。

  3. 将**预测架构**部分中的字段留空。

9. 点击**开始训练**以启动自定义训练流水线。

您现在可以在**训练**页面上查看新的训练流水线（名为 `hello_custom`）。您可能需要刷新页面。此训练流水线执行两个主要任务：

1. 训练流水线会创建一个自定义作业资源（名为 `hello_custom-custom-job`）。片刻之后，您可以在**训练**部分的**自定义作业**页面上查看此资源：

   [转到“自定义作业”](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)

   自定义作业使用您在此部分中指定的计算资源运行训练应用。
2. 自定义作业完成后，训练流水线会在 Cloud Storage 存储桶的 `output/model/` 目录中找到您的训练应用创建的工件。其使用这些工件来创建模型资源。

### 监控训练

如需查看训练日志，请执行以下操作：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**自定义作业**页面。

   [转到“自定义作业”](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)
2. 如需查看您刚刚创建的 `CustomJob` 的详细信息，请点击列表中的 `hello_custom-custom-job`。
3. 在作业详情页面上，点击**查看日志**。

### 查看经过训练的模型

自定义训练流水线完成后，您可以在 Google Cloud 控制台的 Agent Platform 部分的**模型**页面上找到经过训练的模型。

[转到“模型”](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)

该模型的名称为 `hello_custom`。

## 后续步骤

按照[本教程的下一页](serving.md)，处理来自经过训练的机器学习模型的预测。
