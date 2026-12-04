---
title: "表格数据概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview?hl=zh-cn
---

利用 Agent Platform，您可以通过低复杂度的流程和界面使用表格数据执行机器学习。您可以为表格数据问题创建以下模型类型：

- **二元分类**模型可预测二元结果（二者选一）。此模型类型用于是非问题。例如，您可能想要构建一个二元分类模型来预测客户是否会购买订阅。一般而言，二元分类问题所需的数据比其他模型类型少。
- **多类别分类**模型可从三个或更多个互不关联的类别中预测一个类别。使用此模型类型进行分类。例如，作为零售商，您可能希望构建一个多类别分类模型来将客户划分为不同的角色。
- **回归**模型可预测连续值。例如，作为零售商，您可能希望构建一个回归模型来预测客户下个月的支出。
- **预测**模型可预测一系列值。例如，作为零售商，您可能希望预测未来 3 个月的产品每日需求，以便提前备妥适当数量的商品库存。

如需简要了解表格数据，请参阅[表格数据简介](tabular101.md)。如需详细了解 Agent Platform 解决方案，请参阅[用于分类和回归的 Agent Platform 解决方案](../../index.md#classification-regression)和[用于预测的 Agent Platform 解决方案](../../index.md#forecasting)。

## 有关公平性的说明

Google 致力于在遵循[Responsible AI 实践](https://ai.google/responsibilities/responsible-ai-practices/?hl=zh-cn)方面取得进展。
为此，我们的机器学习产品（包括 AutoML）围绕公平性和[以人为本的机器学习](https://medium.com/google-design/human-centered-machine-learning-a770d10562cd)等核心原则进行设计。

## 用于分类和回归的 Agent Platform 解决方案

Agent Platform 提供以下分类和回归解决方案：

- [端到端 AutoML 表格工作流](../../index.md#workflow-automl)
- [使用 AutoML 进行分类和回归](../../index.md#cr-automl)

### 端到端 AutoML 表格工作流

端到端 AutoML 的表格工作流是用于分类和回归任务的完整 AutoML 流水线。它与 [AutoML API](classification-regression/overview.md) 类似，但允许您选择要控制的内容及自动化的内容。您可以控制流水线中的每个步骤，而不是控制整个流水线。这些流水线控制包括：

- 数据拆分
- 特征工程
- 架构搜索
- 模型训练
- 模型集成学习
- 模型提炼

#### 优势

- 支持大小超过 1 TB 且最多包含 1000 列的**大型数据集**。
- 使您能够通过限制架构类型的搜索空间或跳过架构搜索来**提高稳定性并缩短训练时间**。
- 允许您通过手动选择用于训练和架构搜索的硬件来**提高训练速度**。
- 允许您通过精馏或更改集成学习规模来**缩减模型规模并缩短延迟时间**。
- 每个 AutoML 组件都可以在强大的流水线图界面中进行检查，使您可以查看转换后的数据表、评估的模型架构以及更多详细信息。
- 每个 AutoML 组件都可提供更高的灵活性和透明度，例如能够自定义参数、硬件，查看进程状态、日志等。

如需详细了解表格工作流，请参阅[Agent Platform 上的表格工作流](tabular-workflows/overview.md)。
如需详细了解端到端 AutoML 的表格工作流，请参阅[端到端 AutoML 的表格工作流](tabular-workflows/e2e-automl.md)。

### 使用 AutoML 进行分类和回归

Agent Platform 提供集成式、全代管式流水线来处理端到端分类或回归任务。Agent Platform 会搜索最佳超参数集，使用多组超参数训练多个模型，然后根据热门模型的集成学习创建一个最终模型。Agent Platform 会考虑模型类型的[神经网络](https://developers.google.com/machine-learning/glossary?hl=zh-cn#neural_network)和提升树。

#### 优势

- Agent Platform 会为您选择模型类型、模型参数和硬件。

如需了解详情，请参阅[分类和回归概览](classification-regression/overview.md)。

## Agent Platform 预测解决方案

Agent Platform 提供以下预测解决方案：

- [预测表格工作流](../../index.md#workflow-forecasting)
- [使用 AutoML 进行预测](../../index.md#f-automl)
- [使用 BigQuery ML ARIMA_PLUS 进行预测](../../index.md#arima)
- [使用 Prophet 进行预测](../../index.md#prophet)

### 预测表格工作流

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

用于预测的表格工作流是预测任务的完整流水线。它与 [AutoML API](forecasting/overview.md) 类似，但允许您选择要控制的内容及自动化的内容。您可以控制流水线中的每个步骤，而不是控制整个流水线。这些流水线控制包括：

- 数据拆分
- 特征工程
- 架构搜索
- 模型训练
- 模型集成学习

#### 优势

- 支持大小不超过 1TB 且最多包含 200 列的**大型数据集**。
- 使您能够通过限制架构类型的搜索空间或跳过架构搜索来**提高稳定性并缩短训练时间**。
- 允许您通过手动选择用于训练和架构搜索的硬件来**提高训练速度**。
- 允许您通过更改集成学习规模，来**缩减模型规模并缩短延迟时间**。
- 每个组件都可以在强大的流水线图界面中进行检查，使您可以查看转换后的数据表、评估的模型架构以及更多详细信息。
- 每个组件都可提供更高的灵活性和透明度，例如能够自定义参数、硬件，查看进程状态、日志等。

如需详细了解表格工作流，请参阅 [Agent Platform 上的表格工作流](tabular-workflows/overview.md)。如需详细了解用于预测的表格式工作流，请参阅[用于预测的表格式工作流](tabular-workflows/forecasting.md)。

### 使用 AutoML 进行预测

Agent Platform 提供了集成式、全代管式流水线用于处理全代管式预测任务。Agent Platform 会搜索最佳超参数集，使用多组超参数训练多个模型，然后根据热门模型的集成学习创建一个最终模型。您可以选择[时序密集编码器 (TiDE)](https://arxiv.org/abs/2304.08424)、[时间融合转换器 (TFT)](https://ai.googleblog.com/2021/12/interpretable-deep-learning-for-time.html)、[AutoML (L2L)](https://ai.googleblog.com/2020/12/using-automl-for-time-series-forecasting.html) 和 Seq2Seq+ 用于模型训练方法。Agent Platform 仅考虑模型类型的[神经网络](https://developers.google.com/machine-learning/glossary?hl=zh-cn#neural_network)。

#### 优势

- Agent Platform 会为您选择模型参数和硬件。

如需了解详情，请参阅[预测概览](forecasting/overview.md)。

### 使用 BigQuery ML ARIMA_PLUS 进行预测

[BigQuery ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series?hl=zh-cn) 是一种单变量预测模型。作为统计模型，其训练速度比[基于神经网络的模型](forecasting/overview.md)更快。
如果您需要对模型训练进行多次快速迭代，或者需要以低成本的基准来衡量其他模型，我们建议您训练 BigQuery ML ARIMA_PLUS 模型。

与 [Prophet](forecasting-prophet.md) 一样，BigQuery ML ARIMA_PLUS 会尝试将每个时序分解为趋势、季节和节假日，并使用这些模型的推理聚合来生成预测。但是，其中一个区别在于 BQML ARIMA+ 使用 ARIMA 对趋势组件进行建模，而 Prophet 尝试使用分段的逻辑或线性模型拟合曲线。

Google Cloud 提供用于训练 BigQuery ML ARIMA_PLUS 模型的流水线，以及用于从 BigQuery ML ARIMA_PLUS 模型获取批量推理的流水线。两个流水线都是 [Google Cloud 流水线组件](../pipelines/components-introduction.md) (GCPC) 中的 [Gemini Enterprise Agent Platform Pipelines](../pipelines/introduction.md) 实例。

#### 优势

- BigQuery 会为您选择模型参数和硬件。
- 模型训练提供了低成本的基准来与其他模型进行比较。

如需了解详情，请参阅[使用 ARIMA+ 进行预测](forecasting-arima/overview.md)。

### 使用 Prophet 进行预测

Prophet 是由 Meta 维护的预测模型。如需了解算法详情，请参阅 [Prophet 论文](https://peerj.com/preprints/3190/)；如需详细了解该库，请参阅[文档](https://facebook.github.io/prophet/docs/quick_start.html)。

与 [BigQuery ML ARIMA_PLUS](forecasting-arima/overview.md) 一样，Prophet 会尝试将每个时序分解为趋势、季节和节假日，并使用这些模型的推理聚合来生成预测。但是，一个重要的区别在于，BQML ARIMA+ 使用 ARIMA 对趋势组件进行建模，而 Prophet 尝试使用分段的逻辑或线性模型拟合曲线。

Google Cloud 提供用于训练 Prophet 模型的流水线和用于从 Prophet 模型获取批量推理的流水线。两个流水线都是 [Google Cloud 流水线组件](../pipelines/components-introduction.md) (GCPC) 中的 [Gemini Enterprise Agent Platform Pipelines](../pipelines/introduction.md) 实例。

Prophet 与 Agent Platform 的集成意味着您可以执行以下操作：

- 使用 Agent Platform [数据拆分](data-splits.md#forecasting)和[数据选取策略](forecasting/train-model.md#forecast-window)。
- 从存储在 Cloud Storage 中的 BigQuery 表或 CSV 读取数据。Agent Platform 预期每行的格式与 [Agent Platform Forecasting](forecasting/prepare-data.md) 相同。

虽然 Prophet 是多变量模型，但 Agent Platform 仅支持它的单变量版本。

#### 优势

- 您可以选择用于训练的硬件来提高训练速度。

如需了解详情，请参阅[使用 Prophet 进行预测](forecasting-prophet.md)。

## 后续步骤

- 了解[使用表格数据的机器学习](tabular101.md)。
- 了解[使用 AutoML 进行分类和回归](classification-regression/overview.md)。
- 了解[使用 AutoML 进行预测](forecasting/overview.md)。
- 了解[使用 Prophet 进行预测](forecasting-prophet.md)。
- 了解[使用 BigQuery ML ARIMA_PLUS 进行预测](forecasting-arima/overview.md)。
- 了解[表格工作流](tabular-workflows/overview.md)。
