---
title: "向用户授予对开放模型的访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models?hl=zh-cn
---

为了让您能够启用开放模型并发出提示请求， Google Cloud管理员必需[设置所需的权限](../../index.md#set-permissions)并[验证组织政策是否允许使用所需的 API](../../index.md#set-organization-policy)。

## 设置使用开放模型所需的权限

使用开放模型需要具有以下角色和权限：

- 您必须具有 Consumer Procurement Entitlement Manager Identity and Access Management (IAM) 角色。任何被授予此角色的用户都可以在 Model Garden 中启用开放模型。
- 您必须拥有 `aiplatform.endpoints.predict` 权限。此权限包含在 Agent Platform User IAM 角色中。如需了解详情，请参阅 [Agent Platform User](../../machine-learning/general/access-control.md#aiplatform.user) 和[访问权限控制](../access-control.md#permissions)。

### 控制台

1. 如需向用户授予 Consumer Procurement Entitlement Manager IAM 角色，请转到 **IAM** 页面。

   [进入 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?hl=zh-cn)
2. 在**主账号**列中，找到要为其启用开放模型访问权限的用户[主账号](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn#concepts_related_identity)，然后在对应的行中点击 edit　**修改主账号**。
3. 在**修改权限**窗格中，点击　add　**添加其他角色**。
4. 在**选择角色**中，选择 **Consumer Procurement Entitlement Manager**。
5. 在**修改权限**窗格中，点击　add　**添加其他角色**。
6. 在**选择角色**中，选择 **Agent Platform User**。
7. 点击**保存**。

### gcloud

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)
2. 授予在 Model Garden 中启用开放模型所需的 Consumer Procurement Entitlement Manager 角色

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager
   ```
3. 授予包含发出提示请求所需的 `aiplatform.endpoints.predict` 权限的 Agent Platform User 角色：

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/aiplatform.user
   ```

   将 `PRINCIPAL` 替换为主账号的标识符。标识符的格式为 `user|group|serviceAccount:email` 或 `domain:domain`，例如 `user:cloudysanfrancisco@gmail.com`、`group:admins@example.com`、`serviceAccount:test123@example.domain.com` 或 `domain:example.domain.com`。

   输出是一个政策绑定列表，其中包含以下内容：

   ```
   -   members:
     -   user:PRINCIPAL
     role: roles/roles/consumerprocurement.entitlementManager
   ```

   如需了解详情，请参阅[授予单个角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#grant-single-role)和　[`gcloud projects add-iam-policy-binding`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding?hl=zh-cn)。

## 设置组织政策以访问开放模型

如需启用开放模型，您的组织政策必须允许以下 API：Cloud Commerce Consumer Procurement API - `cloudcommerceconsumerprocurement.googleapis.com`

如果您的组织将组织政策设置为[限制服务的使用](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources?hl=zh-cn)，则组织管理员必须通过[设置组织政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources?hl=zh-cn#setting_the_organization_policy)来验证是否允许 `cloudcommerceconsumerprocurement.googleapis.com`。

此外，如果您的组织政策对 Model Garden 中模型的使用进行了限制，则该政策必须允许访问开放模型。如需了解详情，请参阅[控制模型访问权限](../control-model-access.md)。

## 后续步骤

- 了解如何[针对开放模型调用 MaaS API](call-open-model-apis.md)。
