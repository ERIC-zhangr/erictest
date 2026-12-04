---
title: "Hello 图片数据：创建图片分类数据集并导入图片"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset?hl=zh-cn
---

使用 Google Cloud 控制台创建图片分类数据集。
创建数据集后，使用指向公共 Cloud Storage 存储桶中的图片的 CSV 将这些图片导入数据集。

本教程包含多个页面：

1. [设置您的项目和环境。](../image-classification-automl.md)
2. 创建图片分类数据集并导入图片。
3. [训练 AutoML Image 分类模型。](training.md)
4. [评估和分析模型性能。](error-analysis.md)
5. [将模型部署到端点并发送预测。](deploy-predict.md)
6. [清理您的项目。](cleanup.md)

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 图片数据输入文件

> **要点**：一个数据集可用于多个目标。本教程重点介绍*图片分类*（将标签应用于图片），但同样的数据可以用于其他目标，例如*对象检测* （对象标识和标签）。

您在本教程中使用的图片文件来自此 [Tensorflow 博文](https://cloud.google.com/blog/products/gcp/how-to-classify-images-with-tensorflow-using-google-cloud-machine-learning-and-cloud-dataflow?hl=zh-cn)中使用的花卉数据集。这些输入图片存储在公开的 Cloud Storage 存储桶中。此可公开访问的存储桶还包含用于数据导入的 CSV 文件。
此文件有两列：第一列列出 Cloud Storage 中的图片 URI，第二列包含图片的标签。以下是一些示例行：

`gs://cloud-samples-data/ai-platform/flowers/flowers.csv`：

```scdoc
gs://cloud-samples-data/ai-platform/flowers/daisy/10559679065_50d2b16f6d.jpg,daisy
gs://cloud-samples-data/ai-platform/flowers/dandelion/10828951106_c3cd47983f.jpg,dandelion
gs://cloud-samples-data/ai-platform/flowers/roses/14312910041_b747240d56_n.jpg,roses
gs://cloud-samples-data/ai-platform/flowers/sunflowers/127192624_afa3d9cb84.jpg,sunflowers
gs://cloud-samples-data/ai-platform/flowers/tulips/13979098645_50b9eebc02_n.jpg,tulips
```

## 创建图片分类数据集并导入数据

访问[Google Cloud 控制台](https://console.cloud.google.com/agent-platform/?hl=zh-cn)，开始创建数据集并训练图片分类模型。

收到提示时，请务必选择用于您的 Cloud Storage 存储桶的项目。

1. 在“Gemini Enterprise Agent Platform 使用入门”页面中，点击**创建数据集**。

   ![Agent Platform 信息中心](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/create-dataset.png?hl=zh-cn)
2. 为此数据集指定名称（可选）。
3. 在“选择数据类型和目标”部分的“图片”标签页中，选择radio_button_checked**图片分类（单标签）**单选选项。在“区域”下拉菜单中，选择**美国中部**。

   ![新建数据集窗口](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/create-dataset-objective.png?hl=zh-cn)
4. 选择**创建**以创建空数据集。选择“创建”后，您将进入数据导入窗口。
5. 选择 radio_button_checked**从 Cloud Storage 中选择导入文件**，然后指定包含图片位置和标签数据的 CSV 文件的 Cloud Storage URI。在本快速入门中，该 CSV 文件位于 `gs://cloud-samples-data/ai-platform/flowers/flowers.csv`。将以下内容复制并粘贴到“导入文件路径”字段中：

   ![选择文件导入窗口](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/select-import-file.png?hl=zh-cn)

  - ```
    cloud-samples-data/ai-platform/flowers/flowers.csv
    ```

6. 点击**继续**以开始导入图片。导入过程需要几分钟时间。完成后，您将进入下一页，该页面显示了为数据集识别出的所有图片（包括已标记图片和未标记的图片）。

   > 使用指定的花卉数据集时，您会看到多个警告提醒。这些是有针对性的提醒，旨在显示您在使用自己的数据时可能会遇到的错误消息。

## 后续步骤

按照[本教程的下一页](training.md)启动 AutoML 模型训练。
