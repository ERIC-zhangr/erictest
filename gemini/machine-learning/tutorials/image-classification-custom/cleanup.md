---
title: "Hello 自定义训练：清理项目"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup?hl=zh-cn
---

本页面将指导您清理为训练图片分类模型并通过该模型处理预测而创建的 Google Cloud 资源。

本教程包含多个页面：

1. [设置项目和环境](../image-classification-custom.md)。
2. [训练自定义图片分类模型](training.md)。
3. [提供自定义图片分类模型的预测结果](serving.md)。
4. 清理项目。

每个页面均假定您已经按照本教程中之前页面的说明操作。

本文档的其余部分假定您使用的是您在[本教程的第一页](../image-classification-custom.md)中创建的 Cloud Shell 环境。如果原始的 Cloud Shell 会话不再处于打开状态，您可以执行以下操作来返回该环境：

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)
2. 在 Cloud Shell 会话中，运行以下命令：

   ```bash
   cd hello-custom-sample
   ```

## 删除 Agent Platform 资源

本部分介绍了如何删除您为本教程创建的所有 Agent Platform 资源。

### 从端点取消部署模型

本部分介绍如何从端点取消部署模型。您可以将此操作视为将模型与端点断开连接的一种方式。

您必须先按照本部分操作，才能[删除端点](../../../index.md#delete-endpoint)或[删除模型](../../../index.md#delete-model)。

1. 在 Google Cloud 控制台的“智能体平台”部分中，前往**端点**页面。

   [转至 Endpoints](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 点击 `hello_custom` 以转到端点详情页面。
3. 在模型所对应的行中 (`hello_custom`)，点击**取消部署模型 delete**。
4. 在**从端点取消部署模型**对话框中，点击**取消部署**。

### 删除端点

在删除端点之前，您必须[从端点中取消部署模型](../../../index.md#undeploy-model)。删除端点后，您在最多 7 天内无法重复使用该端点名称。

从端点中取消部署模型后，请执行以下操作以删除端点：

1. 在 Google Cloud 控制台的“智能体平台”部分中，前往**端点**页面。

   [转至 Endpoints](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 再次查找端点的行 `hello_custom`。在相应行中，点击**查看更多 more_vert**。然后点击**移除端点**。
3. 在**移除端点**对话框中，点击**确认**。

### 删除模型

在执行本部分操作之前，您必须[从端点中取消部署模型](../../../index.md#undeploy-model)。之后，请执行以下操作以删除模型：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**模型**页面。

   [转到“模型”](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 查找模型的行 `hello_custom`。在相应行中，点击**查看更多 more_vert**。然后点击**删除模型**。
3. 在**删除模型**对话框中，点击**删除**。

### 删除自定义训练流水线和作业

您的训练流水线和自定义作业只是之前发生的训练记录。如果要删除自定义作业，请执行以下操作：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练流水线**页面。

   [转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)
2. 查找训练流水线的行 `hello_custom`。在相应行中，点击**查看更多 more_vert**。然后点击**删除训练流水线**。
3. 在**删除训练作业**对话框中，点击**删除**。
4. 如需前往**自定义作业**页面，请点击Google Cloud 控制台中的**自定义作业**，或点击以下链接：

   [打开“自定义作业”](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)
5. 查找自定义作业的行 `hello_custom-custom-job`。在相应行中，点击**查看更多 more_vert**。然后点击**删除自定义作业**。
6. 在**删除训练作业**对话框中，点击**删除**。

## 清理 Cloud Shell 会话

Cloud Shell 不会产生任何费用，并且[会在一段时间不活动之后自动删除您的主磁盘](https://docs.cloud.google.com/shell/docs/limitations?hl=zh-cn)。 但是，如果您打算近期使用 Cloud Shell 来实现其他目的，则可能需要手动移除您为本教程创建的文件。

在 Cloud Shell 会话中，运行以下命令：

```bash
cd ..
rm -rf hello-custom-sample
```

## 删除您的 Cloud Storage 存储桶

在 Cloud Shell 会话中，运行以下命令：

```bash
gcloud storage rm gs://BUCKET_NAME --recursive --continue-on-error
```

将 `BUCKET_NAME` 替换为您在阅读[本教程的第一页](../image-classification-custom.md)时创建的 Cloud Storage 存储分区的名称。

## 删除 Cloud Run functions 函数

在 Cloud Shell 会话中，运行以下命令：

```bash
gcloud functions delete classify_flower --region=us-central1 --quiet
```

## 后续步骤

- 如需了解在 Agent Platform 上训练机器学习模型的其他方法，请尝试学习其他 [Agent Platform 教程](../../tutorials.md)。
- 阅读 [Agent Platform 的运作方式概览](../../../machine-learning.md)。
