---
title: "教程：使用控制台执行评估"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console?hl=zh-cn
---

了解如何使用 Google Cloud 控制台开始使用 Gen AI Evaluation Service。

## 准备工作

## 评估模型

如需评估模型，请执行以下操作：

1. 在 Google Cloud 控制台中，前往“生成式 AI 评估”页面。

   [前往“评估”页面](https://console.cloud.google.com/agent-platform/evaluation?hl=zh-cn)
2. 点击**新建评估**以打开评估页面。
3. 选择一个来源以加载用于评估的数据集：

  - 如需上传本地 CSV 或 JSONL 文件，请选择**上传文件**。数据集必须包含要在提示模板中使用的提示或记录，还可以选择包含模型回答。行数上限为 200 行。
  - 如需根据提示模板生成提示，请选择**生成数据**。
    Gen AI Evaluation Service 会生成并填充您在创建数据集时在提示模板中定义的变量。如需详细了解如何编写提示模板，请参阅[使用提示模板](prompts/prompt-templates.md)。

    1. 在**提示模板**字段中输入包含变量的提示模板。
    2. 如需为每个变量添加说明或指定要生成的样本数量，请展开**定义变量和样本大小**。
    3. 点击**生成数据集**以生成提示。

4. 根据您的提示生成并评估回答：

   对于某些自适应评分准则，您可以展开**高级**并提供自定义指令（例如 `Evaluate the dataset on cultural sensitivity`），从而引导系统根据每个提示生成评分准则。

  1. 在**评估候选对象**部分中，点击**添加评估候选对象**，或者如果候选对象已存在，请点击 edit **修改**，以定义要评估的提示和回答。例如，您可以指定上传的文件或生成的数据中的提示或回答。
  2. 如需比较多个候选对象，请点击**添加比较候选对象**。
  3. 在**指标**部分，至少添加一个指标，用于对候选对象的回答质量进行评分。如需详细了解指标类型，请参阅 Gen AI Evaluation Service 概览页面上的[评估指标](evaluation-overview.md#metrics)部分。

  1. 在**名称和存储配置**部分中，为评估指定一个名称，并指定一个用于存储评估结果的 Cloud Storage 存储桶。

5. 点击**评估**。

## 查看评估结果

如需查看评估结果，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**生成式 AI 评估**页面。

   [前往“评估”页面](https://console.cloud.google.com/agent-platform/evaluation?hl=zh-cn)
2. 点击评估名称。

   对于评估数据集中的每个提示，系统都会显示回答以及评估结果。

## 评估合作伙伴模型

您可以使用 Gen AI Evaluation Service 评估以下合作伙伴模型：

- **Anthropic**
- **Llama**

Gemini Enterprise Agent Platform Model Garden 支持合作伙伴模型。您必须先在 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn) 中启用合作伙伴模型，然后才能选择该模型进行评估。如需评估合作伙伴模型，请在评估设置期间的模型选择菜单中选择该模型。

### 价格

评估第三方模型的费用取决于在 Gemini Enterprise Agent Platform Model Garden 中进行模型推理所产生的费用。请参阅 [Agent Platform 上的生成式 AI 价格页面](../generative-ai/pricing.md)。

## 后续步骤

- [定义评估指标](determine-eval.md)。
