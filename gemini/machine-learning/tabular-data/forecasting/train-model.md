---
title: "训练预测模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model?hl=zh-cn
---

本页面介绍如何使用 Google Cloud 控制台或 Agent Platform API 通过表式
数据集训练预测模型。

## 准备工作

在训练预测模型之前，完成以下操作：

- [准备训练数据](prepare-data.md)
- [创建 Agent Platform 数据集](create-dataset.md)

## 训练模型

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **数据集** 页面。

   [前往“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 点击要用于训练模型的数据集的名称，以打开其详情页面。
3. 如果您的数据类型使用注释集，请选择要用于此模型的注释集。
4. 点击**训练新模型**。
5. 选择**其他**。
6. 在**训练方法** 页面中，配置以下内容：

  1. 选择模型训练方法。 如需了解详情，请参阅[模型训练方法](../forecasting-parameters.md#training-methods)。
  2. 点击**继续**。

7. 在**模型详情** 页面中，配置以下内容：

  1. 输入新模型的显示名。
  2. 选择目标列。

     目标列是模型将预测的值。
     详细了解[目标列要求](prepare-data.md#data-structure)。
  3. 如果您尚未对数据集设置[**序列标识符**](prepare-data.md#data-structure)和**时间戳**列，请立即选择它们。
  4. 选择您的**数据粒度**。如果您想使用节假日效应建模，请选择 `Daily`。[了解如何选择数据粒度](../bp-tabular.md#granularity)。
  5. **可选**：在**节假日区域**下拉菜单中，选择一个或多个
     地理区域来启用节假日效应建模。在训练期间，Agent Platform 会根据**时间戳** 列中的日期和指定的地理区域在模型中创建节假日分类特征。只有当**数据粒度** 设置为 `Daily` 时，才能选择此选项。默认情况下，节假日效应建模处于停用状态。 如需了解用于节假日效应建模的地理区域，请参阅[节假日区域](../forecasting-parameters.md#holiday-regions)。
  6. 输入您的**上下文窗口**和**预测范围**。

     预测期决定了模型针对每行推理数据将目标值预测到未来多远的时间。
      **预测范围**以**数据粒度**为单位指定。

     上下文窗口设置模型在训练期间的回溯时间（用于预测）。换句话说，对于每个数据点，上下文窗口会确定模型查找回溯模式的时间。
      **上下文窗口** 以**数据粒度** 为单位指定。

     [了解详情](../forecasting-parameters.md#forecast-window)。
  7. 如果您要将测试数据集导出到 BigQuery，请勾选**将测试数据集导出到 BigQuery** (Export test dataset to BigQuery) 并提供表的名称。
  8. 如果您想要手动控制数据拆分或配置预测窗口，请打开**高级选项**。
  9. 默认数据拆分按时间顺序，标准为 80/10/10 百分比。如果您想手动指定将哪些行分配给哪个拆分，请选择**手动**并指定数据拆分列。

     详细了解[数据拆分](../data-splits.md)。
  10. 选择用于生成预测窗口的滚动窗口策略。默认策略是**计数**。

      如需了解详情，请参阅[滚动窗口策略](../forecasting-parameters.md#rolling-window-strategies)。

    - **计数**：在提供的文本框中设置最大窗口数的值。
    - **步长**：在提供的文本框中设置步幅的值。
    - **列**：从提供的下拉菜单中选择适当的列名。

  11. 点击**继续**。

8. 在**训练选项** 页面中，配置以下内容：

  1. 点击**生成统计信息**（如果您尚未生成）。

     生成统计信息会填充**转换**下拉菜单。
  2. 检查您的列列表，并从训练中排除任何不应用于训练模型的列。

     如果您要使用数据拆分列，则应包含该列。
  3. 查看为包含的特征选择的转换，并进行任何所需更新。

     系统会从训练中排除包含所选转换无效数据的行。详细了解[转换](../../datasets/data-types-tabular.md#transformations)。
  4. 对于包含用于训练的每一列，请指定**特征类型**以获取该特征与其时序的关系，以及它在预测时是否可用。详细了解[特征类型和可用性](../forecasting-parameters.md#feature-type)。
  5. 如果您想指定权重列、更改默认的优化目标或启用分层预测，请打开**高级选项**。
  6. **可选**。如果您想指定权重列，请从下拉列表中选择。详细了解[权重列](prepare-data.md#weight)。
  7. **可选**。如果您想选择优化目标，请从列表中选择。详细了解[优化目标](../forecasting-parameters.md#optimization-objectives)。
  8. **可选**。如果您想使用分层预测，请选择**启用分层预测**。您可以从三个分组选项中进行选择：

     您还可以选择设置以下汇总损失权重：

     详细了解[分层预测](hierarchical.md)。

    - `No grouping`
    - `Group by columns`
    - `Group all`

    - `Group total weight`。只有在选择 `Group by columns` 或 `Group all` 选项时才能设置此字段。
    - `Temporal total weight`。
    - `Group temporal total weight`。只有在选择 `Group by columns` 或 `Group all` 选项时才能设置此字段。

  9. 点击**继续**。

9. 在**计算和价格** 页面中，配置以下内容：

  1. 输入模型训练的最大小时数。此设置有助于限制训练费用。实际所用的时间可能超过此值，因为创建新模型涉及其他操作。

     建议的训练时间与预测范围和训练数据的大小有关。下表提供一些预测训练运行示例，以及训练高质量模型所需的训练时间范围。

     | 行 | 特征 | 预测范围 | 训练时间 |
     | --- | --- | --- | --- |
     | 1200 万 | 10 | 6 | 3-6 小时 |
     | 2000 万 | 50 | 13 | 6-12 小时 |
     | 1600 万 | 30 | 365 | 24-48 小时 |

     如需了解训练价格，请参阅[价格页面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#tabular-data)。
  2. 点击**开始训练** 。

     模型训练可能需要几个小时，具体取决于数据的大小和复杂性，以及训练预算（如果指定）。您可以关闭此标签页，稍后再返回。模型完成训练后，您会收到电子邮件。

     > Cloud Storage 或 BigQuery 中的表格训练数据
     > 不会导入 Agent Platform。（从本地
     > 文件导入时，系统会将其导入到 Cloud Storage 中。）创建包含表格数据的数据集时，数据会与数据集相关联。
     > 创建数据集后，您对 Cloud Storage 或
     >  BigQuery 中的数据源所做的更改会纳入使用该数据集训练的模型中。在模型训练开始时，将截取数据集的快照。

### API

> Cloud Storage 或 BigQuery 中的表格训练数据
> 不会导入 Agent Platform。（从本地
> 文件导入时，系统会将其导入到 Cloud Storage 中。）创建包含表格数据的数据集时，数据会与数据集相关联。
> 创建数据集后，您对 Cloud Storage 或
>  BigQuery 中的数据源所做的更改会纳入使用该数据集训练的模型中。在模型训练开始时，将截取数据集的快照。

选择语言或环境标签页：

### REST

您可以使用 [trainingPipelines.create](../../../reference/rest/v1/projects.locations.trainingPipelines/create.md) 命令训练模型。

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION`：您的区域。
- `PROJECT`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TRAINING_PIPELINE_DISPLAY_NAME`：为此操作创建的训练流水线的显示名称。
- `TRAINING_TASK_DEFINITION`：模型训练方法。

  如需了解详情，请参阅[模型训练方法](../forecasting-parameters.md#training-methods)。

  - 时序密集编码器 (TiDE)

    `gs://google-cloud-aiplatform/schema/trainingjob/definition/time_series_dense_encoder_forecasting_1.0.0.yaml`
  - Temporal Fusion Transformer (TFT)

    `gs://google-cloud-aiplatform/schema/trainingjob/definition/temporal_fusion_transformer_time_series_forecasting_1.0.0.yaml`
  - AutoML (L2L)

    `gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_forecasting_1.0.0.yaml`
  - Seq2Seq+

    `gs://google-cloud-aiplatform/schema/trainingjob/definition/seq2seq_plus_time_series_forecasting_1.0.0.yaml`

- `TARGET_COLUMN`：您希望此模型预测的列（值）。
- `TIME_COLUMN`：时间列。[了解详情](prepare-data.md#data-structure)。
- `TIME_SERIES_IDENTIFIER_COLUMN`：时序标识符列。[了解详情](prepare-data.md#data-structure)。
- `WEIGHT_COLUMN`：（可选）权重列。[了解详情](prepare-data.md#weight)。
- `TRAINING_BUDGET`：您希望模型训练的最长时间，以毫节点时为单位（1,000 毫节点时等于一节点时）。
- `GRANULARITY_UNIT`：用于训练数据粒度以及预测水平和上下文窗口的单元。可以是 `minute`、`hour`、`day`、`week`、`month` 或 `year`。 如果您想使用节假日效应建模，请选择 `day`。[了解如何选择数据粒度](../bp-tabular.md#granularity)。
- `GRANULARITY_QUANTITY`：训练数据两次观察所间隔的粒度单位数。对于所有单位（分钟除外），都必须为 1、5、10、15 或 30。[了解如何选择数据粒度](../bp-tabular.md#granularity)。
- `GROUP_COLUMNS`：训练输入表中用于标识层次结构级别分组的列名。这些列必须是“time_series_attributes_columns”。[了解详情](hierarchical.md)。
- `GROUP_TOTAL_WEIGHT`：组汇总损失相对于单个损失的权重。如果设置为“0.0”或未设置，则停用。如果未设置组列，则所有时序将被视为同一组，并按所有时序汇总。[了解详情](hierarchical.md)。
- `TEMPORAL_TOTAL_WEIGHT`：时间汇总损失相对于单个损失的权重。如果设置为“0.0”或未设置，则停用。[了解详情](hierarchical.md)。
- `GROUP_TEMPORAL_TOTAL_WEIGHT`：总（组 x 时间）汇总损失相对于单个损失的权重。如果设置为“0.0”或未设置，则停用。如果未设置组列，则所有时序将被视为同一组，并按所有时序汇总。[了解详情](hierarchical.md)。
- `HOLIDAY_REGIONS`：(可选) 您可以选择一个或多个地理区域来启用
  节假日效应建模。在训练期间，Agent Platform 会根据 `TIME_COLUMN` 中的日期和指定的
  地理区域在模型中创建节假日分类
  特征。如需启用此功能，请将 `GRANULARITY_UNIT` 设置为 `day`
   并在 `HOLIDAY_REGIONS` 字段中指定一个或多个区域。
  默认情况下，节假日效应建模处于停用状态。 如需了解详情，请参阅[节假日区域](../forecasting-parameters.md#holiday-regions)。
- `FORECAST_HORIZON`：预测期决定了模型针对每行推理数据将目标值预测到未来多远的时间。预测范围以数据粒度为单位 (`GRANULARITY_UNIT`) 指定。[了解详情](../forecasting-parameters.md#forecast-window)。
- `CONTEXT_WINDOW`：上下文窗口设置了模型在训练期间的回溯时间（用于预测）。换句话说，对于每个数据点，上下文窗口会确定模型查找回溯模式的时间。
   上下文窗口以数据粒度为单位 (`GRANULARITY_UNIT`) 指定。[了解详情](../forecasting-parameters.md#forecast-window)。
- `OPTIMIZATION_OBJECTIVE`：默认情况下，Agent Platform 会最大限度降低
  均方根误差 (RMSE)。如果您要为预测模型使用其他优化目标，请选择[预测模型的优化目标](../forecasting-parameters.md#optimization-objectives)中的一个选项。如果您选择最大限度地减少分位数损失，则还必须为 `QUANTILES` 指定值。
- `PROBABILISTIC_INFERENCE`：(可选) 如果设置为 `true`，则 Agent Platform 会对预测的概率分布建模。概率推理可以通过处理噪声数据并量化不确定性来提高模型质量。如果指定了
      `QUANTILES`，则 Agent Platform 还会返回
      概率分布的分位数。概率推理仅与
      `Time series Dense Encoder (TiDE)` 和 `AutoML (L2L)` 训练
      方法兼容。它与分层预测和
      `minimize-quantile-loss` 优化目标不兼容。
- `QUANTILES`：用于 `minimize-quantile-loss` 优化目标和概率推理的分位数。提供一个最多包含五个介于 `0` 到 `1`（不含边界值）之间的唯一数字的列表。
- `TIME_SERIES_ATTRIBUTE_COL`：是时序属性的列的名称。[了解详情](../forecasting-parameters.md#feature-type)。
- `AVAILABLE_AT_FORECAST_COL`：在预测时其值已知的协变量列的名称。[了解详情](../forecasting-parameters.md#feature-type)。
- `UNAVAILABLE_AT_FORECAST_COL`：预测值未知的协变量列的名称。[了解详情](../forecasting-parameters.md#feature-type)。
- `TRANSFORMATION_TYPE`：将为用于训练模型的每一列提供转换类型。[了解详情](../../datasets/data-types-tabular.md#transformations)。
- `COLUMN_NAME`：具有指定转换类型的列的名称。必须指定用于训练模型的每一列。
- `MODEL_DISPLAY_NAME`：新训练模型的显示名称。
- `DATASET_ID`：训练数据集的 ID。
- 您可以提供 `Split` 对象来控制数据拆分。如需了解如何控制数据拆分，请参阅[使用 REST 控制数据拆分](../../../index.md#data-split)。
- 您可以提供 `windowConfig` 对象以配置用于生成预测窗口的滚动窗口策略。如需了解详情，请参阅
      [使用 REST 配置滚动窗口策略](../../../index.md#rolling-window)。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines
```

请求 JSON 正文：

```
{
    "displayName": "TRAINING_PIPELINE_DISPLAY_NAME",
    "trainingTaskDefinition": "TRAINING_TASK_DEFINITION",
    "trainingTaskInputs": {
        "targetColumn": "TARGET_COLUMN",
        "timeColumn": "TIME_COLUMN",
        "timeSeriesIdentifierColumn": "TIME_SERIES_IDENTIFIER_COLUMN",
        "weightColumn": "WEIGHT_COLUMN",
        "trainBudgetMilliNodeHours": TRAINING_BUDGET,
        "dataGranularity": {"unit": "GRANULARITY_UNIT", "quantity": GRANULARITY_QUANTITY},
        "hierarchyConfig": {"groupColumns": GROUP_COLUMNS, "groupTotalWeight": GROUP_TOTAL_WEIGHT, "temporalTotalWeight": TEMPORAL_TOTAL_WEIGHT, "groupTemporalTotalWeight": GROUP_TEMPORAL_TOTAL_WEIGHT}
        "holidayRegions" : ["HOLIDAY_REGIONS_1", "HOLIDAY_REGIONS_2", ...]
        "forecast_horizon": FORECAST_HORIZON,
        "context_window": CONTEXT_WINDOW,
        "optimizationObjective": "OPTIMIZATION_OBJECTIVE",
        "quantiles": "QUANTILES",
        "enableProbabilisticInference": "PROBABILISTIC_INFERENCE",
        "time_series_attribute_columns": ["TIME_SERIES_ATTRIBUTE_COL_1", "TIME_SERIES_ATTRIBUTE_COL_2", ...]
        "available_at_forecast_columns": ["AVAILABLE_AT_FORECAST_COL_1", "AVAILABLE_AT_FORECAST_COL_2", ...]
        "unavailable_at_forecast_columns": ["UNAVAILABLE_AT_FORECAST_COL_1", "UNAVAILABLE_AT_FORECAST_COL_2", ...]
        "transformations": [
            {"TRANSFORMATION_TYPE_1":  {"column_name" : "COLUMN_NAME_1"} },
            {"TRANSFORMATION_TYPE_2":  {"column_name" : "COLUMN_NAME_2"} },
            ...
    },
    "modelToUpload": {"displayName": "MODEL_DISPLAY_NAME"},
    "inputDataConfig": {
      "datasetId": "DATASET_ID",
    }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID",
  "displayName": "myModelName",
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_tabular_1.0.0.yaml",
  "modelToUpload": {
    "displayName": "myModelName"
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-08-18T01:22:57.479336Z",
  "updateTime": "2020-08-18T01:22:57.479336Z"
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅
 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```transact-sql
def create_training_pipeline_forecasting_time_series_dense_encoder_sample(
    project: str,
    display_name: str,
    dataset_id: str,
    location: str = "us-central1",
    model_display_name: str = "my_model",
    target_column: str = "target_column",
    time_column: str = "date",
    time_series_identifier_column: str = "time_series_id",
    unavailable_at_forecast_columns: List[str] = [],
    available_at_forecast_columns: List[str] = [],
    forecast_horizon: int = 1,
    data_granularity_unit: str = "week",
    data_granularity_count: int = 1,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    budget_milli_node_hours: int = 8000,
    timestamp_split_column_name: str = "timestamp_split",
    weight_column: str = "weight",
    time_series_attribute_columns: List[str] = [],
    context_window: int = 0,
    export_evaluated_data_items: bool = False,
    export_evaluated_data_items_bigquery_destination_uri: Optional[str] = None,
    export_evaluated_data_items_override_destination: bool = False,
    quantiles: Optional[List[float]] = None,
    enable_probabilistic_inference: bool = False,
    validation_options: Optional[str] = None,
    predefined_split_column_name: Optional[str] = None,
    sync: bool = True,
):
    aiplatform.init(project=project, location=location)

    # Create training job
    forecasting_tide_job = aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob(
        display_name=display_name,
        optimization_objective="minimize-rmse",
    )

    # Retrieve existing dataset
    dataset = aiplatform.TimeSeriesDataset(dataset_id)

    # Run training job
    model = forecasting_tide_job.run(
        dataset=dataset,
        target_column=target_column,
        time_column=time_column,
        time_series_identifier_column=time_series_identifier_column,
        unavailable_at_forecast_columns=unavailable_at_forecast_columns,
        available_at_forecast_columns=available_at_forecast_columns,
        forecast_horizon=forecast_horizon,
        data_granularity_unit=data_granularity_unit,
        data_granularity_count=data_granularity_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        predefined_split_column_name=predefined_split_column_name,
        timestamp_split_column_name=timestamp_split_column_name,
        weight_column=weight_column,
        time_series_attribute_columns=time_series_attribute_columns,
        context_window=context_window,
        export_evaluated_data_items=export_evaluated_data_items,
        export_evaluated_data_items_bigquery_destination_uri=export_evaluated_data_items_bigquery_destination_uri,
        export_evaluated_data_items_override_destination=export_evaluated_data_items_override_destination,
        quantiles=quantiles,
        enable_probabilistic_inference=enable_probabilistic_inference,
        validation_options=validation_options,
        budget_milli_node_hours=budget_milli_node_hours,
        model_display_name=model_display_name,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

## 使用 REST 控制数据拆分

您可以控制在训练集、验证集和测试集之间拆分训练数据的方式。使用拆分列手动指定每一行的数据拆分，并将其作为 JSON 请求的 `inputDataConfig` 中的 `PredefinedSplit`[`Split` 对象](../../../reference/rest/v1/projects.locations.trainingPipelines.md#InputDataConfig)的一部分提供。

`DATA_SPLIT_COLUMN` 是包含数据拆分值（`TRAIN`、`VALIDATION`、`TEST`）的列。

```json
"predefinedSplit": {
  "key": DATA_SPLIT_COLUMN
},
```

[详细了解](../data-splits.md)数据拆分。

## 使用 REST 配置滚动窗口策略

提供 `windowConfig` 对象以配置用于生成预测窗口的滚动窗口策略。默认策略是 `maxCount`。

- 如需使用 `maxCount` 选项，请将以下内容添加到 JSON 请求的 `trainingTaskInputs` 中。`MAX_COUNT_VALUE` 表示最大窗口数。

  ```json
    "windowConfig": {
      "maxCount": MAX_COUNT_VALUE
    },
    ```
  ```
- 如需使用 `strideLength` 选项，请将以下内容添加到 JSON 请求的 `trainingTaskInputs` 中。`STRIDE_LENGTH_VALUE` 表示步幅的值。

  ```json
    "windowConfig": {
      "strideLength": STRIDE_LENGTH_VALUE
    },
    ```
  ```
- 如需使用 `column` 选项，请将以下内容添加到 JSON 请求的 `trainingTaskInputs` 中。`COLUMN_NAME` 是指具有 `True` 或 `False` 值的列的名称。

  ```json
    "windowConfig": {
      "column": "COLUMN_NAME"
    },
    ```
  ```

如需了解详情，请参阅[滚动窗口策略](../forecasting-parameters.md#rolling-window-strategies)。

## 后续步骤

- [评估模型](evaluate-model.md)。
