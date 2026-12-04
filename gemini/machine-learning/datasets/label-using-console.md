---
title: "使用 Google Cloud 控制台为数据添加标签"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console?hl=zh-cn
---

对于图片数据，您可以使用 Google Cloud 控制台导入已加标签或未加标签的数据并添加标签。您还可以在现有标签的数据集中删除标签或添加新标签。

如需了解如何导入数据，请参阅 [AutoML 训练概览](../training/automl-training-overview.md#data)页面上您要使用的数据类型
和目标
的*“准备数据”*页面。继续访问与您的数据类型和目标对应的 *“创建数据集”*页面。

创建数据集并导入未加标签的数据后，您将进入**浏览** 模式。

![ Google Cloud 控制台中数据集的浏览模式视图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/browse-mode.png?hl=zh-cn)

## 如何添加标签

此处提供了数据标注要求的说明。

您刚才在数据集中导入的图片未按预期添加标签。

### 分类

在“浏览”模式下，如果选择了包含未加标签的图片的数据集，您可以看到您上传的图片。

1. 点击**添加新标签**，然后输入新的标签。
2. 点击**完成**。
   对您想要添加的每个标签重复此操作。
3. 选择要添加标签的图片。
   系统会显示标签列表。
4. 选择要与图片关联的标签。
5. 点击**保存**。

### 分类

在**浏览**模式下，如果选择了包含未加标签的图片的数据集，您可以看到您上传的图片。

1. 点击**添加新标签**，然后输入新的标签。
2. 点击**完成**。
   对您想要添加的每个标签重复此操作。
3. 选择要添加标签的图片。
   系统会显示标签列表。
4. 选择要与图片关联的标签。
5. 点击**保存**。
6. 您可以在**浏览**标签页中查看应用于每张图片的标签。

   ![多标签图片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/multi-labeled-images.png?hl=zh-cn)

### 对象检测

在**浏览**模式下，如果选择了包含未加标签的图片的数据集，您可以看到您上传的图片。

1. 点击**添加新标签**，然后输入新的标签。
2. 点击**完成**。
   对您想要添加的每个标签重复此操作。
3. 选择要添加标签的图片。
4. 显示标签对象列表（如果有）。
5. 在“添加注解”窗口中，选择“添加边界框”按钮，向图片添加对象
   边界框。

   ![向图片添加边界框](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/add-bounding-box-image.png?hl=zh-cn)
6. 绘制边界框后，将显示要应用于对象的标签列表。选择合适的标签。

   ![添加标签添加边界框的图片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/image-bounding-box-label.png?hl=zh-cn)
7. 添加完所有标签和边界框后，点击**保存**更新图像的注释。

   ![为添加了边界框的图片保存添加的标签](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/image-save-bounding-box-labels.png?hl=zh-cn)

## 后续步骤

- [训练 AutoML 模型](../training/automl-training-overview.md)。
- [使用 Google Cloud 控制台](../training/automl-edge-console.md)训练 AutoML Edge 模型。
  （仅图片）
- [使用 Agent Platform API 训练 AutoML Edge 模型](../training/automl-edge-api.md)。
  （仅图片）
