---
title: "Gemini Enterprise Agent Platform 和零数据保留政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention?hl=zh-cn
---

Google 是业界首家发布 [AI/机器学习隐私权承诺](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-unveils-ai-and-ml-privacy-commitment?hl=zh-cn)的公司，该承诺概述了客户应拥有最高级别安全性并能够控制其在云中存储的数据的这一信念。该承诺会延伸到 Google Cloud的生成式 AI 产品。Google 通过健全的数据治理实践（包括审核 Google Cloud 在其产品开发中使用的数据），确保 Google 团队遵循这些承诺。如需详细了解 Google 如何处理数据，另请参阅 Google 的[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn) (CDPA)。

## 训练限制

如[服务专用条款的服务条款部分](https://cloud.google.com/terms/service-terms?hl=zh-cn)中的“训练限制”中所述，未经您事先许可或指示，Google 不会使用您的数据来训练或微调任何 AI/机器学习模型。这适用于 Gemini Enterprise Agent Platform 上的所有托管式模型，包括正式版模型和非正式版模型。

## 客户数据保留和实现零数据保留

在以下情形和条件下，客户数据会在 Gemini Enterprise Agent Platform 中保留一段时间，以供模型即服务 (MaaS) 使用。若要实现零数据保留，客户必须在以下各个方面采取特定措施：

- **针对 Google 模型的滥用监控进行提示日志记录**：如 [Google Cloud Platform 服务条款](https://cloud.google.com/terms?hl=zh-cn)第 4.3 节“生成式 AI 安全和滥用”中所述，Google 可能会记录提示，以检测潜在的滥用行为以及违反其[使用限制政策](https://cloud.google.com/terms/aup?hl=zh-cn)和[使用限制政策](https://policies.google.com/terms/generative-ai/use-policy?hl=zh-cn)的行为，作为向客户提供生成式 AI 服务的一部分。只有使用 Google Cloud 受 [Google Cloud Platform 服务条款](https://cloud.google.com/terms?hl=zh-cn)约束的客户才需要记录提示以监控滥用行为。
- **高级 AI 模型的滥用监控提示和回答日志记录**：某些模型或功能可能还需要额外的提示和回答日志记录，以防止滥用，如[高级 AI 安全附录](http://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)中所述。使用某些高级 AI 功能时，可能无法实现零数据保留。如需澄清，请与您的客户支持团队联系。如需了解详情，请参阅[监控滥用行为](../models/abuse-monitoring.md)。
  对于 Anthropic 的 Claude 模型，请参阅 [Anthropic 的 Claude 模型](../index.md#anthropic-claude-models)。
- **依托 Google 搜索进行接地**：如[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 20 条“生成式 AI 服务：依托 Google 搜索进行接地”中所述，Google 会收集并存储日志，其中包含以下客户数据：从最终用户提示中派生的查询，以及客户可能随提示提供的、与任何客户或其最终用户无关的上下文信息，存储时间最长为三 (3) 天。这些存储的信息可能用于调试支持依托 Google 搜索进行接地的系统。如果您使用“依托 Google 搜索进行接地”，则无法禁止存储此信息。 如果您要求零数据保留，建议使用[企业版 Web Grounding](../models/grounding/web-grounding-enterprise.md)。
- **依托 Google 地图进行接地**：如[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 20 条“生成式 AI 服务：依托 Google 地图进行接地”中所述，Google 会将客户可能提供的提示和上下文信息以及生成的输出存储三十 (30) 天，以便创建接地结果，并且这些存储的信息只能用于支持依托 Google 地图进行接地的系统的可靠性工程，例如在出现服务问题时进行调试。如果您使用 Grounding with Google 地图，则无法停用此信息的存储功能。
- **请求-响应日志记录**：此功能默认处于停用状态。您可以使用配置设置，按模型、按项目启用此功能。启用此日志记录后，对指定模型的某些请求和响应会写入指定的 BigQuery 表。如需实现零数据保留，请勿启用此功能。如需详细了解此功能（包括如何启用或停用此功能，或读取当前配置设置），请参阅[记录请求和响应](../models/capabilities/request-response-logging.md)。
- **Interactions API**：将 [Interactions API](../reference/models/interactions-api.md) 与 `store = true` 搭配使用时，Google 会存储用户数据（例如提示、回答和对话状态），以便实现多轮对话和后续检索。如果您未指定 `store` 的值，则所有模型的默认值均为 `true`。如需实现零数据保留，请在 API 请求中明确设置 `store = false`。

这适用于 Gemini Enterprise Agent Platform 上的所有托管式模型，包括 GA 模型和正式发布前(的)模型。

## 代理产品

若要实现代理产品的零数据保留，客户必须遵守以下条件和每个产品的保留时间表：

- **CodeMender 会话数据** - 为了能够恢复长时间运行的“查找并修复”扫描任务，[CodeMender](../agents/codemender.md) 会将会话状态存储在 Spanner 中。在扫描过程中，会话数据（包括目标源代码片段、差异、配置和分析检查点）会以加密形式存储，最长可存储 7 天（自会话创建之日起）。当会话达到终止状态时，源代码和相关内容会在几秒钟内清除；剩余的会话记录会在 7 天 TTL 时自动删除。
  客户可以在 TTL 到期之前删除会话（移除所有关联的数据）。
- **Deep Research 智能体对话数据** - Google 会通过 Interactions API 将提示和对话数据（包括搜索结果和生成的图片）存储七 (7) 天。此会话数据在静态时会加密，并在 7 天 TTL 结束时自动删除。客户可以在 TTL 到期之前删除会话（移除所有关联的数据）。使用 Deep Research 智能体时，无法停用此功能。
- **Agent Platform 沙盒快照**：如果您使用 Snapshot API 来持久保存沙盒状态，则这些快照仅在沙盒 TTL 期间存储。如需实现零数据保留，请勿使用 Sandbox API。

## Google 模型

若要实现 Google 训练模型的零数据保留，客户必须在以下各个方面采取额外的特定措施：

### Gemini Live API 的会话恢复

Gemini Live API 的会话恢复功能默认处于停用状态。用户每次调用 API 时都必须通过在 API 请求中指定相应字段来启用该功能，并且系统会对缓存的数据强制执行项目级隐私设置。启用“会话恢复”后，用户可以通过存储最多 24 小时的缓存数据（包括文本、视频和音频提示数据以及模型输出），在 24 小时内重新连接到上一个会话。如需实现零数据保留，请勿启用此功能。如需详细了解此功能（包括如何启用此功能），请参阅 [Gemini Live API](../models/live-api.md#session-resumption)。

### 隐式数据缓存

默认情况下，Google 已发布的 Gemini 模型会缓存客户数据，以缩短延迟时间并加快回答速度。隐式缓存使用两个存储层级：

- **内存缓存**：默认情况下，为受支持的 Gemini 模型启用。
- **持久缓存**：默认情况下，为支持的 Gemini 模型启用。如需查看支持的模型列表，请参阅[上下文缓存概览](../models/context-cache/context-cache-overview.md#durable-caching-supported-models)。

#### 内存中数据缓存

隐式缓存会将客户数据（输入、输出和派生数据）存储在内存中。内存缓存的数据具有以下属性：

- 它仅存储在内存中，不存储在静态存储中。
- 它仅限于您的项目，绝不会提供给其他项目。
- 系统会在写入后 24 小时内将其删除。
- 它会在处理请求的区域进行处理。
- 它仅用于更快地处理您的请求，绝不会用于训练或微调模型。

#### 持久性数据缓存

在支持持久缓存的模型上，当内存缓存容量耗尽时，Google 会将派生缓存数据（根据您的输入计算出的键值对表示形式）存储在 Agent Platform 服务环境中的持久性存储空间内。持久缓存数据具有以下属性：

- 它会以静态方式存储，并使用 Google 默认加密技术进行加密。
- 它仅限于您的项目，绝不会提供给其他项目。
- 它会在写入后 24 小时内删除，并且通常会更快被逐出。
- 当您使用区域或多区域端点时，数据会保留在所选位置，并遵守其数据驻留要求。使用全球端点时，请求及其缓存的数据可以从任何区域传送。
- 它仅用于更快地处理您的请求，绝不会用于训练或微调模型。

持久缓存不支持客户管理的加密密钥 (CMEK)。

#### 控制数据缓存

如果贵组织的政策不允许存储静态客户数据，您可以[按项目停用持久缓存](../index.md#enabling-disabling-caching)并维护内存缓存。或者，您也可以完全停用缓存。如需在整个组织（而非项目级）停用持久缓存，请与您的客户支持团队联系。

#### 启用和停用数据缓存

您可以使用以下 curl 命令来获取缓存状态、停用缓存、重新启用缓存，或关闭和开启持久缓存。停用缓存会同时停用内存缓存和持久缓存。停用或重新启用缓存时，更改将应用于所有 Google Cloud 区域。如需详细了解如何使用 Identity and Access Management 授予启用或停用缓存所需的权限，请参阅[使用 IAM 进行 Gemini Enterprise Agent Platform 访问权限控制](../machine-learning/general/access-control.md)。展开以下部分，了解如何获取当前缓存设置、停用缓存、启用缓存以及关闭和开启持久缓存。

#### 获取当前缓存设置

运行以下命令，检查是否为项目启用了内存缓存和持久缓存。如需运行此命令，用户必须获得以下角色之一：`roles/aiplatform.viewer`、`roles/aiplatform.user` 或 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
$ gcloud config set project PROJECT_ID

# GetCacheConfig
$ curl -X GET \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig

# Response if durable caching and in-memory caching are enabled (default).
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "DURABLE"
  }
}

# Response if durable caching is turned off and in-memory caching is enabled.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "EPHEMERAL"
  }
}

# Response if all caching is turned off.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "disableCache": true
}

```

#### 关闭缓存

运行以下 curl 命令，为Google Cloud 项目关闭所有缓存。这会同时停用内存缓存和持久缓存，并且不会保留任何缓存数据。如需运行此命令，用户必须获得 Agent Platform 管理员角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
$ gcloud config set project PROJECT_ID

# Turn off all caching.
$ curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": true
    }'

# A successful response confirms that caching is turned off for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}

```

如需保留内存缓存并仅关闭持久性缓存，请参阅**关闭持久性缓存**。

#### 启用缓存

如果您为 Google Cloud 项目停用了缓存，并希望重新启用，请运行以下 curl 命令。如需运行此命令，用户必须获得 Agent Platform 管理员角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
LOCATION_ID="us-central1"
# Setup project_id
$ gcloud config set project PROJECT_ID

# Setup project_id.
$ gcloud config set project ${PROJECT_ID}

# Opt in to caching.
$ curl -X PATCH     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" -H "Content-Type: application/json" https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig -d '{
  "name": "projects/PROJECT_ID/cacheConfig",
  "disableCache": false
}'

# A successful response confirms that caching is turned on for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_NUMBER}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}

```

#### 关闭持久缓存

运行以下 curl 命令，为 Google Cloud 项目关闭持久缓存并保留内存缓存。如需运行此命令，用户必须获得 Agent Platform Administrator 管理员角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
gcloud config set project PROJECT_ID

# Turn off durable caching.
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": false,
      "retentionConfig": {
        "retentionType": "EPHEMERAL"
      }
    }'

# A successful response confirms that durable caching is turned off and in-memory caching stays on.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}

```

#### 开启持久缓存

如果您为 Google Cloud 项目关闭了持久缓存，并希望重新开启，请运行以下 curl 命令。如需运行此命令，用户必须获得 Agent Platform Administrator 管理员角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
gcloud config set project PROJECT_ID

# Turn on durable caching.
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": false,
      "retentionConfig": {
        "retentionType": "DURABLE"
      }
    }'

# A successful response confirms that durable caching is turned on for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}

```

## 合作伙伴模型

零数据保留 (ZDR) 默认设置和注册选项因 Agent Platform 上的合作伙伴模型而异。

每个合作伙伴模型提供商都可以自行定义零数据保留的范围、资格要求以及请求和审批流程。本文档中针对 Google 模型描述的做法并未定义合作伙伴模型的零数据保留。一个提供商的模型获得零数据保留批准后，该批准不适用于同一Google Cloud 项目中的其他模型。

### Anthropic 的 Claude 模型

对于 Agent Platform 上的 Anthropic Claude 模型，Anthropic 定义了[零数据保留 (ZDR) 和计划资格条件](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)。Google 未为这些模型定义 ZDR。

默认情况下，未启用 Anthropic 的网络验证计划 (CVP) 的 Google 托管式 Claude Opus、Claude Sonnet 和 Claude Haiku 模型不受 30 天滥用监控日志记录的约束，并且不需要注册 ZDR。不过，Claude Fable 模型、Claude Mythos 模型以及任何启用了 CVP 的 Claude 模型均被指定为[《高级 AI 安全附录》](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)中的高级 AI。因此， Google Cloud 默认会记录这些模型的提示和回答。这些数据最多会保留 30 天，以便进行安全和滥用行为监控。

如需停用默认安全日志记录并为 Claude Fable 模型、Claude Mythos 模型或启用 CVP 的模型获取 ZDR，您必须明确将Google Cloud 项目注册到 Anthropic 的[企业前沿安全保障 (EFS)](../models/partner-models/claude/enterprise-frontier-safeguards.md) 计划。此 ZDR 覆盖范围在 Google Cloud 项目级层配置，仅适用于已注册 Google Cloud 项目中的受覆盖 Claude 模型。此 ZDR 覆盖范围不涵盖同一项目中的其他模型。现有的直接 Anthropic API ZDR 批准不适用于 Agent Platform。

在您的 Google Cloud 项目获得 EFS ZDR 批准并激活后， Google Cloud不会对该项目中涵盖的 Claude 模型（包括 CVP 使用情况）应用 30 天滥用监控日志记录。 Google Cloud 会继续记录运营和结算元数据，例如词元计数和延迟时间遥测。

| Claude 模型和用量 | 默认提示和回答保留 | 如何获取 ZDR | 详细信息 |
| --- | --- | --- | --- |
| **Claude Opus、Claude Sonnet 和 Claude Haiku**（由 Google 管理，不含 CVP） | **无**（不进行 30 天滥用行为监控日志记录） | 无需注册。 | [可用的 Claude 模型](../models/partner-models/claude.md#available-claude-models) |
| **Claude Opus、Claude Sonnet 和 Claude Haiku**（由 Google 管理，已启用 CVP） | **最长 30 天**（滥用行为监控） | 在 [EFS](../models/partner-models/claude/enterprise-frontier-safeguards.md) 中注册您的项目。 | [Claude 网络验证计划](../models/partner-models/claude/cyber-verification-program.md) |
| **Claude Fable 和 Claude Mythos**（由 Google 管理，所有版本） | **最长 30 天**（滥用行为监控） | 在 [EFS](../models/partner-models/claude/enterprise-frontier-safeguards.md) 中注册您的项目。 | [非 Google 高级 AI 模型](../models/abuse-monitoring.md#advanced-ai-safety)和 [Anthropic 数据保留](../models/abuse-monitoring.md#data_retention) |
| **Google Cloud 上的 Claude 模型（由 Anthropic 管理）** (`claude.googleapis.com`) | **由 Anthropic 管理** | 请与您的 Anthropic 客户代表联系。 | [在 Google Cloud 上使用 Claude 模型（由 Anthropic 管理）](../models/partner-models/claude/anthropic-managed.md) |

#### 请求和验证 ZDR

如需在 Agent Platform 上请求和验证 Claude Fable 模型、Claude Mythos 模型或 CVP 的 ZDR，请按照以下步骤操作：

1. 请与您的 Google Cloud 客户支持团队联系，并提供调用 Claude 的 Google Cloud 项目编号，或提交 Anthropic 的[企业前沿安全保障表单](https://claude.com/form/enterprise-frontier-safeguards)。

   如需了解完整的注册和可选的客户管理存储空间设置步骤，请参阅[适用于 Claude 的 Enterprise Frontier Safeguards](../models/partner-models/claude/enterprise-frontier-safeguards.md#get-started)。
2. 在客户支持团队确认您的项目已注册 EFS 后，请在 Google Cloud 控制台中打开 Model Garden，然后前往注册涵盖的 Claude 模型的模型页面。

   在模型卡片上查看**已启用零数据保留**确认横幅。在活跃的 EFS ZDR 项目中，无需接受《高级 AI 安全附录》和合作伙伴数据共享 (`dataSharingEnabledProvider`)。

#### 停用会保留数据的 Claude 功能

如果您使用 Claude 的可选功能，这些功能可能会缓存或保留数据。如需限制 Google Cloud 项目中的数据保留，请使用以下控件：

- **提示缓存**：Claude 提示缓存是按请求选择启用的，没有隐式缓存。如需阻止 Google Cloud 项目中的任何请求选择启用，请联系[Google Cloud 客户服务](https://console.cloud.google.com/support/createcase/v2?hl=zh-cn)并提供项目编号，为该项目停用 Claude 提示缓存。为项目停用缓存后，系统会拒绝包含提示缓存的请求。请参阅[提示缓存](../models/partner-models/claude/prompt-caching.md)。
- **网页搜索**：网页搜索会将查询发送到 Google Cloud外部的第三方搜索服务提供商。如需让网页搜索保持停用状态，请参阅[控制对网页搜索的访问权限](../models/partner-models/claude/web-search.md#control-access)。
  如需了解 Anthropic 针对网页搜索的数据保留政策，请参阅 Anthropic 的[网页搜索工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)文档； Google Cloud 未针对网页搜索定义或提供 ZDR。
- **批量预测**：批量作业会根据您自己的保留政策，从 Cloud Storage 存储桶或 BigQuery 表中读取输出并将其写入其中。如果您要求不存储提示和输出，请避免使用批量预测。请参阅 [Claude 的批量预测](../models/partner-models/claude/batch.md)。

如需禁止访问高级 AI 模型，或阻止用户接受《高级 AI 安全附录》并启用 CVP，请参阅[管理《高级 AI 安全附录》](../models/abuse-monitoring.md#govern_the_advanced_ai_safety_addendum)和[控制对 Model Garden 模型的访问权限](../models/control-model-access.md)。

### OpenAI 旗舰模型

对于 OpenAI 旗舰模型，OpenAI 定义了零数据保留 (ZDR)。Google 未为这些模型定义 ZDR。如需了解 OpenAI 对 ZDR 的定义以及 ZDR 的运作方式，请参阅以下 OpenAI 文档：

- [OpenAI 平台中的数据控制功能](https://developers.openai.com/api/docs/guides/your-data#zero-data-retention)
- [Google Cloud上的 OpenAI](https://developers.openai.com/api/docs/guides/google-cloud#data-retention)

ZDR 适用于 OpenAI 旗舰模型，但默认处于停用状态，需要按项目获得批准。ZDR 仅适用于获批 Google Cloud 项目中的 OpenAI 旗舰模型，不适用于您在同一项目中使用的其他模型。根据[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)，OpenAI GPT Astra、Sol、Terra 和 Luna 系列的旗舰模型被指定为高级 AI。如需详细了解这些模型的安全和滥用监控，请参阅[非 Google 高级 AI 模型](../models/abuse-monitoring.md#advanced-ai-safety)。

Agent Platform 上 OpenAI 旗舰模型的 ZDR 是在 Google Cloud 项目级层配置的。直接 OpenAI API 的现有 ZDR 批准不适用于 Agent Platform，并且在 Responses API 请求中设置 `store: false` 不会在 Agent Platform 上启用 ZDR。默认情况下，使用高级 AI 模型时， Google Cloud会将提示、文件输入和回答在 Google 拥有的存储空间中记录最多 30 天，存储位置位于 `us` 多区域，用于安全和滥用行为监控。如果某个 Google Cloud 项目的 OpenAI 模型已获批并启用 ZDR，则Google Cloud 不会对该项目中这些 OpenAI 模型的请求应用此 30 天日志记录。客户数据绝不会用于训练或微调模型。

#### 请求和验证 ZDR

如需为 OpenAI 旗舰模型请求和验证 ZDR，请按以下步骤操作：

1. 请与您的 Google Cloud 客户支持团队联系，并提供需要 ZDR 的 Google Cloud 项目 ID 和编号。

   您的客户支持团队会提交 ZDR 请求，供 OpenAI 审核和批准。OpenAI 批准请求后， Google Cloud 会将 ZDR 配置应用于您获批的项目，该配置会在 24 小时内分发到所有服务基础设施。
2. 在 Google Cloud 控制台中，打开 Model Garden，然后前往已获批项目中已启用的 OpenAI 模型的模型页面，验证 ZDR 是否处于活跃状态。

   在模型卡片上查看**已启用零数据保留**确认横幅。在活跃的 ZDR 项目中，不再需要接受《高级 AI 安全附录》。

## 后续步骤

        概览

### [Responsible AI](../models/responsible-ai.md)

了解生成式 AI 的一些局限性以及使用生成式 AI 的推荐做法。

        概览

### [Gemini for Google Cloud 如何使用您的数据](https://docs.cloud.google.com/gemini/docs/discover/data-governance?hl=zh-cn)

了解 Gemini for Google Cloud 如何遵守 Google 的生成式 AI 技术隐私保护承诺。
