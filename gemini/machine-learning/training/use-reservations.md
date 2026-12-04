---
title: "将预留与训练搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations?hl=zh-cn
---

本文档介绍了如何使用 [Compute Engine 预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)来很好地保证无服务器训练作业具有运行所需的虚拟机 (VM) 资源。

预留是 Compute Engine 的一项功能。它们有助于确保您可在需要时随时使用资源来创建具有相同硬件（内存和 vCPU）和可选资源（CPU、GPU、TPU 和本地 SSD 磁盘）的虚拟机。

当您创建预留时，Compute Engine 会验证指定可用区是否有可用的请求容量。如果有，Compute Engine 会预留资源并创建预留，然后会发生以下情况：

- 您可以立即使用预留的资源，并且这些资源会一直可用，直到您删除预留为止。
- 系统会按照与运行中虚拟机相同的按需费率（包括任何适用的折扣）对预留的资源收费，直到您删除预留为止。使用预留的虚拟机不会产生单独的费用。您只需为预留之外的资源（例如磁盘或 IP 地址）支付相应费用。如需了解详情，请参阅[预留价格](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#reservation-billing)。

## 限制和要求

将 Compute Engine 预留用于 Agent Platform 时，请考虑以下限制和要求：

- Agent Platform 只能使用 [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms?hl=zh-cn)、[GPU 虚拟机](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn)或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu?hl=zh-cn)（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)）的预留。
- Agent Platform 无法使用[手动挂接了本地 SSD 磁盘](https://docs.cloud.google.com/compute/docs/disks/local-ssd?hl=zh-cn#lssd_disk_options)的虚拟机的预留。
- 仅支持将 Compute Engine 预留与 Agent Platform 搭配使用来进行无服务器训练、推理，以及用于 [Gemini Enterprise Agent Platform Workbench](../../notebooks/workbench/instances/reservations.md)（预览版）。
- 预留的虚拟机属性必须与 Agent Platform 工作负载完全匹配才能使用该预留。例如，如果预留指定了 `a2-ultragpu-8g` 机器类型，则 Agent Platform 工作负载只有在也使用 `a2-ultragpu-8g` 机器类型时才能使用该预留。请参阅[要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)。
- 如需使用 GPU 虚拟机或 TPU 的共享预留，您必须通过其所有者项目或与之共享该预留的使用方项目来使用该预留。请参阅[共享预留的工作原理](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#how-shared-reservations-work)。
- 为了支持定期更新 Agent Platform 部署，我们建议您为每个并发部署至少增加 1 个虚拟机。
- 动态工作负载调度器的灵活启动和[在永久性资源上运行训练作业](persistent-resource-train.md)均受支持，但在使用 Compute Engine 预留服务进行 Agent Platform 训练时除外。

## 结算

使用 Compute Engine 预留时，您需要为以下各项支付费用：

- Compute Engine 资源的 Compute Engine 价格，包括所有适用的承诺使用折扣 (CUD)。请参阅 [Compute Engine 价格](https://cloud.google.com/compute/all-pricing?hl=zh-cn)。
- 除基础设施使用费之外，还需支付 Agent Platform 无服务器训练管理费。请参阅[自定义训练模型价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#custom-trained_models)。

## 准备工作

- 查看预留的[要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements)和[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions)。
- 查看共享预留的[配额要求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#requirements-shared-reservations)和[限制条件](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#restrictions-shared-reservations)。

## 允许使用预留

在使用 CPU、GPU 虚拟机或 TPU 预留之前，您必须设置其[共享政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn#sharing-policy)，以允许 Agent Platform 使用相应预留。为此，请使用以下方法之一：

- [在创建预留时允许使用](../../index.md#allow-new-reservation)
- [允许在现有预留中使用](../../index.md#allow-existing-reservation)

### 在创建预留时允许使用

在创建 GPU 虚拟机的[单项目预留](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project?hl=zh-cn)或[共享预留](https://docs.cloud.google.com/compute/docs/instances/reservations-shared?hl=zh-cn)时，您可以允许 Agent Platform 使用该预留，如下所示：

- 如果您使用的是 Google Cloud 控制台，请在 **Google Cloud 服务**部分中选择**共享预留**。
- 如果您使用的是 Google Cloud CLI，请添加 `--reservation-sharing-policy` 标志并将其设置为 `ALLOW_ALL`。
- 如果您使用的是 REST API，请在请求正文中添加 `serviceShareType` 字段并将其设置为 `ALLOW_ALL`。

### 允许使用现有预留

对于自动创建的 GPU 虚拟机或 TPU 预留，您只能在相应预留的开始时间之后为未来预留修改预留内容。

如需允许 Agent Platform 使用现有预留，请使用以下方法之一：

- [修改 GPU 虚拟机预留](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modify-sharing-policy)
- [修改 TPU 预留](https://docs.cloud.google.com/tpu/docs/share-reservation?hl=zh-cn#share-with-vertex)

## 验证预留是否已被使用

如需验证预留是否已被使用，请参阅 Compute Engine 文档中的[验证预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-consume?hl=zh-cn#verify-consumption)。

## 使用预留创建无服务器训练作业

使用 REST API 创建使用 GPU 虚拟机的 Compute Engine 预留的无服务器训练作业。

### 预留亲和性和验证的工作原理

提交指定 `reservationAffinity` 配置的自定义训练作业时，Agent Platform 会在将作业加入队列之前验证预留配置：

- **对于 `ANY_RESERVATION`**：

  使用 `ANY_RESERVATION` 时，区域级调度器可能会选择预留之外的可用区。如果发生这种情况，即使您在其他可用区中有未使用的容量，作业也可能会失败，并显示“资源不足”错误。为确保 Agent Platform 确定性地使用您的特定预留，请应用严格握手。使用 `--require-specific-reservation` 标志（以及 `--reservation-sharing-policy=ALLOW_ALL`，如果适用）重新创建 Compute Engine 预留，并将 Agent Platform 流水线的 `reservationAffinityType` 设置为 `SPECIFIC_RESERVATION`。

  - 作业所在区域中必须至少存在一个自动使用的预留，并且该预留必须与 Agent Platform 共享（如果预留在其他宿主项目中，则还必须与您的项目共享）。
  - `reservationAffinity` 中的 `key` 和 `values` 字段必须省略或为空。

- **对于 `SPECIFIC_RESERVATION`**：

  - `key` 字段必须设置为 `compute.googleapis.com/reservation-name`，并且 `values` 字段必须指定作业区域内可用区中的单个现有预留。
  - 指定的预留必须配置为特定定位（而非自动使用），并且必须与 Agent Platform 共享（如果预留在其他宿主项目中，则还必须与您的项目共享）。

如果其中任何一项验证检查失败，API 会立即拒绝请求，并返回 `INVALID_ARGUMENT` 错误。预先验证不会在提交作业时验证机器类型兼容性或可用预留容量。

下表总结了 Agent Platform 如何根据预留状态和 `reservationAffinityType` 处理训练作业：

| 场景 | `ANY_RESERVATION`的行为 | `SPECIFIC_RESERVATION`的行为 |
| --- | --- | --- |
| **预留存在、与机器属性匹配且具有可用容量** | 作业被接受，路由到预留的可用区，并使用预留。 | 作业被接受并使用指定的预留。 |
| **预留存在且与机器属性匹配，但已满** | 作业会被接受并路由到匹配预留所在的可用区。由于预留容量已用尽，Agent Platform 会尝试预配按需容量。 | 作业会被接受，但如果目标预留中没有可用容量，Agent Platform 会它不会回退到按需容量。 |
| **预留存在，但未与 Agent Platform 或使用方项目共享** | 作业在提交时会立即失败，并显示 `INVALID_ARGUMENT` 错误（除非该区域中存在另一个可访问的自动使用的预留）。 | 作业在提交时立即失败，并显示 `INVALID_ARGUMENT` 错误。 |
| **作业所在区域中不存在可访问的预留** | 作业在提交时立即失败，并显示 `INVALID_ARGUMENT` 错误。它不会回退到按需容量。 | 作业在提交时立即失败，并显示 `INVALID_ARGUMENT` 错误。 |

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：将运行容器或 Python 软件包的区域。
- `PROJECT_ID`：在其中创建预留的项目。如需使用其他项目的共享预留，您必须与该项目共享预留。如需了解详情，请参阅[修改共享预留中的使用方项目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify?hl=zh-cn#modifying-consumer-projects-shared-reservation)。
- `JOB_NAME`：必填。`CustomJob` 的显示名称。
- `MACHINE_TYPE`：要用于作业的机器类型。其默认设置为 `n1-standard-2`。如需详细了解受支持的机器类型，请参阅[为自定义训练配置计算资源](configure-compute.md)。
- `ACCELERATOR_TYPE`：要挂接到机器的加速器类型。如需详细了解每种机器类型支持的 GPU 类型，请参阅[用于处理计算工作负载的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#gpus_for_compute_workloads)。
- `ACCELERATOR_COUNT`：要挂接到机器的加速器类型。
- 定义自定义训练作业：

  - `RESERVATION_AFFINITY_TYPE`：必须为 `ANY_RESERVATION`、`SPECIFIC_RESERVATION` 或 `NO_RESERVATION`。

    - `ANY_RESERVATION` 表示 `customJob` 的虚拟机可以自动使用具有匹配属性的任何预留。

      > **注意：**为了优先使用预留，Agent Platform 会将作业路由到匹配预留所在的特定可用区。如果您在该可用区中的预留容量已用尽，Agent Platform 会尝试仅在该可用区中预配按需资源。如果可用区的按需容量不足，您的作业可能会失败，并显示容量不足（库存不足）错误。如需了解详情，请参阅[处理常见错误](understanding-training-service.md#common-errors)。
      >
      >
      >
      >
      > 为降低单个可用区缺货的风险，我们建议您将预留分布到该区域内的多个可用区。例如，您可以在可用区 `a`、`b` 和 `c` 中创建三个 10 GPU 预留，而不是在一个可用区中创建 30 GPU 预留。通过这种方法，Agent Platform 可以评估多个可用区的可用容量。
    - `SPECIFIC_RESERVATION` 表示您的 `customJob` 的虚拟机只能使用虚拟机通过名称明确指向的预留。
    - `NO_RESERVATION` 表示 `customJob` 的虚拟机无法使用任何预留。指定 `NO_RESERVATION` 的效果与省略预留亲和性规范的效果相同。

  - `ZONE`：在其中创建预留的可用区。
  - `RESERVATION_NAME`：预留的名称。
  - `DISK_TYPE`：可选。用于作业的启动磁盘类型：`pd-standard`（默认）或 `pd-ssd`。[详细了解磁盘类型](https://docs.cloud.google.com/compute/docs/disks?hl=zh-cn#disk-types)。
  - `DISK_SIZE`：可选。用于作业的启动磁盘大小（以 GB 为单位）。默认值为 100。
  - `REPLICA_COUNT`：要使用的工作器副本的数量。在大多数情况下，对于[第一个工作器池](create-custom-job.md#configure_distributed_training)，请设置为 `1`。
  - 如果训练应用在自定义容器中运行，请指定以下内容：

    - `CUSTOM_CONTAINER_IMAGE_URI`：要在每个工作器副本上运行的容器映像的 Artifact Registry 或 Docker Hub URI。
    - `CUSTOM_CONTAINER_COMMAND`：可选。启动容器时要调用的命令。此命令会替换容器的默认入口点。
    - `CUSTOM_CONTAINER_ARGS`：可选。启动容器时要传递的参数。

  - 如果训练应用是在预构建容器中运行的 Python 软件包，请指定以下内容：

    - `EXECUTOR_IMAGE_URI`：运行所提供代码的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。
    - `PYTHON_PACKAGE_URIS`：以逗号分隔的 Cloud Storage URI 列表，指定作为训练程序的 Python 软件包文件及其从属软件包。软件包 URI 的数量上限为 100。
    - `PYTHON_MODULE`：安装软件包后要运行的 Python 模块名称。
    - `PYTHON_PACKAGE_ARGS`：可选。要传递给 Python 模块的命令行参数。

  - `TIMEOUT`：可选。作业的最长运行时间。

- 指定要应用于此自定义作业的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

请求 JSON 正文：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE",
          "acceleratorType": "ACCELERATOR_TYPE",
          "acceleratorCount": ACCELERATOR_COUNT,
          "reservationAffinity": {
            "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
            // Use the following key and values only if
            // the reservationAffinityType is SPECIFIC_RESERVATION.
            "key": "compute.googleapis.com/reservation-name",
            "values": [
              "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
            ]
          },
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

响应包含有关规范的信息以及 `TRAININGPIPELINE_ID`。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE",
          "acceleratorType": "ACCELERATOR_TYPE",
          "acceleratorCount": ACCELERATOR_COUNT
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

## 后续步骤

- 详细了解 [Compute Engine 可用区级资源的预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)。
- 了解如何[将预留与 Agent Platform 在线推理搭配使用](../predictions/use-reservations.md)。
- 了解如何[将预留与 Agent Platform 批量推理搭配使用](../predictions/use-reservations-batch.md)。
- 了解如何[查看预留](https://docs.cloud.google.com/compute/docs/instances/reservations-view?hl=zh-cn)。
- 了解如何[监控预留使用情况](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor?hl=zh-cn)。
