---
title: "为 Vertex AI Experiments 设置"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/setup?hl=zh-cn
---

您可以通过 Agent Platform SDK for Python 和Google Cloud 控制台使用 Vertex AI Experiments。Vertex AI Experiments 需要并依赖于 [Vertex ML Metadata](../ml-metadata/introduction.md)。

## 设置

1. 创建服务账号。请参阅[创建具有所需权限的服务账号](tensorboard-training.md#create_a_service_account_with_required_permissions)。
2. 安装 [Agent Platform SDK for Python](../start/install-sdk.md)。
3. 检查您的项目中是否存在 `default` Metadata Store。（必需）

  - 如需查看您的项目是否具有 `default` 元数据存储区，请前往 Google Cloud 控制台中的 `Metadata` 页面。
  - 如果 `default` 元数据存储区不存在，则系统会在以下情况下创建它

    - 您运行第一个 PipelineJob 时创建它、
    - 或者，在 Agent Platform SDK for Python 中创建您的第一个实验。
      可选：如需使用 CMEK 进行配置，请参阅[配置项目的元数据存储区。](../ml-metadata/configure.md)

## 支持的位置

[功能可用性](../general/locations.md#americas_1)表列出了 Vertex AI Experiments 的可用位置。使用 Agent Platform Pipelines 或 Vertex AI TensorBoard 时，它们必须与 Agent Platform 实验位于同一位置。

## 后续步骤

- [创建实验](create-experiment.md)

## 相关笔记本教程

1. [比较经过训练和评估的模型](user-journey/uj-compare-models.md)
2. [使用预构建的数据预处理代码进行模型训练](user-journey/uj-model-training.md)
3. [比较流水线运行](user-journey/uj-compare-pipeline-runs.md)
4. [自动日志记录](user-journey/uj-autologging.md)
