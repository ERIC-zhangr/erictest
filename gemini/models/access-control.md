---
title: "访问权限控制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control?hl=zh-cn
---

如需使用 Gemini Enterprise Agent Platform 上的生成式 AI 功能，需要为您项目中的主账号（例如用户、群组和[服务账号](../machine-learning/general/access-control.md#service-agents)）授予适当的 IAM 角色。您还可以创建自定义角色，以向主账号授予一组用户定义的权限。本页面介绍要授予的适用 IAM 角色以及每项操作所需的特定权限，以便您可以创建自定义角色。

## 预定义角色

您可以向项目中的用户或群组授予以下预定义角色之一，以授予他们访问 Gemini Enterprise Agent Platform 上的生成式 AI 功能的权限：

- [Agent Platform Administrator (`roles/aiplatform.admin`)](../machine-learning/general/access-control.md#aiplatform.admin)
- [Agent Platform User (`roles/aiplatform.user`)](../machine-learning/general/access-control.md#aiplatform.user)

如需详细了解 Gemini Enterprise Agent Platform IAM 角色，请参阅[使用 IAM 进行 Gemini Enterprise Agent Platform 访问权限控制](../machine-learning/general/access-control.md)。

## 权限

下表将生成式 AI 操作映射到该操作所需的权限。如果您需要精细访问权限控制，可以参考这些映射来创建自定义角色。

| 操作 | 所需权限 |
| --- | --- |
| 发出提示请求 | - `aiplatform.endpoints.predict` |
| 在 Vertex AI Studio 中保存、查看、更新和删除提示 | - `aiplatform.datasets.create` - `aiplatform.datasets.update` - `aiplatform.datasets.delete` - `aiplatform.datasets.list` - `aiplatform.datasets.get` |
| 模型调优 | - `aiplatform.pipelineJobs.*` - `aiplatform.customJobs.*` - `aiplatform.datasets.export` - `aiplatform.datasets.get` - `aiplatform.models.upload` - `aiplatform.models.get` - `aiplatform.endpoints.create` - `aiplatform.endpoints.get` - `aiplatform.endpoints.deploy` - `aiplatform.metadataStores.get` - `storage.objects.create` - `storage.objects.update` - `storage.objects.get` - `storage.objects.list` |

如需详细了解 Gemini Enterprise Agent Platform IAM 权限，请参阅 [IAM 权限](../machine-learning/general/iam-permissions.md)。

## 后续步骤

        指南

### [启用数据访问审核日志](enable-audit-logs.md)

在 Agent Platform 中启用数据访问审核日志，以便监控模型端点使用情况。

        指南

### [使用 IAM 控制访问权限](../machine-learning/general/access-control.md)

了解如何使用 Identity and Access Management (IAM) 管理对 Agent Platform 资源的访问权限。

        窗口概览

### [调优简介](start/get-started-with-gemini-3.md)

了解如何通过提供包含一组特定下游任务示例的训练数据集来调优模型。

        窗口概览

### [Responsible AI](responsible-ai.md)

了解生成式 AI 的一些局限性以及使用生成式 AI 的推荐做法。
