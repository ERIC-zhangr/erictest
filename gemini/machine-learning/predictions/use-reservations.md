---
title: "将预留与在线推理搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations?hl=zh-cn
---

本文档介绍了如何使用 [Compute Engine 预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)来确保您的在线推理作业具有运行所需的虚拟机 (VM) 资源。

预留是 Compute Engine 的一项功能。它们有助于确保您可在需要时随时使用资源来创建具有相同硬件（内存和 vCPU）和可选资源（CPU、GPU、TPU 和本地 SSD 磁盘）的虚拟机。

当您创建预留时，Compute Engine 会验证指定可用区是否有可用的请求容量。如果有，Compute Engine 会预留资源并创建预留，然后会发生以下情况：

- 您可以立即使用预留的资源，并且这些资源会一直可用，直到您删除预留为止。
- 系统会按照与运行中虚拟机相同的按需费率（包括任何适用的折扣）对预留的资源收费，直到您删除预留为止。使用预留的虚拟机不会产生单独的费用。您只需为预留之外的资源（例如磁盘或 IP 地址）支付相应费用。如需了解详情，请参阅[预留价格](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#reservation-billing)。

## 限制和要求

将 Compute Engine 预留用于 Agent Platform 时，请考虑以下限制和要求：

- Agent Platform 只能使用 [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms?hl=zh-cn)、[GPU 虚拟机](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn)或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu?hl=zh-cn)（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)）的预留。
- Agent Platform 无法使用[手动挂接了本地 SSD 磁盘](https://docs.cloud.google.com/compute/docs/disks/local-ssd?hl=zh-cn#lssd_disk_options)的虚拟机的预留。
- 仅支持将 Compute Engine 预留与 Agent Platform 搭配使用来进行 Gemini Enterprise Agent Platform 无服务器训练、推理，以及用于 [Gemini Enterprise Agent Platform Workbench](../../notebooks/workbench/instances/reservations.md)（预览版）。
- 预留的虚拟机属性必须与 Agent Platform 工作负载完全匹配才能使用该预留。例如，如果预留指定了 `a2-ultragpu-8g` 机器类型，则 Agent Platform 工作负载只有在也使用 `a2-ultragpu-8g` 机器类型时才能使用该预留。请参阅[要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)。
- 如需使用 GPU 虚拟机或 TPU 的共享预留，您必须通过其所有者项目或与之共享该预留的使用方项目来使用该预留。请参阅[共享预留的工作原理](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#how-shared-reservations-work)。
- 为了支持定期更新 Agent Platform 部署，我们建议您根据 [`DeployedModel`](../../reference/rest/v1/projects.locations.endpoints.md#DeployedModel) 所用的预留类型，按如下方式增加虚拟机数量，使其超出副本总数：

  - `SPECIFIC_RESERVATION`：必须指定至少 1 台额外虚拟机；我们建议增加 10%（至少 1 台）。使用 `SPECIFIC_RESERVATION` 部署的模型保证只会使用预留中的虚拟机。Agent Platform 无法在没有额外虚拟机的情况下执行更新。
  - `ANY`：

- 如需使用 `SPECIFIC_RESERVATION` 预留，请向拥有预留的项目（`service-${PROJECT_NUMBER}@gcp-sa-aiplatform.iam.gserviceaccount.com`，其中 `PROJECT_NUMBER` 是使用预留的项目的项目编号）中的 Agent Platform 服务账号授予 [Compute Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/compute?hl=zh-cn#compute.viewer) IAM 角色。

## 结算

使用 Compute Engine 预留时，您需要为以下各项支付费用：

- Compute Engine 资源的 Compute Engine 价格，包括所有适用的承诺使用折扣 (CUD)。请参阅 [Compute Engine 价格](https://cloud.google.com/compute/all-pricing?hl=zh-cn)。
- 除基础设施使用费之外，还需支付 Agent Platform 在线推理管理费。请参阅[预测价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction-prices)。

> **注意**：当使用预留容量或 Spot 容量时，结算会涉及两个 SKU：带有 `goog-vertex-ai-product:vertex-ai-online-prediction` 标签的 Compute Engine SKU 和 Agent Platform Management Fee SKU。这样一来，您就可以在 Agent Platform 中使用承诺使用折扣 (CUD)。

## 准备工作

- 查看预留的[要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)和[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions)。
- 查看共享预留的[配额要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements-shared-reservations)和[限制条件](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions-shared-reservations)。

## 允许使用预留

在使用 CPU、GPU 虚拟机或 TPU 预留之前，您必须设置其[共享政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#sharing-policy)，以允许 Agent Platform 使用相应预留。为此，请使用以下方法之一：

- [在创建预留时允许使用](../../index.md#allow-new-reservation)
- [允许在现有预留中使用](../../index.md#allow-existing-reservation)

### 在创建预留时允许使用

在创建 GPU 虚拟机的
 [单项目预留](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project?hl=zh-cn)或
 [共享预留](https://docs.cloud.google.com/compute/docs/instances/reservations-shared?hl=zh-cn)时，您可以允许 Agent Platform 使用该预留，如下所示：

- 如果您使用的是 Google Cloud 控制台，请在 **Google Cloud 服务**部分中选择**共享预留**。
- 如果您使用的是 Google Cloud CLI，请添加 `--reservation-sharing-policy` 标志并将其设置为 `ALLOW_ALL`。
- 如果您使用的是 REST API，请在请求正文中添加 `serviceShareType` 字段并将其设置为 `ALLOW_ALL`。

### 允许使用现有预留

对于自动创建的 GPU 虚拟机或 TPU 预留，您只能在相应预留的开始时间之后为未来预留修改预留内容。

如需允许 Agent Platform 使用现有预留，请使用以下方法之一：

- [修改 GPU 虚拟机预留](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modify-sharing-policy)
- [修改 TPU 预留](https://docs.cloud.google.com/tpu/docs/share-reservation?hl=zh-cn#share-with-vertex)

### 允许使用多个特定预留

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

您可以在预留相似性规范的 `values` 字段中的预留名称列表中按优先级顺序指定两个或更多个预留，以允许使用多个特定预留。您应按优先级顺序列出这些属性。

每个预留都必须与 Vertex 共享，并且预留的可用区必须位于端点的区域中。否则，您可以混合使用来自不同源项目和多个可用区的预留。

## 验证预留是否已被使用

如需验证预留是否已被使用，请参阅 Compute Engine 文档中的[验证预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-consume?hl=zh-cn#verify-consumption)。

## 使用预留获取在线推理结果

如需创建使用 GPU 虚拟机的 Compute Engine 预留的模型部署，请使用 REST API 或 Agent Platform SDK for Python。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您使用 Agent Platform 的区域。
- `PROJECT_ID`：在其中创建预留的项目。如需使用其他项目的共享预留，您必须与该项目共享预留。如需了解详情，请参阅[修改共享预留中的使用方项目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modifying-consumer-projects-shared-reservation)。
- `ENDPOINT_ID`：端点的 ID。
- `MODEL_ID`：要部署的模型的 ID。
- `DEPLOYED_MODEL_NAME`：`DeployedModel` 的名称。您还可以将 `Model` 的显示名用于 `DeployedModel`。
- `MACHINE_TYPE`：此部署中每个节点使用的机器类型。其默认设置为 `n1-standard-2`。如需详细了解支持的机器类型，请参阅[为预测配置计算资源](configure-compute.md)。
- `ACCELERATOR_TYPE`：要挂接到机器的加速器类型。如需详细了解每种机器类型支持的 GPU 类型，请参阅[用于处理计算工作负载的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#gpus_for_compute_workloads)。
- `ACCELERATOR_COUNT`：要挂接到机器的加速器类型。
- `RESERVATION_AFFINITY_TYPE`：必须为 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。

  - `ANY` 表示您的 `customJob` 的虚拟机可以自动使用具有匹配属性的任何预留。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob` 的虚拟机只能使用虚拟机通过名称明确指向的预留。
  - `NONE` 表示 `customJob` 的虚拟机无法使用任何预留。指定 `NONE` 的效果与省略预留亲和性规范的效果相同。

- `ZONE`：在其中创建预留的可用区。
- `RESERVATION_NAME_N`：预留的名称，按优先级排序。每个名称都必须是预留或预留块的完整资源名称。
- `MIN_REPLICA_COUNT`：此部署的最小节点数。
  节点数可根据推理负载的需要而增加或减少，直至达到节点数上限并且绝不会少于此节点数。
   此值必须大于或等于 1。
- `MAX_REPLICA_COUNT`：此部署的节点数上限。
  节点数可根据推理负载的需要而增加或减少，直至达到此节点数并且绝不会少于节点数下限。
- `TRAFFIC_SPLIT_THIS_MODEL`：流向此端点的要路由到使用此操作部署的模型的预测流量百分比。默认值为 100。所有流量百分比之和必须为 100。[详细了解流量拆分](../general/deployment.md#models-endpoint)。
- `DEPLOYED_MODEL_ID_N`：可选。如果将其他模型部署到此端点，您必须更新其流量拆分百分比，以便所有百分比之和等于 100。
- `TRAFFIC_SPLIT_MODEL_N`：已部署模型 ID 密钥的流量拆分百分比值。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```

请求 JSON 正文：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT,
        "reservationAffinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_1",
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_2"
          ]
        }
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT
    },
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  },
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-19T17:53:16.502088Z",
      "updateTime": "2020-10-19T17:53:16.502088Z"
    }
  }
}
```

### Python

如需了解如何安装或更新 Agent Platform SDK for Python，请参阅[安装 Agent Platform SDK for Python](../start/install-sdk.md)。
 如需了解详情，请参阅 [Agent Platform SDK for Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

在运行以下任意脚本之前，请先进行以下替换：

- `DEPLOYED_NAME`：已部署模型的名称。
- `TRAFFIC_SPLIT`：已部署模型 ID 密钥的流量拆分百分比值。
- `MACHINE_TYPE`：用于此部署的每个节点的机器资源。其默认设置为 `n1-standard-2`。 详细了解[机器类型](configure-compute.md)。
- `ACCELERATOR_TYPE`：要挂接到机器的加速器类型。如需详细了解每种机器类型支持的 GPU 类型，请参阅[用于处理计算工作负载的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#gpu-models)。
- `ACCELERATOR_COUNT`：要挂接到机器的加速器类型。
- `PROJECT_ID`：在其中创建预留的项目。
      如需使用其他项目的共享预留，您必须与该项目共享预留。如需了解详情，请参阅[修改共享预留中的使用方项目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modifying-consumer-projects-shared-reservation)。
- `ZONE`：预留所在的可用区。
- `RESERVATION_NAME_N`：预留的名称，按优先级排序。每个名称都必须是预留或预留块的完整资源名称。
- `MIN_REPLICA_COUNT`：此部署的最小节点数。
  节点数可根据推理负载的需要而增加或减少，直至达到节点数上限并且绝不会少于此节点数。
   此值必须大于或等于 1。
- `MAX_REPLICA_COUNT`：此部署的节点数上限。
  节点数可根据推理负载的需要而增加或减少，直至达到此节点数并且绝不会少于节点数下限。

根据您要使用的预留类型，执行以下操作之一：

- 如需使用一个或多个特定预留，请执行以下操作：

  ```python
  endpoint5.deploy(
      model = model,
      deployed_model_display_name=DEPLOYED_NAME,
      traffic_split=TRAFFIC_SPLIT,
      machine_type="MACHINE_TYPE",
      accelerator_type="ACCELERATOR_TYPE",
      accelerator_count=ACCELERATOR_COUNT,
      reservation_affinity_type="SPECIFIC_RESERVATION",
      reservation_affinity_key="compute.googleapis.com/reservation-name",
      reservation_affinity_values=[
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_1",
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_2"
          ],
      min_replica_count=MIN_REPLICA_COUNT,
      max_replica_count=MAX_REPLICA_COUNT,
      sync=True
  )
  ```
- 如需使用自动使用的预留，请执行以下操作：

  ```python
  endpoint5.deploy(
      model = model,
      deployed_model_display_name=DEPLOYED_NAME,
      traffic_split=TRAFFIC_SPLIT,
      machine_type="MACHINE_TYPE",
      accelerator_type="ACCELERATOR_TYPE",
      accelerator_count=ACCELERATOR_COUNT,
      reservation_affinity_type="ANY_RESERVATION",
      min_replica_count=MIN_REPLICA_COUNT,
      max_replica_count=MAX_REPLICA_COUNT,
      sync=True
  )
  ```

## 后续步骤

- 详细了解 [Compute Engine 可用区级资源的预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)。
- 了解如何[将预留与 Agent Platform 批量推理搭配使用](use-reservations-batch.md)。
- 了解如何[将预留与 Agent Platform Training 搭配使用](../training/use-reservations.md)。
- 了解如何[查看预留](https://docs.cloud.google.com/compute/docs/instances/reservations-view?hl=zh-cn)。
- 了解如何[监控预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor?hl=zh-cn)。
