---
title: "将自定义限制条件与元数据存储区搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/use-custom-constraints?hl=zh-cn
---

本页面介绍了如何使用 Organization Policy Service 自定义限制条件来限制对以下 Google Cloud 资源执行的特定操作：

- `aiplatform.googleapis.com/MetadataStore`

如需详细了解组织政策，请参阅[自定义组织政策](https://docs.cloud.google.com/organization-policy/overview?hl=zh-cn#custom-organization-policies)。

## 组织政策和限制条件简介

借助 Google Cloud 组织政策服务，您可以对组织的资源进行程序化集中控制。作为[组织政策管理员](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy?hl=zh-cn#orgpolicy.policyAdmin)，您可以定义组织政策，这是一组称为限制条件的限制，会应用于 [Google Cloud 资源层次结构](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy?hl=zh-cn)中的Google Cloud 资源及其后代。您可以在组织、文件夹或项目级强制执行组织政策。

组织政策为各种 Google Cloud 服务提供内置的[托管式限制](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints?hl=zh-cn)。但是，如果您想要更精细地控制和自定义组织政策中受限的特定字段，还可以创建自定义限制条件并在组织政策中使用这些自定义限制条件。

### 政策继承

如果您对资源强制执行政策，默认情况下，该资源的后代会继承组织政策。例如，如果您对某个文件夹强制执行一项政策， Google Cloud 会对该文件夹中的所有项目强制执行该政策。如需详细了解此行为及其更改方式，请参阅[层次结构评估规则](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation?hl=zh-cn#disallow_inheritance)。

### 优势

您可以使用自定义组织政策来允许或拒绝对 Vertex ML Metadata 资源执行特定操作。例如，如果创建或更新 `MetadataStore` 资源说明的请求未能满足组织政策设置的自定义限制条件验证，则请求会失败，并且会向调用方返回错误。

## 准备工作

1. **设置项目**

1. [获取组织资源 ID。](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization?hl=zh-cn#retrieving_your_organization_id)

### 所需的角色

如需获得管理组织政策所需的权限，请让您的管理员为您授予以下 IAM 角色：

- 管理组织政策：组织资源的 [Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy?hl=zh-cn#orgpolicy.policyAdmin) (`roles/orgpolicy.policyAdmin`)
- 创建或更新元数据存储区：项目资源的 [Agent Platform Administrator](../general/access-control.md#aiplatform.admin) (`roles/aiplatform.admin`) 或 [Agent Platform User](../general/access-control.md#aiplatform.user) (`roles/aiplatform.user`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## Vertex ML Metadata 支持的资源

下表列出了您可以在自定义限制条件中引用的 Vertex ML Metadata 资源。

| 资源 | 字段 |
| --- | --- |
| aiplatform.googleapis.com/MetadataStore | `resource.dataplexConfig.enabledPipelinesLineage` |
| `resource.description` | |
| `resource.encryptionSpec.kmsKeyName` | |

## 设置自定义限制条件

自定义限制条件是在 YAML 文件中，由实施组织政策的服务所支持的资源、方法、条件和操作定义的。自定义限制条件的条件使用[通用表达式语言 (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 进行定义。如需详细了解如何使用 CEL 构建自定义限制条件中的条件，请参阅[创建和管理自定义限制条件](https://docs.cloud.google.com/organization-policy/create-custom-constraints?hl=zh-cn#common_expression_language)的 CEL 部分。

### 控制台

如需创建自定义限制条件，请执行以下操作：

1. 在 Google Cloud 控制台中，转到**组织政策**页面。

 [转到组织政策](https://console.cloud.google.com/iam-admin/orgpolicies?hl=zh-cn)
2. 在项目选择器中，选择要为其设置组织政策的项目。
3. 点击 add **自定义限制条件**。
4. 在**显示名称**框中，为限制条件输入一个人类可读名称。此名称会在错误消息中使用，并可用于识别和调试用途。请勿在显示名称中使用个人身份信息 (PII) 或敏感数据，因为此名称可能会在出错提示中公开。此字段最多可包含 200 个字符。
5. 在**限制条件 ID** 框中，为新的自定义限制条件输入所需的 ID。自定义限制条件只能包含字母（包括大写和小写）或数字，例如 `custom.denyMetadataStoreDescription`。此字段最多可包含 70 个字符，不计算前缀 (`custom.`)，例如 `organizations/123456789/customConstraints/custom`。请勿在限制条件 ID 中包含个人身份信息或敏感数据，因为该 ID 可能会在错误消息中公开。
6. 在**说明**框中，输入人类可读的限制条件说明。当违反政策时，此说明将用作错误消息。请包含有关发生违规的原因以及如何解决违规问题的详细信息。请勿在说明中包含个人身份信息或敏感数据，因为该说明可能会在错误消息中公开。
 此字段最多可包含 2000 个字符。
7. 在**资源类型**框中，选择包含要限制的对象和字段的 Google Cloud REST 资源的名称，例如 `container.googleapis.com/Cluster`。大多数资源类型最多支持 20 个自定义限制条件。如果您尝试创建更多自定义限制条件，操作将会失败。
8. 此限制条件只能对 REST `CREATE` 方法强制执行。
9. 如需定义条件，请点击 edit **修改条件**。
10. 在**操作**下，选择在满足条件时是允许还是拒绝评估的方法。
11. 点击**创建限制条件**。

### gcloud

1. 如需创建自定义限制条件，请使用以下格式创建 YAML 文件：
2. 为新的自定义限制条件创建 YAML 文件后，您必须对其进行设置，以使其可用于组织中的组织政策。如需设置自定义限制条件，请使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint?hl=zh-cn) 命令：
3. 如需验证自定义限制条件是否存在，请使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints?hl=zh-cn) 命令：

## 强制执行自定义组织政策

如需强制执行限制条件，您可以创建引用该限制条件的组织政策，并将该组织政策应用于 Google Cloud 资源。

### 控制台

1. 在 Google Cloud 控制台中，前往**组织政策**页面。

 [转到组织政策](https://console.cloud.google.com/iam-admin/orgpolicies?hl=zh-cn)
2. 在项目选择器中，选择要为其设置组织政策的项目。
3. 从**组织政策**页面上的列表中选择您的限制条件，以查看该限制条件的**政策详情**页面。
4. 如需为该资源配置组织政策，请点击**管理政策**。
5. 在**修改政策**页面，选择**覆盖父级政策**。
6. 点击**添加规则**。
7. 在**强制执行**部分中，选择是否强制执行此组织政策。
8. （可选）如需使组织政策成为基于某个标记的条件性政策，请点击**添加条件**。请注意，如果您向组织政策添加条件规则，则必须至少添加一个无条件规则，否则无法保存政策。如需了解详情，请参阅[使用标记限定组织政策的范围](https://docs.cloud.google.com/organization-policy/scope-policies?hl=zh-cn)。
9. 点击**测试更改**以模拟组织政策的效果。如需了解详情，请参阅[使用 Policy Simulator 测试组织政策更改](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies?hl=zh-cn)。
10. 如需在试运行模式下强制执行组织政策，请点击**设置试运行政策**。如需了解详情，请参阅[测试组织政策](https://docs.cloud.google.com/organization-policy/test-policies?hl=zh-cn)。
11. 验证试运行模式下的组织政策按预期运行后，点击**设置政策**来设置现行政策。

### gcloud

1. 如需创建包含布尔值规则的组织政策，请创建引用该限制条件的 YAML 政策文件：
2. 如需在[试运行模式](https://docs.cloud.google.com/organization-policy/test-policies?hl=zh-cn)下强制执行组织政策，请运行以下带有 `dryRunSpec` 标志的命令：
3. 验证试运行模式下的组织政策按预期运行后，使用 `org-policies set-policy` 命令和 `spec` 标志设置现行政策：

## 测试自定义组织政策

以下示例创建自定义限制条件和政策，不允许元数据存储区的说明以“test”开头。

在开始之前，您必须了解以下信息：

- 您的组织 ID
- 项目 ID

### 创建限制条件

1. 将以下文件保存为 `constraint-validate-displayname-test.yaml`：

 ```yaml
 name: organizations/ORGANIZATION_ID/customConstraints/custom.denyMetadataStoreDescription
 resourceTypes:
 - resource.Description
 methodTypes:
 - CREATE
 condition: "resource.displayName.startsWith('Test')"
 actionType: DENY
 displayName: Deny metadata store descriptions that start with 'test'
 description: Only allow metadata store descriptions that don't start with 'test'
 ```

 这定义了一个限制条件，即新元数据存储区的说明不能以“test”开头。

 1. 应用限制条件：

 ```bash
 gcloud org-policies set-custom-constraint ~/constraint-validate-displayname-test.yaml
 ```
 2. 验证限制条件存在：

 ```bash
 gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
 ```

 输出类似于以下内容：

 ```
 CUSTOM_CONSTRAINT ACTION_TYPE METHOD_TYPES RESOURCE_TYPES DISPLAY_NAME
 custom.denyMetadataStoreDescription DENY CREATE resource.Description Deny metadata store descriptions that start with 'test'
 ...
 ```

### 创建政策

1. 将以下文件保存为 `policy-validate-displayname-test.yaml`：

 ```yaml
 name: projects/PROJECT_ID/policies/custom.denyMetadataStoreDescription
 spec:
 rules:
 - enforce: true
 ```

 将 `PROJECT_ID` 替换为您的项目 ID。
2. 应用政策：

 ```bash
 gcloud org-policies set-policy ~/policy-validate-displayname-test.yaml
 ```
3. 验证政策存在：

 ```bash
 gcloud org-policies list --project=PROJECT_ID
 ```

 输出类似于以下内容：

 ```
 CONSTRAINT LIST_POLICY BOOLEAN_POLICY ETAG
 custom.denyMetadataStoreDescription - SET COCsm5QGENiXi2E=
 ```

 应用政策后，请等待大约两分钟，以便 Google Cloud 开始强制执行政策。

### 测试政策

尝试创建说明为“test_metadata_store”的元数据存储区。

### REST

如需创建 [`MetadataStore`](../../reference/rest/v1/projects.locations.metadataStores.md#MetadataStore) 资源，请使用 [`metadataStores/create`](../../reference/rest/v1/projects.locations.metadataStores/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：要在其中创建元数据存储区的区域。如需详细了解支持 Vertex ML Metadata 的区域，请参阅 [Vertex ML Metadata 位置指南](../general/locations.md#feature-availability)。
- `PROJECT_ID`：要在其中创建元数据存储区的 Google Cloud 项目。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/metadataStores?metadata_store_id=default
```

请求 JSON 正文：

```
{
 "description":"test_metadata_store",
 "encryptionSpec": {
 "kmsKeyName":""
 },
 "dataplexConfig":{"enabledPipelinesLineage":"false"}
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \ -H "Authorization: Bearer $(gcloud auth print-access-token)" \ -H "Content-Type: application/json; charset=utf-8" \ -d @request.json \ "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/metadataStores?metadata_store_id=default"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest ` -Method POST ` -Headers $headers ` -ContentType: "application/json; charset=utf-8" ` -InFile request.json ` -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/metadataStores?metadata_store_id=default" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
 "error": {
 "code": 400,
 "message": "Operation denied by org policy on resource 'projects/PROJECT_ID/locations/LOCATION': [\"customConstraints/custom.denyMetadataStoreDescription\": \"Only allow metadata store descriptions that don't start with 'test'\"]",
 "status": "FAILED_PRECONDITION",
 "details": [
 {
 "@type": "type.googleapis.com/google.rpc.ErrorInfo",
 "reason": "CUSTOM_ORG_POLICY_VIOLATION",
 "domain": "googleapis.com",
 "metadata": {
 "service": "aiplatform.googleapis.com",
 "customConstraints": "customConstraints/custom.denyMetadataStoreDescription"
 }
 }
 ]
 }
}
```

## 后续步骤

- 详细了解[组织政策服务](https://docs.cloud.google.com/organization-policy/overview?hl=zh-cn)。
- 详细了解如何[创建和管理组织政策](https://docs.cloud.google.com/organization-policy/create-organization-policies?hl=zh-cn)。
- 查看托管式[组织政策限制条件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints?hl=zh-cn)的完整列表。
