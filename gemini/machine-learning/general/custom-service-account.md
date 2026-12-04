---
title: "使用自定义服务账号"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account?hl=zh-cn
---

本指南介绍了如何将 Gemini Enterprise Agent Platform 配置为在以下情况下使用自定义服务账号：

- 当您执行[自定义训练](../training/overview.md)时，您可以将 Agent Platform 配置为使用训练容器中的自定义服务账号，无论服务账号是[预构建的容器](../training/pre-built-containers.md)还是[自定义容器](../training/containers-overview.md)。
- [将自定义训练的 `Model` 资源部署到 `Endpoint` 资源以执行在线预测](../predictions/deploy-model-api.md)时，您可以将 Agent Platform 配置为使用提供预测的容器，无论是[预构建容器](../predictions/pre-built-containers.md)还是[自定义容器](../predictions/custom-container-requirements.md)。
- 在项目之间[复制 `Model` 资源](../../reference/rest/v1/projects.locations.models/copy.md)时，您可以将 Agent Platform 配置为使用自定义服务账号访问源项目中的模型。

## 何时使用自定义服务账号

Agent Platform 在运行时，常常会对应于 Google 为您的 Google Cloud 项目创建和管理的多个[服务账号](https://docs.cloud.google.com/iam/docs/service-accounts?hl=zh-cn)的权限。如需在特定环境中授予 Agent Platform 对其他 Google Cloud服务的更多访问权限，您可以[向 Agent Platform 服务代理添加特定角色](access-control.md#grant_service_agents_access_to_other_resources)。

但是，自定义 Service Agent 的权限可能无法提供您所需的精细访问权限控制。一些常见使用场景包括：

- 允许对 Agent Platform 作业和模型授予更少的权限。
  默认 Agent Platform 服务代理有权访问 BigQuery 和 Cloud Storage。
- 允许不同的作业访问不同的资源。
  您可能希望允许许多用户在单个项目中启动作业，但仅允许每个用户的作业访问特定的 BigQuery 表或 Cloud Storage 存储桶。

例如，您可能希望单独自定义您运行的每个[自定义训练作业](../training/create-custom-job.md)，以便其能够访问您项目外部的其他Google Cloud 资源。

此外，自定义 Service Agent 的权限不会更改可对经过自定义训练的 `Model` 执行预测的容器的可用权限。

要在每次执行自定义训练时自定义访问权限，或自定义训练 `Model` 的预测容器的权限，您必须使用自定义服务账号。

## 默认访问权限

本部分介绍自定义训练容器可用的默认访问权限以及自定义训练的 `Model` 资源的预测容器。使用自定义服务账号时，您需要为特定 `CustomJob`、`HyperparameterTuningJob`、`TrainingPipeline` 或 `DeployedModel` 资源替换此访问权限。

### 训练容器

创建 `CustomJob`、`HyperparameterTuningJob` 或自定义 `TrainingPipeline` 时，默认情况下，[训练容器](../training/configure-container-settings.md)利用Google Cloud 项目的 Gemini Enterprise Agent Platform Custom Code Service Agent 运行。

详细了解 [Gemini Enterprise Agent Platform Custom Code Service Agent](access-control.md#service-agents)，包括如何向其授予其他 Google Cloud 资源的访问权限。

### 预测容器

将自定义训练的 `Model` 部署到 `Endpoint` 时，预测容器会使用由 Agent Platform 管理的服务账号运行。此服务账号与 [Agent Platform 服务代理](access-control.md#service-agents)不同。

预测容器默认使用的服务账号有权[读取模型制品](../predictions/custom-container-requirements.md#artifacts)，Agent Platform 会在 [`AIP_STORAGE_URI` 环境变量](../predictions/custom-container-requirements.md#aip-variables)中存储的 URI 处提供这些制品。请勿依赖服务账号获得任何其他权限。您无法自定义服务账号的权限。

## 配置自定义服务账号

以下部分介绍如何设置用于 Agent Platform 的自定义服务账号，以及如何配置要使用的 `CustomJob`、`HyperparameterTuningJob`、`TrainingPipeline` 或 `DeployedModel` 服务账号。请注意，您无法配置自定义服务账号以从 Artifact Registry 拉取映像。Gemini Enterprise Agent Platform 使用默认服务账号拉取映像。

### 设置自定义服务账号

如需设置自定义服务账号，请执行以下操作：

1. [创建用户管理的服务账号。](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts?hl=zh-cn#creating) 用户代管式服务账号可以与 Agent Platform 资源位于同一项目中，也可以位于其他项目中。
2. [为您的新服务账号授予 IAM 角色](https://docs.cloud.google.com/iam/docs/granting-roles-to-service-accounts?hl=zh-cn)，以便其能够访问您希望 Agent Platform 在自定义训练或预测期间使用的 Google Cloud 服务和资源。
3. **可选**：如果用户代管式服务账号与训练作业位于不同的项目中，您必须向您在其中使用 Agent Platform 的项目的 Agent Platform 服务代理授予 [Service Account Token Creator 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions?hl=zh-cn#token-creator-role) (roles/iam.serviceAccountTokenCreator)。

   ```bash
   gcloud iam service-accounts add-iam-policy-binding \
       --role=roles/iam.serviceAccountTokenCreator \
       --member=serviceAccount:AI_PLATFORM_SERVICE_AGENT \
       CUSTOM_SERVICE_ACCOUNT
   ```
4. **可选**：如果您还计划将用户代管式服务账号用于预测，则必须向您在其中使用 Agent Platform 的项目的 Agent Platform Service Agent 授予 Service Account Admin 角色 (`roles/iam.serviceAccountAdmin`)：

   ```bash
   gcloud iam service-accounts add-iam-policy-binding \
     --role=roles/iam.serviceAccountAdmin \
     --member=serviceAccount:AI_PLATFORM_SERVICE_AGENT \
     CUSTOM_SERVICE_ACCOUNT
   ```

   替换以下内容：

   > **注意**： 此命令会将 Service Account Admin 角色授予您项目的 Agent Platform Service Agent。请注意，该角色的授权范围仅限于您的自定义服务账号资源，而非整个项目。详细了解如何[在资源级层和项目级层授予权限](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn#resource)。

  - `AI_PLATFORM_SERVICE_AGENT`：您项目的 Agent Platform Service Agent 的邮箱，格式如下：

    `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`

    如需查找 Agent Platform 服务代理，请前往 Google Cloud 控制台中的 **IAM** 页面。

    [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
  - `CUSTOM_SERVICE_ACCOUNT`：您在本节的上一步中创建的新用户管理服务账号的电子邮件地址。

### 为 Agent Platform 资源指定自定义服务账号

将 Agent Platform 配置为对资源使用特定服务账号的过程称为[*将服务账号关联*到资源](https://docs.cloud.google.com/iam/docs/attach-service-accounts?hl=zh-cn#attaching-to-resources)。以下部分介绍了如何将[您在上一部分中创建的服务账号](../../index.md#setup)关联到多个 Agent Platform 资源。

> **注意**：如需关联服务账号，您必须拥有服务账号的 `iam.serviceAccounts.actAs` 权限。如果您成功完成本指南的上一部分，则可能已经有此权限。如果您没有此权限，请让项目管理员授予您自定义服务账号的 [Service Account User 角色 (`roles/iam.serviceAccountUser`)](https://docs.cloud.google.com/iam/docs/service-account-permissions?hl=zh-cn#user-role)。

#### 将服务账号关联到自定义训练资源

如需将 Agent Platform 配置为在自定义训练期间使用[新服务账号](../../index.md#setup)，请在开始自定义训练时，在 [`CustomJobSpec`](../../reference/rest/Shared.Types/CustomJobSpec.md) 消息的 `serviceAccount` 字段中指定服务账号的邮箱。根据您正在创建的[自定义训练资源](../training/custom-training-methods.md)，此字段在 API 请求中的展示位置会有所不同：

- **如果您要创建 `CustomJob`**，请在 `CustomJob.jobSpec.serviceAccount` 中指定服务账号的电子邮件地址。

  详细了解如何[创建 `CustomJob`](../training/create-custom-job.md)。
- **如果您要创建 `HyperparameterTuningJob`**，请在 `HyperparameterTuningJob.trialJobSpec.serviceAccount` 中指定服务账号的电子邮件地址。

  详细了解如何[创建 `HyperparameterTuningJob`](../training/using-hyperparameter-tuning.md)。
- **如果要创建不含超参数调节的自定义 `TrainingPipeline`**，请在 `TrainingPipeline.trainingTaskInputs.serviceAccount` 中指定服务账号的电子邮件地址。
- **如果要创建具有超参数调节的自定义 `TrainingPipeline`**，请在 `TrainingPipeline.trainingTaskInputs.trialJobSpec.serviceAccount` 中指定服务账号的电子邮件地址。

#### 将服务账号附加到执行在线预测的容器

如需将自定义训练的 `Model` 的预测容器配置为使用[新的服务账号](../../index.md#setup)，请在将 `Model` 部署到`Endpoint`：

### 控制台

按照[使用Google Cloud 控制台部署模型](../predictions/deploy-model-console.md)执行操作。指定模型设置时，请在**服务账号**下拉列表中选择服务账号。

### gcloud

按照[使用 Agent Platform API 部署模型](../predictions/deploy-model-api.md)执行操作。运行 `gcloud ai endpoints deploy-model` 命令时，请使用 `--service-account` 标志指定服务账号的邮箱。

在使用下面的命令数据之前，请先进行以下替换：

- `ENDPOINT_ID`：端点的 ID。
- `LOCATION_ID`：您在其中使用 Agent Platform 的区域。
- `MODEL_ID`：要部署的模型的 ID。
- `DEPLOYED_MODEL_NAME`：`DeployedModel` 的名称。您还可以将 `Model` 的显示名用于 `DeployedModel`。
- `MACHINE_TYPE`：可选。用于此部署的每个节点的机器资源。其默认设置为 `n1-standard-2`。[详细了解机器类型。](../predictions/configure-compute.md)
- `MIN_REPLICA_COUNT`：此部署的最小节点数。
  节点数可根据推理负载的需要而增加或减少，直至达到节点数上限并且绝不会少于此节点数。
- `MAX_REPLICA_COUNT`：此部署的节点数上限。
  节点数可根据推理负载的需要而增加或减少，直至达到此节点数并且绝不会少于节点数下限。
- `CUSTOM_SERVICE_ACCOUNT`：服务账号的电子邮件地址。例如：`SA_NAME@PROJECT_ID.iam.gserviceaccount.com`

执行 [gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model?hl=zh-cn) 命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100 \
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID `
  --region=LOCATION `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME `
  --machine-type=MACHINE_TYPE `
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=100 `
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

#### Windows (cmd.exe)

> **注意**：通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID ^
  --region=LOCATION ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME ^
  --machine-type=MACHINE_TYPE ^
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=100 ^
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

### API

按照[使用 Agent Platform API 部署模型](../predictions/deploy-model-api.md)执行操作。发送 [`projects.locations.endpoints.deployModel` 请求](../../reference/rest/v1/projects.locations.endpoints/deployModel.md)时，请将 [`deployedModel.serviceAccount` 字段](../../reference/rest/v1/projects.locations.endpoints.md#DeployedModel.FIELDS.service_account)设置为服务账号的电邮地址。

#### 将服务账号附加到 CopyModel 请求

如需将 Agent Platform 配置为在复制模型时使用[新服务账号](../../index.md#setup)，请在 [`CopyModelRequest`](../../reference/rest/v1/projects.locations.models/copy.md) 消息的 `customServiceAccount` 字段中指定服务账号的邮箱。此服务账号必须属于模型复制到的目标项目，并且您需要拥有此服务账号的 `iam.serviceAccounts.actAs` 权限。

### REST

按照[使用 Agent Platform API 复制模型](../model-registry/copy-model.md#copy-model-projects)中的说明，在请求 JSON 正文中添加 `customServiceAccount` 字段。

### API

发送 [`projects.locations.models.copy` 请求](../../reference/rest/v1/projects.locations.models/copy.md)时，请将 `customServiceAccount` 字段设置为服务账号的邮箱。

## 在代码中访问 Google Cloud 服务

如果您按照前面部分中的说明将 Agent Platform 配置为使用自定义服务账号，那么您的训练容器或预测容器将可以访问该服务账号有权访问的任何 Google Cloud 服务和资源。

如需访问 Google Cloud 服务，请编写您的[训练代码](../training/code-requirements.md)或[预测服务代码](../predictions/custom-container-requirements.md)，以使用[应用默认凭证 (ADC)](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#adc)，并明确指定要访问的资源的项目 ID 或项目编号。详细了解如何[编写代码来访问其他 Google Cloud服务](../training/code-requirements.md#other-services)。

## 限制

Gemini Enterprise Agent Platform 中的自定义服务账号具有以下限制：

- 对于批量推理，即使配置了自定义服务账号，Gemini Enterprise Agent Platform 服务代理仍将用于访问 BigQuery 和 Cloud Storage。
- 每个项目、每个区域、每项服务（例如 Vertex AI Inference）最多可有 20 个自定义服务账号。

## 后续步骤

- 详细了解 Agent Platform 的[访问权限控制](access-control.md)。
- 了解特定的 [IAM 权限](iam-permissions.md)及其支持的操作。
