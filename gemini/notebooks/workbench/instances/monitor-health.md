---
title: "监控健康状况"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health?hl=zh-cn
---

Gemini Enterprise Agent Platform Workbench 实例提供了多种方法来监控笔记本的健康状况。本页面介绍如何使用这些方法。

## 监控健康状况的方法

您可以通过几种不同的方法来监控 Agent Platform Workbench 实例的健康状况。本页面介绍如何使用以下方法：

- [使用客机属性报告系统健康状况](../../../index.md#guest-attributes)
- [向 Cloud Monitoring 报告自定义指标](../../../index.md#report-custom-metrics)
- [通过在 Agent Platform Workbench 实例上安装 Monitoring 来向 Monitoring 报告系统和应用指标](../../../index.md#install-monitoring)
- [使用诊断工具](../../../index.md#diagnostic-tool)

### 准备工作

## 使用客机特性报告系统健康状况

您可以使用客机特性来报告以下核心服务的系统健康状况：

- Docker 服务
- Docker 反向代理代理
- Jupyter 服务
- Jupyter API

客机属性是指应用在 Agent Platform Workbench 实例上运行时可写入的特定类型的自定义元数据。如需详细了解客机属性，请参阅[虚拟机元数据简介](https://docs.cloud.google.com/compute/docs/metadata/overview?hl=zh-cn#guest_attributes)。

### 实例如何使用客机属性报告系统健康状况

`notebooks-collection-agent` 服务在后台运行 Python 进程，以验证 Agent Platform Workbench 实例的核心服务的状态，并将客机属性更新为 `1`（如果未检测到任何问题）或 `-1`（如果检测到故障）。

要使用 `notebooks-collection-agent` 服务报告 Agent Platform Workbench 实例的健康状况，您必须在创建 Agent Platform Workbench 实例时启用以下客机属性：

- `enable-guest-attributes=TRUE`：这会在 Agent Platform Workbench 实例上启用客机属性。默认情况下，所有新实例都会启用此属性。
- `report-event-health=TRUE`：这会将系统健康状况检查结果记录到客机特性。

`notebooks-collection-agent` 服务不需要任何特殊权限即可写入实例的客机特性。

> **注意**：`notebooks-collection-agent` 服务使用大约 50 MB 的内存在后台运行。

### 创建启用了系统健康状况客机属性的 Agent Platform Workbench 实例

如需使用系统健康状况客机属性报告 Agent Platform Workbench 实例的运行状况，您必须在创建 Agent Platform Workbench 实例时选中**启用系统健康状况报告**复选框。

您可以使用 Google Cloud 控制台或 Google Cloud CLI 启用系统健康状况报告。

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    查看可用的 [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#workbench-locations)。

5. 在**系统健康状况**部分的**报告**中，选择**报告系统健康状况**。
6. 完成实例创建对话框的其余部分，然后点击**创建**。

### gcloud

1. 在 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell?hl=zh-cn) 中或安装了 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs?hl=zh-cn) 的任何环境中，输入以下 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud?hl=zh-cn) 命令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=enable-guest-attributes=TRUE,report-event-health=TRUE
   ```

   请替换以下内容：

  - `INSTANCE_NAME`：新实例的名称
  - `IMAGE_FAMILY`：要用于创建实例的映像系列名称
  - `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)；例如 `n1-standard-4`
  - `ZONE`：您希望新实例所在的可用区，例如 `us-west1-a`

2. 通过[Google Cloud 控制台](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)访问您的实例。

### 通过客机特性监控系统健康状况

对于[已启用相关客机属性](../../../index.md#enable-guest-attributes)的 Agent Platform Workbench 实例，您可以使用 Google Cloud 控制台、Google Cloud CLI 和 Compute Engine 命令，或 Google Cloud CLI 和 Gemini Enterprise Agent Platform Workbench 命令来检索系统健康状况客机属性的值。

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击要查看其系统健康状况的实例名称。
3. 在**实例详情**页面上，点击**健康状况**标签页。查看实例及其核心服务的状态。

### gcloud 和 Compute Engine

```bash
gcloud compute instances get-guest-attributes INSTANCE_NAME \
    --zone ZONE
```

请替换以下内容：

- `INSTANCE_NAME`：实例的名称
- `ZONE`：实例所在的可用区

如果您的核心服务健康状况良好，结果将如下所示。
值 `1` 表示未检测到故障。

```
 NAMESPACE   KEY                         VALUE
 notebooks   docker_proxy_agent_status   1
 notebooks   docker_status               1
 notebooks   jupyterlab_api_status       1
 notebooks   jupyterlab_status           1
 notebooks   system-health               1
 notebooks   updated                     2023-06-20 17:00:00.12345
```

如果四个核心服务中的任何一个发生故障，系统健康状况将报告为值 `-1`，表示系统故障。在大多数情况下，系统故障意味着无法访问 JupyterLab。

故障结果的示例可能如下所示。

```
 NAMESPACE   KEY                         VALUE
 notebooks   docker_proxy_agent_status   -1
 notebooks   docker_status               -1
 notebooks   jupyterlab_api_status       1
 notebooks   jupyterlab_status           1
 notebooks   system-health               -1
 notebooks   updated                     2023-06-20 17:00:00.12345
```

## 向 Monitoring 报告自定义指标

利用 Agent Platform Workbench 实例，您可以收集系统状态和 JupyterLab 指标，并将它们报告给 Cloud Monitoring。这些自定义指标与[在 Agent Platform Workbench 实例上安装 Monitoring](../../../index.md#install-monitoring) 时报告的标准指标不同。

报告给 Monitoring 的自定义指标包括：

- 以下 Agent Platform Workbench 核心服务的系统健康状况：

  - Docker 服务
  - Docker 反向代理代理
  - Jupyter 服务
  - Jupyter API

- 以下 JupyterLab 指标：

  - 内核数量
  - 终端数量
  - 连接数量
  - 会话数量
  - 最高内存使用量
  - 高内存
  - 当前内存量

### 实例如何向 Monitoring 报告自定义指标

要向 Monitoring 报告自定义指标，您必须在创建 Agent Platform Workbench 实例时启用 `report-notebook-metrics` 元数据设置。

您还必须确保 Agent Platform Workbench 实例的服务账号具有 Monitoring Metric Writer (`roles/monitoring.metricWriter`) 权限。如需了解详情，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

### 创建向 Monitoring 报告自定义指标的 Gemini Enterprise Agent Platform Workbench 实例

如需向 Monitoring 报告自定义指标，您必须在创建 Agent Platform Workbench 实例时选中**向 Cloud Monitoring 报告自定义指标**复选框。

您可以使用 Google Cloud 控制台或 gcloud CLI 启用向 Cloud Monitoring 报告自定义指标的功能。

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    查看可用的 [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#workbench-locations)。

5. 在**系统健康状况**部分的**报告**中，选择**向 Cloud Monitoring 报告自定义指标**。
6. 完成实例创建对话框的其余部分，然后点击**创建**。

### gcloud

1. 在 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell?hl=zh-cn) 中或安装了 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs?hl=zh-cn) 的任何环境中，输入以下 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud?hl=zh-cn) 命令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=report-notebook-metrics=TRUE
   ```

   请替换以下内容：

  - `INSTANCE_NAME`：新实例的名称
  - `IMAGE_FAMILY`：要用于创建实例的映像系列名称
  - `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)，例如 `n1-standard-4`
  - `ZONE`：您希望新实例所在的可用区，例如 `us-west1-a`

2. 通过[Google Cloud 控制台](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)访问您的实例。

### 向服务账号授予 Monitoring Metric Writer 权限

创建新的 Agent Platform Workbench 实例后，向 Agent Platform Workbench 实例的服务账号授予 Monitoring Metric Writer 权限 (`roles/monitoring.metricWriter`)。如需了解详情，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

### 通过 Monitoring 监控自定义指标

对于[启用了报告自定义指标功能](../../../index.md#report-custom-metrics)的 Agent Platform Workbench 实例，您可以使用 Google Cloud 控制台监控自定义指标。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击要查看其自定义指标的实例名称。
3. 在**实例详情**页面上，点击**监控**标签页。查看实例的自定义指标。

## 在实例上安装 Monitoring

此选项会自动安装 Monitoring。安装需要使用 256 MB 磁盘空间。需要连接到互联网才能向 Monitoring 报告指标。

### 实例如何报告系统和应用指标

如需通过在 Agent Platform Workbench 实例上安装 Cloud Monitoring 来报告系统和应用指标，您必须在创建 Agent Platform Workbench 实例时选中**安装 Cloud Monitoring 代理**复选框。
这些指标不同于您[启用 `report-notebook-metrics` 元数据设置](../../../index.md#report-custom-metrics)时报告的自定义指标。

### 创建用于向 Monitoring 报告系统和应用指标的 Agent Platform Workbench 实例

如需在 Agent Platform Workbench 实例上安装 Monitoring，您可以使用 Google Cloud 控制台或 gcloud CLI。

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    查看可用的 [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#workbench-locations)。

5. 在**系统健康状况**部分的**报告**中，选择**安装 Cloud Monitoring**。
6. 完成实例创建对话框的其余部分，然后点击**创建**。

### gcloud

1. 在 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell?hl=zh-cn) 中或安装了 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs?hl=zh-cn) 的任何环境中，输入以下 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud?hl=zh-cn) 命令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=install-monitoring-agent=TRUE
   ```

   请替换以下内容：

  - `INSTANCE_NAME`：新实例的名称
  - `IMAGE_FAMILY`：要用于创建实例的映像系列名称
  - `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)；例如 `n1-standard-4`
  - `ZONE`：您希望新实例所在的可用区，例如 `us-west1-a`

2. 通过[Google Cloud 控制台](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)访问您的实例。

### 通过 Monitoring 监控系统和应用指标

对于[已安装 Monitoring](../../../index.md#install-monitoring) 的 Agent Platform Workbench 实例，您可以使用 Google Cloud 控制台监控系统和应用指标：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击要查看其系统和应用指标的实例名称。
3. 在**实例详情**页面上，点击**监控**标签页。查看实例的系统和应用指标。 如需了解如何解读这些指标，请参阅[查看资源指标](https://docs.cloud.google.com/compute/docs/instances/observe-monitor-vms?hl=zh-cn#review_resource_metrics)。

## 使用诊断工具监控系统健康状况

Agent Platform Workbench 实例包含一个内置诊断工具，可帮助您监控实例的系统健康状况。

### 诊断工具执行的任务

该诊断工具会执行以下任务：

- 验证以下 Agent Platform Workbench 核心服务的状态：

  - Docker 服务
  - Docker 反向代理代理
  - Jupyter 服务
  - Jupyter API

- 检查启动磁盘和数据磁盘的磁盘占用空间是否超过 85% 的阈值。
- 安装 [`lsof`](https://github.com/lsof-org/lsof)（需要互联网连接）。
- 收集以下实例日志：

  - 网络信息（`ifconfig`、`netstat`）
  - `/var/log/` 文件夹中的日志
  - Docker 状态信息
  - `lsof`（打开文件）数据
  - Docker 服务状态
  - “反向代理”代理的状态
  - Jupyter 服务状态
  - Jupyter API 状态
  - 代理的代理配置文件
  - Python 进程

- 运行以下命令并收集结果：

  - pip freeze
  - conda list
  - gcloud compute instances describe `INSTANCE_NAME`
  - gcloud config list

### 运行诊断工具

如果您的实例使用自定义容器，请参阅 Agent Platform Workbench 自定义容器文档中的[运行诊断工具](create-custom-container.md#run-diagnostic-tool)。

如需在不使用自定义容器的实例中运行诊断工具，请完成以下步骤：

1. [使用 ssh 连接到您的 Agent Platform Workbench 实例](ssh-access.md)。
2. 在 SSH 终端中，运行以下命令：

   ```bash
   sudo -i
   cd /opt/deeplearning/bin/
   ./diagnostic_tool.sh
   ```

   诊断工具会收集日志，将它们压缩到 `.tar.gz` 文件中，并将该文件放到 `/tmp/` 文件夹中。
3. 提取该文件，然后评估内容。
   内容包括：

  - **`log` 文件夹**：`var/log/` 文件夹中的日志
  - **`report.log`**：收集的所有命令的输出
  - **`proxy-agent-config.json`**：代理配置信息
  - **Docker 日志**：包含 Docker 容器日志的 `-json.log` 文件

您可以将以下选项与诊断工具结合使用。

| 选项 | 说明 |
| --- | --- |
| -r | 尝试恢复失败的 Agent Platform Workbench 核心服务状态的修复选项 |
| -s | 在未确认的情况下运行 |
| -b | 将 `.tar.gz` 文件上传到 Cloud Storage 存储桶。 |
| -v | 在失败时排查相应工具的调试选项 |
| -c | 将 30 秒的数据包流量捕获到 Agent Platform Workbench 实例中，并过滤 SSH |
| -d | 用于保存日志的目标文件夹 |
| -h | 帮助 |

## 后续步骤

- [详细了解虚拟机元数据](https://docs.cloud.google.com/compute/docs/metadata/overview?hl=zh-cn)。
- [详细了解 Monitoring](https://docs.cloud.google.com/monitoring/docs/monitoring-overview?hl=zh-cn)。
