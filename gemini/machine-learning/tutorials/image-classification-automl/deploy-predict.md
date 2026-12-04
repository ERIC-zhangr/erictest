---
title: "Hello 图片数据：将模型部署到端点并发送预测"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict?hl=zh-cn
---

AutoML Image 图片分类模型训练完毕后，可以使用Google Cloud 控制台创建端点并将模型部署到该端点。将模型部署到这个新端点后，请将图片发送到模型以进行标签预测。

本教程包含多个页面：

1. [设置您的项目和环境。](../image-classification-automl.md)
2. [创建图片分类数据集并导入图片。](dataset.md)
3. [训练 AutoML Image 分类模型。](training.md)
4. [评估和分析模型性能。](error-analysis.md)
5. 将模型部署到端点并发送预测。
6. [清理您的项目。](cleanup.md)

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 将模型部署到端点

从“模型”页面访问经过训练的模型，以将其部署到新的或现有的端点：

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**训练**页面。

   [前往“训练”页面](https://console.cloud.google.com/agent-platform/training?hl=zh-cn)
2. 选择经过训练的 AutoML 模型。您将被带往**评估**标签页，您可以在其中查看模型性能指标。
3. 选择 tab **部署和测试**标签页。
4. 点击**部署到端点**。
5. 选择 radio_button_checked**创建新端点**，将端点名称设置为 `hello_automl_image`，然后点击**继续**。
6. 在**模型设置**中，接受 **100%** 的**流量拆分**，在**计算节点数**中输入**1**，然后点击**完成**。
7. 点击**部署**以将模型部署到新端点。

创建端点并将 AutoML 模型部署到新端点需要几分钟时间。

## 将预测发送到模型

端点创建完毕后，您可以在 Google Cloud 控制台中发送单个图片注解（预测）请求。

1. 转到您在上一步中创建端点的相同**部署和测试**标签页的“测试模型”部分（**模型 > `your_model` > tab 部署和测试**）。
2. 点击**上传图片**，选择一个本地保存的图片用于预测，然后查看其预测标签。

   ![界面中的图片预测](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/model-predict.png?hl=zh-cn)

   *图片来源*：[Siming Ye, Unsplash](https://unsplash.com/photos/qE-_sYxOMa8)（*显示在界面视图中*）。

## 后续步骤

按照[本教程的最后一页](cleanup.md)清理您创建的资源。
