---
title: "在 Colab Enterprise 中创建运行时模板"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-runtime-template?hl=zh-cn
---

本页面介绍如何在 Colab Enterprise 中创建运行时模板。

如需在笔记本中运行代码，请使用名为运行时的计算资源。您可以使用默认运行时或根据运行时模板创建的运行时。通过创建运行时模板，您可以配置模板以根据需要优化运行时的性能、费用和其他特性。

详细了解[运行时和运行时模板](https://docs.cloud.google.com/colab/docs/runtimes?hl=zh-cn)。

## 准备工作

### 所需的角色

如需获得在 Colab Enterprise 中创建运行时模板所需的权限，请让您的管理员为您授予项目的 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseAdmin)) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

## 创建运行时模板

如需创建运行时模板，您可以使用 Google Cloud 控制台、Google Cloud CLI、REST API 或 Terraform。

### 控制台

如需创建运行时模板，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **运行时模板**页面。

   [进入运行时模板](https://console.cloud.google.com/agent-platform/colab/runtime-templates?hl=zh-cn)
2. 点击 add_box **新建模板**。

   此时会显示**创建新的运行时模板**对话框。

### 运行时基础知识

1. 在**运行时基本信息**部分中，输入**显示名称**。
2. 在**区域**菜单中，选择需要运行时模板的区域。
3. 可选：添加运行时模板的**说明**。
4. 可选：如需添加标签，请点击 add **添加标签**，然后输入**键**和**值**对。
    如需添加更多标签，请重复此步骤。
5. 点击**继续**。

### 配置计算

1. 在**配置计算**部分的**机器类型**菜单中，选择机器类型。如需了解机器类型，请参阅[机器家族资源和比较指南](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)。

   如果您选择的是带有 GPU 的机器类型，请选择**加速器类型**和**加速器数量**。如果您无法选择所需的 GPU 数量，可能需要增加配额。请参阅[申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。
2. 在**数据磁盘类型**菜单中，选择磁盘类型。
3. 在**数据磁盘大小**字段中，输入大小（以 GB 为单位）。
4. 在**空闲机器关停**部分中：

  - 如需关闭空闲机器关停，请清除**启用空闲机器关停**。
  - 如需更改非活跃时间段，请在**关停前保持非活跃状态的时间（分钟）**部分中，将数字更改为所需的非活跃分钟数。在 Google Cloud 控制台中，您可以将此设置设为 10 到 1440 之间的任何整数值。

5. 点击**继续**。

### 环境

1. 在**环境**部分中，选择**环境**。
    默认值为**最新**（目前为 Python 3.13）。
2. 可选：在**启动后脚本**字段中，输入启动后脚本的 URI。如需详细了解如何使用启动后脚本，请参阅[使用启动后脚本](https://docs.cloud.google.com/colab/docs/post-startup-script?hl=zh-cn)。
3. 可选：在启动后脚本网址下，选择启动后脚本的行为。默认行为是**运行一次**。如需了解详情，请参阅[启动后脚本行为](https://docs.cloud.google.com/colab/docs/post-startup-script?hl=zh-cn#behavior)。
4. 可选：如需添加环境变量，请点击 add **添加环境变量**，然后输入**键**和**值**对。
    如需添加更多环境变量，请重复此步骤。
5. 点击**继续**。

### 网络和安全

1. 在**网络和安全**部分的**网络**菜单中，选择一个网络。如果您未选择网络，则系统会选择您的默认网络。
2. 在**子网**菜单中，选择一个子网。
3. 如需停用公共互联网访问权限，请清除**启用公共互联网访问权限**复选框。
4. 如需停用最终用户凭据访问权限，请清除**启用最终用户凭据**复选框。

### 完成运行时模板的创建

点击**创建**以完成运行时模板的创建。

您的运行时模板会显示在**运行时模板**标签页上的列表中。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `DISPLAY_NAME`：运行时模板的显示名称。
- `PROJECT_ID`：您的项目 ID。
- `REGION`：您希望运行时模板所在的区域。
- `MACHINE_TYPE`：要用于运行时的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)。
- `ACCELERATOR_TYPE`：要用于运行时的硬件加速器类型。
- `ACCELERATOR_COUNT`：要用于运行时的加速器数量。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" \
    --project=PROJECT_ID \
    --region=REGION \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" `
    --project=PROJECT_ID `
    --region=REGION `
    --machine-type=MACHINE_TYPE `
    --accelerator-type=ACCELERATOR_TYPE `
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" ^
    --project=PROJECT_ID ^
    --region=REGION ^
    --machine-type=MACHINE_TYPE ^
    --accelerator-type=ACCELERATOR_TYPE ^
    --accelerator-count=ACCELERATOR_COUNT
```

如需详细了解用于从命令行创建运行时模板的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/create?hl=zh-cn)。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `REGION`：您希望运行时模板所在的区域。
- `PROJECT_ID`：您的项目 ID。
- `DISPLAY_NAME`：运行时模板的显示名称。
- `MACHINE_TYPE`：要用于运行时的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)。
- `ACCELERATOR_TYPE`：要用于运行时的硬件加速器类型。
- `ACCELERATOR_COUNT`：要用于运行时的加速器数量。

HTTP 方法和网址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates
```

请求 JSON 正文：

```
{
  "displayName": "DISPLAY_NAME",
  "machineSpec": {
    {
      "machineType": MACHINE_TYPE
      "acceleratorType": ACCELERATOR_TYPE,
      "acceleratorCount": ACCELERATOR_COUNT,
    }
  },
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates" | Select-Object -Expand Content
```

如果成功，响应正文将包含一个 [Operation](../../reference/rest/Shared.Types/ListOperationsResponse.md#Operation) 实例。

如需了解详情，请参阅 [`notebookRuntimeTemplates.create` REST API 文档](../../reference/rest/v1/projects.locations.notebookRuntimeTemplates/create.md)。

## 授予对运行时模板的访问权限

创建运行时模板后，您必须授予该模板的访问权限，以使主账号可以使用它。主账号只有在具有以下权限时才能根据运行时模板[创建运行时](https://docs.cloud.google.com/colab/docs/create-runtime?hl=zh-cn)：

- 运行时模板的访问权限。
- 创建运行时所需的权限。

## 后续步骤

- 详细了解[运行时和运行时模板](https://docs.cloud.google.com/colab/docs/runtimes?hl=zh-cn)。
- 了解如何根据运行时模板[创建运行时](https://docs.cloud.google.com/colab/docs/create-runtime?hl=zh-cn)。
