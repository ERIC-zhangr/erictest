---
title: "Hello 图片数据：训练 AutoML 图片分类模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training?hl=zh-cn
---

使用 Google Cloud 控制台训练 AutoML 图片分类模型。创建数据集并导入数据后，使用Google Cloud 控制台查看训练图片并开始训练模型。

本教程包含多个页面：

1. [设置您的项目和环境。](../image-classification-automl.md)
2. [创建图片分类数据集并导入图片。](dataset.md)
3. 训练 AutoML Image 分类模型。
4. [评估和分析模型性能。](error-analysis.md)
5. [将模型部署到端点并发送预测。](deploy-predict.md)
6. [清理您的项目。](cleanup.md)

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 查看导入的图片

数据集导入完成后，您将进入**浏览**标签页。您还可以通过从菜单中选择**数据集**来访问此标签页。选择与新数据集关联的**注解集**（一组单标签图片注解）。

> **要点**：注释集是与数据类型和特定目标（在本例中为图片数据类型、分类目标）关联的注释集合。如需详细了解*注释集*，请参阅[创建注释集](../../datasets/create-annotation-set.md)。

[转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)

![数据集页面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/dataset-annotation-set.png?hl=zh-cn)

## 开始 AutoML 模型训练

选择以下任一选项即可开始训练：

- 选择**训练新模型**。
- 从菜单中选择**模型**，然后选择**创建**。

1. [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 选择**创建**以打开**训练新模型**窗口。
3. 选择**选择训练方法**，然后选择**目标数据集**（如果未自动选择）。确保选中 radio_button_checked **AutoML** 单选按钮，然后选择**继续**。

   ![训练新模型窗口第 1 步](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/train-training-method.png?hl=zh-cn)
4. （可选）选择**定义模型**，然后输入**模型名称**。点击**继续**。

   ![训练新模型窗口第 4 步](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/training-model-details.png?hl=zh-cn)
5. 选择**训练选项**。根据您的准确率和延迟时间需求选择模型选项。（可选）启用增量训练，然后点击**继续**。

   增量训练注意事项如下：

   ![训练新模型窗口第 5 步](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/training-option-uptrain.png?hl=zh-cn)

  - 如果此项目中至少有一个已训练的基本模型具有相同的目标，则可以启用增量训练。
  - 增量训练可让您使用现有的基本模型作为训练新模型的起点，而不是从头开始训练新模型。
  - 增量训练通常有助于加快训练速度并节省训练时间。
  - 基础模型可以根据不同的数据集进行训练。

6. 选择**计算和价格**。指定节点时预算为 **8 个节点时**。选择**开始训练**。

   节点时预算是指模型用于训练的最长时间（可能会略有不同）。此值会乘以[每个节点时的价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#automl_models)，以计算总训练费用。训练小时数越多，模型越准确（在一定程度上），但费用也越高。出于开发目的，低预算是可以的，但对于生产环境，在成本和准确率之间取得平衡非常重要。

训练需要数小时。模型训练完成后，系统会发送邮件通知。

## 后续步骤

请按照[本教程的后续页面](error-analysis.md)查看经过训练的 AutoML 模型的性能，并探索改进模型的方法。

按照[将模型部署到端点并进行预测](deploy-predict.md)说明操作以部署经过训练的 AutoML 模型。系统会将图片发送到模型进行预测。
