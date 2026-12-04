---
title: "在 Colab Enterprise 中创建运行时"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-runtime?hl=zh-cn
---

本页面介绍了如何在 Colab Enterprise 中创建、启动和删除运行时。

您可以创建一个运行时，以便在具有与默认配置不同的运行时上运行代码。运行时是根据运行时模板创建的，其中包括机型和磁盘大小等规范。

如需详细了解运行时，请参阅[运行时和运行时模板](https://docs.cloud.google.com/colab/docs/runtimes?hl=zh-cn)。

## 准备工作

### 所需的角色

如需获得在 Colab Enterprise 中创建运行时所需的权限，请让您的管理员为您授予项目的 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseAdmin)) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

## 创建运行时

如需创建运行时，您可以使用 Google Cloud 控制台或 Google Cloud CLI。

### 控制台

如需创建运行时，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **运行时**页面。

   [转到“运行时”](https://console.cloud.google.com/agent-platform/colab/runtimes?hl=zh-cn)
2. 在**区域**菜单中，选择要运行运行时环境的区域。它必须与使用它的笔记本位于同一区域。
3. 点击 add_box **创建**。

   系统会显示**创建 Agent Platform 运行时**对话框。
4. 在**运行时模板**菜单中，选择一个运行时模板。如果未列出任何运行时模板，请[创建运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。
5. 在**运行时名称**字段中，输入运行时的名称。
6. 点击**创建**。

默认情况下，当您创建运行时时，您会自动获得启动和删除该运行所需的权限。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `DISPLAY_NAME`：运行时的显示名称。
- `RUNTIME_TEMPLATE_ID`：运行时模板的 ID。运行时模板用于指定运行时的计算配置。
- `PROJECT_ID`：您的项目 ID。
- `REGION`：您希望运行时所在的区域。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" \
    --runtime-template=RUNTIME_TEMPLATE_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" `
    --runtime-template=RUNTIME_TEMPLATE_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" ^
    --runtime-template=RUNTIME_TEMPLATE_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

默认情况下，当您创建运行时时，您会自动获得启动和删除该运行所需的权限。

如需详细了解用于从命令行创建运行时模板的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes/create?hl=zh-cn)。

## 启动运行时

如需启动运行时，您可以使用 Google Cloud 控制台或 gcloud CLI。

### 控制台

如需启动运行时，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **运行时**页面。

   [转到“运行时”](https://console.cloud.google.com/agent-platform/colab/runtimes?hl=zh-cn)
2. 在**区域**菜单中，选择包含运行时的区域。
3. 选择您要启动的运行时。
4. 点击**开始**。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `RUNTIME_ID`：运行时的 ID。
- `PROJECT_ID`：您的项目 ID。
- `REGION`：运行时所在的区域。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

如需详细了解用于从命令行创建运行时模板的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/create?hl=zh-cn)。

## 删除运行时

如需删除运行时，您可以使用 Google Cloud 控制台或 gcloud CLI。

### 控制台

如需删除运行时，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **运行时**页面。

   [转到“运行时”](https://console.cloud.google.com/agent-platform/colab/runtimes?hl=zh-cn)
2. 在**区域**菜单中，选择包含运行时的区域。
3. 选择您要删除的运行时。
4. 点击 delete **删除**。
5. 点击**确认**。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `RUNTIME_ID`：运行时的 ID。
- `PROJECT_ID`：您的项目 ID。
- `REGION`：运行时所在的区域。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

如需详细了解用于从命令行创建运行时模板的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes/delete?hl=zh-cn)。

## 问题排查

本部分介绍了如何解决在 Colab Enterprise 中创建运行时的问题。

### 无法创建运行时

当您无法创建运行时时，就会出现此问题。 另请参阅[无法创建默认运行时](../../index.md#unable-to-create-default-runtime-no-template-create-permission)。
最常见的原因如下：

#### 配额不足

如果您无法创建运行时，则可能已超出 Compute Engine 运行时配额。

Colab Enterprise 为运行时使用 Compute Engine 配额。如需了解详情，请参阅 [Compute Engine 配额和限制概览](https://docs.cloud.google.com/compute/quotas-limits?hl=zh-cn)。

如需解决此问题，请[申请调整配额](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。

#### 无法获得的资源

尝试创建运行时时发生以下错误。

```
No available zone found for runtime RUNTIME_ID
for machine type MACHINE_TYPE
with accelerator type: ACCELERATOR. Please try again later.
```

如果笔记本区域中的机型配置没有可用的资源，则会出现此错误。

如需解决此问题，请尝试以下方法之一：

- 在其他区域中创建运行时。
- 创建具有其他机器类型配置的运行时模板，然后基于新的运行时模板创建运行时。

#### 默认运行时已存在

如果默认运行时已存在，则您尝试通过默认运行时模板创建运行时时，会发生以下错误。

```
Failed to create runtime

One click runtime already exists.
```

如果您尝试通过默认运行时模板创建运行时，则 Colab Enterprise 会尝试创建默认运行时。每位用户、每个项目和每个区域只能有一个默认运行时。如果该默认运行时已存在，则 Colab Enterprise 无法创建其他默认运行时。

如需解决此问题，请连接到现有的默认运行时，或通过非默认运行时模板创建运行时。

### 无法创建默认运行时

当 Colab Enterprise 创建默认运行时时，它会先创建一个默认运行时模板，然后使用该模板生成默认运行时。如果您尝试创建默认运行时，但没有创建运行时模板所需的权限，则 Colab Enterprise 无法创建默认运行时。

如需解决此问题，请让您的管理员为您授予可提供 `aiplatform.notebookRuntimeTemplates.create` 权限的角色。

## 后续步骤

- 详细了解[运行时和运行时模板](https://docs.cloud.google.com/colab/docs/runtimes?hl=zh-cn)。
- [连接到运行时](https://docs.cloud.google.com/colab/docs/connect-to-runtime?hl=zh-cn)。
- 了解如何[创建运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。
