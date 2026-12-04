---
title: "将预留与批量推理搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch?hl=zh-cn
---

> **预览版**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅
> [发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本文档介绍了如何使用
 [Compute Engine 预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)
 来确保您的批量推理作业具有运行所需的虚拟机 (VM) 资源。

预留是 Compute Engine 的一项功能。它们有助于确保您可在需要时随时使用资源来创建具有相同硬件（内存和 vCPU）和可选资源（CPU、GPU、TPU 和本地 SSD 磁盘）的虚拟机。

当您创建预留时，Compute Engine 会验证指定可用区是否有可用的请求容量。如果有，Compute Engine 会预留资源并创建预留，然后会发生以下情况：

- 您可以立即使用预留的资源，并且这些资源会一直可用，直到您删除预留为止。
- 系统会按照与运行中虚拟机相同的按需费率（包括任何适用的折扣）对预留的资源收费，直到您删除预留为止。使用预留的虚拟机不会产生单独的费用。您只需为预留之外的资源（例如磁盘或 IP 地址）支付相应费用。如需了解详情，请参阅[预留价格](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#reservation-billing)。

## 限制和要求

将 Compute Engine 预留与 Agent Platform 搭配使用时，请考虑以下
 限制和要求：

- Agent Platform 只能使用
      [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms?hl=zh-cn)、
      [GPU 虚拟机](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn)或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu?hl=zh-cn)（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)）的预留。
- Agent Platform 无法使用手动挂接了
      [本地 SSD 磁盘](https://docs.cloud.google.com/compute/docs/disks/local-ssd?hl=zh-cn#lssd_disk_options)的虚拟机的预留。
- 仅支持将 Compute Engine 预留与 Agent Platform 搭配使用来进行 Gemini Enterprise Agent Platform 无服务器训练、推理，以及用于[Gemini Enterprise Agent Platform Workbench](../../notebooks/workbench/instances/reservations.md)（预览版）。
- 预留的虚拟机属性必须与 Agent Platform 工作负载完全匹配才能使用该预留
  。例如，如果预留指定了
      `a2-ultragpu-8g` 机器类型，则 Agent Platform 工作负载只有在也使用 `a2-ultragpu-8g` 机器类型时才能使用该预留。请参阅
      [要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)。
- 如需使用 GPU 虚拟机或 TPU 的共享预留，您必须通过其所有者项目或与之共享该预留的使用方项目来使用该预留。请参阅
  [共享预留的工作原理](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#how-shared-reservations-work)。
- 如需使用 `SPECIFIC_RESERVATION` 预留，请向拥有预留的项目（`service-${PROJECT_NUMBER}@gcp-sa-aiplatform.iam.gserviceaccount.com`，其中 `PROJECT_NUMBER` 是使用预留的项目的项目编号）中的 Agent Platform 服务帐号授予 [Compute Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/compute?hl=zh-cn#compute.viewer) IAM 角色。
- 将 Compute Engine
   预留与 Agent Platform 批量推理结合使用时，不支持以下服务和功能：

  - 联邦风险和授权管理计划 (FedRAMP) 合规性

## 结算

使用 Compute Engine 预留时，您需要为以下各项支付费用：

- Compute Engine 资源的 Compute Engine 价格，包括所有适用的承诺使用折扣 (CUD)。请参阅
  [Compute Engine 价格](https://cloud.google.com/compute/all-pricing?hl=zh-cn)。
- 除基础设施使用费之外，还需支付 Agent Platform 批量推理管理费。请参阅[预测价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction-prices)。

## 准备工作

- 查看预留的[要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)和[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions)。
- 查看共享预留的[配额要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements-shared-reservations)和[限制条件](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions-shared-reservations)。

## 允许使用预留

在使用 CPU、GPU 虚拟机或 TPU 预留之前，您必须设置其
 [共享政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#sharing-policy)，以允许
 Agent Platform 使用相应预留。为此，请使用以下方法之一：

- [在创建预留时允许使用](../../index.md#allow-new-reservation)
- [允许在现有预留中使用](../../index.md#allow-existing-reservation)

### 在创建预留时允许使用

在创建 GPU 虚拟机的
 [单项目预留](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project?hl=zh-cn)或
 [共享预留](https://docs.cloud.google.com/compute/docs/instances/reservations-shared?hl=zh-cn)时，您可以
 允许 Agent Platform 使用该预留，如下所示：

- 如果您使用的是 Google Cloud 控制台，请在 **Google Cloud 服务** 部分中
  选择 **共享预留**。
- 如果您使用的是 Google Cloud CLI，请添加 `--reservation-sharing-policy` 标志并将其设置为 `ALLOW_ALL`。
- 如果您使用的是 REST API，请在请求正文中添加
        `serviceShareType` 字段并将其设置为 `ALLOW_ALL`。

### 允许使用现有预留

对于自动创建的 GPU 虚拟机或 TPU 预留，您只能在相应预留的开始时间之后
 为未来预留修改预留内容。

如需允许 Agent Platform 使用现有预留，请使用以下方法之一：
 方法：

- [修改 GPU 虚拟机预留](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modify-sharing-policy)
- [修改 TPU 预留](https://docs.cloud.google.com/tpu/docs/share-reservation?hl=zh-cn#share-with-vertex)

## 验证预留是否已被使用

如需验证预留是否已被使用，请参阅 Compute Engine 文档中的[验证预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-consume?hl=zh-cn#verify-consumption)。

## 使用预留获取批量推理结果

如需创建使用 GPU 虚拟机的 Compute Engine 预留的批量推理请求，您可以使用 REST API，并为来源和目标选择 Cloud Storage 或 BigQuery。

### Cloud Storage

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：存储模型和执行批量预测作业
  的区域。例如 `us-central1`。
- `PROJECT_ID`：在其中创建预留的项目。
   如需使用其他项目的共享预留，您必须与该项目共享预留。如需了解详情，请参阅[修改共享预留中的使用方项目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modifying-consumer-projects-shared-reservation)。
- `BATCH_JOB_NAME`：批量预测作业的显示名称。
- `MODEL_ID`：用于执行预测的模型的 ID。
- `INPUT_FORMAT`：[输入数据格式](../../index.md#input_data_requirements)：`jsonl`、`csv`、`tf-record`、`tf-record-gzip` 或 `file-list`。
- `INPUT_URI`：输入数据的 Cloud Storage URI。可能包含通配符。
- `OUTPUT_DIRECTORY`：您希望 Agent Platform 用于保存输出的目录的 Cloud Storage URI。
- `MACHINE_TYPE`：要用于此批量预测作业的[机器资源](configure-compute.md)
  。
- `ACCELERATOR_TYPE`：要挂接到机器的加速器类型。如需详细了解每种机器类型支持的 GPU 类型，请参阅[用于处理计算工作负载的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#gpus_for_compute_workloads)。
- `ACCELERATOR_COUNT`：要挂接到机器的加速器类型。
- `RESERVATION_AFFINITY_TYPE`：必须为 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。

  - `ANY` 表示 `customJob` 的虚拟机可以自动使用具有匹配属性的任何预留。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob`
            虚拟机只能使用虚拟机专门按名称指定的预留。
  - `NONE` 表示 `customJob` 的虚拟机无法使用任何预留。指定 `NONE` 的效果与省略预留亲和性规范的效果相同。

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
      "machineType": MACHINE_TYPE,
      "acceleratorType": "ACCELERATOR_TYPE",
      "acceleratorCount": ACCELERATOR_COUNT,
      "reservationAffinity": {
        "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
        "key": "compute.googleapis.com/reservation-name",
        "values": [
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
        ]
      }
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

### BigQuery

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：存储模型和执行批量预测作业
  的区域。例如 `us-central1`。
- `PROJECT_ID`：在其中创建预留的项目。
   如需使用其他项目的共享预留，您必须与该项目共享预留。如需了解详情，请参阅[修改共享预留中的使用方项目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modifying-consumer-projects-shared-reservation)。
- `BATCH_JOB_NAME`：批量预测作业的显示名称。
- `MODEL_ID`：用于执行预测的模型的 ID。
- `INPUT_PROJECT_ID`：您要从中获取数据的项目的 ID。 Google Cloud
- `INPUT_DATASET_NAME`：您要从中获取数据的 BigQuery 数据集的名称。
- `INPUT_TABLE_NAME`：您要从中获取数据的 BigQuery 表的名称。
- `OUTPUT_PROJECT_ID`：您要将输出保存到的项目的 ID。 Google Cloud
- `OUTPUT_DATASET_NAME`：您要将输出保存到的目标
   BigQuery 数据集的名称。
- `OUTPUT_TABLE_NAME`：您要将输出保存到的 BigQuery 目标表名称。
- `MACHINE_TYPE`：要用于此批量预测作业的[机器资源](configure-compute.md)。
- `ACCELERATOR_TYPE`：要挂接到机器的加速器类型。如需详细了解每种机器类型支持的 GPU 类型，请参阅[用于处理计算工作负载的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#gpus_for_compute_workloads)。
- `ACCELERATOR_COUNT`：要挂接到机器的加速器类型。
- `RESERVATION_AFFINITY_TYPE`：必须为 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。

  - `ANY` 表示 `customJob` 的虚拟机可以自动使用具有匹配属性的任何预留。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob`
            虚拟机只能使用虚拟机专门按名称指定的预留。
  - `NONE` 表示 `customJob` 的虚拟机无法使用任何预留。指定 `NONE` 的效果与省略预留亲和性规范的效果相同。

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
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri": "bq://INPUT_PROJECT_ID.INPUT_DATASET_NAME.INPUT_TABLE_NAME"
    },
  },
  "outputConfig": {
    "predictionsFormat":"bigquery",
    "bigqueryDestination":{
      "outputUri": "bq://OUTPUT_PROJECT_ID.OUTPUT_DATASET_NAME.OUTPUT_TABLE_NAME"
    }
  },
  "dedicatedResources" : {
    "machineSpec" : {
      "machineType": MACHINE_TYPE,
      "acceleratorType": "ACCELERATOR_TYPE",
      "acceleratorCount": ACCELERATOR_COUNT,
      "reservationAffinity": {
        "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
        "key": "compute.googleapis.com/reservation-name",
        "values": [
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
        ]
      }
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
    "bigquerySource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "bigqueryDestination": {
      "outputUri": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-05-30T02:58:44.341643Z",
  "updateTime": "2020-05-30T02:58:44.341643Z",
}
```

### 检索批量推理结果

批量推理任务完成后，推理的输出存储在您在请求中指定的 Cloud Storage 存储桶或 BigQuery 位置中。

## 后续步骤

- 详细了解 [Compute Engine 可用区级资源的预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)。
- [了解如何将预留与 Agent Platform 在线推理搭配使用。](use-reservations.md)
- [了解如何将预留与 Agent Platform 训练搭配使用。](../training/use-reservations.md)
- 了解如何[查看预留](https://docs.cloud.google.com/compute/docs/instances/reservations-view?hl=zh-cn)。
- 了解如何[监控预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor?hl=zh-cn)。
