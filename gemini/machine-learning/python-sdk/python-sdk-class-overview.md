---
title: "Agent Platform SDK 类概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/python-sdk-class-overview?hl=zh-cn
---

数据科学家和机器学习 (ML) 开发者可使用 Agent Platform SDK for Python 在自定义机器学习工作流中构建、训练和部署模型。这包括创建数据集并上传数据、训练机器学习模型、上传和存储模型、部署模型、运行批量预测作业以及管理模型和端点。

Agent Platform SDK 还包含用于使用文本、代码、聊天和文本嵌入基础模型创建生成式 AI 解决方案的类。您可以使用这些类来生成文本、创建文本或代码聊天机器人、调优基础模型以及创建文本嵌入。文本嵌入是用于搜索商品的向量形式的文本。如需了解详情，请参阅
[Agent Platform SDK 语言模型类](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai?hl=zh-cn)。

您可以在 Gemini Enterprise Agent Platform 中托管的 JupyterLab 笔记本中使用 Agent Platform SDK for
Python 来编写和运行代码。笔记本包含预安装的机器学习框架，例如 TensorFlow 和 PyTorch。您还可以使用其他笔记本（如
Colab 笔记本），或使用您选择的支持 Python 的开发者环境。

如果您想立即试用 Agent Platform SDK for Python，请参阅以下资源：

- [Agent Platform SDK for Python 简介](use-python-sdk.md)
- [Agent Platform SDK 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn)
- [Agent Platform SDK 语言模型参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai?hl=zh-cn)
- [使用 Gemini Enterprise Agent Platform 和 Python SDK 训练模型](../tutorials/tabular-bq-prediction.md)

Agent Platform SDK 包含许多类，可帮助您自动执行数据注入、训练模型和进行预测。它还包含可帮助您监控、评估和优化机器学习 (ML) 工作流的类。这些类可以大致分为以下类别：

- [数据类](data-classes.md)可用于处理结构化数据、
  非结构化数据和 Gemini Enterprise Agent Platform Feature Store 数据。
- [训练类](training-classes.md)可帮助对结构化和非结构化数据进行 AutoML
  训练，还可进行自定义训练、
  超参数训练和流水线训练。
- [模型类](model-classes.md)可用于处理模型和模型评估。
- [预测类](prediction-classes.md)可用于进行批量预测、在线
  预测和 Vector Search 预测。
- [跟踪类](tracking-classes.md)可与 Gemini Enterprise Agent Platform ML Metadata、
  Agent Platform 上的实验和 Vertex AI TensorBoard 搭配使用。
