---
title: "在 Gemini Enterprise Agent Platform 上创建代管式数据集的概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview?hl=zh-cn
---

您可以使用代管式数据集提供用于在 Gemini Enterprise Agent Platform 上训练 AutoML 和自定义模型的源数据。代管式数据集对于 AutoML 是必需的，对于自定义训练则是可选的。

## 权限和访问权限控制

当您使用 Cloud Storage 存储桶中的数据创建数据集时，Agent Platform 需要获得访问相应数据的权限。Agent Platform 使用一种特殊的 Google 代管式服务账号（称为服务代理）来安全地访问您的数据。如需详细了解所需角色以及服务代理的运作方式，请参阅[使用 IAM 进行访问权限控制](../general/access-control.md#service-agents)。

## 为 AutoML 模型创建代管式数据集

您可以使用Google Cloud 控制台或 Agent Platform API 创建托管式数据集，用于训练 AutoML 模型。有关如何执行此操作的说明会因数据类型和模型目标而略有不同。首先准备训练数据。

### 图片

了解如何为以下类型的图片 AutoML 模型创建代管式数据集：

- [图片分类模型](../image-data/classification/prepare-data.md)
- [图片对象检测模型](../image-data/object-detection/prepare-data.md)

### 表格

了解如何为以下类型的表格 AutoML 模型创建代管式数据集：

- [表格分类和回归模型](../tabular-data/classification-regression/prepare-data.md)
- [表格预测模型](../tabular-data/forecasting/prepare-data.md)

## 为自定义训练模型创建代管式数据集

无论您的数据类型或模型目标是什么，有关如何创建用于训练自定义模型的代管式数据集的说明都是相同的。

如需了解详情，请参阅[使用代管式数据集](../training/using-managed-datasets.md)。

## 使用 Knowledge Catalog 查看托管式数据集

Knowledge Catalog 是一项全代管式可伸缩元数据管理服务，与 Agent Platform 集成，使您可以在一个集中的位置跨项目和区域搜索数据集。

您可以使用 Knowledge Catalog 来发现、了解数据并使用切面丰富数据。

如需详细了解如何管理 Agent Platform 资源的元数据和切面，请参阅[Knowledge Catalog](https://docs.cloud.google.com/dataplex/docs/catalog-overview?hl=zh-cn)中的[管理切面并丰富元数据](https://docs.cloud.google.com/dataplex/docs/enrich-entries-metadata?hl=zh-cn)。
