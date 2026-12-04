---
title: "Hello 表格数据：创建数据集并训练 AutoML 分类模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/dataset-train?hl=zh-cn
---

使用 Google Cloud 控制台创建表格数据集并训练分类模型。

## 创建表格式数据集

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**数据集**页面。

   [转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 点击按钮栏中的**创建**以创建新数据集。
3. 输入 `Structured_AutoML_Tutorial` 作为数据集名称，然后选择**表格**标签页。
4. 选择**回归/分类**目标。

   将**区域**设置为 **us-central1**。
5. 点击**创建**以创建数据集。

   在本教程中，您将使用托管在 Cloud Storage 上的公开提供的银行数据集。
6. 在**选择数据源**部分，点击**从 Cloud Storage 中选择 CSV 文件**。
7. 在**导入文件路径**中，输入 `cloud-ml-tables-data/bank-marketing.csv`。
8. 点击**继续**。

## 分析数据集

在“分析”部分中，您可以查看有关数据集的更多信息，例如缺失值或 NULL 值。

由于我们的数据集已经针对本教程进行了正确的格式化，因此您无需在此页面上执行任何操作，并且可以跳过本部分。

1. **可选**。点击**生成统计信息**，查看数据集中缺失值或 NULL 值的数量。此过程可能需要 10 分钟或更长时间。
2. **可选**。点击任一特征列可详细了解数据值。

## 训练 AutoML 分类模型

1. 点击**训练新模型**。
2. 选择**其他**。
3. 在**训练方法**窗格中，确认为**数据集**字段选择了先前创建的数据集。
4. 在**目标**字段，选择**分类**。
5. 确认已选择 AutoML 训练方法。
6. 点击**继续**。
7. 在**模型详情**窗格中，选择**存款**作为目标列，然后点击**继续**。

   目标列是我们正在训练模型进行预测的内容。对于 `bank-marketing.csv` 数据集，`Deposit` 列表明客户是否购买了定期存款（2 = 是，1 = 否）。

   在**训练选项**窗格中，您可以添加特征并转换列数据。如果未选择任何列，则默认情况下，所有非目标列都将用作训练的特征。此数据集已可供使用，因此无需进行任何转换。
8. 点击**继续**。
9. 在**计算和价格**窗格中，输入 `1` 作为训练预算。

   训练预算是指模型用于训练的最长时间（可能会略有不同）。此值会乘以[每个节点时的价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#automl_models)，以计算总训练费用。训练时间越长，模型就越准确（但会达到一个上限），不过费用也会更高。对于开发目的而言，低预算是可以的，但对于生产而言，在成本和准确性之间取得平衡非常重要。
10. 点击**开始训练**。

模型完成训练后，其在模型标签页中显示为实时链接，带有绿色对勾标记状态图标。

## 后续步骤

您的模型目前正在接受训练，这可能需要一个小时或更长的时间才能完成。训练完成后，您将收到一封电子邮件。当您的模型完成训练后，请按照[本教程的下一页](deploy-predict.md)部署您的模型并请求预测。

本教程使用针对 AutoML 训练进行了清理和格式化的数据集，但大部分数据需要在进行一些处理之后才能投入使用。训练数据的质量会影响所创建的模型的效果。[详细了解](../../tabular-data/classification-regression/prepare-data.md)如何准备数据。

数据的收集和准备过程对于确保机器学习模型的准确性而言至关重要。[详细了解](../../tabular-data/bp-tabular.md)最佳做法。

[详细了解](../../tabular-data/classification-regression/create-dataset.md)如何创建表格数据集。

Gemini Enterprise Agent Platform 提供了两种模型训练方法：AutoML 和自定义训练。借助 AutoML，您只需极少的工作量和机器学习经验即可进行训练；而借助自定义训练，您可以完全控制训练功能。[详细了解](../../start/training-methods.md)训练方法。

Gemini Enterprise Agent Platform 会检查源数据类型和特征值，并推断它将在模型训练中如何使用该特征。建议您查看每一列的数据类型，验证其是否已被正确解读。如果需要，您可以为任何特征指定其他支持的转换。[详细了解](../../datasets/data-types-tabular.md)转换。

[详细了解](../../tabular-data/classification-regression/train-model.md)如何针对分类或回归模型训练 AutoML。
