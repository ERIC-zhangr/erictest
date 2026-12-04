---
title: "创建和管理技能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **注意：**您可以在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中集中管理和治理独立 skill。如需了解详情，请参阅[注册技能](https://docs.cloud.google.com/agent-registry/register-skills?hl=zh-cn)。

> 如需查看在技能注册表中创建和管理技能的示例，请在以下任一环境中运行“技能注册表简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/skill-registry/intro_skill_registry.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fskill-registry%2Fintro_skill_registry.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fskill-registry%2Fintro_skill_registry.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/skill-registry/intro_skill_registry.ipynb)

本指南介绍了如何使用 REST API 在技能注册表中创建、更新和管理技能。

## 准备工作

在使用技能注册表之前，请先设置环境：

> **注意：**如需只读权限，`roles/aiplatform.viewer` 角色就足够了。技能注册表会继承项目级权限。

## 合规

下表总结了合规状态：

| 功能 | 状态 |
| --- | --- |
| Access Transparency | 支持 |
| 美国和欧盟的数据驻留 (DRZ) | 支持 |
| 客户管理的加密密钥 (CMEK) | 不支持 |
| HIPAA 认证 | 不支持 |
| VPC-SC | 不支持 |

## 可用区域

技能注册表在以下区域提供：

| 区域 | 位置 |
| --- | --- |
| `us-central1` | 爱荷华 |
| `europe-west4` | 荷兰 |
| `us-east5` | 俄亥俄州，哥伦布 |

## 创建技能

如需创建新技能，请使用 `CreateSkill` 方法。此操作是[长时间运行的操作](../../index.md#get-details-of-lro)。

如需查看预期技能结构的示例，请参阅 [Google Cloud 技能代码库](https://github.com/google/skills/tree/main)中的 `SKILL.md` 文件。

### REST

以下部分介绍了如何使用 REST API 创建技能。

#### 准备载荷

在调用 API 之前，请将技能文件打包到 ZIP 归档文件中，并将其编码为单行 base64 字符串。如需准备载荷，请按以下步骤操作：

> **注意**：压缩后的载荷必须满足特定的大小和内容要求，才能成功提取。如需了解详情，请参阅[技能载荷验证](../skill-registry.md#skill-payload-validation)。

1. 前往技能目录：

   ```bash
   cd <SKILL_DIRECTORY>
   ```
2. 创建 ZIP 归档文件并将其编码为 base64。

   例如：

   ```bash
   zip -r skill.zip scripts/ references/ SKILL.md assets/ && base64 -w 0 -i skill.zip
   ```

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：`SKILL_ID` 是不可变的，一经创建便会永久保留，即使您稍后删除技能也是如此。技能 ID 必须遵循以下限制：

  - 长度必须介于 1 到 63 个字符之间。
  - 只能包含小写字母、数字和连字符。
  - 必须以字母开头，以字母或数字结尾。
  - 不得以 `gcp-` 开头（此前缀预留给内置技能）。

> **注意：**请使用描述性 `SKILL_ID`。由于技能附加到代理后，`SKILL_ID` 会成为文件夹名称，因此有意义的名称有助于模型理解技能的用途。

- `DISPLAY_NAME`：与智能体搭配使用的技能的名称。`RetrieveSkills` 方法使用显示名称和说明来搜索相关技能。
- `DESCRIPTION`：技能用途的说明。
- `BASE64_ZIPPED_BODY`：技能 ZIP 归档文件的 base64 编码内容。

#### HTTP 方法和网址

```bash session
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills?skillId=SKILL_ID
```

#### 请求 JSON 正文

```json
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION",
"zippedFilesystem": "BASE64_ZIPPED_BODY"
}
```

#### `curl` 命令

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "displayName": "DISPLAY_NAME",
      "description": "DESCRIPTION",
      "zippedFilesystem": "BASE64_ZIPPED_BODY"
    }' \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills?skillId=SKILL_ID"
```

### Python

在本地目录中整理技能文件（例如 `SKILL.md`、指令和代码文件）。SDK 支持传递本地目录路径（会自动压缩）或预先压缩的路径。

对于 `google-cloud-aiplatform`（提供 `agentplatform`）`1.154.0` 版及更高版本：

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.create(
    skill_id="SKILL_ID",
    display_name="DISPLAY_NAME",
    description="DESCRIPTION",
    config={
        # Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

对于 `1.154.0` 之前的 `google-cloud-aiplatform`（提供 `agentplatform`）版本：

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.create(
    display_name="DISPLAY_NAME",
    description="DESCRIPTION",
    config={
        "skill_id": "SKILL_ID",
        # Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

### Node.js

在本地目录中整理技能文件（例如 `SKILL.md`、指令和代码文件）。SDK 支持传递本地目录路径（会自动压缩）或预先压缩的路径。

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.create({
  skillId: 'SKILL_ID',
  displayName: 'DISPLAY_NAME',
  description: 'DESCRIPTION',
  config: {
    // Local directory path (automatically compressed) or pre-zipped path (.zip)
    localPath: 'SKILL_PATH',
  },
});
console.log(skill.name);
```

## 更新技能

如需更新现有技能，请使用 `UpdateSkill` 方法。此操作是[长时间运行的操作](../../index.md#get-details-of-lro)。

您可以更新现有技能的显示名称、说明和载荷（压缩文件系统）。只有 `updateMask` 查询参数中列出的字段会更新。

### REST

以下部分介绍了如何使用 REST API 更新技能。

#### 准备载荷

可选。如果您要更新技能的文件，请将更新后的技能文件打包到 ZIP 归档文件中，并将其编码为单行 base64 字符串：

> **注意**：压缩后的载荷必须满足特定的大小和内容要求，才能成功提取。如需了解详情，请参阅[技能载荷验证](../skill-registry.md#skill-payload-validation)。

1. 前往技能目录：

   ```bash
   cd <SKILL_DIRECTORY>
   ```
2. 创建 ZIP 归档文件并将其编码为 base64：

   ```bash
   zip -r skill.zip scripts/ references/ SKILL.md assets/ && base64 -w 0 -i skill.zip
   ```

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：要更新的技能的 ID。
- `DISPLAY_NAME`：可选。技能的新名称。
- `DESCRIPTION`：可选。对技能用途的新描述。
- `BASE64_ZIPPED_BODY`：可选。更新后的压缩技能归档的 base64 编码内容。

#### HTTP 方法和网址

```bash session
PATCH https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### 请求 JSON 正文

```json
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION",
"zippedFilesystem": "BASE64_ZIPPED_BODY"
}
```

#### `curl` 命令

以下 `curl` 命令会更新显示名称、说明和压缩的技能文件。

```bash
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{
      "displayName": "DISPLAY_NAME",
      "description": "DESCRIPTION",
      "zippedFilesystem": "BASE64_ZIPPED_BODY"
    }' \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID?updateMask=displayName,description,zippedFilesystem"
```

### Python

SDK 支持通过传递解压缩的本地目录路径或预压缩路径来更新技能文件。

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.update(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID",
    config={
        "display_name": "DISPLAY_NAME",
        "description": "DESCRIPTION",
        # Optional. Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

### Node.js

SDK 支持通过传递解压缩的本地目录路径或预压缩路径来更新技能文件。

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.update({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
  config: {
    displayName: 'DISPLAY_NAME',
    description: 'DESCRIPTION',
    // Optional. Local directory path (automatically compressed) or pre-zipped path (.zip)
    localPath: 'SKILL_PATH',
  },
});
console.log(skill.name);
```

## 列出技能

如需检索特定位置中技能的摘要元数据（包括名称、显示名称和说明），请使用 `ListSkills` 方法。

### REST

以下部分介绍了如何使用 REST API 列出技能。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：您要列出的技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills"
```

#### 输出示例

```
{
"name": "projects/1234567890/locations/us-central1/skills/3456789012",
"createTime": "2026-05-10T00:02:12.497720Z",
"updateTime": "2026-05-10T00:02:19.064874Z",
"displayName": "cymbal_skill",
"description": "A skill for managing Cymbal projects.",
"state": "ACTIVE"
}
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

pager = client.skills.list()
for skill in pager:
    print(skill.name, skill.display_name)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const pager = await client.skills.list();
for await (const skill of pager) {
  console.log(skill.name, skill.displayName);
}
```

## 获取技能

如需检索技能最新修订版本的元数据和载荷，请使用 `GetSkill` 方法。

### REST

以下部分介绍了如何使用 REST API 获取技能。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：要检索的技能的 ID。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.get(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
print(skill)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.get({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
console.log(skill);
```

## 删除技能

如需删除技能及其所有修订版本，请使用 `DeleteSkill` 方法。
此操作是[长时间运行的操作](../../index.md#get-details-of-lro)。

> **注意：**您无法删除 ID 以 `gcp-` 开头的内置技能。

> **注意：**删除技能后，其 `SKILL_ID` 会被预留，24 小时内无法重复使用。

### REST

以下部分介绍了如何使用 REST API 删除技能。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：要删除的技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：要删除的技能的 ID。

#### HTTP 方法和网址

```bash session
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### `curl` 命令

```bash
curl -X DELETE \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

client.skills.delete(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

await client.skills.delete({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
```

## 列出 skill 修订版本

如需检索特定技能的修订历史记录，请使用 `ListSkillRevisions` 方法。

### REST

以下部分介绍了如何使用 REST API 列出技能修订版本。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：您所需的技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：技能的 ID。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions"
```

#### 输出示例

```json
{
  "skillRevisions": [
    {
      "name": "projects/1234567890/locations/us-central1/skills/cymbal_skill/revisions/4567890123",
      "createTime": "2026-05-10T00:02:12.497720Z",
      "updateTime": "2026-05-10T00:02:19.064874Z"
    }
  ]
}
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.skills.revisions.list(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
for skill_revision in response.skill_revisions:
    print(skill_revision.name, skill_revision.create_time)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const response = await client.skills.revisions.list({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
for (const revision of response.skillRevisions || []) {
  console.log(revision.name, revision.createTime);
}
```

## 获取技能修订版本

如需检索技能的特定修订版本，请使用 `GetSkillRevision` 方法。

### REST

以下部分介绍了如何使用 REST API 获取技能修订版本。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `SKILL_ID`：技能的 ID。
- `REVISION_ID`：要检索的特定修订版本的 ID。这可以在 [`ListSkillRevisions` 方法](../../index.md#list-skill-revisions)返回的 `name` 字段中找到。例如，如果 `name` 为 `projects/1234567890/locations/us-central1/skills/cymbal-skill/revisions/4567890123`，则修订版本 ID 为 `4567890123`。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

revision = client.skills.revisions.get(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID"
)
print(revision)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const revision = await client.skills.revisions.get({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID',
});
console.log(revision);
```

## 检索技能

使用 `RetrieveSkills` 方法通过语义搜索查找技能。例如，您可以通过描述要完成的任务来搜索技能，例如 `find skills to manage cloud resources`。

### REST

以下部分介绍了如何使用 REST API 检索技能。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：您要搜索的技能所在的区域。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `QUERY`：用于查找匹配技能的查询字符串。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills:retrieve?query=QUERY
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills:retrieve?query=QUERY"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.skills.retrieve(
    query="QUERY",
    config={"top_k": TOP_K},
)
for retrieved_skill in response.retrieved_skills:
    print(retrieved_skill.skill_name, retrieved_skill.description)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const response = await client.skills.retrieve({
  query: 'QUERY',
  config: {
    topK: TOP_K,
  },
});
for (const retrievedSkill of response.retrievedSkills || []) {
  console.log(retrievedSkill.skillName, retrievedSkill.description);
}
```

## 获取长时间运行的操作的详细信息

Skill Registry API 中的某些方法（例如 `CreateSkill`、`UpdateSkill` 和 `DeleteSkill`）是异步的，会返回长时间运行的操作。长时间运行的操作是一种 API 模式，用于可能需要大量时间才能完成的操作。该 API 不会等待操作完成，而是会返回一个操作资源。

这些方法的响应包含一个 `name` 字段，其中包含操作 ID。例如，`name` 可能如下所示：`projects/PROJECT_NUMBER/locations/LOCATION/skills/SKILL_ID/operations/OPERATION_ID`。

如需检查长时间运行的操作的状态并获取其详细信息，请将 `GetOperation` 方法与提取的 `OPERATION_ID` 搭配使用。

### REST

以下部分介绍了如何使用 REST API 获取操作。

#### 请求变量

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：操作运行所在的区域。此区域必须与您在初始请求中使用的区域一致。如需了解详情，请参阅[可用区域](../../index.md#available-regions)。
- `OPERATION_ID`：操作的 ID。从 `CreateSkill`、`UpdateSkill` 或 `DeleteSkill` 返回的 `name` 字段中提取此信息。

#### HTTP 方法和网址

```bash session
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID
```

#### `curl` 命令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
```

## 后续步骤

        指南

### [将 skill 关联到智能体](../managed-agents/create-manage.md#create-attach-skills)

了解如何在 Agent Platform 上使用 Managed Agents API 创建或更新代理时附加已注册的技能。

        指南

### [ADK Skill Registry 集成](https://adk.dev/integrations/skills-registry/)

了解如何在 ADK 中与 Skill Registry 集成。
