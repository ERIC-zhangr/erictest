---
title: "使用第三方凭据创建实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance?hl=zh-cn
---

# 使用第三方凭据创建实例

本页面介绍了如何使用第三方凭据创建 Gemini Enterprise Agent Platform Workbench 实例。

## 概览

您可以使用员工身份联合提供的第三方凭据创建和管理 Gemini Enterprise Agent Platform Workbench 实例。
员工身份联合使用外部身份提供方 (IdP) 通过代理为一组用户授予对 Agent Platform Workbench 实例的访问权限。

通过向 Agent Platform Workbench 实例的服务帐号分配
[员工池主账号](https://docs.cloud.google.com/iam/docs/workforce-identity-federation?hl=zh-cn#representing-workforce-users)
，即可授予对 Agent Platform Workbench 实例的访问权限。

## 准备工作

1. 使用
       [员工 身份池](https://docs.cloud.google.com/iam/docs/workforce-identity-federation?hl=zh-cn#workforce-identity-pools)配置 IdP。

### 创建实例所需的角色

如需确保员工池主账号拥有创建 Agent Platform Workbench 实例所需的权限，请让您的管理员为员工池主账号授予项目的[Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.admin) (`roles/notebooks.admin`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为员工池主账号授予所需的权限。

### 使用第三方凭据所需的角色

您的员工池主账号需要有权访问 Agent Platform Workbench 实例的服务帐号，并拥有特定权限。

如需确保员工池主账号拥有通过第三方凭据使用 Agent Platform Workbench 实例所需的权限，请让您的管理员为员工池主账号授予您在创建实例时指定的服务帐号的以下 IAM 角色：

- [Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountTokenCreator) (`roles/iam.serviceAccountTokenCreator`)
- [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountUser) (`roles/iam.serviceAccountUser`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为员工池主账号授予所需的权限。

## 使用第三方凭据创建实例

如需确保 Agent Platform Workbench 实例包含 `byoid.googleusercontent.com` 网域，您必须执行以下操作之一：

- 使用 Google Cloud
  员工身份联合控制台创建实例。
- 创建实例时，使用 `enable_third_party_identity` 标志。

您可以通过
Google Cloud 控制台或 gcloud CLI 使用第三方凭据创建 Gemini Enterprise Agent Platform Workbench：

### 控制台

1. 使用员工池提供方登录 Google Cloud 控制台。

   [前往控制台](https://console.cloud.google/vertex-ai/?hl=zh-cn)
2. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google/vertex-ai/workbench/instances?hl=zh-cn)
3. 点击 add_box **新建**。
4. 在**新建实例**对话框中，点击**高级选项**。
5. 在**创建实例**对话框的 **IAM 和安全性**部分中，执行以下操作：

  1. 确保已选中**服务账号**。
  2. 清除**使用默认 Compute Engine 服务账号**，然后在**服务账号电子邮件地址**字段中输入与您的员工主账号关联的服务账号电子邮件地址。

6. 点击**创建** 。

   Agent Platform Workbench 会创建一个实例并自动启动该实例。
   当实例可供使用时，Agent Platform Workbench 会激活一个**打开 JupyterLab** 链接。

### gcloud

如需使用员工身份池向 gcloud CLI 进行身份验证，请按照 [IAM 指南](https://docs.cloud.google.com/iam/docs/workforce-obtaining-short-lived-credentials?hl=zh-cn)操作。

在使用以下任何命令数据之前，
请进行以下替换：

- `INSTANCE_NAME`：Agent Platform Workbench 实例的名称；必须以字母开头，后跟最多 62 个小写字母、数字或连字符 (-)，且不能以连字符结尾
- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `VM_IMAGE_PROJECT`：虚拟机映像所属的 Google Cloud 项目的 ID，格式为 `projects/IMAGE_PROJECT_ID`
- `VM_IMAGE_NAME`：完整的映像名称；如需查找特定版本的映像名称，请参阅[查找特定版本](create-specific-version.md#find_the_specific_version_that_you_want)
- `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)
- `METADATA`：要应用于此实例的自定义元数据；例如，如需指定 post-startup-script，您可以使用 `post-startup-script` 元数据标记，格式为 `"--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh"`
- `SERVICE_ACCOUNT_EMAIL`：与您的员工主账号关联的服务账号电子邮件地址

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA \
    --service-account-email=SERVICE_ACCOUNT_EMAIL \
    --enable-third-party-identity
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --vm-image-project=VM_IMAGE_PROJECT `
    --vm-image-name=VM_IMAGE_NAME `
    --machine-type=MACHINE_TYPE `
    --metadata=METADATA `
    --service-account-email=SERVICE_ACCOUNT_EMAIL `
    --enable-third-party-identity
```

#### Windows (cmd.exe)

> **注意**：通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --vm-image-project=VM_IMAGE_PROJECT ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA ^
    --service-account-email=SERVICE_ACCOUNT_EMAIL ^
    --enable-third-party-identity
```

如需详细了解用于从命令行创建
示例的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create?hl=zh-cn)。

Agent Platform Workbench 会创建一个实例并自动启动该实例。
当实例可供使用时，Agent Platform Workbench
会在 Google Cloud 控制台中激活一个**打开 JupyterLab** 链接。

## 使用第三方凭据访问 Jupyterlab

新的 Gemini Enterprise Agent Platform Workbench 实例会使用以下网域创建两个单独的代理网址：

- `byoid.googleusercontent.com`：此网域只能由通过员工身份池进行身份验证的用户使用。其值存储在实例的元数据字段 `proxy-byoid-url` 中。此元数据值会在[Google Cloud员工身份联合控制台](https://docs.cloud.google.com/iam/docs/workforce-console-learn-more?hl=zh-cn) (`console.cloud.google/`) 中激活**打开 JupyterLab** 链接。
- `googleusercontent.com`：此网域只能由通过 Google 的默认第一方身份验证进行身份验证的用户使用。其值存储在实例的元数据字段 `proxy-url` 中。此元数据值会在Google Cloud 控制台 (`console.cloud.google.com`) 中激活**打开 JupyterLab** 链接。

## 后续步骤

- 如需详细了解用于预配笔记本的第三方主账号，请参阅[员工身份联合](https://docs.cloud.google.com/iam/docs/workforce-identity-federation?hl=zh-cn#what-is-wfif)。
