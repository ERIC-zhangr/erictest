---
title: "通过元数据管理功能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata?hl=zh-cn
---

本页面介绍如何通过修改实例的元数据键值对来管理某些 Gemini Enterprise Agent Platform Workbench 实例功能。

## 元数据键

如需了解各个功能及其对应的元数据键，请参阅下表。

| 功能 | 说明 | 元数据键 | 接受的值和默认值 |
| --- | --- | --- | --- |
| 在容器映像上启用 Cloud Storage FUSE | 将 `/dev/fuse` 装载到容器，并启用 `gcsfuse` 以在容器中使用。 | `container-allow-fuse` | - `true`：启用 Cloud Storage FUSE。 - `false`（默认值）：不启用 Cloud Storage FUSE。 |
| nbconvert | 可让您以其他文件类型导出和下载笔记本。 | `notebook-disable-nbconvert` | - `true`：停用 nbconvert。 - `false`（默认值）：启用 nbconvert。 |
| 删除至回收站 | 从 JupyterLab 中删除时使用操作系统的回收站行为。 | `notebook-enable-delete-to-trash` | - `true`：允许删除到回收站。 - `false`（默认值）：使用默认的 JupyterLab 行为。 |
| Managed Service for Apache Spark | 允许访问 Managed Service for Apache Spark 内核。 如需了解详情，请参阅[创建启用 Managed Service for Apache Spark 的实例](create-dataproc-enabled.md)。 | `disable-mixer` | - `true`：禁止访问 Managed Service for Apache Spark 内核。 - `false`（默认值）：允许访问 Managed Service for Apache Spark 内核。 |
| BigQuery | 启用 BigQuery JupyterLab 插件，该插件在 JupyterLab 中提供数据集浏览器、SQL 查询编辑器和查询历史记录。 | `disable-bigquery` | - `true`：关闭 BigQuery JupyterLab 插件。 - `false`（默认）：启用 BigQuery JupyterLab 插件。 |
| 空闲机器关停 | 启用空闲机器关停功能。 如需了解详情，请参阅[空闲机器关停](idle-shutdown.md)。 | `idle-timeout-seconds` | 表示空闲时间的整数，以秒为单位。默认值为 `10800` 秒（180 分钟）。 |
| 客户机特性 | 启用客户机属性。运行空闲关停所需的条件。 如需了解详情，请参阅[运行空闲关停的要求](idle-shutdown.md#requirements)。 | `enable-guest-attributes` | `true`（默认值）：启用客机属性。 `false`：停用客机属性。 |
| 预定操作系统补丁 | 安排实例的自动操作系统更新。这会启用 Debian 的[无人值守升级服务](https://wiki.debian.org/UnattendedUpgrades)，并且仅适用于基于虚拟机的映像。 | `install-unattended-upgrades` | - `true`：开启自动操作系统更新。 - `false`（默认）：关闭自动操作系统更新。 |
| 自定义 Jupyter 用户 | 指定默认 Jupyter 用户的名称。此设置决定了笔记本的文件夹名称。例如，您可以将目录更改为 `/home/CUSTOM_NAME`，而不是使用默认的 `/home/jupyter/` 目录。此元数据键不会影响对实例的访问。 | `jupyter-user` | 字符串。默认值为 `jupyter`。 |
| 文件下载 | 可让您从 JupyterLab 下载文件。 | `notebook-disable-downloads` | - `true`：停用文件下载。 - `false`（默认值）：启用文件下载。 |
| 根访问权限 | 启用根访问权限。 | `notebook-disable-root` | - `true`：停用根访问权限。 - `false`（默认值）：启用根访问权限。 |
| 终端访问权限 | 启用终端访问权限。 | `notebook-disable-terminal` | - `true`：停用终端访问权限。 - `false`（默认值）：启用终端访问权限。 |
| 预定升级 | 预定实例的自动升级。 | `notebook-upgrade-schedule` | 您设置的每周或每月时间表，采用 [unix-cron 格式](https://man7.org/linux/man-pages/man5/crontab.5.html)，例如 `00 19 * * MON` 表示格林威治标准时间 (GMT) 每周一的 19:00。默认情况下，此功能处于关闭状态。如需停用此功能或使其保持关闭状态，请从配置中省略 `notebook-upgrade-schedule` 元数据键，或将其值设置为空字符串 (`""`)。 |
| 启动后脚本 | 在其他启动脚本完成后运行自定义脚本。如需详细了解执行顺序，请参阅[启动脚本执行顺序](../../../index.md#startup-script-order)。 | `post-startup-script` | Cloud Storage 中启动后脚本的 URI，例如 `gs://bucket/hello.sh`。默认情况下，此功能处于关闭状态。 |
| 启动脚本后行为 | 定义启动后脚本运行的时间和方式。 | `post-startup-script-behavior` | - `run_once`（默认）：在实例创建或升级后运行启动脚本一次。 - `run_every_start`：在每次启动后运行启动后脚本。 - `download_and_run_every_start`：从来源重新下载启动后脚本，然后在每次启动后运行该脚本。 |
| 报告事件健康状况 | 每 30 秒检查一次虚拟机指标的健康状况。 | `report-event-health` | - `true`（默认值）：启用事件健康状况报告。 - `false`：停用事件健康状况报告。 |
| 启用 JupyterLab 4 或切换到 JupyterLab 3 | 启用 JupyterLab 3。JupyterLab 4 默认处于启用状态。 | `enable-jupyterlab4` | - `true`（默认值）：启用 JupyterLab 4。 - `false`：启用 JupyterLab 3。 |
| Antigravity CLI | 在运行 Debian 12 (`workbench-instances-2603`) 或更高版本映像的实例上，启用 [Antigravity CLI](antigravity-cli.md) 及其启动器图块、笔记本技能、插件和 `%%agy` 单元格魔术。实例会在启动时应用该值。 | `enable-antigravity` | - `true`（新实例的默认设置）：开启 Antigravity CLI。 - `false`：停用 Antigravity CLI。 |

## 启动脚本执行顺序

如果您为 Agent Platform Workbench 实例使用多个启动脚本，这些脚本会按以下顺序运行：

1. `startup-script`：初始启动后每次启动期间的第一次运行。
2. `startup-script-url`：初始启动后每次启动期间的第二次运行。
3. `workbench-startup-scripts`：在 Compute Engine 启动脚本（`startup-script` 和 `startup-script-url`）完成后运行。
4. `post-startup-script`：在 `workbench-startup-scripts` 完成后运行。

请注意，对于 `post-startup-script` 元数据键，您必须以 Cloud Storage URI 的形式提供脚本。您不能直接将脚本内容作为值提供。

## Compute Engine 管理的元数据

Compute Engine 预定义了部分元数据键。如需了解详情，请参阅[预定义的元数据键](https://docs.cloud.google.com/compute/docs/metadata/predefined-metadata-keys?hl=zh-cn)。

## 受保护的元数据键

某些元数据键已为系统预留，仅供系统使用。如果您为这些元数据键分配值，则新值将会被系统值覆盖。

预留的元数据键包括但不限于：

- `agent-health-check-interval-seconds`
- `agent-health-check-path`
- `cos-update-strategy`
- `custom-container-image`
- `custom-container-payload`
- `data-disk-uri`
- `dataproc-allow-custom-clusters`
- `dataproc-cluster-name`
- `dataproc-configs`
- `dataproc-default-subnet`
- `dataproc-locations-list`
- `dataproc-machine-types-list`
- `dataproc-notebooks-url`
- `dataproc-region`
- `dataproc-service-account`
- `disable-check-xsrf`
- `euc-enabled`
- `framework`
- `generate-diagnostics-bucket`
- `generate-diagnostics-file`
- `generate-diagnostics-options`
- `google-logging-enabled`
- `image-url`
- `install-monitoring-agent`
- `install-nvidia-driver`
- `installed-extensions`
- `last_updated_diagnostic`
- `last_updated_diagnostics`
- `notebooks-api`
- `notebooks-api-version`
- `notebooks-examples-location`
- `notebooks-location`
- `proxy-backend-id`
- `proxy-byoid-url`
- `proxy-mode`
- `proxy-status`
- `proxy-url`
- `proxy-user-mail`
- `report-container-health`
- `report-event-url`
- `report-notebook-metrics`
- `report-system-health`
- `report-system-status`
- `resource-url`
- `restriction`
- `serial-port-logging-enable`
- `service-account-mode`
- `shutdown-script`
- `title`
- `use-collaborative`
- `user-data`
- `version`

## 创建具有特定元数据的实例

您可以使用 Google Cloud 控制台、Google Cloud CLI、Terraform 或 Notebooks API 创建具有特定元数据的 Agent Platform Workbench 实例。

### 控制台

创建 Agent Platform Workbench 实例时，您可以在**高级选项**的**环境**部分中添加元数据。

![“环境”部分中的“添加元数据”按钮](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/metadata-during-create.png?hl=zh-cn)

### gcloud

创建 Agent Platform Workbench 实例时，您可以使用以下命令添加元数据：

```bash
gcloud workbench instances create INSTANCE_NAME --metadata=KEY=VALUE
```

### Terraform

如需添加元数据，请使用元数据键值对创建资源。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      key = "value"
    }
  }
}
```

### Notebooks API

使用 [`instances.create`](../reference/rest/v2/projects.locations.instances/create.md) 方法和元数据值来管理相应的功能。

## 更新实例的元数据

您可以使用 Google Cloud 控制台、Google Cloud CLI、Terraform 或 Notebooks API 更新 Agent Platform Workbench 实例的元数据。

### 控制台

如需更新 Agent Platform Workbench 实例的元数据，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在实例列表中，点击要更新的实例名称。
3. 在**实例详情**页面上，点击**软件和安全**。
4. 在**元数据**部分，更新要更改的元数据键值对。
5. 点击**提交**。

### gcloud

您可以使用以下命令更新 Agent Platform Workbench 实例上的元数据：

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=KEY=VALUE
```

### Terraform

您可以更改元数据键值对，以管理 Agent Platform Workbench 实例上的相应功能。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      key = "updated_value"
    }
  }
}
```

### Notebooks API

使用 [`instances.patch`](../reference/rest/v2/projects.locations.instances/patch.md) 方法与元数据值以及 `updateMask` 中的 `gce_setup.metadata` 来管理相应的功能。

## 从实例中移除元数据

您可以使用 Google Cloud 控制台、Google Cloud CLI、Terraform 或 Notebooks API 从 Agent Platform Workbench 实例中移除元数据。

### 控制台

如需从 Agent Platform Workbench 实例中移除元数据，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在实例列表中，点击要修改的实例名称。
3. 在**实例详情**页面上，点击**软件和安全**。
4. 在**元数据**部分，在要删除的键值对右侧，点击delete**删除**。
5. 点击**提交**。

### gcloud

您可以使用以下命令从 Agent Platform Workbench 实例中移除元数据：

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=KEY
```

### Terraform

您可以移除元数据键值对，以管理 Agent Platform Workbench 实例的相应功能。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
    }
  }
}
```

### Notebooks API

使用 [`instances.patch`](../reference/rest/v2/projects.locations.instances/patch.md) 方法并将元数据值设置为空字符串，并使用 `updateMask` 中的 `gce_setup.metadata`，以移除相应的功能。
