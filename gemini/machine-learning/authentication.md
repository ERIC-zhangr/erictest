---
title: "向 Agent Platform 进行身份验证"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication?hl=zh-cn
---

本文档介绍了如何以编程方式向 Gemini Enterprise Agent Platform 进行身份验证。如何向 Gemini Enterprise Agent Platform 进行身份验证取决于您用于访问 API 的界面以及运行代码的环境。

    如需了解如何使用 Agent Platform API，请参阅 [API 与参考文档](../apis.md)。如果您尝试向 Gemini Enterprise Agent Platform Workbench 进行身份验证，请参阅[向 Gemini Enterprise Agent Platform Workbench 进行身份验证](../notebooks/workbench/reference/authentication.md)。

如需详细了解 Google Cloud 身份验证，请参阅[身份验证方法](https://docs.cloud.google.com/docs/authentication?hl=zh-cn)。

## API 访问权限

Agent Platform 支持程序化访问。您可以通过以下方式访问 API：

- [客户端库](../index.md#client-libraries)
- [Google Cloud CLI](../index.md#gcloud)
- [REST](../index.md#rest)

### 客户端库

[Agent Platform 客户端库](start/client-libraries.md)提供了以程序化方式向 Agent Platform 进行身份验证的高级语言支持。

为了对 Google Cloud API 的调用进行身份验证，客户端库支持[应用默认凭证 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn)；这些库会在一组指定的位置查找凭据，并使用这些凭据对发送到 API 的请求进行身份验证。借助 ADC，您可以在各种环境（例如本地开发或生产环境）中为您的应用提供凭据，而无需修改应用代码。

### Google Cloud CLI

使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud/reference/ai?hl=zh-cn) 访问 Agent Platform 时，您需要以主账号的身份向 Google Cloud 进行身份验证，该主账号会提供 gcloud CLI 命令使用的凭据。

如果您的组织的安全政策阻止用户账号获取所需的权限，您可以使用[服务账号模拟](../index.md#sa-impersonation)。

如需了解详情，请参阅[使用 gcloud CLI 时进行身份验证](https://docs.cloud.google.com/sdk/docs/authenticate?hl=zh-cn)。如需详细了解如何将 gcloud CLI 与 Agent Platform 搭配使用，请参阅 [gcloud CLI 参考页面](https://docs.cloud.google.com/sdk/gcloud/reference/ai?hl=zh-cn)。

### REST

您可以使用 [gcloud CLI 凭据](https://docs.cloud.google.com/sdk/docs/authenticate?hl=zh-cn)或[应用默认凭证](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn)向 [Agent Platform API](../reference/rest.md) 进行身份验证。如需详细了解 REST 请求身份验证，请参阅[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## API 密钥

API 密钥提供了一种方法，可将 API 调用与项目相关联，以进行结算和配额计算，而无需确定调用者的身份。API 密钥只能与支持 API 密钥的 API 方法结合使用。

Agent Platform 支持以下 API 方法使用 API 密钥：

- `generateContent`
- `streamGenerateContent`

如需详细了解如何将 API 密钥与 Agent Platform 搭配使用，请参阅[使用 API 密钥进行身份验证](../models/start/api-keys.md)。

 如需了解有关如何使用 API 密钥的一般信息，请参阅[使用 API 密钥进行身份验证](https://docs.cloud.google.com/docs/authentication/api-keys?hl=zh-cn)。

## 为 Agent Platform 设置身份验证

设置身份验证的方式取决于代码在其中运行的环境。

以下是最常用的身份验证设置选项。如需了解有关身份验证的更多选项和信息，请参阅[身份验证方法](https://docs.cloud.google.com/docs/authentication?hl=zh-cn)。

在完成这些说明之前，您必须完成[设置项目和开发环境](start/cloud-environment.md)中所述的 Agent Platform 基本设置。

### 对于本地开发环境

您可以通过以下方式为本地开发环境设置凭据：

- [客户端库或第三方工具的用户凭据](../index.md#client-libs)
- [从命令行发出的 REST 请求的用户凭据](../index.md#rest-requests)
- [服务账号模拟](../index.md#sa-impersonation)

#### 客户端库或第三方工具

在本地环境中设置[应用默认凭证 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn)：

1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。

    安装完成后，运行以下命令来[初始化](https://docs.cloud.google.com/sdk/docs/initializing?hl=zh-cn) Google Cloud CLI：

   ```bash
   gcloud init
   ```

   如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

   登录屏幕随即出现。在您登录后，您的凭据会存储在 [ADC 使用的本地凭据文件](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn#personal)中。

如需详细了解如何在本地环境中使用 ADC，请参阅[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

#### 从命令行发出的 REST 请求

从命令行发出 REST 请求时，您可以通过在发送该请求的命令中添加 [`gcloud auth print-access-token`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token?hl=zh-cn) 来使用 gcloud CLI 凭据。

以下示例列出了指定项目的服务账号。您可以对任何 REST 请求使用相同的模式。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts"
```

#### PowerShell (Windows)

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts" | Select-Object -Expand Content
```

如需详细了解如何使用 REST 和 gRPC 进行身份验证，请参阅[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。如需了解本地 ADC 凭据与 gcloud CLI 凭据之间的区别，请参阅 [gcloud CLI 身份验证配置和 ADC 配置](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc?hl=zh-cn#gcloud-credentials)。

#### 服务账号模拟

在大多数情况下，您可以使用用户凭据从本地开发环境进行身份验证。如果这种方法不可行，或者您需要测试分配给服务账号的权限，则可以使用服务账号模拟。您必须拥有 `iam.serviceAccounts.getAccessToken` 权限，该权限包含在 [Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountTokenCreator) (`roles/iam.serviceAccountTokenCreator`) IAM 角色中。

您可以使用 [`gcloud config set` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/config?hl=zh-cn)将 gcloud CLI 设置为使用服务账号模拟：

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```

对于某些语言，您可以使用服务账号模拟创建本地 ADC 文件，供客户端库使用。只有 Go、Java、Node.js 和 Python 客户端库支持此方法，而其他语言不支持此方法。如需使用服务账号模拟设置本地 ADC 文件，请将 [`--impersonate-service-account` 标志](https://docs.cloud.google.com/sdk/gcloud/reference?hl=zh-cn#--impersonate-service-account)与 [`gcloud auth application-default login` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login?hl=zh-cn)结合使用：

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```

如需详细了解服务账号模拟，请参阅[使用服务账号模拟](https://docs.cloud.google.com/docs/authentication/use-service-account-impersonation?hl=zh-cn)。

### 在 Google Cloud上

如需对 Google Cloud上运行的工作负载进行身份验证，请使用关联到代码在其中运行的计算资源（例如 [Compute Engine 虚拟机 [VM] 实例](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances?hl=zh-cn#using)）的服务账号的凭据。对于在 Google Cloud 计算资源上运行的代码，这是首选的身份验证方法。

对于大多数服务，您必须在创建将运行代码的资源时关联服务账号；您之后无法添加或替换服务账号。Compute Engine 是一个例外，它允许您随时将服务账号关联到虚拟机实例。

使用 gcloud CLI 创建服务账号并将其关联到您的资源：

1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。

    安装完成后，运行以下命令来[初始化](https://docs.cloud.google.com/sdk/docs/initializing?hl=zh-cn) Google Cloud CLI：

   ```bash
   gcloud init
   ```

   如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
2. 设置身份验证：

  1. 确保您拥有“Create Service Accounts”IAM 角色 (`roles/iam.serviceAccountCreator`) 和“Project IAM Admin”角色 (`roles/resourcemanager.projectIamAdmin`)。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。
  2. 创建服务账号：

     ```bash
     gcloud iam service-accounts create SERVICE_ACCOUNT_NAME
     ```

     将 `SERVICE_ACCOUNT_NAME` 替换为服务账号的名称。
  3. 如需提供对项目和资源的访问权限，请向服务账号授予角色：

     ```bash
     gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com" --role=ROLE
     ```

     请替换以下内容：

     > **注意**：`--role` 标志会影响服务账号可以访问项目中的哪些资源。您可以撤消这些角色或稍后授予其他角色。
     >
     >
     >   在生产环境中，请勿授予 Owner、Editor 或 Viewer 角色。应授予满足您需求的[预定义角色](https://docs.cloud.google.com/iam/docs/understanding-roles?hl=zh-cn#predefined_roles)或[自定义角色](https://docs.cloud.google.com/iam/docs/understanding-custom-roles?hl=zh-cn)。

    - `SERVICE_ACCOUNT_NAME`：服务账号的名称
    - `PROJECT_ID`：您在其中创建服务账号的项目的 ID
    - `ROLE`：要授予的角色

  4. 如需向服务账号授予其他角色，请运行与上一步中相同的命令。
  5. 向将服务账号关联到其他资源的主账号授予所需角色。

     ```bash
     gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com --member="user:USER_EMAIL" --role=roles/iam.serviceAccountUser
     ```

     请替换以下内容：

    - `SERVICE_ACCOUNT_NAME`：服务账号的名称
    - `PROJECT_ID`：您在其中创建服务账号的项目的 ID
    - `USER_EMAIL`：Google 账号的电子邮件地址

3. 创建将运行代码的资源，并将服务账号关联到该资源。例如，如果您使用 Compute Engine：

         创建 Compute Engine 实例。按如下方式配置实例：

   ```bash
   gcloud compute instances create INSTANCE_NAME --zone=ZONE --service-account=SERVICE_ACCOUNT_EMAIL
   ```

  - 将 `INSTANCE_NAME` 替换为您偏好的实例名称。
  - 将 `--zone` 标志设置为您要在其中创建实例的[可用区](https://docs.cloud.google.com/compute/docs/zones?hl=zh-cn#available)。
  - 将 `--service-account` 标志设置为您创建的服务账号的电子邮件地址。

如需详细了解如何向 Google API 进行身份验证，请参阅[身份验证方法](https://docs.cloud.google.com/docs/authentication?hl=zh-cn)。

### 在本地或在其他云服务提供商上

如需在 Google Cloud 外部设置身份验证，首选方法是使用工作负载身份联合。如需了解详情，请参阅身份验证文档中的[为本地或其他云服务提供商设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-on-premises?hl=zh-cn)。

## Agent Platform 的访问权限控制

向 Agent Platform 进行身份验证后，您必须获得访问 Google Cloud 资源的授权。Agent Platform 使用 Identity and Access Management (IAM) 进行授权。

如需详细了解 Agent Platform 的角色，请参阅[使用 IAM 进行 Gemini Enterprise Agent Platform 访问权限控制](general/access-control.md)。如需详细了解 IAM 和授权，请参阅 [IAM 概览](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn)。

## 后续步骤

- 了解如何[向 Gemini Enterprise Agent Platform Workbench 进行身份验证](../notebooks/workbench/reference/authentication.md)。
- 了解 [Google Cloud 身份验证方法](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#auth-decision-tree)。
- 请参阅[身份验证使用场景](https://docs.cloud.google.com/docs/authentication/use-cases?hl=zh-cn)列表。
