---
title: "为所部署的代理管理访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access?hl=zh-cn
---

在 Gemini Enterprise Agent Platform 中管理已部署智能体的访问权限，涉及为访问外部资源的智能体以及访问智能体的外部客户端配置身份验证和授权。本文档介绍了可用的身份验证方法，包括智能体身份、服务账号、API 密钥和 OAuth 客户端。

不同的访问模式可使用不同类型的身份验证方法：

| 身份验证方法 | 使用场景 | 关于此身份验证方法 |
| --- | --- | --- |
| [代理身份](../../index.md#agent-identity)（预览版） | 直接从代理中访问数据源。 | 使用代理身份部署的代理可以根据您向代理授予的 IAM 权限访问资源。 |
| [服务账号](../../index.md#roles) | 直接从代理中访问数据源。 | 所部署的代理可以访问其服务账号有权访问的所有资源。 |
| [API 密钥](../../index.md#secrets) | 从代理中使用 API 密钥向端点发送请求。 | 在使用此身份验证方法之前，请确定您要使用的 API 支持 API 密钥。 |
| [OAuth 客户端 ID](../../index.md#oauth-clients-and-credentials) | 为代理的最终用户处理用户账号、注册、登录或授权。 | 要求代理向用户进行请求并获得用户同意。 |

## 代理身份

如果您使用智能体身份[为智能体设置了身份和权限](../../build/runtime/setup.md#identity-and-permissions)，请参阅[将智能体身份与 Agent Runtime 搭配使用](agent-identity.md)，了解如何管理对资源的访问权限控制。

## 服务账号

如果您使用服务账号[为代理设置了身份和权限](../../build/runtime/setup.md#identity-and-permissions)，则您在 Agent Runtime 上部署的代理将使用 *AI Platform Reasoning Engine Service Agent* 或您的自定义服务账号运行。

### AI Platform Reasoning Engine Service Agent

AI Platform Reasoning Engine Service Agent 服务账号使用 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 格式。

此服务账号具有 Vertex AI *推理引擎服务代理* **角色** (`roles/aiplatform.reasoningEngineServiceAgent`)，该角色可授予所部署的代理所需的默认权限。您可以在 [IAM 文档](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.reasoningEngineServiceAgent)中查看默认权限的完整列表。

> **注意**：*AI Platform Reasoning Engine Service Agent* 由项目中未指定代理身份或自定义服务账号的所有代理共享。任何有权在项目中部署或更新智能体的任何主账号都可以访问授予此服务代理的任何角色或密钥（即使不使用 `secret_env`，也可以直接从智能体代码调用 API）。对于 Secret Manager 密文等敏感资源，请使用隔离的[代理身份](agent-identity.md)（限制对该代理的 `aiplatform.reasoningEngines.update` 访问权限）或专用的[自定义服务账号](../../build/runtime/setup.md#custom-service-account)。

### 列出所部署的代理的角色

### 控制台

1. 转到 **IAM** 页面。

   [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
2. 选择与您的 Google Cloud 项目对应的项目。
3. 找到与用作代理身份的[服务账号](../../build/runtime/setup.md#identity-and-permissions)相匹配的**主账号**。
4. 您可以在**角色**列下找到所部署的代理的角色。

> **注意：**对于 AI Platform Reasoning Engine Service Agent 服务账号，您需要选择“包括 Google 提供的角色授权”，才能在主账号表中显示该服务账号。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud projects get-iam-policy PROJECT_ID_OR_NUMBER \
  --flatten="bindings[].members" \
  --filter="bindings.members:serviceAccount:PRINCIPAL" \
  --format="value(bindings.role)"
```

其中

- `PROJECT_ID_OR_NUMBER` 是您的项目 ID 或编号，
- `PRINCIPAL` 基于在 Runtime 上部署代理时使用的[服务账号](../../build/runtime/setup.md#identity-and-permissions)。

如需了解详情，请参阅 [IAM 文档](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#iam-get-policy-gcloud)和 [CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/projects/get-iam-policy?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-api-python-client
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令以列出所部署的代理的角色：

```python
from google.cloud import resourcemanager_v3
from google.iam.v1 import iam_policy_pb2

project_id = "PROJECT_ID"
principal = "PRINCIPAL"

crm_service = resourcemanager_v3.ProjectsClient()
policy = crm_service.get_iam_policy(iam_policy_pb2.GetIamPolicyRequest(
    resource=f"projects/{project_id}"
))
for binding in policy.bindings:
    for member in binding.members:
        if principal in member:
            print(binding.role)
```

其中，`PRINCIPAL` 基于在 Runtime 上部署代理时使用的[服务账号](../../build/runtime/setup.md#identity-and-permissions)。

### 为所部署的代理授予角色

### 控制台（推荐）

1. 转到 **IAM** 页面。

   [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
2. 选择与您的 Google Cloud 项目对应的项目。
3. 找到与用作代理身份的[服务账号](../../build/runtime/setup.md#identity-and-permissions)相匹配的**主账号**。
4. 点击“修改”按钮，添加角色，然后点击“保存”按钮，以向**主账号**添加所需的角色。

> **注意：**对于 AI Platform Reasoning Engine Service Agent 服务账号，您需要选择“包括 Google 提供的角色授权”，才能在主账号表中显示该服务账号。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member=PRINCIPAL --role=ROLE_NAME
```

其中

- `PRINCIPAL` 基于在 Runtime 上部署代理时使用的[服务账号](../../build/runtime/setup.md#identity-and-permissions)。
- `ROLE_NAME` 是您要授予的角色的名称。如需了解预定义角色的列表，请参阅[了解角色](https://docs.cloud.google.com/iam/docs/understanding-roles?hl=zh-cn)。

如需了解详情，请参阅 [IAM 文档](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#iam-grant-single-role-gcloud)和 [CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding?hl=zh-cn)。

### Python

我们不建议您自行编写 Python 代码来为所部署的代理授予或撤销角色。我们建议您使用 Google Cloud 控制台或 `gcloud` 进行一次性操作，或使用 [Terraform](https://cloud.google.com/blog/topics/developers-practitioners/implementing-iam-access-control-code-hashicorp-terraform?hl=zh-cn) 以编程方式管理 IAM 访问权限控制。如果您希望或需要使用 Python 执行此操作，请参阅 [IAM 客户端库的文档](https://docs.cloud.google.com/iam/docs/write-policy-client-libraries?hl=zh-cn#client-libraries-usage-python)。

### 从所部署的代理撤销角色

### 控制台（推荐）

1. 转到 **IAM** 页面。

   [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
2. 选择与您的 Google Cloud 项目对应的项目。
3. 找到与用作代理身份的[服务账号](../../build/runtime/setup.md#identity-and-permissions)相匹配的**主账号**。
4. 点击“编辑”按钮，移除相应角色，然后点击“保存”按钮，以从**主账号**撤销角色。

> **注意：**对于 AI Platform Reasoning Engine Service Agent 服务账号，您需要选择“包括 Google 提供的角色授权”，才能在主账号表中显示该服务账号。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID --member=PRINCIPAL --role=ROLE_NAME
```

其中

- `PRINCIPAL` 基于在 Runtime 上部署代理时使用的[服务账号](../../build/runtime/setup.md#identity-and-permissions)。
- `ROLE_NAME` 是您要撤销的角色的名称。如需了解预定义角色的列表，请参阅[了解角色](https://docs.cloud.google.com/iam/docs/understanding-roles?hl=zh-cn)。

如需了解详情，请参阅 [IAM 文档](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#iam-revoke-single-role-gcloud)和 [CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/projects/remove-iam-policy-binding?hl=zh-cn)。

### Python

我们不建议您自行编写 Python 代码来为所部署的代理授予或撤销角色。我们建议您使用 Google Cloud 控制台或 `gcloud` 进行一次性操作，或使用 [Terraform](https://cloud.google.com/blog/topics/developers-practitioners/implementing-iam-access-control-code-hashicorp-terraform?hl=zh-cn) 以编程方式管理 IAM 访问权限控制。如果您希望或需要使用 Python 执行此操作，请参阅 [IAM 客户端库的文档](https://docs.cloud.google.com/iam/docs/write-policy-client-libraries?hl=zh-cn#client-libraries-usage-python)。

## API 密钥

API 密钥使用 Secret，其中包含一个或多个 Secret 版本，以及标签和复制信息等元数据。Secret 的实际载荷存储在 [Secret 版本](https://docs.cloud.google.com/secret-manager/docs/add-secret-version?hl=zh-cn)中。Secret 存储在项目中（通过 Secret Manager），并且可以在所部署的代理之间共享，但 IAM 访问权限应在单个 Secret 级层（而非项目级层）进行绑定，以遵循[最小权限原则](https://docs.cloud.google.com/secret-manager/docs/access-control?hl=zh-cn#principle-of-least-privilege)。如需在 Secret Manager 中列出与某个代理对应的 Secret，您可以添加标签并使用这些标签进行过滤。

按照[管理对 Secret 的访问权限](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets?hl=zh-cn)（例如，使用 `gcloud secrets add-iam-policy-binding`）中的说明，向隔离的[智能体身份](agent-identity.md)或专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)（而非共享的默认 [*AI Platform Reasoning Engine Service Agent*](../../index.md#service-agent)）授予对各个 Secret 的 `roles/secretmanager.secretAccessor` 权限。使用 `AGENT_IDENTITY` 时，请限制代理上的 `aiplatform.reasoningEngines.update` 权限，以便只有获得授权的主体才能修改以该身份运行的代码。

### 创建 Secret

### 控制台

1. 前往 **Secret Manager** 页面。

   [转到 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 在 **Secret Manager** 页面上，点击**创建密钥**。
3. 在**名称**字段中，输入 Secret 的名称（例如 `my-secret`）。
4. 可选：如需在创建初始 Secret 时也添加 Secret 版本，请在 **Secret 值**字段中输入 Secret 的值（例如 `abcd1234`）。
5. 前往**标签**，然后点击**添加标签**。
6. 输入键及其对应的值以创建标签。
7. 点击**创建密钥**。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud secrets create SECRET_ID --replication-policy="automatic"
```

其中

- `SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符。
- `FILE_PATH` 是包含版本详细信息的文件的完整路径（包括文件名）。

如需了解详情，请参阅 Secret Manager 文档，了解如何创建 [Secret](https://docs.cloud.google.com/secret-manager/docs/creating-and-accessing-secrets?hl=zh-cn#create-secret-gcloud) 和 [Secret 版本](https://docs.cloud.google.com/secret-manager/docs/add-secret-version?hl=zh-cn#secretmanager-add-secret-version-gcloud)；或者参阅 CLI 参考文档，了解如何创建 [Secret](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/create?hl=zh-cn) 和 [Secret 版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/add?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-cloud-secret-manager
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令

```python
from google.cloud import secretmanager
import google_crc32c

client = secretmanager.SecretManagerServiceClient()
secret = client.create_secret(request={
    "parent": "projects/PROJECT_ID",
    "secret_id": "SECRET_ID",
    "secret": {  # google.cloud.secretmanager_v1.types.Secret
        # Required. The replication policy cannot be changed after the Secret has been created.
        "replication": {"automatic": {}},
        # Optional. Labels to associate with the secret.
        "labels": {"type": "api_key", "provider": "anthropic"},
        # Optional. The secret's time-to-live in seconds with format (e.g.,
        # "900s" for 15 minutes). If specified, the secret versions will be
        # automatically deleted upon reaching the end of the TTL period.
        "ttl": "TTL",
    },
})

anthropic_api_key = "API_KEY"  # The secret to be stored.
payload_bytes = anthropic_api_key.encode("UTF-8")
# Optional. Calculate payload checksum.
crc32c = google_crc32c.Checksum()
crc32c.update(payload_bytes)

version = client.add_secret_version(request={
    "parent": secret.name,
    "payload": {
        "data": payload_bytes,
        "data_crc32c": int(crc32c.hexdigest(), 16),  # Optional.
    },
})
print(f"Added secret version: {version.name}")
```

### 获取 Secret

### 控制台

1. 前往 **Secret Manager** 页面。

   [转到 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 在 **Secret Manager** 页面上，点击 Secret 的名称进行描述。
3. **Secret 详细信息**页面列出了有关 Secret 的信息。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud secrets versions describe VERSION_ID --secret=SECRET_ID
```

其中

- `VERSION_ID` 是相应 Secret 版本的 ID，
- `SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符。

如需了解详情，请参阅 [Secret Manager 文档](https://docs.cloud.google.com/secret-manager/docs/view-secret-version?hl=zh-cn#secretmanager-get-secret-version-gcloud)或 [CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/describe?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-cloud-secret-manager
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令

```python
from google.cloud import secretmanager

client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
response = client.get_secret(request={"name": name})
```

### 列出 Secret

### 控制台

1. 前往 **Secret Manager** 页面。

   [转到 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 在“Secret”表中，点击**过滤条件**字段。
3. 选择过滤条件属性及其对应的值，例如 `Location:asia-east1`。
4. 系统会根据输入的值自动过滤表。
5. （可选）如需过滤 Secret 版本，请选择一个 Secret 以访问其版本，然后使用**版本**表中的**过滤条件**选项。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。

如需列出项目的所有 Secret，请运行以下命令：

```bash
gcloud secrets list --filter="FILTER"
```

其中，`FILTER` 是字符串（例如 `name:asecret OR name:bsecret`）或正则表达式（例如 `name ~ "secret_ab.*"`）。

如需列出某个 Secret 的所有版本，请运行以下命令：

```bash
gcloud secrets versions list SECRET_ID
```

其中，`SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符。

如需了解详情，请参阅 Secret Manager 文档，了解如何[过滤 Secret](https://docs.cloud.google.com/secret-manager/docs/filtering?hl=zh-cn#secretmanager-filter-secret-gcloud) 和[列出 Secret 版本](https://docs.cloud.google.com/secret-manager/docs/view-secret-version?hl=zh-cn#secretmanager-list-secret-versions-gcloud)；或者参阅 CLI 参考文档，了解如何列出 [Secret](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/list?hl=zh-cn) 和 [Secret 版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/list?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-cloud-secret-manager
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
for secret in client.list_secrets(request={
    "parent": "projects/PROJECT_ID",
    "filter": "FILTER", # e.g. "labels.provider=anthropic"
}):
    print(f"Found secret: {secret.name}")
```

### 更新 Secret

### 控制台

1. 前往 **Secret Manager** 页面。

   [转到 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 在 **Secret Manager** 页面上，点击 Secret 名称旁边的复选框。
3. 如果**信息面板**已关闭，请点击**显示信息面板**以显示信息。
4. 在**信息面板**中，选择**标签**标签页。
5. 点击**添加标签**，然后输入标签的键和值。
6. 点击**保存**。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。然后运行以下命令：

```bash
gcloud secrets update SECRET_ID --update-labels=KEY=VALUE
```

其中

- `SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符，
- `KEY` 是标签键，
- `VALUE` 是标签的对应值。

如需了解详情，请参阅 [Secret Manager 文档](https://docs.cloud.google.com/secret-manager/docs/edit-secrets?hl=zh-cn#secretmanager-update-secret-gcloud)或 [CLI 参考文档](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/update?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-cloud-secret-manager
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
response = client.update_secret(request={
    "secret": {
        "name": name,
        "labels": {"type": "api_key", "provider": "anthropic"}, # updated labels
    },
    "update_mask": {"paths": ["labels"]},
})
print(f"Updated secret: {response.name}")
```

### 删除 Secret

### 控制台

1. 前往 **Secret Manager** 页面。

   [转到 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 在 **Secret Manager** 页面上 Secret 对应的**操作**列中，点击**查看更多**。
3. 在菜单中选择**删除**。
4. 在**删除密文**对话框中，输入密文的名称。
5. 点击**删除密文**按钮。

### gcloud

首先，[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn) `gcloud` CLI。

如需删除 Secret 版本，请运行以下命令：

```bash
gcloud secrets versions destroy VERSION_ID --secret=SECRET_ID
```

其中

- `VERSION_ID` 是相应 Secret 版本的资源名称，
- `SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符。

如需删除某个 Secret 及其所有版本，请运行以下命令：

```bash
gcloud secrets delete SECRET_ID
```

其中，`SECRET_ID` 是相应 Secret 的 ID 或 Secret 的完全限定标识符

如需了解详情，请参阅 Secret Manager 文档，了解如何[删除 Secret](https://docs.cloud.google.com/secret-manager/docs/delete-secrets?hl=zh-cn#secretmanager-delete-secret-gcloud) 和[销毁 Secret 版本](https://docs.cloud.google.com/secret-manager/docs/destroy-secret-version?hl=zh-cn#secretmanager-destroy-secret-version-gcloud)；或者参阅 CLI 参考文档，了解如何[删除 Secret](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/delete?hl=zh-cn) 和[销毁 Secret 版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/destroy?hl=zh-cn)。

### Python

首先，运行以下命令来安装客户端库

```bash
pip install google-cloud-secret-manager
```

然后[验证自己的身份](../../build/runtime/setup.md#authentication)，并运行以下命令

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
client.delete_secret(request={"name": name})
```

## OAuth 客户端和凭证

客户端 ID 用于向 Google 的 OAuth 服务器标识单个代理。如果您的代理在多个平台上运行，那么每个平台都需要有自己的客户端 ID。概括来讲，如需集成基于 OAuth 的代理，您需要执行以下操作：

1. 创建 OAuth 客户端和凭证。
2. 将客户端 ID 和 Secret 存储在 Secret Manager 中。（请参阅[创建 Secret](../../index.md#create-secret)）。
3. 在代理中[开发期间](https://docs.cloud.google.com/agent-builder/agent-engine/develop/custom?hl=zh-cn#secret-manager)访问 Secret。

> **注意：**如需了解详情，请参阅[设置 OAuth 2.0](https://developers.google.com/identity/protocols/oauth2/?hl=zh-cn)。[详细了解](https://support.google.com/cloud/answer/6158849?hl=zh-cn) OAuth 客户端类型。

### 创建 OAuth 客户端凭据

1. 在 Google Cloud 控制台中，前往 **Google Auth Platform > 客户端**页面。

   [前往“Google Auth Platform”>“客户端”](https://console.cloud.google.com/auth/clients?hl=zh-cn)
2. （如有必要）如果屏幕显示“尚未配置 Google Auth Platform”，请点击**开始使用**，然后填写**项目配置**。（可以在以后更新这些内容。）如需详细了解是否可用于生产环境，请访问 [OAuth 2.0 政策合规性](https://developers.google.com/identity/protocols/oauth2/production-readiness/policy-compliance?hl=zh-cn)。
3. 点击**创建客户端**。
4. 将**应用类型**设置为 `Web application`。
5. 将 OAuth 客户端的名称设置为 `OAUTH_CLIENT_DISPLAY_NAME`。
6. 在**已获授权的重定向 URI** 下，添加 `REDIRECT_URI` 的 URI。
7. 在“客户端密钥”下，点击“下载 JSON”按钮。系统会下载一个包含以下内容的 `client_secret.json` 文件：

```python
{'web': {
    'client_id': "CLIENT_ID",
    'client_secret': "CLIENT_SECRET",
    'project_id': "PROJECT_ID",
    'redirect_uris': [REDIRECT_URIs],
    'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
    'token_uri': 'https://www.googleapis.com/oauth2/v3/token',
    'auth_provider_x509_cert_url': 'https://www.googleapis.com/oauth2/v1/certs',
    'javascript_origins': "JAVASCRIPT_ORIGINS",  # Optional.
}}
```

1. 将客户端 ID 和 Secret 存储在 [Secret Manager](../../index.md#create-secret) 中，例如，

```python
from google.cloud import secretmanager
import google_crc32c
import json

client = secretmanager.SecretManagerServiceClient()
secret = client.create_secret(request={
    "parent": "projects/PROJECT_ID",
    "secret_id": "OAUTH_SECRET_ID", # e.g. "oauth-client-demo"
    "secret": {
        "labels": {"type": "oauth_client"},
        "replication": {"automatic": {}},
    },
})

payload_bytes = json.dumps(cred).encode("UTF-8")
crc32c = google_crc32c.Checksum()
crc32c.update(payload_bytes)

client.add_secret_version(request={
    "parent": secret.name,
    "payload": {
        "data": payload_bytes,
        "data_crc32c": int(crc32c.hexdigest(), 16),
    },
})
```

> **注意：**您可以通过[Google Cloud 控制台](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)验证 OAuth 客户端凭证是否已存储在 Secret Manager 中。

### 列出 OAuth 客户端

1. 在 Google Cloud 控制台中，前往 **Google Auth Platform > 客户端**页面，其中列出了 OAuth 客户端凭证。

   [前往“Google Auth Platform”>“客户端”](https://console.cloud.google.com/auth/clients?hl=zh-cn)

### 删除 OAuth 客户端

1. 在 Google Cloud 控制台中，前往 **Google Auth Platform > 客户端**页面。

   [前往“Google Auth Platform”>“客户端”](https://console.cloud.google.com/auth/clients?hl=zh-cn)
2. 选择要删除的 OAuth 客户端凭证，然后点击“删除”。

## 客户管理的加密密钥 (CMEK)

默认情况下， Google Cloud 会使用 Google 管理的加密密钥自动加密静态数据。如果您对保护数据的密钥有特定的合规性或监管要求，则可以将[客户管理的加密密钥 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek?hl=zh-cn) 用于所部署的代理。

请参阅 [Gemini Enterprise Agent Platform 的 CMEK](../../machine-learning/general/cmek.md) 文档，了解有关将 CMEK 与 Gemini Enterprise Agent Platform 搭配使用的常规要求和指南，包括以下内容：

- 项目设置（结算和已启用的 API）
- 密钥环和密钥的创建
- 所需的权限授予

如需为代理启用 CMEK，您需要在创建 Agent Platform 实例时指定 `encryption_spec` 并提供 Cloud Key Management Service 密钥。如需查看代码示例，请参阅[配置客户管理的加密密钥](deploy-an-agent.md#cmek)。

### 限制

将 CMEK 与 Agent Runtime 搭配使用时，存在以下限制：

- **多区域和全球端点限制：**在 Agent Runtime 上部署的智能体仅支持 Cloud Key Management Service 中的单区域密钥，其中密钥环和密钥区域与 Agent Platform 实例的区域一致。多区域端点（`us` 或 `eu`）不支持部署具有 CMEK 的 Agent Runtime。不过，如果您创建独立的父智能体 Agent Platform 实例而不部署 Agent Runtime 代码（用于存储 [Agent Platform 会话](../sessions.md#cmek)或 [Agent Platform 记忆库](../memory-bank.md#cmek)数据），则可以在区域级和多区域级位置（`us` 搭配 `us` 密钥，或 `eu` 搭配 `europe` 密钥）配置 CMEK。`global` 端点不支持任何资源的 CMEK。
- **无法更新 CMEK 实例的加密密钥：**如果在部署代理时使用了 CMEK 密钥，则无法针对该部署更改加密密钥。如需使用新密钥，您必须部署新的 Agent Platform 实例。
- **某些元数据和运营数据未使用您的密钥加密：**CMEK 会加密代理的存储中的核心数据（静态数据）。不过，某些元数据和运行时运营数据**不会**使用您的密钥进行加密。而是使用 Google 的默认加密方式进行加密。其中包括：

  - 代理元数据：

    - 显示名称
    - 说明

  - 运行时运营数据：

    - 服务账号邮箱
    - 代理对象类方法名称
    - 环境变量

## VPC Service Controls (VPC-SC)

Agent Runtime 支持 [VPC Service Controls](../../machine-learning/general/vpc-service-controls.md)，以加强数据安全性并降低数据渗漏风险。

配置 VPC Service Controls 后，已部署的智能体会保留对 Google API 和服务（例如 BigQuery API、Cloud SQL Admin API 和 Agent Platform API）的安全访问权限，从而确保在您定义的边界内实现无缝操作。至关重要的是，VPC Service Controls 可有效阻止所有公共互联网访问，将数据移动限制在授权的网络边界内，从而显著改善企业安全状况。

> **注意：**如果您在 VPC-SC 环境中使用 Agent Runtime，则可能需要在边界中配置其他入站流量规则，以允许来自 Agent Runtime Service Agent (`service-PROJECT_NUMBER @gcp-sa-aiplatform-re.iam.gserviceaccount.com`) 的入站流量。

[部署代理](deploy-an-agent.md)中列出了可用的部署选项。根据您的部署选项，需要配置以下入站规则：

- 对于基于 pickle 的部署，需要进入 `storage.googleapis.com` 服务和 `artifactregistry.googleapis.com` 服务。
- 对于基于源代码的部署、基于 Git 的部署和自带 Dockerfile (BYOD) 部署，需要入站流量到 `artifactregistry.googleapis.com` 服务。
- 对于自带容器 (BYOC) 部署，不需要额外的入站流量规则。

### 将 VPC Service Controls 与 Agent Gateway 搭配使用

对于 2026 年 9 月 8 日之后创建的 Agent-to-Anywhere（出站流量）部署，Agent Gateway 支持 VPC Service Controls。如需在 VPC Service Controls 服务边界内运行 Agent Runtime 和 Agent Gateway，您的部署必须满足以下要求：

- 网关必须使用代理连接模板 (`AgentConnectivityTemplate`)，并将 `vpcEgress` 设置为 `ALL_TRAFFIC`，以便所有出站代理流量都通过 VPC 网络路由。
- 您的 VPC 网络必须为 `googleapis.com.` 配置专用 Cloud DNS 区域和 DNS 对等互连，以便将 Google API 流量解析为 `restricted.googleapis.com` (`199.36.153.4/30`) 或内部 Private Service Connect 端点。
- 如果您的代理绑定到强制执行网关，则必须在代理注册表中将所需的区域和 mTLS `Agent Platform API` 端点列入许可清单。

如需查看分步配置说明，请参阅以下资源：

- [Agent Gateway 的 VPC Service Controls 合规性](../../govern/gateways/set-up-vpc-connectivity.md#vpc-sc-compliance)
- [通过 Agent Gateway 路由 Agent Runtime 流量](agent-gateway-runtime-deploy.md)
- [适用于会话的 VPC Service Controls](../sessions.md#vpc-sc)
