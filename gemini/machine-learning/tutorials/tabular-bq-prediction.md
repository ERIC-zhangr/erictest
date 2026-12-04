---
title: "使用 Gemini Enterprise Agent Platform 和 Python SDK 训练模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction?hl=zh-cn
---

> 完成本教程需要 30 到 60 分钟。

本教程是完整的指南，介绍了如何使用 Python 版 Agent Platform SDK 创建自定义训练模型。在笔记本 (IPYNB) 文件中运行使用 Docker 容器训练和创建模型的代码。本教程适用于不熟悉 Gemini Enterprise Agent Platform 但熟悉笔记本、Python 和机器学习 (ML) 工作流的数据科学家。

该过程开始使用 Google Cloud 控制台来创建包含您的工作的项目。在您的项目中，您将使用 Vertex AI Workbench 创建 Jupyter 笔记本。您可在笔记本环境中运行用于下载和准备数据集的代码，然后使用数据集创建和训练模型。在本教程结束时，经过训练的模型可生成预测。

本教程的目标是引导您在不到一小时的时间内完成创建预测所需的每个步骤。所使用的数据集相对较小，因此训练模型所需的时间不会太长。完成后，您可以将所学知识应用于更大的数据集。数据集越大，预测结果就越准确。

## 教程步骤

1. [前提条件](tabular-bq-prediction/prerequisites.md) - 创建 Google Cloud账号和项目。
2. [创建笔记本](tabular-bq-prediction/create-notebook.md) - 创建并准备 Jupyter 笔记本及其环境。您可使用该笔记本运行用于创建数据集、创建和训练模型以及生成预测的代码。
3. [创建数据集](tabular-bq-prediction/create-dataset.md) - 下载公开可用的 BigQuery 数据集，然后使用该数据集创建 Gemini Enterprise Agent Platform 表格数据集。数据集包含用于训练模型的数据。
4. [创建训练脚本](tabular-bq-prediction/create-training-script.md) - 创建要传递给训练作业的 Python 脚本。该脚本会在训练作业训练和创建模型时运行。
5. [训练模型](tabular-bq-prediction/train-and-deploy-model.md) - 使用表格数据集训练和部署模型。您可以使用模型来创建预测结果。
6. [进行预测](tabular-bq-prediction/make-prediction.md) - 使用模型创建预测。本部分还会引导您删除运行本教程时创建的资源，以免产生不必要的费用。

## 您将完成的操作

本教程将向您介绍如何使用 Agent Platform SDK for Python 执行以下操作：

- 创建 Cloud Storage 存储桶以存储数据集
- 预处理数据以进行训练
- 使用处理后的数据在 BigQuery 中创建数据集
- 使用 BigQuery 数据集创建 Gemini Enterprise Agent Platform 表格式数据集
- 创建和训练自定义训练的模型
- 将经过自定义训练的模型部署到端点
- 生成预测结果
- 取消部署模型
- 删除本教程中创建的所有资源，以免产生更多费用

## 使用的计费资源

本教程使用与 Gemini Enterprise Agent Platform、BigQuery 和 Cloud Storage Google Cloud 服务相关联的计费资源。详情请参阅以下内容：

- [Gemini Enterprise Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)以及[免费云功能和试用优惠](https://cloud.google.com/free/docs/free-cloud-features?hl=zh-cn#free-trial)
- [BigQuery 价格](https://cloud.google.com/bigquery/pricing?hl=zh-cn)和 [BigQuery 免费层级用量](https://cloud.google.com/free/docs/free-cloud-features?hl=zh-cn#bigquery)
- [Cloud Storage 价格](https://cloud.google.com/storage/pricing?hl=zh-cn)和 [Cloud Storage 免费层级用量](https://cloud.google.com/free/docs/free-cloud-features?hl=zh-cn#storage)
- [Google Cloud 价格计算器](https://cloud.google.com/products/calculator?hl=zh-cn)

为避免产生更多费用，本教程的最后一步将引导您移除您创建的所有计费 Google Cloud 资源。
