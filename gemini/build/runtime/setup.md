---
title: "设置环境"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup?hl=zh-cn
---

在使用 Agent Runtime 之前，您需要确保已设置环境。您需要有启用了结算功能的 Google Cloud 项目，具有所需的权限，设置 Cloud Storage 存储桶，并安装 Agent Platform SDK for Python。请参阅以下主题，确保您已准备好开始使用 Agent Runtime。

如需查看参考 Terraform 示例来简化 Agent Runtime 环境设置和部署，请考虑探索 [agent-starter-pack](https://github.com/GoogleCloudPlatform/agent-starter-pack?tab=readme-ov-file#-agent-starter-pack)。

## 通过 Google Cloud设置

您可以通过创建 Google Cloud 项目来为 Agent Runtime 设置 Google Cloud 。

### Google Cloud 项目

每个项目都可以通过项目编号和项目 ID 这两种方式来识别。`PROJECT_NUMBER` 由系统在您创建项目时自动创建，`PROJECT_ID` 则是由您或项目创建者创建的。如需设置项目，请执行以下操作：

> **注意：**您需要拥有 `serviceusage.services.enable` 权限才能启用 API。如果您没有此权限，请让您的管理员为您授予 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

## 获取所需的角色

如需获得使用 Agent Runtime 所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 为代理设置身份和权限

设置身份和权限时，您有以下选项：

- [智能体身份（推荐）](../../scale/runtime/agent-identity.md)
  在 Agent Runtime 上使用智能体时，使用 Identity and Access Management (IAM) 智能体身份提供安全和访问管理功能。智能体身份与每个智能体绑定。默认情况下，代理具有 *Vertex AI Agent Engine - Agent Default Access 角色* (`roles/aiplatform.agentDefaultAccess`)，该角色仅包含基本的项目级日志记录和模型调用权限，以及 *Vertex AI Agent Engine - Agent Context Editor 角色* (`roles/aiplatform.agentContextEditor`)，该角色限制代理只能访问自己的会话、记忆和沙盒。

  注意：此角色可访问的某些功能可能处于[预览版](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)阶段
- [服务账号](https://docs.cloud.google.com/iam/docs/service-account-overview?hl=zh-cn)：服务账号在您部署到 Agent Runtime 的代理之间共享。您可以通过以下两种方式使用服务账号：

  - **默认服务代理：**默认情况下，代理使用 *AI Platform Reasoning Engine Service Agent*。Google 管理的此服务账号具有 *Vertex AI Reasoning Engine Service Agent* 角色 (`roles/aiplatform.reasoningEngineServiceAgent`)，其中包括部署的代理所需的默认权限。
  - **自定义服务账号：**您可以指定自己的服务账号供代理使用。这样，您就可以更精细地控制授予代理的权限。

### 代理身份

如需在部署代理之前设置 IAM 政策，您可以创建代理身份，而无需部署代理代码。为此，请创建一个仅包含 `identity_type` 字段的 Agent Platform 实例：

```python
remote_app = client.agent_engines.create(
      config={
          "identity_type": types.IdentityType.AGENT_IDENTITY,
      },
)
```

使用代理身份创建 Agent Platform 实例后，您可以执行以下操作：

1. 根据您的应用场景，为代理身份授予其他角色。
2. 使用 [`agent_engine.update(...)`](../../scale/runtime/manage-deployed-agents.md#update) 添加代理代码。

### 默认服务代理

默认情况下，系统会使用 *AI 平台推理引擎服务代理*。您可以在 [IAM 文档](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.reasoningEngineServiceAgent)中查看默认权限的完整列表。

> **注意：**默认的 *AI Platform Reasoning Engine Service Agent* 会在项目中所有未配置智能体身份或自定义服务账号的智能体之间共享。任何有权在项目中部署或更新代理的主账号都可以访问授予该代理的任何权限或密钥（即使不使用 `secret_env`，也可以直接从代理代码调用 API）。对于 Secret Manager 密文等敏感资源，请改用隔离的[代理身份](../../scale/runtime/agent-identity.md)（限制 `aiplatform.reasoningEngines.update` 对该代理的访问权限）或专用的[自定义服务账号](setup.md#custom-service-account)。

如果您的代理需要默认权限集之外的非敏感权限，您可以向此服务代理授予其他角色：

1. 前往 **IAM** 页面，然后勾选“包括 Google 提供的角色授权”复选框。

   [进入 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
2. 找到与 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 匹配的主账号。
3. 依次点击“编辑”按钮和“保存”按钮，向主账号添加所需的角色。

### 手动生成默认服务代理

虽然推理引擎服务代理会在 Agent Runtime 部署期间自动预配，但在某些情况下，您可能需要事先手动生成推理引擎服务代理。如果您需要向相应服务代理授予特定角色，以确保部署过程具有必要的权限并避免可能发生的部署失败，则这一点尤为重要。

以下是手动生成推理引擎服务代理的步骤：

1. 使用 Google Cloud CLI 生成推理引擎服务代理。

   ```bash
   gcloud beta services identity create --service=aiplatform.googleapis.com --project=PROJECT-ID-OR-PROJECT-NUMBER
   ```

   > **注意**：Google Cloud CLI 命令的响应可能仅显示 Vertex AI Service Agent。但是，系统还会创建 Reasoning Engine Service Agent。
2. 前往 **IAM** 页面，然后点击**授予访问权限**。

   [进入 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
3. 在**添加主账号**部分的**新的主账号**字段中，输入 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`。
4. 在**分配角色**部分，找到并选择您需要的角色。
5. 点击**保存**按钮。

### 自定义服务账号

如需使用您自己的服务账号，您需要向其授予运行代理所需的权限。您的自定义服务账号可能需要 *Agent Platform User* 角色 (`roles/aiplatform.user`)。

1. 如果您没有服务账号，请创建一个。请参阅[创建服务账号](https://docs.cloud.google.com/iam/docs/service-accounts-create?hl=zh-cn)。
2. 向服务账号授予 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) 角色。
3. 向服务账号授予代理代码所需的任何其他角色。
4. 如需使用此服务账号部署代理，请向您自己授予此自定义服务账号的 *Service Account User* 角色 (`roles/iam.serviceAccountUser`)。
5. 部署代理时，请指定自定义服务账号的邮箱。如需了解详情，请参阅[配置自定义服务账号](../../scale/runtime/deploy-an-agent.md#service-account)。

### 跨项目自定义服务账号

如果您的自定义服务账号来自其他项目，则需要在服务账号所在的项目和部署代理的项目中进行额外配置。

1. **停用跨项目服务账号使用情况组织政策**：在服务账号所在的项目中，确保**未**强制执行 `iam.disableCrossProjectServiceAccountUsage` 组织政策。如需了解详情，请参阅[停用跨项目服务账号使用情况强制执行](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts?hl=zh-cn#disable_cross-project_service_account_usage_enforcement)。
2. **向 Agent Platform Service Agent 授予权限：**在服务账号所在的项目中，向您计划部署代理的项目的 Agent Platform Service Agent (`service-RESOURCE_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 授予 *Service Account Token Creator* (`roles/iam.serviceAccountTokenCreator`) 角色。
3. **向自定义服务账号授予权限：**在您计划部署代理的项目中，向自定义服务账号授予必要的角色。这通常包括 *Agent Platform User* 角色 (`roles/aiplatform.user`) 以及代理代码所需的任何其他角色。

## （可选）创建 Cloud Storage 存储桶

是否需要 Cloud Storage 存储桶取决于 Agent Platform SDK for Python 是否需要在部署前暂存代理代码：

- **从源文件部署**：智能体以文件形式存在。Agent Platform SDK for Python 可以将这些文件直接打包并上传到部署服务，因此无需 Cloud Storage 暂存存储桶。
- **从代理对象部署**：代理存在于内存中。Agent Platform SDK for Python 会打包此对象并将其上传到 Cloud Storage 存储桶，该存储桶充当部署服务的暂存区域。

### 从源文件部署

如果您[从源文件](../../scale/runtime/deploy-an-agent.md#create-agent-platform-instance)部署代理，则不需要 Cloud Storage 存储桶。

### 从对象部署

当您[从代理对象](../../scale/runtime/deploy-an-agent.md)进行部署时，Agent Runtime 会在部署过程中将已部署代理的制品暂存在 Cloud Storage 存储桶中。确保已通过身份验证以使用 Gemini Enterprise Agent Platform 的主账号（您自己或服务账号）对此存储桶具有 `Storage Admin` 访问权限。这是因为 Agent Platform SDK for Python 会将您的代码写入此存储桶。

如果您已设置存储桶，则可以跳过此步骤。否则，您可以按照标准说明创建存储桶。

> **注意：**我们强烈建议您，在将代理部署到 Agent Runtime 的同一项目中创建 Cloud Storage 存储桶。
> 如果您使用其他项目中的存储桶，则必须手动向 Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 授予对 Cloud Storage 存储桶的读取权限。

请让您的管理员向您授予项目的 [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) (`roles/storage.admin`) IAM 角色。

### Google Cloud 控制台

1. 在 Google Cloud 控制台中，前往 Cloud Storage **存储桶**页面。

   [进入“存储桶”](https://console.cloud.google.com/storage/browser?hl=zh-cn)
2. 点击 add_box **创建**。
3. 在**创建存储桶**页面上，输入您的存储桶信息。要转到下一步，请点击**继续**。

  1. 在**开始使用**部分中，执行以下操作：

    - 输入符合[存储桶命名要求](https://docs.cloud.google.com/storage/docs/bucket-naming?hl=zh-cn#requirements)的全局唯一名称。
    - 如需添加[存储桶标签](https://docs.cloud.google.com/storage/docs/tags-and-labels?hl=zh-cn#bucket-labels)，请展开**标签**部分 (expand_more)，点击 *add_box* **添加标签**，并为标签指定 `key` 和 `value`。

  2. 在**选择数据存储位置**部分中，执行以下操作：

    1. 选择[位置类型](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn)。
    2. 从**[位置类型](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn#available-locations)**下拉菜单中选择一个位置，用于永久存储存储桶的数据。

      - 如果您选择[双区域](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn#location-dr)位置类型，还可以通过勾选相关复选框来启用[增强型复制](https://docs.cloud.google.com/storage/docs/availability-durability?hl=zh-cn#turbo-replication)。

    3. 如需设置[跨存储桶复制](https://docs.cloud.google.com/storage/docs/availability-durability?hl=zh-cn#cross-bucket-replication)，请选择**通过 Storage Transfer Service 添加跨存储桶复制**，然后按照以下步骤操作：

       #### 设置跨存储桶复制

       1. 在**存储桶**菜单中，选择一个存储桶。
       2. 在**复制设置**部分中，点击**配置**以配置复制作业的设置。

          系统会显示**配置跨存储桶复制**窗格。

         - 如需按对象名称前缀过滤要复制的对象，请输入要用于包含或排除对象的前缀，然后点击 add **添加前缀**。
         - 如需为复制的对象设置存储类别，请从**存储类别**菜单中选择一个存储类别。
               如果您跳过此步骤，则复制的对象会默认使用目标存储桶的存储类别。
         - 点击**完成**。

  3. 在**选择数据存储方式**部分中，执行以下操作：

    1. 为存储桶选择[默认存储类别](https://docs.cloud.google.com/storage/docs/storage-classes?hl=zh-cn)，或者选择 [Autoclass](https://docs.cloud.google.com/storage/docs/autoclass?hl=zh-cn) 对存储桶数据进行自动存储类别管理。
    2. 如需启用[分层命名空间](https://docs.cloud.google.com/storage/docs/hns-overview?hl=zh-cn)，请在**针对数据密集型工作负载优化存储**部分中，选择**在此存储桶上启用分层命名空间**。

       > **注意：**您无法在现有存储桶中启用分层命名空间。

  4. 在**选择如何控制对对象的访问权限**部分中，选择存储桶是否强制执行[禁止公开访问](https://docs.cloud.google.com/storage/docs/public-access-prevention?hl=zh-cn)，然后为存储桶对象选择[访问权限控制方法](https://docs.cloud.google.com/storage/docs/access-control?hl=zh-cn)。

     > **注意：**如果[组织政策](https://docs.cloud.google.com/storage/docs/org-policy-constraints?hl=zh-cn#public-access-prevention)强制执行**禁止公开访问**设置，则您无法更改此设置。
  5. 在**选择如何保护对象数据**部分中，执行以下操作：

    - 在**数据保护**下，选择您要为存储桶设置的任何选项。

      - 如需启用[软删除](https://docs.cloud.google.com/storage/docs/soft-delete?hl=zh-cn)，请点击**软删除政策（用于数据恢复）**复选框，然后指定您希望在删除对象后保留对象的天数。
      - 如需设置[对象版本控制](https://docs.cloud.google.com/storage/docs/object-versioning?hl=zh-cn)，请点击**对象版本控制（用于版本控制）**复选框，然后指定每个对象的最大版本数以及非当前版本过期的天数。
      - 如需对对象和存储桶启用保留政策，请点击**保留（为了合规）**复选框，然后执行以下操作：

        - 如需启用[对象保留锁定](https://docs.cloud.google.com/storage/docs/object-lock?hl=zh-cn)，请点击**启用对象保留**复选框。
        - 如需启用[存储桶锁定](https://docs.cloud.google.com/storage/docs/bucket-lock?hl=zh-cn)，请点击**设置存储桶保留政策**复选框，然后选择保留期限的时间单位和时长。

    - 如需选择对象数据的加密方式，请展开**数据加密**部分 (expand_more)，然后选择[**数据加密**方法](https://docs.cloud.google.com/storage/docs/encryption?hl=zh-cn)。

4. 点击**创建**。

### 命令行

## 安装并初始化 Agent Platform SDK for Python

本部分假定您已[设置 Python 开发环境](https://docs.cloud.google.com/python/docs/setup?hl=zh-cn)，或者正在使用 Colab（或已为您设置开发环境的任何其他合适运行时）。

### （可选）设置虚拟环境。

我们还建议您[设置虚拟环境](https://docs.cloud.google.com/python/docs/setup?hl=zh-cn#installing_and_using_virtualenv)来隔离依赖项。

### 安装

为了尽可能减少您必须安装的依赖项，我们将依赖项分为以下几类：

- `agent_engines`：部署到 Agent Runtime 所需的软件包集。
- `adk`：兼容的智能体开发套件 (ADK) 软件包集。
- `langchain`：兼容的 LangChain 和 LangGraph 软件包集。
- `ag2`：兼容的 AG2 软件包集。
- `llama_index`：兼容的 LlamaIndex 软件包集。

安装 Agent Platform SDK for Python 时，您可以指定所需的依赖项（以英文逗号分隔）。如需安装所有这些内容，请执行以下操作：

```bash
pip install google-cloud-aiplatform[agent_engines,adk,langchain,ag2,llama_index]>=1.112.0
```

如需在 Agent Platform 上使用 [Agent2Agent (A2A)](create-an-a2a-agent.md)，您还必须安装 a2a-sdk 软件包：

```bash
pip install google-adk[a2a]
```

### 身份验证

### Colab

运行以下代码：

```python
from google.colab import auth

auth.authenticate_user(project_id="PROJECT_ID")
```

### Cloud Shell

您无需执行任何操作。

### 本地 Shell

运行以下命令：

```bash
gcloud auth application-default login
```

### 导入并初始化 SDK

运行以下代码，以导入并初始化适用于 Agent Runtime 的 SDK：

### Google Cloud 项目

```python
import vertexai
from vertexai import agent_engines # For the prebuilt templates

client = vertexai.Client(  # For service interactions via client.agent_engines
    project="PROJECT_ID",
    location="LOCATION",
)
```

其中

- `PROJECT_ID` 是您在其中[开发](../../scale/runtime/deploy-an-agent.md)和[部署](../../scale/runtime/deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)。
- `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。

## （可选）自带容器 (BYOC)

> 如需查看自带容器 (BYOC) 的示例，请在以下任一环境中运行“在 Agent Runtime 上部署容器化智能体”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_deploy_your_containerised_agent.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_deploy_your_containerised_agent.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_deploy_your_containerised_agent.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_deploy_your_containerised_agent.ipynb)

默认情况下，Agent Runtime 会在部署过程中为您构建容器。如果您想构建用于[部署](../../scale/runtime/deploy-an-agent.md#from-container-image)的自定义容器，请按照本部分中的说明操作。

如需使用自定义容器部署代理，请完成以下高级任务：

1. 构建容器映像并将其推送到 Artifact Registry。
2. [为代理设置身份和权限](../../index.md#identity-and-permissions)。
3. 向 Agent Runtime [默认服务代理](../../index.md#default-service-agent)授予 Artifact Registry Reader 角色。

> **重要提示：**如果您计划通过 Agent Gateway 路由 BYOC 智能体的流量，则必须将自定义容器映像配置为信任网关的根证书授权机构 (CA)。如需查看相关说明，请参阅[为 Agent Gateway 配置自定义容器 (BYOC) 智能体](../../scale/runtime/agent-gateway-runtime-deploy.md#configure-byoc)。

### 构建并推送容器映像

如需构建和推送容器映像，请按照[使用 Cloud Build 构建和推送 Docker 映像](https://docs.cloud.google.com/build/docs/build-push-docker-image?hl=zh-cn)中的说明操作。

### 为 Agent Runtime 设置身份和权限

如需从 Artifact Registry 代码库导入容器，您需要使用 Agent Runtime [默认服务代理](../../index.md#default-service-agent)。

默认情况下，系统会在您的项目中自动生成服务代理。如果该服务账号不存在，请按照[为代理设置身份和权限](../../index.md#identity-and-permissions)中的说明创建和配置该服务账号。

### 授予 Artifact Registry Reader 角色

向默认服务代理 (`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) 授予 Artifact Registry Reader 角色 (`roles/artifactregistry.reader`)。

运行以下命令，向默认服务代理授予所需角色：

```bash
gcloud projects add-iam-policy-binding PROJECT_NUMBER \
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.reader"
```

#### （可选）授予跨项目权限

如果您的容器映像存储在 Artifact Registry 代码库中，而该代码库所在的 Google Cloud 项目与代理部署到的项目不同，则需要跨项目权限。

在这种情况下，请在 Artifact Registry 代码库项目中向 Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 授予 Artifact Registry Reader 角色。

```bash
gcloud projects add-iam-policy-binding AR_REPO_PROJECT_NUMBER \
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.reader"
```

## 后续步骤

        概览

### [创建代理](create-an-agent.md)

了解如何使用 Agent Platform Runtime 创建智能体。

        问题排查

### [排查代理创建问题](../../troubleshooting/agent-creation.md)

了解如何解决创建自定义代理时的常见错误。

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
