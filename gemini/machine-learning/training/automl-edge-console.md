---
title: "使用 Google Cloud 控制台训练 AutoML Edge 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console?hl=zh-cn
---

您可以在某些数据类型直接在界面中创建 AutoML Edge（可导出）模型
，或通过以编程方式启动训练流水线作业
[programmatically](automl-edge-api.md)。您可以使用准备好的数据集创建此模型。在 Google Cloud 控制台中或使用
[API](automl-edge-api.md)创建此数据集。Agent Platform API 使用数据集中的条目来训练、测试模型并评估模型性能。查看评估结果，根据需要调整训练数据集，并使用改进的数据集创建新的训练作业。

训练作业可能需要几个小时才能完成。控制台的 Agent Platform
页面显示训练状态。 Google Cloud

> **注意** ：AutoML Edge 对象检测处于维护模式。我们只会处理严重故障。我们建议您迁移到替代解决方案，例如开源 (OSS) 模型。

## 训练 AutoML Edge 模型

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **数据集** 页面。

   [转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 点击要用于训练模型的数据集的名称，以打开其详情页面。
3. 如果您的数据类型使用注释集，请选择要用于此模型的注释集。
4. 点击**训练新模型** 。
5. 在**训练新模型** 页面中，完成以下步骤：

  1. 选择 radio_button_checked
     **AutoML Edge** 作为训练方法，然后点击 **继续**。
  2. 输入新模型的显示名。
  3. 如果您要手动设置训练数据的拆分方式，请展开
     *高级选项**，然后选择数据拆分选项。如需了解详情，请参阅 [AutoML 模型的数据拆分简介](../general/ml-use.md)。
  4. 点击**继续** 。
  5. 选择最符合您需求的优化目标。您可以优化准确率和/或延迟时间。
  6. 点击**继续** 。
  7. 在**计算和价格** 窗口中，输入模型训练小时数的上限。

     此设置有助于限制训练费用。实际所用的时间可能超过此值，因为创建新模型涉及其他操作。

6. 如果要在模型无法再改进时停止训练，请选择**启用早停法** 。
7. 点击**开始训练** 。

   模型训练可能需要几个小时，具体取决于您的训练预算（仅限图片）以及数据的大小和复杂程度。您可以关闭此标签页，稍后再返回。模型完成训练后，您会收到电子邮件。

## 后续步骤

- [评估 AutoML 模型](../training-overview.md#automl)。
- [导出 AutoML Edge 模型](../export/export-edge-model.md)。
