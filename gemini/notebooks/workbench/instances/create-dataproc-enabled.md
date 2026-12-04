---
title: "创建启用了 Spark 的 Managed Service for Apache Spark Agent Platform Workbench 实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-dataproc-enabled?hl=zh-cn
---

> **Dataproc Serverless** 现已更名为 **Managed Service for Apache Spark**。在更新之前， Google Cloud 控制台和 JupyterLab 页面将引用之前的名称。

本页面介绍了如何创建启用了 Managed Service for Apache Spark 的 Gemini Enterprise Agent Platform Workbench 实例。本页面还介绍了 Managed Service for Apache Spark JupyterLab 扩展程序的优势，并简要介绍了如何将该扩展程序与 Managed Service for Apache Spark 和 Managed Service for Apache Spark on Compute Engine 搭配使用。

## Managed Service for Apache Spark JupyterLab 扩展程序概览

从 `M113` 版及更高版本开始，Agent Platform Workbench 实例预安装了 Managed Service for Apache Spark JupyterLab 扩展程序。

> **注意：**您还可以[在本地机器或 Compute Engine 虚拟机实例上安装和使用 Managed Service for Apache Spark JupyterLab 扩展程序](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions?hl=zh-cn)。

Managed Service for Apache Spark JupyterLab 扩展程序提供了两种运行 Apache Spark 笔记本作业的方法：Managed Service for Apache Spark 集群和 Managed Service for Apache Spark。

- **Managed Service for Apache Spark 集群**包含一组丰富的功能，可控制 Spark 运行的基础架构。您可以选择 Spark 集群的大小和配置，从而对您的环境进行自定义和控制。此方法非常适合复杂的工作负载、长时间运行的作业和精细的资源管理。
- **Managed Service for Apache Spark** 消除了基础架构问题。您只需提交 Spark 作业，Google 会在后台处理资源的预配、伸缩和优化。这种无服务器方法为数据科学和机器学习工作负载提供了经济实惠的方案。

无论选择哪一种方法，您都可以使用 Spark 进行数据处理和分析。选择 Managed Service for Apache Spark 集群还是 Managed Service for Apache Spark 取决于您的特定工作负载要求、所需的控制级别和资源使用模式。

使用 Managed Service for Apache Spark 处理数据科学和机器学习工作负载的优势包括：

- **无需管理集群**：您无需担心预配、配置或管理 Spark 集群。这样可以节省时间和资源。
- **自动扩缩**：Managed Service for Apache Spark 会根据工作负载自动扩缩，因此您只需为使用的资源付费。
- **高性能**：Managed Service for Apache Spark 针对性能进行了优化，并利用 Google Cloud的基础架构。
- **与其他 Google Cloud 技术集成**：Managed Service for Apache Spark 与其他 Google Cloud 产品（例如 BigQuery 和 Knowledge Catalog）集成。

如需了解详情，请参阅 [Managed Service for Apache Spark 文档](https://docs.cloud.google.com/dataproc-serverless/docs?hl=zh-cn)。

## 准备工作

### 所需的角色

如需确保服务账号拥有在 Managed Service for Apache Spark 集群上运行笔记本文件所需的权限，请让您的管理员为服务账号授予以下 IAM 角色：

> **重要提示：**您必须向服务账号（而不是向您的用户账号）授予这些角色。如果未能向正确的主账号授予这些角色，可能会导致权限错误。

- 针对您的项目的 [Dataproc Worker](https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc?hl=zh-cn#dataproc.worker) (`roles/dataproc.worker`)
- 针对拥有 `dataproc.clusters.use` 权限的集群的 [Dataproc Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc?hl=zh-cn#dataproc.editor) (`roles/dataproc.editor`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

这些预定义角色包含在 Managed Service for Apache Spark 集群或 Managed Service for Apache Spark 集群上运行笔记本文件所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

在 Managed Service for Apache Spark 集群或 Managed Service for Apache Spark 集群上运行笔记本文件需要以下权限：

- `dataproc.agents.create`
- `dataproc.agents.delete`
- `dataproc.agents.get`
- `dataproc.agents.update`
- `dataproc.tasks.lease`
- `dataproc.tasks.listInvalidatedLeases`
- `dataproc.tasks.reportStatus`
- `dataproc.clusters.use`

您的管理员也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为服务账号授予这些权限。

## 创建已启用 Managed Service for Apache Spark 的实例

如需创建启用了 Managed Service for Apache Spark 的 Agent Platform Workbench 实例，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，确保选中**启用 Dataproc Serverless Interactive 会话**。
5. 确保将 **Workbench 类型**设置为**实例**。
6. 在**环境**部分中，确保您使用最新版本或编号为 `M113` 或更高的版本。
7. 点击**创建**。

   Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会激活一个**打开 JupyterLab** 链接。

> **注意：**特定的网络配置可能会影响您使用 Managed Service for Apache Spark 扩展程序的能力。如需详细了解如何确保网络配置兼容，请参阅[网络配置选项](create.md#network-options)。

## 打开 JupyterLab

在实例名称旁边，点击**打开 JupyterLab**。

JupyterLab **启动器**标签页会在浏览器中打开。默认情况下，该标签页包含 **Managed Service for Apache Spark Notebooks** 和 **Managed Service for Apache Spark Jobs and Sessions** 部分。如果所选项目和区域中存在支持 Jupyter 的集群，则系统会显示一个名为 **Managed Service for Apache Spark Cluster Notebooks** 的部分。

## 将该扩展程序与 Managed Service for Apache Spark 搭配使用

与 Agent Platform Workbench 实例位于同一区域和项目中的 Managed Service for Apache Spark 运行时模板显示在 JupyterLab **启动器**标签页的 **Managed Service for Apache Spark Notebooks** 部分中。

如需创建运行时模板，请参阅[创建 Managed Service for Apache Spark 运行时模板](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions?hl=zh-cn#create_a_serverless_runtime_template)。

如需打开新的 Serverless Spark 笔记本，请点击运行时模板。远程 Spark 内核大约需要一分钟才能启动。内核启动后，您就可以开始编写代码了。

## 将扩展程序与 Managed Service for Apache Spark on Compute Engine 搭配使用

如果您创建了 [Managed Service for Apache Spark on Compute Engine Jupyter 集群](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter?hl=zh-cn#install_jupyter)，则**启动器**标签页会包含 **Managed Service for Apache Spark Cluster Notebooks** 部分。

对于您有权访问该区域和项目中的每个支持 Jupyter 的 Managed Service for Apache Spark 集群，系统都会显示四个卡片。

如需更改区域和项目，请执行以下操作：

1. 选择**设置 > Cloud Managed Service for Apache Spark 设置**。
2. 在 **Setup Config** 标签页上的**项目信息**下，更改**项目 ID** 和**区域**，然后点击**保存**。

   这些更改在您重启 JupyterLab 后才会生效。
3. 如需重启 JupyterLab，请选择**文件 > 关停**，然后点击 **Agent Platform Workbench 实例**页面上的**打开 JupyterLab**。

如需创建新笔记本，请点击相应卡片。Managed Service for Apache Spark 集群上的远程内核启动后，您可以开始编写代码，然后在集群上运行代码。

## 使用 gcloud CLI 和 API 管理实例上的 Managed Service for Apache Spark

本部分介绍了在 Agent Platform Workbench 实例上管理 Managed Service for Apache Spark 的方法。

### 更改 Managed Service for Apache Spark 集群的区域

Agent Platform Workbench 实例的默认内核（例如 Python 和 TensorFlow）是在实例的虚拟机中运行的本地内核。在启用了 Managed Service for Apache Spark 的 Agent Platform Workbench 实例上，您的笔记本通过远程内核在 Managed Service for Apache Spark 集群上运行。
远程内核在实例虚拟机外部的服务上运行，这使您可以访问同一项目中的任何 Managed Service for Apache Spark 集群。

默认情况下，Agent Platform Workbench 使用实例所在区域中的 Managed Service for Apache Spark 集群，但您可以[更改 Managed Service for Apache Spark 区域](../../../index.md#dataproc-compute)，只要 Managed Service for Apache Spark 集群上启用了[组件网关](https://docs.cloud.google.com/dataproc/docs/concepts/accessing/dataproc-gateways?hl=zh-cn)和[可选的 Jupyter 组件](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter?hl=zh-cn)。

### 测试访问权限

默认情况下，Agent Platform Workbench 实例会启用 Managed Service for Apache Spark JupyterLab 扩展程序。如需测试对 Managed Service for Apache Spark 的访问权限，您可以通过向 `kernels.googleusercontent.com` 网域发送以下 curl 请求来检查对实例远程内核的访问权限：

```
curl --verbose -H "Authorization: Bearer $(gcloud auth print-access-token)" https://PROJECT_ID-dot-REGION.kernels.googleusercontent.com/api/kernelspecs | jq .
```

如果 curl 命令失败，请检查并确保：

1. 您的 DNS 条目配置正确。
2. 同一项目中有一个可用集群（如果不存在，您需要创建一个）。
3. 您的集群已启用[组件网关](https://docs.cloud.google.com/dataproc/docs/concepts/accessing/dataproc-gateways?hl=zh-cn)和[可选的 Jupyter 组件](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter?hl=zh-cn)。

### 停用 Managed Service for Apache Spark

Agent Platform Workbench 实例创建时默认启用 Managed Service for Apache Spark。您可以通过将 `disable-mixer` `metadata` 键设置为 `true`，在创建 Agent Platform Workbench 实例时停用 Managed Service for Apache Spark。

```bash
gcloud workbench instances create INSTANCE_NAME --metadata=disable-mixer=true
```

### 启用 Managed Service for Apache Spark

您可以通过更新元数据值，在已停止的 Agent Platform Workbench 实例上启用 Managed Service for Apache Spark。

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=disable-mixer=false
```

## 使用 Terraform 管理 Managed Service for Apache Spark

在 Terraform 上，Agent Platform Workbench 实例的 Managed Service for Apache Spark 使用元数据字段中的 `disable-mixer` 键进行管理。通过将 `disable-mixer` `metadata` 键设置为 `false` 来启用 Managed Service for Apache Spark。将 `disable-mixer` 元数据键设置为 `true` 可以关闭 Managed Service for Apache Spark。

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
      disable-mixer = "false"
    }
  }
}
```

## 问题排查

如需诊断和解决与创建 Managed Service for Apache Spark 实例相关的问题，请参阅[排查 Agent Platform Workbench 问题](../../../machine-learning/general/troubleshooting-workbench.md#dataproc-instances)。

## 后续步骤

- 如需详细了解 Managed Service for Apache Spark JupyterLab 扩展程序，请参阅[使用 JupyterLab 扩展程序开发无服务器 Spark 工作负载](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions?hl=zh-cn)。
- 如需详细了解 Managed Service for Apache Spark，请参阅 [Managed Service for Apache Spark 文档](https://docs.cloud.google.com/dataproc-serverless/docs?hl=zh-cn)
- [了解如何在不预配和管理集群的情况下运行 Managed Service for Apache Spark 工作负载。](https://cloud.google.com/blog/products/data-analytics/serverless-spark-on-google-cloud-interactive-tutorial?hl=zh-cn)
- 如需详细了解如何将 Spark 与 Google Cloud 产品和服务搭配使用，请参阅 [Spark on Google Cloud](https://docs.cloud.google.com/solutions/spark?hl=zh-cn)。
- 浏览 [GitHub 上提供的 Managed Service for Apache Spark 模板](https://github.com/GoogleCloudPlatform/dataproc-templates)。
- 通过 [GitHub 上的 `serverless-spark-workshop`](https://github.com/GoogleCloudPlatform/serverless-spark-workshop) 了解 Serverless Spark。
- 阅读 [Apache Spark 文档](https://spark.apache.org/docs/latest/)。
