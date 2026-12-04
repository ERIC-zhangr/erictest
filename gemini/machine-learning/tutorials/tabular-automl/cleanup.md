---
title: "Hello 表格数据：清理项目"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/cleanup?hl=zh-cn
---

清理您在本教程中创建的 Google Cloud 资源。请按照以下步骤操作，以避免部分资源产生意外费用。

## 删除 Agent Platform 资源

本部分介绍如何删除以下项目资源：端点、模型和数据集。

### 删除端点

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**端点**页面。

   [转到“端点”页面](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 点击您的端点，打开其详情页面。
3. 在模型所对应的行中，点击**取消部署模型 delete**。
4. 在**从端点取消部署模型**对话框中，点击**取消部署**。
5. 返回**端点**标签页，然后找到您的端点。点击**查看更多 more_vert**。
6. 点击**移除端点**并确认操作。

### 删除模型

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**模型**页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 找到您的模型。在相应行中，点击**查看更多 more_vert**。
3. 点击**删除模型**并确认操作。

### 删除数据集

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**数据集**页面。

   [转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 找到您的数据集。在相应行中，点击**查看更多 more_vert**。
3. 点击**删除数据集**。

## 后续步骤

- 如需了解在 Agent Platform 上训练机器学习模型的其他方法，请尝试其他 [Agent Platform 教程](../../tutorials.md)。
- 阅读 [Agent Platform 的工作原理概览](../../../machine-learning.md)。
