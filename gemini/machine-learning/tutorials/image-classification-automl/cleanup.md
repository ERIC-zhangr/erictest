---
title: "Hello 图片数据：清理项目"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup?hl=zh-cn
---

清理您为训练图片分类模型并通过该模型获取预测而创建的 Google Cloud 资源。请按照以下步骤操作，以避免部分资源产生意外费用。

本教程包含多个页面：

1. [设置您的项目和环境。](../image-classification-automl.md)
2. [创建图片分类数据集并导入图片。](dataset.md)
3. [训练 AutoML Image 分类模型。](training.md)
4. [评估和分析模型性能。](error-analysis.md)
5. [将模型部署到端点并发送预测。](deploy-predict.md)
6. 清理您的项目。

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 删除 Gemini Enterprise Agent Platform 资源

本部分介绍如何取消部署模型，然后删除以下项目资源：端点、模型、数据集和 Cloud Storage 存储桶。

### 取消部署模型

在删除模型和端点之前，必须先取消部署模型。

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**训练**页面。

   [前往“训练”页面](https://console.cloud.google.com/agent-platform/training?hl=zh-cn)
2. 选择经过训练的 AutoML 模型。您将转到**评估**标签页。
3. 点击**部署和测试**标签页。
4. 找到您的模型。在模型所在的行中，点击三个垂直点 more_vert，然后点击**取消部署模型**。
5. 在**取消部署模型**中，点击**确认**。

### 删除端点

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**端点**页面。

   [转到“端点”页面](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 找到您的端点 `hello_automl_image`。在该行中，点击三个垂直点 more_vert，然后点击**移除端点**。
3. 在**移除端点**中，点击**确认**。

### 删除模型

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**模型**页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 找到您的模型。在该行中，点击三个垂直点 more_vert，然后点击**删除模型**。
3. 在**删除模型及其所有关联的版本**中，点击**删除**。

### 删除数据集

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**数据集**页面。

   [转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 找到您的数据集。在该行中，点击三个垂直点 more_vert，然后点击**删除数据集**。
3. 在**删除数据集**中，点击**删除**。

## 清理 Cloud Shell 会话

Cloud Shell 不会产生任何费用，并且[会在一段时间不活动之后自动删除您的主磁盘](https://docs.cloud.google.com/shell/docs/limitations?hl=zh-cn)。

## 删除您的 Cloud Storage 存储桶

1. 在 Google Cloud 控制台中，前往 Cloud Storage **存储桶**页面。

   [进入“存储桶”](https://console.cloud.google.com/storage/browser?hl=zh-cn)
2. 点击要删除的存储分区对应的复选框。
3. 如需删除存储分区，请点击delete**删除**，然后按照说明操作。

## 后续步骤

- 如需了解在 Gemini Enterprise Agent Platform 上训练机器学习模型的其他方法，请尝试其他 [Gemini Enterprise Agent Platform 教程](../../tutorials.md)。
- 阅读 [Gemini Enterprise Agent Platform 的运作方式概览](../../../machine-learning.md)。
