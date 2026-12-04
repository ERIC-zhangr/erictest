---
title: "创建启用了机密计算功能的实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-confidential-computing?hl=zh-cn
---

本文档介绍了如何创建启用了机密计算功能的 Gemini Enterprise Agent Platform Workbench 实例。

## 概览

机密计算是一种通过基于硬件的可信执行环境 (TEE) 来保护使用中的数据的方法。TEE 是安全且独立的环境，可防止对使用中的应用和数据进行未经授权的访问或修改。此安全标准由[机密计算联盟](https://confidentialcomputing.io/)定义。

如果创建启用了机密计算功能的 Agent Platform Workbench 实例，该新创建的 Agent Platform Workbench 实例将是机密虚拟机实例。如需详细了解机密虚拟机实例，请参阅[机密虚拟机概览](https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview?hl=zh-cn)。

## 准备工作

### 所需的角色

如需获得创建 Agent Platform Workbench 实例所需的权限，请让您的管理员为您授予项目的 [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.runner) (`roles/notebooks.runner`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建实例

您可以使用 Google Cloud 控制台、gcloud CLI 或 REST API 创建启用了机密计算功能的实例：

### 控制台

如需创建启用了机密计算功能的 Agent Platform Workbench 实例，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**机器类型**部分中，选择 N2D 机器类型。仅支持 N2D 机器类型。
5. 在**机密虚拟机服务**下，选择**启用机密计算**。
6. 在**启用机密计算**对话框中，点击**启用**。
7. 点击**创建**。

   Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会激活一个**打开 JupyterLab** 链接。

### gcloud

如需创建启用了机密计算功能的 Agent Platform Workbench 实例，请使用 [`gcloud workbench instances create`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create?hl=zh-cn) 命令并将 `--confidential-compute-type` 设置为 `SEV`。

在使用下面的命令数据之前，请先进行以下替换：

- `INSTANCE_NAME`：Agent Platform Workbench 实例的名称；必须以字母开头，后面最多可跟 62 个小写字母、数字或连字符 (-)，但不能以连字符结尾
- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)，例如 `n2d-standard-2`

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --machine-type=MACHINE_TYPE \
    --confidential-compute-type=SEV
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --machine-type=MACHINE_TYPE `
    --confidential-compute-type=SEV
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --machine-type=MACHINE_TYPE ^
    --confidential-compute-type=SEV
```

Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会在 Google Cloud 控制台中激活**打开 JupyterLab** 链接。

### REST

如需创建启用了机密计算功能的 Agent Platform Workbench 实例，请使用 [`projects.locations.instances.create`](../reference/rest/v2/projects.locations.instances/create.md) 方法，并在 [`GceSetup`](../reference/rest/v2/projects.locations.instances.md#gcesetup) 中添加 `confidentialInstanceConfig`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)，例如 `n2d-standard-2`

HTTP 方法和网址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances
```

请求 JSON 正文：

```
{
  "gce_setup": {
    "machine_type": "MACHINE_TYPE",
    "confidentialInstanceConfig": {
      "confidentialInstanceType": SEV
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances" | Select-Object -Expand Content
```

Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会在 Google Cloud 控制台中激活**打开 JupyterLab** 链接。

## 确认实例是否已启用机密计算功能

如需确认 Agent Platform Workbench 实例是否已启用机密计算功能，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在**实例名称**列中，点击要检查的实例的名称。

   **实例详情**页面会打开。
3. 点击**虚拟机详情**旁边的**在 Compute Engine 中查看**。
4. 在 Compute Engine 详情页面上，**机密虚拟机服务**的值显示为 `Enabled` 或 `Disabled`。

## 限制

创建或使用启用了机密计算功能的 Agent Platform Workbench 实例时，存在以下局限性：

- 仅支持 N2D 机器类型。请参阅 [N2D 机器类型](https://docs.cloud.google.com/compute/docs/general-purpose-machines?hl=zh-cn#n2d_machine_types)。
- 仅支持 AMD SEV 机密计算技术。如需了解详情，请参阅 [AMD SEV](https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview?hl=zh-cn#amd_sev)。
- 创建 Agent Platform Workbench 实例后，无法启用或停用机密计算功能。

## 结算

使用启用了机密计算功能的 Agent Platform Workbench 实例时，您需要为以下各项支付费用：

- Agent Platform Workbench 实例使用费。请参阅 [Agent Platform 价格](../../../generative-ai/pricing.md#notebooks)。
- 机密计算使用费。请参阅[机密虚拟机价格](https://cloud.google.com/confidential-computing/confidential-vm/pricing?hl=zh-cn)。

## 后续步骤

- 如需使用笔记本帮助您开始使用 Gemini Enterprise Agent Platform 和其他 Google Cloud 服务，请参阅 [Agent Platform 笔记本教程](../../../machine-learning/tutorials/jupyter-notebooks.md)。
- 如需检查 Agent Platform Workbench 实例的健康状况，请参阅[监控健康状况](monitor-health.md)。
