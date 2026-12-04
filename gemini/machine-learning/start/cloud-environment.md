---
title: "设置项目和开发环境"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning//start/cloud-environment?hl=zh-cn
---

为了帮助您开始使用 Gemini Enterprise Agent Platform，本页面将指导您如何创建 Google Cloud 项目并启用 Agent Platform API。如果您没有执行这些任务的权限，请[让管理员](../../index.md#ask_admin)为您设置项目并启用 Gemini Enterprise Agent Platform。本页面还介绍了如何在本地开发环境中设置 Google Cloud CLI。

## 设置项目

请按照以下步骤设置项目：

> **注意**：如果您是为团队设置项目的管理员，请参阅[为团队设置项目](../general/set-up-project.md)。

## 设置身份验证

## 让管理员为您设置 Gemini Enterprise Agent Platform 项目

本部分介绍了管理员如何授予使用 Gemini Enterprise Agent Platform 所需的角色。

1. 确定一个有意义的项目名称和项目 ID，以便识别您的项目。
   如果您属于某个组织或计划创建多个项目，请考虑需遵循或可以遵循哪些命名惯例和[文件夹](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy?hl=zh-cn#folders)层次结构，以使项目组织清晰。
2. 所需的角色：

  1. 大多数 Gemini Enterprise Agent Platform 功能的访问权限由 [Agent Platform User](../general/access-control.md#aiplatform.user) (`roles/aiplatform.user`) IAM 角色授予，并且应足以满足大多数 Gemini Enterprise Agent Platform 用户的需求。如需完全控制 Gemini Enterprise Agent Platform 资源，您可以申请 [Agent Platform Administrator](../general/access-control.md#aiplatform.admin) (`roles/aiplatform.admin`) 角色。如需了解这些角色与其他 Gemini Enterprise Agent Platform 角色之间的区别，请参阅[使用 IAM 进行 Gemini Enterprise Agent Platform 访问权限控制](../general/access-control.md)。
  2. 如果您还打算在 Google Cloud中使用 [Gemini Enterprise Agent Platform Workbench 实例](../../notebooks/workbench/introduction.md)，请让管理员为您授予项目的 [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.admin) (`roles/notebooks.admin`) IAM 角色，以及项目或 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)的 [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountUser) `(roles/iam.serviceAccountUser)` IAM 角色。
  3. 此外，如需启用必要的 API，您需要 [Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageAdmin) `(roles/serviceusage.serviceUsageAdmin)` IAM 角色，或者您的管理员需要按照前几个步骤为您启用 API。

3. 让您的管理员为您启用 Agent Platform API。
   如果您已获得 [Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageAdmin) `(roles/serviceusage.serviceUsageAdmin)` IAM 角色，则将能够自行执行此操作。

> **注意**：Agent Platform 中的某些任务要求您使用 Agent Platform 之外的其他Google Cloud 产品。例如，在大多数情况下，您必须在创建自定义训练流水线时使用 Cloud Storage 和 Artifact Registry。您可能需要执行额外的设置任务才能使用其他 Google Cloud 产品。

## 后续步骤

- 阅读 [Agent Platform 概览](../../machine-learning.md)。
- 浏览其中一个 [Agent Platform 使用教程](../tutorials.md)。
- 了解如何[使用 Agent Platform SDK for Python](../python-sdk/use-python-sdk.md)，它提供了与 Agent Platform 进行交互的另一种方法。
