---
title: "Claude 网络验证计划"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

Anthropic 对前沿 Claude 模型应用实时网络安全防护措施，以防止在恶意网络操作中滥用。Anthropic 的[网络验证计划](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet) (CVP) 是一个信任框架，可让经过验证的组织使用 Claude 模型执行合法的防御性网络安全任务，并解除默认的两用限制。

本文档介绍了 CVP 在 Gemini Enterprise Agent Platform 上的运作方式、支持的模型，以及如何为项目注册和配置模型。

## 网络安全防护措施的运作方式

Anthropic 的实时评估分类器会检查提示和补全内容，以防范与网络安全相关的风险。在 Claude Opus 4.7、Claude Opus 4.8、Claude Sonnet 5 和 Claude Opus 5 上，这些安全措施将活动分为两层：

- **禁止的使用情形**：几乎没有或完全没有合法防御应用的高风险恶意活动，例如勒索软件开发、命令与控制 (C2) 基础设施生成、恶意软件编写或自动化大规模数据渗漏。**所有用户都将永久无法执行被禁止的活动。网络验证计划绝不会解除对禁止活动的限制。**
- **高风险两用**：对授权安全运维至关重要，但也可能被威胁行为者滥用的活动。例如漏洞发现、可利用性分析、概念验证漏洞利用验证、红队演练和对手攻击路径模拟。默认情况下，双重用途活动会被屏蔽，但经过验证的组织可以通过网络验证计划调整这些防护措施。

对于 Claude Opus 5.5、Claude Sonnet 5.5、Claude Mythos 5.1 以及后续推出的新模型，CVP 提供三个访问权限层级，而不是单一访问权限级别：

- 国防访问权限
- 红队访问权限
- 专用访问权限

如需详细了解这些层级和 Anthropic 的使用政策，请参阅 [Claude 上的实时网络安全措施](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet)。

## 支持的模型

Agent Platform 上的网络验证计划支持以下 Anthropic 模型：

- **Claude Opus 4.7 及更高版本、Claude Sonnet 5 及更高版本、Claude Haiku 5.5 及更高版本，以及所有 Claude Mythos 模型**：需要同时启用高级 AI 功能 (`advancedAiEnabled: true`) 以及与 Anthropic 共享数据 (`dataSharingEnabledProvider: ANTHROPIC`)。这包括 Claude Opus 4.7、Claude Opus 4.8 和 Claude Sonnet 5，这些模型之前只需要启用高级 AI 功能。
- **Claude Fable 模型**：CVP 不会减少 Fable 模型的屏蔽次数。每个 CVP 访问权限层级都包含对 Claude Mythos 的访问权限。
- **Claude Haiku 4.5、Claude Sonnet 4.5、Claude Sonnet 4.6、Claude Opus 4.5 和 Claude Opus 4.6**：不在 CVP 涵盖范围内。这些模型不提供“网络验证计划”选项。

## 准备工作

在加入网络验证计划之前，请确保您满足以下前提条件：

- 一个启用了 Agent Platform API 的 Google Cloud 项目。
- 对项目的以下 Identity and Access Management (IAM) 权限：

  - 如需接受《高级 AI 安全附录》，您需要拥有 [Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.admin) (`roles/aiplatform.admin`) 角色具备的 `aiplatform.consents.update` 权限。
  - 如需配置发布商模型设置，您需要：`aiplatform.endpoints.setPublisherModelConfig`，该权限包含在 [Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.admin) (`roles/aiplatform.admin`) 角色中。

- **数据保留理解**：在 CVP 中注册模型会将该模型指定为 Google 的[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)下的“高级 AI”。根据 Anthropic 的安全政策，发送到启用了 CVP 的模型的提示和回答最多会保留 30 天，以便进行滥用行为监控。如需了解详情，请参阅[高级 AI 安全](../../abuse-monitoring.md#advanced_ai_safety)。
- **数据共享理解**：Anthropic 要求为所有加入 CVP 的模型启用数据共享，以便进行滥用行为监控。如需注册模型，您必须同意保留数据，并配置与 Anthropic 的数据共享。如需了解详情，请参阅[记录和共享请求和响应](../../capabilities/request-response-logging.md#enable-data-sharing)。

## 如何注册

在 Agent Platform 上加入网络验证计划的过程分为三个步骤：

1. 在Google Cloud 控制台中[接受《高级 AI 安全附录》](../../../index.md#accept-addendum)。
2. [填写 Anthropic 的网络用例申请表单](../../../index.md#complete-use-case-form)。
3. 在 Google Cloud 控制台中或使用 `setPublisherModelConfig` API，针对每个目标模型和位置[启用高级 AI 以及与 Anthropic 的数据共享](../../../index.md#enable-advanced-ai)。

### 第 1 步：接受《高级 AI 安全附录》

授权管理员必须为每个 Google Cloud 项目接受一次《高级 AI 安全附录》。

如需接受附录，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 **Model Garden**。

   [转到 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 选择符合条件的 Claude 模型。请参阅[支持的模型](../../../index.md#supported-models)。
3. 在模型详情页面上，找到**网络验证计划（可选）**卡片。
4. 点击**注册步骤**，展开注册核对清单。
5. 在**第 1 步：接受《高级 AI 安全附录》**中，查看附录，然后选中确认复选框，确认您有权约束贵组织遵守该附录。
6. 点击**接受**。

> **注意：**必须通过 Google Cloud 控制台中的 Model Garden 接受。此步骤没有可用的 API 方法。

### 第 2 步：填写 Anthropic 的网络用例表单

您安全团队的授权代表必须直接向 Anthropic 提交申请：

1. 登录 Anthropic 的[验证门户](https://portal.anthropic.com/link?account_source=gcp&program=cvp)。
2. 打开**关联的账号**，选择**关联账号**，然后选择 **Google Cloud**。
3. 输入您的项目 ID（而非项目编号）。
4. 运行显示的 `gcloud` 命令，选择**我已授予访问权限**，然后选择**验证**。
5. 打开**计划**，选择**网络验证计划**，然后选择**申请**。
6. 描述您的防御性安全工作流和应用场景（例如，授权渗透测试、漏洞研究或安全运维）。
7. 提交表单。
8. Anthropic 批准您的申请后，请返回验证门户并打开**网络验证计划**页面。
9. 在**关联的账号的访问权限**下，为项目开启已获批准的访问权限级别。

### 第 3 步：在模型上启用高级 AI 和数据共享

接受《高级 AI 安全附录》并获得 Anthropic 的批准后，请在要用于防御性网络安全工作的每个 Claude 模型上配置所需设置。必须按项目、位置、发布商和模型应用配置。

#### 使用 Google Cloud 控制台

1. 在 Google Cloud 控制台中，前往 **Model Garden**，然后选择 Claude 模型。
2. 选择**网络验证计划**。
3. 在**启用高级 AI 模式**下，开启**启用高级 AI 功能**。
4. 在**开启人工审核**下，开启**是否与合作伙伴共享请求-响应日志？**，输入 `Anthropic` 进行确认，然后点击**启用**。
5. 点击**完成 CVP 设置**。
6. 针对要与 CVP 搭配使用的每个模型重复上述步骤。

如果模型的页面未显示**网络验证计划**选项，或者您更喜欢使用 API，请使用下一部分中的 API 调用。对于 Claude Mythos 模型，这些设置已作为使用模型的条件而预先配置。

#### 使用 API

在 `v1beta1` 端点上调用 `setPublisherModelConfig`，以同时启用 `advancedAiEnabled` 以及与 Anthropic (`dataSharingEnabledProvider`) 的数据共享：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:setPublisherModelConfig" \
  -d '{
    "publisherModelConfig": {
      "claudeFeatureConfig": {
        "advancedAiEnabled": true
      },
      "dataSharingEnabledProvider": "ANTHROPIC"
    },
    "updateMask": "claudeFeatureConfig.advancedAiEnabled,dataSharingEnabledProvider"
  }'
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `MODEL_ID`：Claude 模型标识符（例如 `claude-opus-5-5` 或 `claude-sonnet-5`）。

### API 的重要注意事项

- **使用 `v1beta1`**：`v1beta1` API 接口支持 `setPublisherModelConfig` 方法。
- **始终包含 `updateMask`**：`updateMask` 字段至关重要。如果您省略 `updateMask`，则调用会替换整个 `PublisherModelConfig` 对象，这会无意中清除其他设置，例如 `loggingConfig` 或 `dataSharingEnabledProvider`。
- **长时间运行的操作**：此方法会返回 `google.longrunning.Operation`。轮询操作，直到返回 `done: true`。
- **配置范围**：发布商模型配置按项目、位置、发布商和模型进行限定。如果您在多个区域中使用模型，请配置每个端点。本页面上的示例配置了全球端点。对于其他位置，请同时更改网址的主机名和 `locations/` 段。对于多区域端点（`us` 或 `eu`），请使用 `aiplatform.LOCATION.rep.googleapis.com`。对于区域端点（例如 `us-east5`），请使用 `LOCATION-aiplatform.googleapis.com`。

### 验证模型配置

如需验证是否已为特定模型启用这两项设置，请调用 `fetchPublisherModelConfig` 方法：

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:fetchPublisherModelConfig"
```

如果这两项设置均已启用，则响应如下：

```json
{
  "claudeFeatureConfig": {
    "advancedAiEnabled": true
  },
  "dataSharingEnabledProvider": "ANTHROPIC"
}
```

## 问题排查

本部分介绍了如何解决您在注册或使用网络验证计划时可能会遇到的常见问题。

### 网络安全任务的请求仍被屏蔽

如果您调用的项目、模型和位置未启用高级 AI 或数据共享，请求仍会成功，但会应用 Anthropic 的默认网络安全防护措施。

如果您的提示继续触发安全防护拒绝：

1. **确认活动类别**：验证任务是否为合法的两用任务，而非禁止的用例。禁止的活动（例如勒索软件代码编写或恶意软件开发）将对所有用户永久屏蔽，并且无法在 CVP 下解除屏蔽。
2. **验证 Anthropic 审批**：确认 Anthropic 已针对贵组织的 CVP 申请发送审批确认电子邮件，并且在验证门户中的**关联账号的访问权限**下，已为项目开启已获批的访问权限级别。
3. **检查项目是否一致**：确保推理请求来自您在 Anthropic 申请中提交且已接受附录的同一 Google Cloud 项目 ID。
4. **确认模型级配置**：对您要调用的确切模型 ID 和区域调用 `fetchPublisherModelConfig`，以确认 `advancedAiEnabled: true` 和 `dataSharingEnabledProvider: ANTHROPIC` 均已设置。模型配置的作用域为每个模型、每个位置和每个项目。
5. **提交误报申诉**：如果您认为合法的防御性提示被错误地屏蔽，请使用 [Anthropic 的网络屏蔽报告和申诉表单](https://claude.com/form/cyber-block-false-positive-report-cvp-rejection-appeal)提交申诉。

### 接受附录时权限遭拒

如果您在 Model Garden 中尝试接受附录时收到权限错误，请确保您的账号具有 `aiplatform.consents.update` 权限。请与您的项目管理员联系，让对方为您分配 Agent Platform Administrator 角色 (`roles/aiplatform.admin`)。

### API 响应中缺少字段

如果调用 `fetchPublisherModelConfig` 返回空对象 (`{}`)，则表示未对该模型应用任何自定义发布商模型设置。使用适当的 `updateMask` 重新运行 `setPublisherModelConfig`。

## 后续步骤

- 了解 [Agent Platform 中 Claude 的安全分类器](safety.md)。
- 查看 [Agent Platform 中的滥用行为监控](../../abuse-monitoring.md)。
- 了解 [Responsible AI 实践](../../responsible-ai.md)。
