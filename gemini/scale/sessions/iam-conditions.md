---
title: "使用 IAM Conditions 控制对会话的访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions?hl=zh-cn
---

默认情况下，会话 Identity and Access Management 权限位于项目级。本文档介绍了如何使用 IAM Conditions 更精细地控制对 Agent Platform 会话资源的访问权限。

## 概览

借助 IAM Conditions，您可以仅在满足指定条件时授予对会话和会话事件资源的访问权限。您可以使用 API 属性 `aiplatform.googleapis.com/sessionUserId` 以及用通用表达式语言编写的表达式，根据会话资源中的 `userId` 字符串控制对会话的访问。用户 ID 是在创建会话时提供的任意字符串，例如 `userId = "userA"`。

这些条件式 Identity and Access Management 政策是在项目级层创建的，适用于项目中的所有会话和会话事件。您可以将 IAM 条件应用于各种主账号，包括项目的用户和服务账号。

IAM Conditions 条件可用于同时授予多个相关会话资源（包括尚不存在的资源）的 Identity and Access Management (IAM) 访问权限。您可以限制对会话和事件的访问权限，以便用户只能访问自己的信息，或者开发者只能查看某些会话资源，而无需特殊权限。

## 准备工作

如需为会话和会话事件设置条件式 Identity and Access Management 政策，请执行以下操作：

- **查看 IAM Conditions**：熟悉 [IAM Conditions 概览](https://docs.cloud.google.com/iam/docs/conditions-overview?hl=zh-cn)。
- **确定必要的角色**：确定哪些[专用会话 IAM 角色](../../index.md#session-roles)适合您的应用场景，以确保遵循最小权限原则。
- **确定受影响的主账号**：确定组织中哪些人应获得哪些权限。例如，请考虑以下情况：

  - 用户是否应该能够看到其他用户的会话？
  - 开发者是否应该能够看到所有会话？
  - 项目管理员是否应该能够查看所有会话？
  - 某些代理身份是否应该能够访问某些会话？

- **授予 IAM 角色**：确保您拥有执行本文档中的任务所需的必要权限。

  如需获得将 IAM Condition 应用于 Agent Platform 会话资源所需的权限，请让管理员向您授予以下 IAM 角色：

  如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

  这些预定义角色包含将 IAM Conditions 应用于 Agent Platform Sessions 资源所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

  #### 所需权限

  您需要具备以下权限才能将 IAM Condition 应用于 Agent Platform 会话资源：

  - 在项目级层设置条件 IAM 访问权限：`resourcemanager.projects.setIamPolicy`

  您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

      如果您计划在整个组织中使用 IAM Conditions 条件，则还需要[管理组织政策的权限](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints?hl=zh-cn#required-roles)。

  - 对于项目：Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)

## 为会话创建条件式访问权限

通过在项目级向 Identity and Access Management 政策绑定添加条件，授予对会话的条件式访问权限。该条件使用 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', "")` 函数来检查会话资源的用户 ID。您在[创建会话](manage-with-api.md#create-a-session)时定义用户 ID。

如需查看有关创建具有条件的 IAM 政策的详细指南，请参阅[允许政策中的条件](https://docs.cloud.google.com/iam/docs/conditions-overview?hl=zh-cn#allow-conditions)。

如需向主账号授予单个角色，请执行以下操作：

### 控制台

1. 在 Google Cloud 控制台中，前往 **IAM** 页面。

   [转到 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project%2Cfolder%2CorganizationId&hl=zh-cn)
2. 选择您的项目。
3. 选择要向其授予一个角色的主账号：

  - 如需向已拥有资源的其他角色的主账号授予角色，请找到包含主账号的行，点击该行中的 edit **修改主账号**，然后点击 add **添加其他角色**。

    如需向[服务代理](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#service-agents)授予角色，请选中**包括 Google提供的角色授权**复选框以查看其电子邮件地址。

    > **注意**：管理资源访问权限时，您无法修改继承的角色。要修改继承的角色，请找到授予角色的资源。
  - 如需向尚未拥有资源的任何角色的主账号授予角色，请点击 person_add **授予访问权限**，然后输入[主账号标识符](https://docs.cloud.google.com/iam/docs/principal-identifiers?hl=zh-cn)。例如，`my-user@example.com` 或 `//iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。

4. 从下拉列表中选择要授予的角色。出于最佳安全做法考虑，请选择一个仅包含主账号所需权限的角色。您可以选择[专用会话 IAM 角色](../../index.md#session-roles)之一。
5. 使用 `aiplatform.googleapis.com/sessionUserId` 作为 API 属性，为角色添加条件。请参阅以下[示例](../../index.md#examples)，了解一些可能的条件语句。
6. 点击**保存**。将向主账号授予资源上的角色。

### gcloud

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。
2. `add-iam-policy-binding` 命令使您可以快速向主账号授予角色。

   在使用下面的命令数据之前，请先进行以下替换：

   执行以下命令：

   #### Linux、macOS 或 Cloud Shell

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member=PRINCIPAL --role=ROLE_NAME \
       --condition=CONDITION
   ```

   #### Windows (PowerShell)

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID `
       --member=PRINCIPAL --role=ROLE_NAME `
       --condition=CONDITION
   ```

   #### Windows (cmd.exe)

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID ^
       --member=PRINCIPAL --role=ROLE_NAME ^
       --condition=CONDITION
   ```

   响应中包含更新后的 IAM 政策。

  - `PROJECT_ID`：您的 Google Cloud 项目 ID。项目 ID 为字母数字，例如 `my-project`。
  - `PRINCIPAL`：主账号（或成员）的标识符，通常其格式如下：`PRINCIPAL_TYPE:ID`。
     例如 `user:my-user@example.com` 或 `principalSet://iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。如需查看 `PRINCIPAL` 可以采用的值的完整列表，请参阅[主账号标识符](https://docs.cloud.google.com/iam/docs/principal-identifiers?hl=zh-cn)。

    对于主账号类型 `user`，标识符中的域名必须是 Google Workspace 网域或 Cloud Identity 网域。如需了解如何设置 Cloud Identity 网域，请参阅 [Cloud Identity 概览](https://docs.cloud.google.com/identity/docs/overview?hl=zh-cn)。
  - `ROLE_NAME`：要撤消的角色的名称。请采用以下某种格式：

    从下拉列表中选择要授予的角色。出于最佳安全做法考虑，请选择一个仅包含主账号所需权限的角色。您可以选择其中一个[专用会话 IAM 角色](iam-conditions.md#session-roles)。

    - 预定义角色：`roles/aiplatform.IDENTIFIER`
    - 项目级自定义角色：`projects/PROJECT_ID/roles/IDENTIFIER`

  - `CONDITION`：向角色添加条件，使用 `aiplatform.googleapis.com/sessionUserId` 作为 API 特性。请参阅以下[示例](iam-conditions.md#examples)，了解一些可能的条件语句。

### Terraform

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

 如需了解详情，请参阅 [Terraform 提供程序参考文档](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

如果您使用 Terraform 设置 IAM 政策，则可以在 [google_project_iam_member](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/google_project_iam#google_project_iam_member) 资源中添加条件，以限制成员对会话的访问。

```hcl
resource "google_project_iam_member" "example" {
  project    = "PROJECT_ID"
  role       = "ROLE"
  member     = "MEMBER"
  condition {
    title       = "Session Access Condition"
    description = "IAM condition for Session"
    expression  = "CONDITION"
  }
}
```

执行以下变量替换操作：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
      项目 ID 为字母数字，例如 `my-project`。
- `ROLE`：要授予的 IAM 角色，例如 `roles/aiplatform.sessionEditor`。
- `MEMBER`：要向其授予角色的主账号，例如 `user:developerA@corp.com`。如需查看 `MEMBER` 可以采用的值的完整列表，请参阅[主账号标识符](https://docs.cloud.google.com/iam/docs/principal-identifiers?hl=zh-cn)。
- `CONDITION`：使用 `aiplatform.googleapis.com/sessionUserId` 作为 API 属性的 IAM Condition。如需了解一些可能的条件语句，请参阅以下[示例](../../index.md#examples)。

## 用户 ID 级权限的最佳实践

为会话构建条件时，请遵循以下最佳实践：

1. **使用专用会话 IAM 角色**：会话 IAM Condition 应仅用于适用于会话和会话事件的角色。您可以使用 `aiplatform.googleapis.com/sessionViewer`、`aiplatform.googleapis.com/sessionEditor` 和 `aiplatform.googleapis.com/sessionUser` 等专用角色来防止过度宽松的访问权限。如需了解详情，请参阅[专用会话 IAM 角色](../../index.md#session-roles)部分。
2. **使用肯定条件**：我们建议对 `aiplatform.googleapis.com/sessionUserId` 使用肯定条件（例如检查是否相等或是否存在前缀），以提高准确性。由于不受支持的类型和服务由空用户 ID 表示，因此否定条件（例如检查不相等）可能会无意中匹配大量资源，这可能会过于宽松，并导致意外授予权限。
3. **尽可能缩短条件**：我们建议在 IAM Condition 表达式中使用最短、最简单的逻辑，尤其是在您计划使用大量条件时。IAM 允许政策有大小限制，简化条件可避免达到 IAM 限制。如需了解详情，请参阅[限制](../../index.md#limitations)。例如，您可以通过组合复合语句 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == 'sessionA' || api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == sessionB'` 来简化对两个不同用户 ID 的检查，因为它的求值结果与较短的语句 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') in ['sessionA', 'sessionB']` 相同。

## 专用会话 IAM 角色

使用 IAM Condition 时，请务必防止过于宽松的 IAM 政策。下表列出了在为会话 API 授予条件 IAM 角色时可以使用的专用角色：

| 角色名称 | 说明 | 包含的权限 |
| --- | --- | --- |
| `roles/aiplatform.sessionViewer` | 授予对会话和列出事件的只读权限。 | - `aiplatform.googleapis.com/sessions.get` - `aiplatform.googleapis.com/sessions.list` - `aiplatform.googleapis.com/sessionEvents.list` |
| `roles/aiplatform.sessionEditor` | 授予对会话和附加事件的写入权限。 | - `aiplatform.googleapis.com/sessions.create` - `aiplatform.googleapis.com/sessions.update` - `aiplatform.googleapis.com/sessions.delete` - `aiplatform.googleapis.com/sessionEvents.append` |
| `roles/aiplatform.sessionUser` | 授予对会话和事件的完整访问权限，包括所有查看者和编辑者权限。 | 包含 `sessionEditor` 和 `sessionViewer` 的所有权限。 |

## 将 IAM Conditions 与会话搭配使用

本部分介绍了将 IAM Conditions 与会话搭配使用的以下示例：

1. [向用户 ID 完全匹配的会话授予读取权限。](../../index.md#example-1)
2. [向用户 ID 中包含特定前缀的会话授予写入权限。](../../index.md#example-2)
3. [授予对包含两个用户 ID 之一的会话的完整访问权限。](../../index.md#example-3)

### 向用户 ID 完全匹配的会话授予读取权限

以下条件仅向个人 `userA@gmail.com` 授予对具有确切用户 ID `userA` 的会话的查看权限。

这意味着，只要用户 ID 正好是 `userA`，该用户就能够获取会话并列出会话事件。用户无权访问具有用户 ID（例如 `userB`）的会话。

```transact-sql
{
  "members": ["user:userA@gmail.com"],
  "role": "roles/aiplatform.sessionViewer",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == 'userA'"
  }
}
```

### 向用户 ID 中包含特定前缀的会话授予写入权限

以下条件向个人 `developerA@corp.com` 授予对包含以 `user` 开头的用户 ID 的任何会话的编辑权限。您可以使用 `startsWith` 进行前缀检查，使用 `endsWith` 进行后缀检查。

这意味着，开发者能够创建、更新和删除会话，以及附加事件，并使用 `userA` 或 `user1234` 等用户 ID。

```transact-sql
{
  "members": ["user:developerA@corp.com"],
  "role": "roles/aiplatform.sessionEditor",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '').startsWith('user')"
  }
}
```

### 授予对包含两个用户 ID 之一的会话的完整访问权限

以下条件向群组 `group:engineering@corp.com` 用户（查看者和编辑者）授予对仅具有用户 ID `userA` 或 `user123` 的会话的访问权限。

```transact-sql
{
  "members": ["group:engineering@corp.com"],
  "role": "roles/aiplatform.sessionUser",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') in ['userA', 'user123']"
  }
}
```

## 限制

1. **主账号限制**：IAM 政策最多只能包含 1,500 个唯一主账号。您可以使用 Google 群组来管理此限制。如需了解详情，请参阅[针对所有主账号的限制](https://cloud.google.com/iam/docs/allow-policies?hl=zh-cn#principal-limits)。
2. **`ListSessions` API 支持**：ListSessions API 不支持 IAM 条件。如需授予 ListSessions 权限，您必须向主账号授予无条件角色，例如 `aiplatform.googleapis.com/sessionViewer`、`aiplatform.googleapis.com/sessionUser` 或相关的无条件 Gemini Enterprise Agent Platform 角色。
