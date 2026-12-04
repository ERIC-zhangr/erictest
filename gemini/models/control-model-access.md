---
title: "控制对 Model Garden 模型的访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access?hl=zh-cn
---

Model Garden 的组织政策可让您集中控制用户可以访问的模型以及他们可以执行的操作。默认情况下，任何有权使用 Gemini Enterprise Agent Platform 的用户都可以使用 Model Garden 来发现、自定义和部署各种 Google 和第三方模型。

例如，如果您有一组可在生产环境中使用的已获批准的 Google 模型和第三方模型，则设置 Model Garden 政策可能会很有用。您可以在组织、文件夹或项目级层定义政策，以便用户只能访问已获批准的模型。政策适用于所有主账号。组织政策不是针对每个用户的政策。如需了解详情，请参阅[组织政策服务简介](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview?hl=zh-cn)。

## 政策评估

在评估时，系统会审核对特定资源有影响的所有政策，并且仅合并适用的政策，然后进行评估。任何显式拒绝值都优先于任何显式允许值。

例如，假设您有一项文件夹政策拒绝了特定模型，而有一项项目政策允许了同一模型。假设这些政策已合并，则在项目级层，对模型的访问权限会被拒绝，因为文件夹级层的显式拒绝政策优先。但是，如果您将项目政策设置为覆盖所有父级政策，则可以在项目级层访问该模型。

如需了解详情，请参阅 Resource Manager 文档中的[了解层次结构评估](https://docs.cloud.google.com/resource-manager/docs/organization-policy/understanding-hierarchy?hl=zh-cn)。

## 注意事项

- Model Garden 组织政策仅适用于 Model Garden 中的模型。例如，此政策不适用于在 Gemini Enterprise Agent Platform Model Registry 中注册的模型。
- 组织政策不能超过 500 个允许和拒绝的值。
- 对于自定义政策，您必须单独指定每个模型。您无法允许或拒绝一组模型。例如，您无法拒绝所有第三方模型，也无法仅对 Google 模型允许执行预测操作。

## 政策详情

设置政策时，您需要定义以下操作之一：

- 允许使用所有模型。
- 拒绝所有模型。
- 设置自定义政策规则，以允许或拒绝特定模型列表。

默认情况下，如果未设置或继承任何政策，则允许所有模型和操作。

对于自定义拒绝政策，您可以明确拒绝列出的模型，并隐式允许所有其他模型。同样，对于自定义允许政策，您可以明确允许列出的模型，并隐式拒绝所有其他模型。

如需在自定义政策和[模型操作](../index.md#actions)中指定模型，请使用以下格式：

```
publishers/PUBLISHER/models/MODEL_NAME:ACTION
```

替换以下内容：

- `PUBLISHER`：拥有政策所适用的模型的发布商的名称。
- `MODEL_NAME`：要允许或拒绝的模型名称。
- `ACTION`：要包含在政策中的[模型操作](../index.md#actions)。

例如，如需针对 Gemini 3.5 Flash 模型定义有关预测的政策规则，请指定 `publishers/google/models/gemini-3.5-flash:predict`。

完全限定的 ID (`publishers/PUBLISHER/models/MODEL_NAME`) 也称为“模型 ID”。如需查找模型的模型 ID，请前往 Model Garden 中的模型卡片。如需查看模型卡片的链接，请参阅[在 Model Garden 中探索 AI 模型](model-garden/explore-models.md)中的模型列表。

> **注意：**某些端点使用专用的发布商模型 ID，该 ID 在 Model Garden 中没有可见的模型卡片。例如，为 Anthropic Claude 模型统计 token 数量时，会使用专用的发布商模型 ID。如果您使用 `vertexai.allowedModels` 限制条件配置许可清单，除了目标 Claude 模型之外，还要将 `publishers/anthropic/models/count-tokens:predict` 添加到允许的值中。如需了解详情，请参阅[统计 Claude 模型的 token 数](partner-models/claude/count-tokens.md)。

### 模型操作

对于每个模型，您可以允许或拒绝以下操作：

- `predict`：指定用户是否可以针对具有托管式 API 的模型（模型即服务）进行在线预测和批量预测。
- `deploy`：对于没有托管式 API 的模型，用于指定用户是否可以在 Google Cloud上部署模型。例如，此操作适用于 Google Cloud 控制台中的一键式部署。
- `tune`：指定用户是否可以对模型进行调优。

#### 为模型操作设置政策

您可以使用 Google Cloud 控制台或 Google Cloud CLI 为 Model Garden 设置政策。限制条件的名称为 `vertexai.allowedModels`。如需详细了解如何设置政策，请参阅 Resource Manager 文档中的以下主题：

- 如需了解 Google Cloud 控制台说明，请参阅[创建和管理组织政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies?hl=zh-cn)。
- 如需了解 gcloud CLI 说明，请参阅[使用限制条件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints?hl=zh-cn)。

### 合作伙伴模型功能

对于合作伙伴模型，您可以控制对以下功能的访问权限：

- `web_search`：指定用户是否可以对合作伙伴模型使用网页搜索。
  对于属于组织的项目，此功能默认处于拒绝状态，必须明确允许。
- `structured_outputs`：指定用户是否可以为合作伙伴模型使用结构化输出。对于属于组织的项目，此功能默认处于拒绝状态，必须明确允许。

#### 为合作伙伴模型功能设置政策

您可以使用 `vertexai.allowedPartnerModelFeatures` 限制条件为合作伙伴模型允许 `web_search` 和 `structured_outputs`。由于合作伙伴模型功能默认处于拒绝状态，因此此限制条件仅支持 `allowedValues`、`allowAll` 和 `denyAll` 规则，不支持 `deniedValues` 列表。如需设置或更新组织政策，您必须具有 Organization Policy Administrator 管理员角色 (`roles/orgpolicy.policyAdmin`)。

当 `vertexai.allowedPartnerModelFeatures` 不允许某项功能时，只有调用该功能的请求会失败并返回 `HTTP 400 FAILED_PRECONDITION` 错误。不调用该功能的标准推理请求不受影响，不属于组织的项目也不受影响。

## 示例政策

以下示例政策采用 YAML 格式，您可以在通过 gcloud CLI 设置政策时使用。

### 拒绝一组模型并允许所有其他模型

以下示例拒绝对一组特定模型执行操作。

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
    values:
      deniedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

将 `ORGANIZATION_ID` 替换为您的 Google Cloud组织的 ID。如需了解详情，请参阅[获取组织资源](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization?hl=zh-cn#acquiring)。

### 允许一组模型并拒绝所有其他模型

以下示例允许对一组特定模型执行操作。

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
    values:
      allowedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

### 为合作伙伴模型启用 `web_search`

如需为合作伙伴模型启用 `web_search` 功能，您可以指定以下内容：

- 特定发布商的所有模型的所有功能，例如：`publishers/anthropic`
- 特定发布商的所有模型的 `web_search` 功能，例如：`publishers/anthropic:web_search`
- 特定模型的所有特征，例如：`publishers/anthropic/models/MODEL_NAME`
- 特定模型的 `web_search` 功能，例如：`publishers/anthropic/models/MODEL_NAME:web_search`

以下示例展示了 `allowedValues` 支持的格式。仅包含您要授予的最低访问权限级别：

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
    values:
      allowedValues:
      # Allow all features of this publisher
      - publishers/anthropic
      # Allow web_search across all models of this publisher
      - publishers/anthropic:web_search
      # Allow all features of this model
      - publishers/anthropic/models/MODEL_NAME
      # Allow web_search for this specific model
      - publishers/anthropic/models/MODEL_NAME:web_search
```

### 为合作伙伴模型启用 `structured_outputs`

如需为合作伙伴模型启用 `structured_outputs` 功能，您可以指定以下内容：

- 特定发布商的所有模型的所有功能，例如：`publishers/anthropic`
- 特定发布商的所有模型的 `structured_outputs` 功能，例如：`publishers/anthropic:structured_outputs`
- 特定模型的所有特征，例如：`publishers/anthropic/models/MODEL_NAME`
- 特定模型的 `structured_outputs` 功能，例如：`publishers/anthropic/models/MODEL_NAME:structured_outputs`

以下示例展示了 `allowedValues` 支持的格式。仅包含您要授予的最低访问权限级别：

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
    values:
      allowedValues:
      # Allow all features of this publisher
      - publishers/anthropic
      # Allow structured_outputs across all models of this publisher
      - publishers/anthropic:structured_outputs
      # Allow all features of this model
      - publishers/anthropic/models/MODEL_NAME
      # Allow structured_outputs for this specific model
      - publishers/anthropic/models/MODEL_NAME:structured_outputs
```

## 后续步骤

        指南

### [使用 Model Garden 中的模型](model-garden/use-models.md)

在 Google Cloud 控制台中使用 Model Garden 中的生成模型。

        指南

### [在 Model Garden 中测试模型功能](model-garden/quickstart.md)

使用 Model Garden 中的演示，快速查看和测试各种模型的功能。
