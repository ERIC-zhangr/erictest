---
title: "将灵活启动虚拟机与推理搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-flex-start-vms?hl=zh-cn
---

> **预览**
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

本指南介绍了将灵活启动虚拟机与 Gemini Enterprise Agent Platform 推理搭配使用的优势和局限性。本指南还介绍了如何部署使用灵活启动虚拟机的模型。

## 概览

您可以使用
由
[动态工作负载调度器](https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler?hl=zh-cn)提供支持的灵活启动虚拟机来降低运行推理作业的费用。
灵活启动虚拟机提供大幅折扣，非常适合短时工作负载。

您可以指定灵活启动虚拟机的所需时长，最长为 7 天。请求的时间到期后，已部署的模型会自动取消部署。您也可以在时间到期之前手动取消部署模型。

## 自动取消部署

如果您请求灵活启动型虚拟机运行特定时长，则模型会在该时间段结束后自动取消部署。例如，如果您请求灵活启动虚拟机运行 5 小时，则该模型会在提交 5 小时后自动取消部署。您只需为工作负载的运行时间付费。

## 限制和要求

使用灵活启动虚拟机时，请考虑以下限制和要求：

- **最长持续时间**：灵活启动虚拟机的使用时长上限为 7 天。任何时长超过此上限的部署请求都会被拒绝。
- **TPU 支持**：不支持将灵活启动虚拟机与
      TPU Pod 搭配使用。
- **Quota**：在启动作业之前，请确保您有足够的
   Agent Platform 抢占式配额。
  如需了解详情，请参阅
      [速率配额](../quotas.md#serving)。
- **排队预配**：不支持将灵活启动虚拟机与
  排队预配
  搭配使用。
- **节点回收**：不支持节点回收。

## 结算

如果您的工作负载运行时间少于 7 天，使用灵活启动虚拟机可以降低费用。

使用灵活启动虚拟机时，您需要根据作业时长和所选的机器类型付费。您只需为工作负载的实际运行时间付费。您无需为作业在队列中的时间或请求的时长到期后的任何时间付费。

结算分布在两个 SKU 中：

- Compute Engine SKU，标签为 `vertex-ai-online-prediction`。请参阅
  [动态工作负载调度器价格](https://cloud.google.com/products/dws/pricing?hl=zh-cn)。
- Agent Platform 管理费 SKU。请参阅
  [Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#prediction)。

## 使用灵活启动虚拟机获取推理结果

如需在部署模型以获取推理结果时使用灵活启动虚拟机，您可以使用 REST API。

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION_ID`：您使用 Agent Platform 的区域。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `ENDPOINT_ID`：端点的 ID。
- `MODEL_ID`：要部署的模型的 ID。
- `DEPLOYED_MODEL_NAME`：`DeployedModel` 的名称。您还可以将 `Model` 的显示名用于 `DeployedModel`。
- `MACHINE_TYPE`：可选。用于此部署的每个节点的机器资源。其默认设置为 `n1-standard-2`。[详细了解机器类型。](configure-compute.md)
- `ACCELERATOR_TYPE`：可选。要挂接到机器的加速器类型。[了解详情](configure-compute.md#gpus)。
- `ACCELERATOR_COUNT`：可选。每个副本要使用的加速器数量。
- `MAX_RUNTIME_DURATION`：灵活启动部署的最长持续时间。
      部署的模型会在该时长后自动取消部署。以秒为单位指定时长，并以 `s` 结尾。例如，`3600s` 表示 1 小时。最大值为 `604800s`（7 天）。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

请求 JSON 正文：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/LOCATION/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "enableContainerLogging": true,
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "flexStart": {
        "maxRuntimeDuration": "MAX_RUNTIME_DURATION"
      },
      "minReplicaCount": 2,
      "maxReplicaCount": 2
    },
  },
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-19T17:53:16.502088Z",
      "updateTime": "2020-10-19T17:53:16.502088Z"
    }
  }
}
```

## 后续步骤

- [将 Spot 虚拟机与 Agent Platform 推理](use-spot-vms.md)搭配使用。
- [将预留与 Agent Platform 推理搭配使用](use-reservations.md)。
