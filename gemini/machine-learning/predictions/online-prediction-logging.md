---
title: "使用在线推理日志记录"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging?hl=zh-cn
---

对于 AutoML 表格模型、AutoML Image 模型和自定义训练模型，您可以在模型部署或端点创建期间启用或停用推理日志。本页面介绍了不同类型的可用推理日志，以及如何启用或停用这些日志。

## 推理日志的类型

您可以使用多种类型的推理日志从推理节点获取信息：

- **容器日志记录**，用于将来自推理节点的 `stdout` 和 `stderr` 信息流记录到 [Cloud Logging](https://docs.cloud.google.com/logging/docs/overview?hl=zh-cn) 中。调试需要这些日志。

  > **注意：**Python 中的默认日志记录行为会将输出发送到 `stderr`，这些输出在 Cloud Logging 中将显示为 `ERROR` 级别。如果您希望容器日志在 `INFO` 级别显示，请配置容器日志记录以将输出发送到 `stdout`。如需了解详情，请参阅 Python [日志记录处理程序](https://docs.python.org/3/library/logging.handlers.html)教程和 Python [Logging 食谱集](https://docs.python.org/3/howto/logging-cookbook.html)。

  容器 `stdout` 和 `stderr` 收集以异步方式运行，因此日志写入不会延迟或阻止推理请求。如果推理副本生成大量日志，或者在向 Cloud Logging 发送日志时遇到暂时性延迟，则在副本继续提供预测服务时，可能会丢弃一些 `stdout` 和 `stderr` 条目。如果您的工作负载要求记录每个推理日志条目，请[直接将日志写入 Cloud Logging](../../index.md#direct-cloud-logging)。

  - 在 `v1` 服务端点上，容器日志记录默认处于启用状态。您可以在部署模型时停用它。您也可以在[变更](../../reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md)已部署的模型时停用或启用日志记录。
  - 在 `v1beta1` 服务端点上，容器日志记录默认处于停用状态。您可以在部署模型时启用它。您也可以在[变更](../../reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md)已部署的模型时停用或启用日志记录。

- **访问日志记录**，用于将每个请求的时间戳和延迟时间等信息记录到 Cloud Logging 中。

  在 `v1` 和 `v1beta1` 服务端点上，访问日志记录默认处于停用状态。您可以在将模型部署到端点时启用访问日志记录。
- **请求-响应日志记录**，用于将在线推理请求和响应的样本记录到 BigQuery 表中。

  您可以通过创建或修补推理端点来启用请求-响应日志记录。

您可以单独启用或停用各种类型的日志。

## 推理日志设置

您可以在创建端点、将模型部署到端点或变更已部署的模型时启用或停用在线推理日志。

如需更新访问日志的设置，您必须[取消部署模型](../../reference/rest/v1/projects.locations.endpoints/undeployModel.md)，然后使用新设置重新部署模型。您可以更新容器日志的设置，而无需重新部署模型。

以较高的每秒查询次数 (QPS) 进行的在线推理可能会生成大量日志，而这些日志要按照 [Cloud Logging 价格](https://cloud.google.com/stackdriver/pricing?hl=zh-cn#logging-costs)计费。如需估算在在线推理日志的价格，请参阅[估算日志记录的账单](https://docs.cloud.google.com/stackdriver/estimating-bills?hl=zh-cn)。如需降低此费用，您可以停用推理日志记录。

### 启用和停用推理日志

以下示例重点说明了修改默认日志设置的位置：

### 控制台

在Google Cloud 控制台中将模型部署到端点或创建新端点时，您可以在**日志记录**步骤中指定要启用的推理日志的类型。选中相应复选框可启用**访问日志记录** (Access logging) 或**容器日志记录** (Container logging)，清除相应复选框可停用这些日志。

使用 REST API 更新容器日志的设置。

使用 REST API 启用请求-响应日志记录。Google Cloud 控制台和 gcloud CLI 不支持请求-响应日志记录配置。

如需了解有关如何部署模型的更多信息，请参阅[使用 Google Cloud 控制台部署模型](deploy-model-console.md)。

### gcloud

如需更改在已部署模型中针对其启用日志的默认行为，请在 `gcloud` 命令中添加标志：

### `v1` 服务端点

运行 [`gcloud ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model?hl=zh-cn)：

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --accelerator=count=2,type=nvidia-tesla-t4 \
  --disable-container-logging \
  --enable-access-logging
```

### `v1beta1` 服务端点

运行 [`gcloud beta ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/endpoints/deploy-model?hl=zh-cn)：

```bash
gcloud beta ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --accelerator=count=2,type=nvidia-tesla-t4 \
  --enable-access-logging \
  --enable-container-logging
```

使用 REST API 更新容器日志的设置。

使用 REST API 启用请求-响应日志记录。Google Cloud 控制台和 gcloud CLI 不支持请求-响应日志记录配置。

如需详细了解如何部署模型，请参阅[使用 Agent Platform API 部署模型](deploy-model-api.md)。

### REST

如需更改在已部署模型中针对其启用日志的默认行为，请将相关字段设置为 `True`：

### `v1` 服务端点

如需停用**容器日志记录**，请在调用 [`projects.locations.endpoints.deployModel`](../../reference/rest/v1/projects.locations.endpoints/deployModel.md) 或 [`projects.locations.endpoints.mutateDeployedModel`](../../reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md) 时将 `disableContainerLogging` 字段设置为 `True`。

如需启用**访问日志记录**，请在使用 [`projects.locations.endpoints.deployModel`](../../reference/rest/v1/projects.locations.endpoints/deployModel.md) 部署模型时，将 `enableAccessLogging` 设置为 `True`。

### `v1beta1` 服务端点

如需启用**容器日志记录**，请在调用 [`projects.locations.endpoints.deployModel`](../../reference/rest/v1/projects.locations.endpoints/deployModel.md) 或 [`projects.locations.endpoints.mutateDeployedModel`](../../reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md) 时将 `enableContainerLogging` 字段设置为 `True`。

如需启用**访问日志记录**，请在使用 [`projects.locations.endpoints.deployModel`](../../reference/rest/v1beta1/projects.locations.endpoints/deployModel.md) 部署模型时，将 `enableAccessLogging` 设置为 `True`。

如需详细了解如何部署模型，请参阅[使用 Agent Platform API 部署模型](deploy-model-api.md)。

**请求-响应日志记录**

只有在使用 [`projects.locations.endpoints.create`](../../reference/rest/v1/projects.locations.endpoints/create.md) 创建端点或使用 [`projects.locations.endpoints.patch`](../../reference/rest/v1/projects.locations.endpoints/patch.md) 修补现有端点时才能启用请求-响应日志记录。

请求-响应日志记录是在端点级别完成的，因此系统会记录发送到同一端点下所有已部署模型的请求。

创建或修补端点时，请使用以下条目填充[端点资源](../../reference/rest/v1/projects.locations.endpoints.md)的 `predictRequestResponseLoggingConfig` 字段：

- `enabled`：设置为 `True` 以启用请求-响应日志记录。
- `samplingPercentage`：此标志表示介于 0 和 1 之间的一个数字，用于定义要记录的请求的比例。例如，将此值设置为 `1` 以便记录所有请求，或设置为 `0.1` 以便记录 10% 的请求。
- [`BigQueryDestination`](../../reference/rest/v1/BigQueryDestination.md)：用于日志记录的 BigQuery 表。如果仅指定项目名称，则系统会创建名为 `logging_ENDPOINT_DISPLAY_NAME_ENDPOINT_ID` 的新数据集，其中 `ENDPOINT_DISPLAY_NAME` 遵循 [BigQuery 命名规则](https://docs.cloud.google.com/bigquery/docs/datasets?hl=zh-cn#dataset-naming)。如果您未指定表名称，则系统会创建名为 `request_response_logging` 的新表。

  BigQuery 表的架构应如下所示：

  | 字段名称 | 类型 | 模式 |
  | --- | --- | --- |
  | `endpoint` | STRING | 可以为空 |
  | `deployed_model_id` | STRING | 可以为空 |
  | `logging_time` | TIMESTAMP | 可以为空 |
  | `request_id` | NUMERIC | 可以为空 |
  | `request_payload` | STRING | REPEATED |
  | `response_payload` | STRING | REPEATED |

下面是一个示例配置：

```
{
   "predict_request_response_logging_config": {
     "enabled": true,
     "sampling_rate": 0.5,
     "bigquery_destination": {
       "output_uri": "bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
     }
   }
}
```

## 针对专用端点和 Private Service Connect 端点的推理请求-响应日志记录

对于[专用端点](../general/deployment.md#create-dedicated-endpoint)和 [Private Service Connect](private-service-connect.md) 端点，您可以使用请求-响应日志记录功能来记录 TensorFlow、PyTorch、sklearn 和 XGBoost 模型的请求和响应载荷（大小不超过 10 MB，较大的载荷会自动跳过）。

请求-响应日志记录仅适用于 [`predict`](../../reference/rest/v1/projects.locations.endpoints/predict.md) 和 [`rawPredict`](../../reference/rest/v1/projects.locations.endpoints/rawPredict.md) 方法。

要启用请求-响应日志记录，请使用以下条目填写[端点资源](../../reference/rest/v1/projects.locations.endpoints.md)的 [`predictRequestResponseLoggingConfig`](../../reference/rest/v1/projects.locations.endpoints.md#PredictRequestResponseLoggingConfig) 字段：

- `enabled`：设置为 `True` 以启用请求-响应日志记录。
- `samplingRate`：要记录的请求和响应的比例。设置为大于 0 且小于或等于 1 的数字。例如，将此值设置为 `1` 以便记录所有请求，或设置为 `0.1` 以便记录 10% 的请求。
- [`BigQueryDestination`](../../reference/rest/v1/BigQueryDestination.md)：输出内容的 BigQuery 位置，以项目或表的 URI 形式表示。

以下是用于创建启用请求-响应日志记录的专用端点的配置示例：

```bash
curl -X POST \
-H "Content-Type: application/json" \
-H "Authorization: Bearer `gcloud auth print-access-token`" https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints \
-d '{displayName: "ENDPOINT_NAME", \
     dedicatedEndpointEnabled: true, \
     predictRequestResponseLoggingConfig: { \
       enabled: true, \
       samplingRate: 1.0, \
       bigqueryDestination: { \
          outputUri:"bq://PROJECT_ID" \
       } \
     } \
   }'
```

替换以下内容：

- `LOCATION_ID`：您在其中使用 Agent Platform 的区域。
- `PROJECT_NUMBER`：您的 Google Cloud项目的项目编号。
- `ENDPOINT_NAME`：端点的显示名称。
- `PROJECT_ID`： Google Cloud 项目的项目 ID。

以下是创建 Private Service Connect 端点并启用请求-响应日志记录功能的配置示例：

```bash
curl -X POST \
-H "Content-Type: application/json" \
-H "Authorization: Bearer `gcloud auth print-access-token`" https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints \
-d '{displayName: "ENDPOINT_NAME", \
     privateServiceConnectConfig: { \
       enablePrivateServiceConnect: true, \
       projectAllowlist: ["ALLOWED_PROJECTS"] \
     }, \
     predictRequestResponseLoggingConfig: { \
       enabled: true, \
       samplingRate: 1.0, \
       bigqueryDestination: { \
          outputUri:"bq://PROJECT_ID" \
       } \
     } \
   }'
```

替换以下内容：

- `ALLOWED_PROJECTS`：以英文逗号分隔的 Google Cloud项目 ID 的列表，每个项目 ID 都用英文引号括起来。例如 `["PROJECTID1", "PROJECTID2"]`。
  如果某个项目未包含在此列表中，您将无法从该项目向 Agent Platform 端点发送推理请求。请务必在此列表中添加 `VERTEX_AI_PROJECT_ID`，以便您可以从端点所在的同一项目中调用该端点。

## 请求-响应日志记录和 Model Monitoring v1

请求-响应日志记录和 [Model Monitoring v1](../model-monitoring/overview.md) 在后端使用相同的 BigQuery 表来记录传入的请求。为防止此 BigQuery 表发生意外更改，请在同时使用这两种功能时实施以下限制：

- 如果端点启用了模型监控，则不能对同一端点启用请求-响应日志记录。
- 如果在同一端点上同时启用了请求-响应日志记录和模型监控，则将无法更改请求-响应日志记录配置。

## 直接将日志写入 Cloud Logging

标准容器 `stdout` 和 `stderr` 日志记录专为操作调试而设计。如果推理副本生成大量日志，或者在向 Cloud Logging 发送日志时遇到暂时性延迟，则可能会丢弃一些 `stdout` 和 `stderr` 条目，而不是延迟或阻止推理请求。如果您的[自定义容器](custom-container-requirements.md)工作负载要求不间断地记录每个请求的日志条目，请将已部署的模型配置为使用[自定义服务账号](../general/custom-service-account.md)，并将日志条目直接发送到 Cloud Logging。

如需确保已部署模型的自定义服务账号具有直接向 Cloud Logging 写入日志条目所需的权限，请让管理员向已部署模型的自定义服务账号授予项目的 [Logs Writer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.logWriter) (`roles/logging.logWriter`) IAM 角色。

> **重要提示：**您必须向已部署模型的自定义服务账号（而不是向您的用户账号）授予此角色。如果未能向正确的主账号授予此角色，可能会导致权限错误。

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)向已部署模型的自定义服务账号授予所需的权限。

将自定义服务账号附加到已部署的模型后，在自定义容器中使用后台线程或异步任务，通过 Cloud Logging API 中的 [`entries.write`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/write?hl=zh-cn) 方法写入结构化日志条目。

标准 Cloud Logging 客户端库不会自动检测 [Agent Platform `AIP_*` 环境变量](custom-container-requirements.md#aip-variables)，因此它们会记录通用资源类型，例如 `global`。因此，在过滤 `resource.type="aiplatform.googleapis.com/Endpoint"` 时，这些条目与查询或[日志接收器](https://docs.cloud.google.com/logging/docs/routing/overview?hl=zh-cn#sinks)（用于将匹配的日志路由到支持的目标位置）不匹配。

在 `entries.write` 请求中，传递显式 [`aiplatform.googleapis.com/Endpoint`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/Endpoint) 受监控的资源，并设置以下 `resource.labels` 字段：

- 将 `endpoint_id` 设置为 `AIP_ENDPOINT_ID` 的值。
- 使用 `AIP_PROJECT_NUMBER` 将 `resource_container` 设置为 `projects/PROJECT_NUMBER`。
- 将 `location` 设置为端点的区域，例如 `us-central1`。

由于 Agent Platform 不会自动为区域设置 `AIP_*` 环境变量，因此请在上传模型时通过 [`containerSpec.env`](../../reference/rest/v1/ModelContainerSpec.md#FIELDS.env) 等方式将区域显式传递给容器。如需匹配标准 Agent Platform 容器日志过滤条件，还需设置 `LogEntry` `labels` 字段，其中键 `deployed_model_id` 设置为 `AIP_DEPLOYED_MODEL_ID` 的值，键 `replica_id` 设置为 `HOSTNAME` 的值。

如果您的自定义容器固定了特定的 `protobuf` 或 `grpcio` 版本，或者运行异步 HTTP 堆栈，您可以通过 HTTPS 向 `https://logging.googleapis.com/v2/entries:write` 发送批量 JSON 请求，从而避免客户端库软件包冲突。使用容器的现有 HTTP 和身份验证库以及 `https://www.googleapis.com/auth/logging.write` OAuth 2.0 范围对这些请求进行身份验证，或通过设置 `GOOGLE_CLOUD_DISABLE_GRPC=true` 将 Cloud Logging 客户端库配置为使用 REST 传输。

## 后续步骤

- [估算在线推理日志记录的价格](https://docs.cloud.google.com/stackdriver/estimating-bills?hl=zh-cn)。
- [使用 Google Cloud 控制台](deploy-model-console.md)或[使用 Agent Platform API](deploy-model-api.md) 部署模型。
- 了解[如何创建 BigQuery 表](https://docs.cloud.google.com/bigquery/docs/tables?hl=zh-cn)。
