---
title: "为 AutoML 图片训练创建注解集"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set?hl=zh-cn
---

注解集是您应用于非结构化数据集的数据以便进行模型训练的一组标签。注解集与数据类型和模型目标（例如 `image/classification`）相关联。您可以为图片数据类型创建注解集。

如需了解如何将注解集的标签应用于数据集的数据，请参阅[使用 Google Cloud 控制台添加标签](label-using-console.md)。

## 如何创建注解集

在 Gemini Enterprise Agent Platform 中创建数据集时，如果导入的 CSV 或 [JSON 行](https://jsonlines.org/)文件包含标签，Gemini Enterprise Agent Platform 会自动创建注解集，并为其分配您为数据集选择的目标。例如，如果您选择*图片*作为数据类型并选择*分类*作为目标，则系统会创建注解集 `DATASET_NAME\_icn`，其中“icn”代表“图片分类”。

如果数据集已创建，并且您想要添加注解集或其他注解集，则可以在 Google Cloud 控制台中创建它们，如以下部分所述。

## 创建新的注释集

您只能在Google Cloud 控制台中为现有数据集创建新的注解集。

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform **数据集**页面。

   [前往“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 点击要为其创建注解集的数据集。

   此时会显示数据集。

   ![Agent Platform 信息中心](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/dataset-appears-vcn.png?hl=zh-cn)
3. 在数据集名称旁边的选择器框中，选择**创建注解集**。
4. 在**创建注解集**窗格中，输入注解集的名称。
5. 选择模型目标。
6. 点击**创建**。

   系统会显示数据集视图，并显示新的注解集。现在，您可以将新注解集的标签应用于您的数据。

## 后续步骤

- [使用 Google Cloud 控制台](label-using-console.md)为数据集修改或添加标签。
