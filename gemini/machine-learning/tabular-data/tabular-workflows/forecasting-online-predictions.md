---
title: "获取预测模型的在线推理结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-online-predictions?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供在线推理和批量推理这两个选项，用来通过经过训练的预测模型来预测未来的值。

在线推理是同步请求。如果您要发出请求以响应应用输入，或者在其他需要及时推理的情况下，可以使用在线推理。

批量推理请求是异步请求。如果您不需要立即响应并且希望使用单个请求处理累积的数据，可使用批量推理。

本页面介绍如何使用在线推理来预测未来的值。如需了解如何使用批量推理来预测值，请参阅[获取预测模型的批量推理结果](forecasting-batch-predictions.md)。

您必须先将模型部署到端点，然后才能使用模型进行推理。端点是一组物理资源。

您可以请求说明而不是推理。解释的局部特征重要性值可以表示每个特征对推理结果的贡献程度。如需查看概念性概览，请参阅[用于预测的特征归因](../forecasting-explanations.md)。

如需了解在线推理的价格，请参阅 [Tabular Workflows 的价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction-prices)。

## 准备工作

在发出在线推理请求之前，您必须先[训练](forecasting-train.md)模型。

## 创建或选择端点

使用函数 [`aiplatform.Endpoint.create()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_create) 创建端点。如果您已有端点，请使用 [`aiplatform.Endpoint()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn) 函数进行选择。

以下代码提供了一个示例：

```python
# Import required modules
from google.cloud import aiplatform
from google.cloud.aiplatform import models

PROJECT_ID = "PROJECT_ID"
REGION = "REGION"

# Initialize the Vertex SDK for Python for your project.
aiplatform.init(project=PROJECT_ID, location=REGION)
endpoint = aiplatform.Endpoint.create(display_name='ENDPOINT_NAME')
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `REGION`：您使用 Gemini Enterprise Agent Platform 的区域。
- `ENDPOINT_NAME`：端点的显示名称。

## 选择经过训练的模型

使用 [`aiplatform.Model()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model?hl=zh-cn) 函数选择经过训练的模型：

```python
# Create reference to the model trained ahead of time.
model_obj = models.Model("TRAINED_MODEL_PATH")
```

替换以下内容：

- `TRAINED_MODEL_PATH`：例如 `projects/PROJECT_ID/locations/REGION/models/[TRAINED_MODEL_ID]`

## 将模型部署到端点

使用 [`deploy()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_deploy) 函数将模型部署到端点。以下代码提供了一个示例：

```python
deployed_model = endpoint.deploy(
    model_obj,
    machine_type='MACHINE_TYPE',
    traffic_percentage=100,
    min_replica_count='MIN_REPLICA_COUNT',
    max_replica_count='MAX_REPLICA_COUNT',
    sync=True,
    deployed_model_display_name='DEPLOYED_MODEL_NAME',
)
```

替换以下内容：

- `MACHINE_TYPE`：例如 `n1-standard-8`。[详细了解机器类型](../../predictions/configure-compute.md)。
- `MIN_REPLICA_COUNT`：此部署的最小节点数。
  您可以根据推理负载的需要增加或减少节点数，但数量不得超过节点数上限，且绝不得低于此下限。此值必须大于或等于 1。如果您不设置 `min_replica_count` 变量，则该值将默认为 `1`。
- `MAX_REPLICA_COUNT`：此部署的节点数上限。
  您可以根据推理负载的需要增加或减少节点数，但数量不能超过此上限，且绝不能低于节点数下限。如果您不设置 `max_replica_count` 变量，则节点数上限将设置为 `min_replica_count` 的值。
- `DEPLOYED_MODEL_NAME`：`DeployedModel` 的名称。您还可以将 `Model` 的显示名称用于 `DeployedModel`。

模型部署可能需要大约十分钟时间。

## 获取在线推理结果

如需获取推理，请使用 [`predict()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_predict) 函数并提供一个或多个输入实例。以下代码展示了一个示例：

```python
predictions = endpoint.predict(instances=[{...}, {...}])
```

每个输入实例都是一个 Python 字典，它具有训练模型所用的架构。它必须包含两类键值对：一类是“预测时可用”的键值对，需与时间列对应；另一类是“预测时不可用”的键值对，需包含目标推理列的历史值。Gemini Enterprise Agent Platform 要求每个输入实例属于单个时序。实例中键值对的顺序并不重要。

输入实例存在以下限制条件：

- 预测时可用键值对必须都具有相同的数据点数量。
- 预测不可用键值对必须都具有相同的数据点数量。
- 预测时可用键值对的数据点数量必须至少与预测时不可用键值对的数据点数量相同。

如需详细了解预测中使用的列类型，请参阅[特征类型和预测时的可用性](../forecasting-parameters.md#feature-type)。

以下代码演示了一组（两个）输入实例。`Category` 列包含属性数据。`Timestamp` 列包含预测时可用的数据。三个数据点是上下文数据，两个数据点是范围数据。`Sales` 列包含预测时不可用的数据。三个数据点都是上下文数据。如需了解如何在预测中使用上下文和范围，请参阅[预测范围、上下文窗口和预测窗口](../forecasting-parameters.md#forecast-window)。

```text only
instances=[
  {
    # Attribute
    "Category": "Electronics",
    # Available at forecast: three days of context, two days of horizon
    "Timestamp": ['2023-08-03', '2023-08-04', '2023-08-05', '2023-08-06', '2023-08-07'],
    # Unavailable at forecast: three days of context
    "Sales": [490.50, 325.25, 647.00],
  },
  {
    # Attribute
    "Category": "Food",
    # Available at forecast: three days of context, two days of horizon
    "Timestamp": ['2023-08-03', '2023-08-04', '2023-08-05', '2023-08-06', '2023-08-07'],
    # Unavailable at forecast: three days of context
    "Sales": [190.50, 395.25, 47.00],
  }
])
```

对于每个实例，Gemini Enterprise Agent Platform 会返回 `Sales` 的两个推理结果作为响应，分别对应两个预测期时间戳（“2023-08-06”和“2023-08-07”）。

为获得最佳性能，每个输入实例中上下文数据点的数量和范围数据点的数量必须与模型训练时使用的上下文和范围长度一致。如果不一致，Gemini Enterprise Agent Platform 会填充或截断实例，使之与模型的大小相匹配。

如果输入实例中的上下文数据点数量小于或大于用于模型训练的上下文数据点数量，请确保此数据点数量在所有预测时可用键值对和所有预测时不可用键值对之间保持一致。

例如，假设一个模型用四天的上下文数据和两天的范围数据进行训练。只需使用三天的上下文数据即可发出推理请求。在这种情况下，预测时不可用键值对包含三个值。预测时可用键值对必须包含五个值。

## 在线推理的输出

Gemini Enterprise Agent Platform 在 `value` 字段中提供在线推理输出：

```text only
{
  'value': [...]
}
```

推理响应的长度取决于模型训练中使用的预测期以及输入实例的预测期。推理响应的长度是这两个值中的最小值。

请参考以下示例：

- 用于训练模型的 `context` = `15`，`horizon` = `50`。输入实例的 `context` = `15`，`horizon` = `20`。推理响应的长度为 `20`。
- 用于训练模型的 `context` = `15`，`horizon` = `50`。输入实例的 `context` = `15`，`horizon` = `100`。推理响应的长度为 `50`。

### TFT 模型的在线推理输出

对于使用 [Temporal Fusion Transformer (TFT)](../forecasting-parameters.md#training-methods) 训练的模型，除了 `value` 字段中的推理之外，Gemini Enterprise Agent Platform 还提供 TFT 可解释性 `tft_feature_importance`：

```scdoc
{
  "tft_feature_importance": {
    "attribute_weights": [...],
    "attribute_columns": [...],
    "context_columns": [...],
    "context_weights": [...],
    "horizon_weights": [...],
    "horizon_columns": [...]
  },
  "value": [...]
}
```

- `attribute_columns`：预测特征（[时间不变](../forecasting-parameters.md#feature-type)）。
- `attribute_weights`：与每个 `attribute_columns` 关联的权重。
- `context_columns`：预测特征，其[上下文窗口](../forecasting-parameters.md#forecast-window)值用作 TFT 长/短期记忆(LSTM) 编码器的输入。
- `context_weights`：与预测实例的每个 `context_columns` 关联的特征重要性权重。
- `horizon_columns`：预测特征，其[预测范围](../forecasting-parameters.md#forecast-window)值用作 TFT 长短期记忆 (LSTM) 解码器的输入。
- `horizon_weights`：与预测实例的每个 `horizon_columns` 关联的特征重要性权重。

### 针对分位数损失进行了优化的模型的在线推理输出

对于针对[分位数损失](../forecasting-parameters.md#optimization-objectives)进行了优化的模型，Gemini Enterprise Agent Platform 提供以下在线推理输出：

```scdoc
{
  "value": [...],
  "quantile_values": [...],
  "quantile_predictions": [...]
}
```

- `value`：如果您的分位数集包含中位数，则 `value` 是中位数处的推理值。否则，`value` 是该集合中最低分位数对应的推理值。例如，如果分位数集为 `[0.1, 0.5, 0.9]`，则 `value` 是分位数 `0.5` 的推理值。如果分位数集为 `[0.1, 0.9]`，则 `value` 是分位数 `0.1` 的推理值。
- `quantile_values`：分位数的值，在模型训练期间设置此值。
- `quantile_predictions`：与 quantile_values 关联的推理值。

例如，假设一个目标列为销售价值的模型。分位数值定义为 `[0.1, 0.5, 0.9]`。Gemini Enterprise Agent Platform 会返回以下分位数推理值：`[4484, 5615, 6853]`。在这里，分位数集包括中位数，因此 `value` 是分位数 `0.5` 的推理结果 (`5615`)。您可以按如下方式解读分位数推理结果：

- `P(sales value < 4484)` = 10%
- `P(sales value < 5615)` = 50%
- `P(sales value < 6853)` = 90%

### 使用概率推理的模型的在线推理输出

如果模型使用概率推理，则 `value` 字段包含优化目标的最小化器。例如，如果优化目标为 `minimize-rmse`，则 `value` 字段包含平均值。 如果优化目标为 `minimize-mae`，则 `value` 字段包含中位数值。

如果您的模型使用分位数进行概率推理，那么除了提供优化目标的最小值解之外，Gemini Enterprise Agent Platform 还会提供分位数值及其推理结果。分位数值是在模型训练期间设置的。分位数推理是与分位数值关联的推理值。

## 获取在线说明

如需获取说明，请使用 [`explain()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_explain) 函数并提供一个或多个输入实例。以下代码展示了一个示例：

```python
explanations = endpoint.explain(instances=[{...}, {...}])
```

对于在线推理和在线说明，输入实例的格式是相同的。如需了解详情，请参阅[获取在线推理结果](../../../index.md#get-inferences)。

如需从概念上大致了解特征归因，请参阅[用于预测的特征归因](../forecasting-explanations.md)。

## 在线说明的输出

以下代码演示了如何输出说明结果：

```python
# Import required modules
import json
from google.protobuf import json_format

def explanation_to_dict(explanation):
  """Converts the explanation proto to a human-friendly json."""
  return json.loads(json_format.MessageToJson(explanation._pb))

for response in explanations.explanations:
  print(explanation_to_dict(response))
```

说明结果的格式如下：

```scdoc
{
  "attributions": [
    {
      "baselineOutputValue": 1.4194682836532593,
      "instanceOutputValue": 2.152980089187622,
      "featureAttributions": {
        ...
        "store_id": [
          0.007947325706481934
        ],
        ...
        "dept_id": [
          5.960464477539062e-08
        ],
        "item_id": [
          0.1100526452064514
        ],
        "date": [
          0.8525647521018982
        ],
        ...
        "sales": [
          0.0
        ]
      },
      "outputIndex": [
        2
      ],
      "approximationError": 0.01433318599207033,
      "outputName": "value"
    },
    ...
  ]
}
```

`attributions` 元素的数量取决于模型训练中使用的范围以及输入实例的范围。元素数量是这两个值中的最小值。

`attributions` 元素中的 `featureAttributions` 字段包含一个值，对应输入数据集中的每一列。Gemini Enterprise Agent Platform 会为所有类型的特征生成说明：属性、预测时可用和预测时不可用。如需详细了解 `attributions` 元素的字段，请参阅[归因](../../../reference/rest/v1/ModelExplanation.md#attribution)。

## 删除端点

使用 [`undeploy_all()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_undeploy_all) 和 [`delete()`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_delete) 函数删除端点。以下代码展示了一个示例：

```python
endpoint.undeploy_all()
endpoint.delete()
```

## 后续步骤

- 了解[在线推理的价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction-prices)。
