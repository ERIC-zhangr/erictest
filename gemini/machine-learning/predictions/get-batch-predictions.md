---
title: "从自定义训练模型获取批量推理结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions?hl=zh-cn
---

本页面介绍了如何使用 Google Cloud 控制台或 Agent Platform API 从自定义训练模型获取批量推理结果。

如要发出批量推理请求，您需要指定[输入源](../../index.md#input_data_requirements)和 Gemini Enterprise Agent Platform 存储批量推理结果的输出位置（[Cloud Storage](https://docs.cloud.google.com/storage/docs/introduction?hl=zh-cn) 或 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction?hl=zh-cn)）。

## 限制和要求

获取批量推理结果时，需考虑以下限制和要求：

- 为了尽量减少处理时间，您的输入和输出位置必须位于相同的单区域或多区域。例如，如果输入位于 `us-central1`，则输出可以位于 `us-central1` 或 `US`，但不能位于 `europe-west4`。如需了解详情，请参阅 [Cloud Storage 位置](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn)和 [BigQuery 位置](https://docs.cloud.google.com/bigquery/docs/locations?hl=zh-cn)。
- 您的输入和输出还必须与模型位于相同的单区域或多区域。
- 与在线推理不同，批量推理作业不会[自动扩缩](../general/deployment.md#scaling)。由于预先知道所有输入数据，因此系统会在作业开始时便将数据划分到每个副本。系统会使用 `starting_replica_count` 参数。系统会忽略 `max_replica_count` 参数。
- BigQuery ML 模型不是自定义训练的模型。不过，在以下条件下，您可以使用本页面中的信息从 BigQuery ML 模型获取批量推理结果：

  - BigQuery ML 模型必须在 Gemini Enterprise Agent Platform Model Registry 中注册。
  - 如需将 BigQuery 表用作输入，您必须使用 Agent Platform API 将 [`InstanceConfig.instanceType`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md#instanceconfig) 设置为 `"object"`。

- 批量推理模型的加载过程会在大约 40 分钟后超时。如果您看到以下错误消息，请使用较小的模型进行批量推理：
  `Error: model server never became ready. Please validate that your model file or container configuration are valid.`
- 自定义服务账号仅支持模型服务器，不支持执行数据读写操作（从 Cloud Storage 和 BigQuery 读取数据以及向 Cloud Storage 和 BigQuery 写入数据）的批量推理客户端。

## 输入数据要求

批量请求的输入指定要发送到模型进行推理的内容。我们支持以下输入格式：

> **注意：**Gemini Enterprise Agent Platform 会先将输入转换为 JSON 实例，然后再将其发送到推理容器。请确保您的容器接受实例（如[自定义容器要求](custom-container-requirements.md#inference)中所述）。

> **注意**：对于 [PyTorch 预构建容器](pre-built-containers.md#pytorch)，Gemini Enterprise Agent Platform 会先将每个实例封装在 `data` 字段中，然后再将其发送到容器。这是因为 TorchServe 的默认处理程序预期每个实例都封装在 `data` 字段中。

### JSON 行

使用一个 [JSON Lines](https://jsonlines.org/) 文件来指定需要进行推理的输入实例的列表。将文件存储在 Cloud Storage 存储桶中。

**示例 1**

以下示例显示了一个 JSON 行文件，其中每行包含一个数组：

```json
[1, 2, 3, 4]
[5, 6, 7, 8]
```

以下是通过 HTTP 请求正文发送到容器的内容：

### 所有其他容器

```
{"instances": [ [1, 2, 3, 4], [5, 6, 7, 8] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [1, 2, 3, 4] },
{ "data": [5, 6, 7, 8] } ]}
```

**示例 2**

以下示例显示 JSON 行文件，其中每行包含一个对象。

```json
{ "values": [1, 2, 3, 4], "key": 1 }
{ "values": [5, 6, 7, 8], "key": 2 }
```

以下是通过 HTTP 请求正文发送到容器的内容。请注意，系统会将同一请求正文发送到所有容器。

```json
{"instances": [
  { "values": [1, 2, 3, 4], "key": 1 },
  { "values": [5, 6, 7, 8], "key": 2 }
]}
```

**示例 3**

对于 PyTorch 预构建容器，请确保按照 TorchServe 默认处理程序的要求将每个实例封装在 `data` 字段中：Gemini Enterprise Agent Platform 不会为您封装实例。例如：

```json
{ "data": { "values": [1, 2, 3, 4], "key": 1 } }
{ "data": { "values": [5, 6, 7, 8], "key": 2 } }
```

以下是通过 HTTP 请求正文发送到推理容器的内容：

```json
{"instances": [
  { "data": { "values": [1, 2, 3, 4], "key": 1 } },
  { "data": { "values": [5, 6, 7, 8], "key": 2 } }
]}
```

### TFRecord

以 [TFRecord 格式](https://www.tensorflow.org/guide/data?hl=zh-cn#consuming_tfrecord_data)保存输入实例。您可以选择使用 Gzip 压缩 TFRecord 文件。将 TFRecord 文件存储在 Cloud Storage 存储桶中。

Agent Platform 将 TFRecord 文件中的每个实例读取为二进制文件，然后使用名为 `b64` 的单个键对实例进行 base64 编码，使其成为 JSON 对象。

以下是通过 HTTP 请求正文发送到容器的内容：

### 所有其他容器

```
{"instances": [
{ "b64": "b64EncodedASCIIString" },
{ "b64": "b64EncodedASCIIString" } ]}
```

### PyTorch 容器

```
{"instances": [ { "data": {"b64": "b64EncodedASCIIString" } }, { "data": {"b64": "b64EncodedASCIIString" } }
]}
```

确保您的容器知道如何解码实例。

### CSV

在 CSV 文件中每行指定一个输入实例。第一行必须是标题行。您必须将所有字符串用英文双引号 (") 括起来。Agent Platform 不接受包含换行符的单元值。不带英文引号的值会被读取为浮点数。

以下示例展示了包含两个输入实例的 CSV 文件：

```c#
"input1","input2","input3"
0.1,1.2,"cat1"
4.0,5.0,"cat2"
```

以下是通过 HTTP 请求正文发送到容器的内容：

### 所有其他容器

```
{"instances": [ [0.1,1.2,"cat1"], [4.0,5.0,"cat2"] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [0.1,1.2,"cat1"] },
{ "data": [4.0,5.0,"cat2"] } ]}
```

### 文件列表

创建一个文本文件，其中每一行是一个文件的 Cloud Storage URI。Agent Platform 将每个文件的内容读取为二进制文件，然后使用名为 `b64` 的单个键对实例进行 base64 编码，使其成为 JSON 对象。

如果您打算使用 Google Cloud 控制台来获取批量推理结果，请将文件列表直接粘贴到 Google Cloud 控制台中。否则，请将列表保存在 Cloud Storage 存储桶中。

以下示例展示了包含两个输入实例的文件列表：

```text only
gs://path/to/image/image1.jpg
gs://path/to/image/image2.jpg
```

以下是通过 HTTP 请求正文发送到容器的内容：

### 所有其他容器

```
{ "instances": [
{ "b64": "b64EncodedASCIIString" },
{ "b64": "b64EncodedASCIIString" } ]}
```

### PyTorch 容器

```
{ "instances": [ { "data": { "b64": "b64EncodedASCIIString" } }, { "data": { "b64": "b64EncodedASCIIString" } }
]}
```

确保您的容器知道如何解码实例。

### BigQuery

将 BigQuery 表指定为 `projectId.datasetId.tableId`。
Agent Platform 将表中的每一行转换为 JSON 实例。

例如，如果您的表包含以下内容：

| 第 1 列 | 第 2 列 | 第 3 列 |
| --- | --- | --- |
| 1.0 | 3.0 | "Cat1" |
| 2.0 | 4.0 | "Cat2" |

以下是通过 HTTP 请求正文发送到容器的内容：

### 所有其他容器

```
{"instances": [ [1.0,3.0,"cat1"], [2.0,4.0,"cat2"] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [1.0,3.0,"cat1"] },
{ "data": [2.0,4.0,"cat2"] } ]}
```

以下是将 BigQuery 数据类型转换为 JSON 的方式：

| BigQuery 类型 | JSON 类型 | 示例值 |
| --- | --- | --- |
| 字符串 | 字符串 | "abc" |
| 整数 | 整数 | 1 |
| 浮点数 | 浮点数 | 1.2 |
| 数字 | 浮点数 | 4925.000000000 |
| 布尔值 | 布尔值 | true |
| TimeStamp | 字符串 | "2019-01-01 23:59:59.999999+00:00" |
| 日期 | 字符串 | "2018-12-31" |
| 时间 | 字符串 | "23:59:59.999999" |
| DateTime | 字符串 | "2019-01-01T00:00:00" |
| 录制 | 对象 | { "A": 1,"B": 2} |
| 重复类型 | 数组类型 | [1, 2] |
| 嵌套记录 | 对象 | {"A": {"a": 0}, "B": 1} |

## 分区数据

批量推理使用 MapReduce 将输入分片到每个副本。为了使用 MapReduce 功能，输入应该是可分区的。

Gemini Enterprise Agent Platform 会自动对 **BigQuery**、**文件列表**和 **JSON 行**输入进行分区。

Gemini Enterprise Agent Platform 不会自动对 **CSV** 文件进行分区，因为它们本身不适合分区。CSV 文件中的行不是自描述的，不是类型化的，而且可能包含新行。我们建议不要将 CSV 输入用于对吞吐量敏感的应用。

对于 **TFRecord** 输入，请务必将实例拆分为较小的文件，并使用通配符（例如 `gs://my-bucket/*.tfrecord`）将文件传递给作业，从而手动对数据进行分区。文件数量应至少为指定的副本数量。

## 过滤和转换输入数据

您可以通过在 [`BatchPredictionJob`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md) 请求中指定 [`instanceConfig`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md#instanceconfig) 来过滤和转换批量输入。

借助**过滤**功能，您可以从推理请求中排除输入数据中的某些字段，也可以仅将输入数据中的部分字段添加到推理请求中，而无需在推理容器中执行任何自定义预处理或后处理。如果输入数据文件具有模型不需要的额外列（例如键或其他数据），则此功能非常有用。

借助**转换**功能，您可以以 JSON `array` 或 `object` 格式将实例发送到容器。如需了解详情，请参阅 [`instanceType`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md#instanceconfig)。

例如，如果您的输入表包含以下内容：

| customerId | col1 | col2 |
| --- | --- | --- |
| 1001 | 1 | 2 |
| 1002 | 5 | 6 |

并且您指定了以下 `instanceConfig`：

```json
{
  "name": "batchJob1",
  ...
  "instanceConfig": {
    "excludedFields":["customerId"]
    "instanceType":"object"
  }
}
```

然后，推理请求中的实例将作为 JSON 对象发送，并且不包含 `customerId` 列：

```json
{"col1":1,"col2":2}
{"col1":5,"col2":6}
```

请注意，指定以下 `instanceConfig` 会产生相同的结果：

```json
{
  "name": "batchJob1",
  ...
  "instanceConfig": {
    "includedFields": ["col1","col2"]
    "instanceType":"object"
  }
}
```

有关如何使用特征过滤条件的演示，请参阅[使用特征过滤的自定义模型批量推理](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)笔记本。

## 请求批量推理

您可以使用 Google Cloud 控制台或 Agent Platform API 发出批量推理请求。批量推理任务可能需要一些时间才能完成，具体取决于提交的输入数据项数量。

当您请求批量推理时，推理容器将以用户提供的[自定义服务账号](../general/custom-service-account.md)身份运行。读取/写入操作（例如从数据源读取推理实例或写入推理结果）均使用 [Gemini Enterprise Agent Platform 服务代理](../general/access-control.md#service-agents)完成，默认情况下有权访问 BigQuery 和 Cloud Storage。

### Google Cloud 控制台

使用 Google Cloud 控制台请求批量推理。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**批量预测**页面。

[前往“批量预测”页面](https://console.cloud.google.com/agent-platform/batch-predictions?hl=zh-cn)

1. 点击**创建**以打开**新建批量预测**窗口。
2. 在**定义批量预测**部分，完成以下步骤：

  1. 为批量推理输入一个名称。
  2. 在**模型名称**部分，选择要用来执行该批量推理的模型的名称。
  3. 在**选择来源**部分，选择适用于[输入数据](../../index.md#input_data_requirements)的来源：

    - 如果您已将输入设置为 JSON 行、CSV 或 TFRecord 格式，请选择 **Cloud Storage 上的文件（JSON 行、CSV、TFRecord、TFRecord、Gzip）**。然后在**源路径**字段中指定输入文件。
    - 如果您使用文件列表作为输入，请选择 **Cloud Storage 上的文件（其他）**，然后将文件列表粘贴到下面的字段中。
    - 对于 BigQuery 输入，选择 **BigQuery 路径**。如果您选择 BigQuery 作为输入，则还必须选择 BigQuery 作为输出和 Google-managed encryption key。BigQuery 不支持将客户管理的加密密钥 (CMEK) 用作输入/输出。

  4. 在**目标路径**字段中，指定您希望 Agent Platform 存储批量推理输出的 Cloud Storage 目录。
  5. （可选）您可以勾选**为此模型启用特征归因**，以便在批量推理响应中获取[特征归因](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn)。然后点击**修改**以[配置说明设置](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations?hl=zh-cn)。（如果您之前为模型配置了说明设置，则修改说明设置是可选的，否则需要这样做。）
  6. 为批量推理作业指定计算选项：**计算节点数量**、[**机器类型**](configure-compute.md)，以及（可选）[**加速器类型**](configure-compute.md#gpus)和**加速器数量**。

3. 可选：适用于批量推理的[**模型监控**](../model-monitoring/overview.md)分析功能已推出[预览版](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。请参阅将偏差检测配置添加到批量推理作业的[前提条件](../model-monitoring/model-monitoring-batch-predictions.md#prerequisites)。

  1. 点击以**为此批量预测启用模型监控**。
  2. 选择**训练数据源**。 输入您选择的训练数据源的数据路径或位置。
  3. 可选：在**提醒阈值**下，指定触发提醒的阈值。
  4. 在**邮件通知**部分，输入一个或多个以逗号分隔的电子邮件地址，以便在模型超出提醒阈值时接收提醒。
  5. 可选：在**通知渠道**部分，添加 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options?hl=zh-cn) 渠道，以便在模型超出提醒阈值时接收提醒。您可以选择现有的 Cloud Monitoring 渠道，也可以通过点击**管理通知渠道**来创建一个新的 Cloud Monitoring 渠道。 Google Cloud 控制台支持 PagerDuty、Slack 和 Pub/Sub 通知渠道。

4. 点击**创建**。

### API

使用 Agent Platform API 发送批量推理请求。根据您用于获取批量推理结果的工具选择相应的标签页。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：存储模型和执行批量预测作业的区域。例如 `us-central1`。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `BATCH_JOB_NAME`：批量预测作业的显示名称。
- `MODEL_ID`：用于执行预测的模型的 ID。
- `INPUT_FORMAT`：[输入数据格式](../../index.md#input_data_requirements)：`jsonl`、`csv`、`tf-record`、`tf-record-gzip` 或 `file-list`。
- `INPUT_URI`：输入数据的 Cloud Storage URI。可能包含通配符。
- `OUTPUT_DIRECTORY`：您希望 Agent Platform 用于保存输出的目录的 Cloud Storage URI。
- `MACHINE_TYPE`：要用于此批量预测作业的[机器资源](configure-compute.md)。

  您可以选择[配置 `machineSpec` 字段](../../reference/rest/v1/MachineSpec.md)以[使用加速器](configure-compute.md#gpus)，但以下示例未展示这一设置。
- `BATCH_SIZE`：每个预测请求中发送的实例数；默认值为 64。增加批次大小可以产生更高的吞吐量，但也可能会导致请求超时。
- `STARTING_REPLICA_COUNT`：此批量预测作业的节点数。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```

请求 JSON 正文：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "INPUT_FORMAT",
    "gcsSource": {
      "uris": ["INPUT_URI"],
    },
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_DIRECTORY",
    },
  },
  "dedicatedResources" : {
    "machineSpec" : {
      "machineType": MACHINE_TYPE
    },
    "startingReplicaCount": STARTING_REPLICA_COUNT
  },
  "manualBatchTuningParameters": {
    "batch_size": BATCH_SIZE,
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "BATCH_JOB_NAME 202005291958",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_DIRECTORY"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-05-30T02:58:44.341643Z",
  "updateTime": "2020-05-30T02:58:44.341643Z",
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Java 设置说明执行操作。

 如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

在以下示例中，将 `PREDICTIONS_FORMAT` 替换为 `jsonl`。
如需了解如何替换其他占位符，请参阅本部分的 `REST & CMD LINE` 标签页。

```java
import com.google.cloud.aiplatform.util.ValueConverter;
import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.BatchDedicatedResources;
import com.google.cloud.aiplatform.v1.BatchPredictionJob;
import com.google.cloud.aiplatform.v1.GcsDestination;
import com.google.cloud.aiplatform.v1.GcsSource;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.ModelName;
import com.google.protobuf.Value;
import java.io.IOException;

public class CreateBatchPredictionJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String modelName = "MODEL_NAME";
    String instancesFormat = "INSTANCES_FORMAT";
    String gcsSourceUri = "GCS_SOURCE_URI";
    String predictionsFormat = "PREDICTIONS_FORMAT";
    String gcsDestinationOutputUriPrefix = "GCS_DESTINATION_OUTPUT_URI_PREFIX";
    createBatchPredictionJobSample(
        project,
        displayName,
        modelName,
        instancesFormat,
        gcsSourceUri,
        predictionsFormat,
        gcsDestinationOutputUriPrefix);
  }

  static void createBatchPredictionJobSample(
      String project,
      String displayName,
      String model,
      String instancesFormat,
      String gcsSourceUri,
      String predictionsFormat,
      String gcsDestinationOutputUriPrefix)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (JobServiceClient client = JobServiceClient.create(settings)) {

      // Passing in an empty Value object for model parameters
      Value modelParameters = ValueConverter.EMPTY_VALUE;

      GcsSource gcsSource = GcsSource.newBuilder().addUris(gcsSourceUri).build();
      BatchPredictionJob.InputConfig inputConfig =
          BatchPredictionJob.InputConfig.newBuilder()
              .setInstancesFormat(instancesFormat)
              .setGcsSource(gcsSource)
              .build();
      GcsDestination gcsDestination =
          GcsDestination.newBuilder().setOutputUriPrefix(gcsDestinationOutputUriPrefix).build();
      BatchPredictionJob.OutputConfig outputConfig =
          BatchPredictionJob.OutputConfig.newBuilder()
              .setPredictionsFormat(predictionsFormat)
              .setGcsDestination(gcsDestination)
              .build();
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-2")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();
      BatchDedicatedResources dedicatedResources =
          BatchDedicatedResources.newBuilder()
              .setMachineSpec(machineSpec)
              .setStartingReplicaCount(1)
              .setMaxReplicaCount(1)
              .build();
      String modelName = ModelName.of(project, location, model).toString();
      BatchPredictionJob batchPredictionJob =
          BatchPredictionJob.newBuilder()
              .setDisplayName(displayName)
              .setModel(modelName)
              .setModelParameters(modelParameters)
              .setInputConfig(inputConfig)
              .setOutputConfig(outputConfig)
              .setDedicatedResources(dedicatedResources)
              .build();
      LocationName parent = LocationName.of(project, location);
      BatchPredictionJob response = client.createBatchPredictionJob(parent, batchPredictionJob);
      System.out.format("response: %s\n", response);
      System.out.format("\tName: %s\n", response.getName());
    }
  }
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```transact-sql
def create_batch_prediction_job_dedicated_resources_sample(
    project: str,
    location: str,
    model_resource_name: str,
    job_display_name: str,
    gcs_source: Union[str, Sequence[str]],
    gcs_destination: str,
    instances_format: str = "jsonl",
    machine_type: str = "n1-standard-2",
    accelerator_count: int = 1,
    accelerator_type: Union[str, aiplatform_v1.AcceleratorType] = "NVIDIA_TESLA_K80",
    starting_replica_count: int = 1,
    sync: bool = True,
):
    aiplatform.init(project=project, location=location)

    my_model = aiplatform.Model(model_resource_name)

    batch_prediction_job = my_model.batch_predict(
        job_display_name=job_display_name,
        gcs_source=gcs_source,
        gcs_destination_prefix=gcs_destination,
        instances_format=instances_format,
        machine_type=machine_type,
        accelerator_count=accelerator_count,
        accelerator_type=accelerator_type,
        starting_replica_count=starting_replica_count,
        sync=sync,
    )

    batch_prediction_job.wait()

    print(batch_prediction_job.display_name)
    print(batch_prediction_job.resource_name)
    print(batch_prediction_job.state)
    return batch_prediction_job
```

#### BigQuery

上一个 REST 示例使用 Cloud Storage 作为源和目标。如需改用 BigQuery，请进行以下更改：

- 将 `inputConfig` 字段更改为以下内容：

  ```json
  "inputConfig": {
     "instancesFormat": "bigquery",
     "bigquerySource": {
        "inputUri": "bq://SOURCE_PROJECT_ID.SOURCE_DATASET_NAME.SOURCE_TABLE_NAME"
     }
  }
  ```
- 将 `outputConfig` 字段更改为以下内容：

  ```json
  "outputConfig": {
     "predictionsFormat":"bigquery",
     "bigqueryDestination":{
        "outputUri": "bq://DESTINATION_PROJECT_ID.DESTINATION_DATASET_NAME.DESTINATION_TABLE_NAME"
     }
   }
  ```
- 替换以下内容：

  - `SOURCE_PROJECT_ID`：源 Google Cloud 项目的 ID
  - `SOURCE_DATASET_NAME`：来源 BigQuery 数据集的名称
  - `SOURCE_TABLE_NAME`：BigQuery 源表的名称
  - `DESTINATION_PROJECT_ID`：目标 Google Cloud 项目的 ID
  - `DESTINATION_DATASET_NAME`：目标 BigQuery 数据集的名称
  - `DESTINATION_TABLE_NAME`：BigQuery 目标表的名称

#### 特征重要性

如果您希望返回推理的特征重要性值，请将 `generateExplanation` 属性设置为 `true`。请注意，预测模型不支持特征重要性，因此您无法在批量推理请求中包含特征重要性。

特征重要性（有时称为特征归因）是 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn) 的一部分。

只有在[为说明配置了 `Model`](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations?hl=zh-cn) 或指定了 `BatchPredictionJob` 的 [`explanationSpec` 字段](../../reference/rest/v1/projects.locations.batchPredictionJobs.md#BatchPredictionJob.FIELDS.explanation_spec)时，才能将 `generateExplanation` 设置为 `true`。

### 选择机器类型和副本数量

与使用较大的机器类型相比，通过增加副本数量进行横向扩缩能够以更线性且可预测的方式提高吞吐量。

通常，我们建议您尽可能为作业指定最小的机器类型并增加副本的数量。

为了实现成本效益，建议您选择的副本数量能够使批量推理作业至少运行 10 分钟。这是因为您需要按每个副本节点时付费，其中包括每个副本启动所需的大约 5 分钟。仅处理几秒钟然后关停并不经济实惠。

一般来说，如果实例数为几千，我们建议将 `starting_replica_count` 设置为几十。如果实例数为几百万，我们建议将 `starting_replica_count` 设置为几百。您还可以使用以下公式来估算副本的数量：

`N / (T * (60 / Tb))`

其中：

- **N：**作业中的批次数量。例如，100 万个实例 / 100 批次大小 = 10,000 个批次。
- **T**：批量推理作业的预期时间。例如，10 分钟。
- **Tb**：副本处理单个批次所需的时间（以秒为单位）。例如，在 2 核机器类型上，处理每个批次需要 1 秒。

在我们的示例中，10,000 个批次 /（10 分钟 * [60 / 1 秒]）的结果向上取整得到 17 个副本。

这些建议均为近似指导建议。它们不一定能为每个模型提供最佳吞吐量。它们不会提供对处理时间和费用的精确估算。并且它们不一定能针对每种场景实现最佳费用/吞吐量权衡。您可将建议用作合理的起点，并根据需要进行调整。如需衡量模型的吞吐量等特征，请运行[找到理想的机器类型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/find_ideal_machine_type/find_ideal_machine_type.ipynb)笔记本。

#### 适用于 GPU 或 TPU 加速机器

遵循上述准则（也适用于 CPU 专用模型），并注意以下其他事项：

- 您可能需要更多的 CPU 和 GPU（例如，用于数据预处理）。
- GPU 机器类型需要更长的启动时间（10 分钟），因此，您可能需要将批量推理作业的目标时间设置得更长（例如，至少 20 分钟，而不是 10 分钟），以确保将合理比例的时间和费用花在生成推理结果上。

### 检索批量推理结果

批量推理任务完成后，推理的输出存储在您在请求中指定的 Cloud Storage 存储桶或 BigQuery 位置中。

### 批量推理结果示例

输出文件夹包含一组 JSON 行文件。

这些文件的名称为 `{gcs_path}/prediction.results-{file_number}-of-{number_of_files_generated}`。由于批量推理的分布式特性，文件的数量是非确定性的。

文件中的每一行对应输入中的一个实例，并具有以下键值对：

- `prediction`：包含容器返回的值。
- `instance`：对于文件列表，包含 Cloud Storage URI。对于所有其他输入格式，它包含通过 HTTP 请求正文发送给容器的值。

#### 示例 1

如果 HTTP 请求包含：

```json
{
  "instances": [
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]}
```

并且容器返回：

```json
{
  "predictions": [
    [0.1,0.9],
    [0.7,0.3]
  ],
}
```

然后，JSON 行输出文件为：

```json
{ "instance": [1, 2, 3, 4], "prediction": [0.1,0.9]}
{ "instance": [5, 6, 7, 8], "prediction": [0.7,0.3]}
```

#### 示例 2

如果 HTTP 请求包含：

```json
{
  "instances": [
    {"values": [1, 2, 3, 4], "key": 1},
    {"values": [5, 6, 7, 8], "key": 2}
]}
```

并且容器返回：

```json
{
  "predictions": [
    {"result":1},
    {"result":0}
  ],
}
```

然后，JSON 行输出文件为：

```json
{ "instance": {"values": [1, 2, 3, 4], "key": 1}, "prediction": {"result":1}}
{ "instance": {"values": [5, 6, 7, 8], "key": 2}, "prediction": {"result":0}}
```

### 面向用户的端点

> **预览版
>
>  - 面向用户的批量推理端点**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

为了提高可观测性并减少需要管理的配额数量，模型服务器以面向用户的 Agent Platform 端点形式提供。配置以下任一功能都会导致模型部署到面向用户的端点：

- 共享预留
- Spot 虚拟机
- 灵活启动型虚拟机

## 使用 Explainable AI

我们不建议对大量数据运行[基于特征的说明](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn#feature-based)。这是因为每个输入都可能会根据一组可能的特征值扇出到数千个请求，这可能会导致处理时间和费用大幅增加。通常，通过小型数据集足以了解特征重要性。

批量推理不支持[基于样本的解释](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn#example-based)。

## 笔记本

> 如需了解详情，请在以下某个环境中运行“启用特征过滤功能的自定义模型批量预测”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fprediction%2Fcustom_batch_prediction_feature_filter.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fprediction%2Fcustom_batch_prediction_feature_filter.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)

## 后续步骤

- 了解[用于推理的计算资源](configure-compute.md)。
- 了解如何[将预留与 Agent Platform 批量推理搭配使用](use-reservations-batch.md)。
