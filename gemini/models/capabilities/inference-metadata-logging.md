---
title: "记录推理请求元数据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging?hl=zh-cn
---

Agent Platform 可以为项目处理的每个推理请求写入一个结构化日志条目。每个条目都会记录有关请求的元数据：模型、区域、词元计数（包括输入词元、输出词元、缓存词元、思考词元）、预配吞吐量消耗、端到端请求延迟时间、错误代码以及您附加的任何标头标签或请求标签。条目会发送到 Cloud Logging，您可以在[Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view?hl=zh-cn)中使用 SQL 查询这些条目。如需开启日志记录，请参阅[启用推理请求元数据日志](../../index.md#enable)。

推理请求日志记录仅记录元数据。它不会记录提示或回答。如果您需要提示和回答内容，请改用[请求-回答日志记录](request-response-logging.md)。

本页面介绍了如何启用推理请求元数据日志、每个条目包含的内容以及如何查询这些日志。

## 使用场景

推理请求元数据日志可以回答汇总指标无法回答的问题：

- 通过为每个请求附加您自己的标头标签、请求标签或同时附加这两种标签，将令牌支出归因于团队、应用或租户。
- 查看哪些单个请求计入了预配吞吐量配额，哪些请求是按需处理的。
- 按标头标签或请求标签细分吞吐量、延迟时间和错误率。
- 衡量每个请求的缓存行为，而不是汇总衡量。
- 深入了解秒级用量，例如项目为何收到 429 错误，或预配吞吐量为何溢出。如需了解解决 429 错误的步骤，请参阅[排查错误代码 429 问题](../deploy/error-code-429.md)。如需查找收到这些错误的秒数，请参阅[按区域划分的错误率和延迟时间](../../index.md#query-errors)。

## 日志记录支持的 API 方法

以下内容支持推理请求元数据日志：

- 使用 `generateContent` 或 `streamGenerateContent` 的 Gemini 模型，包括通过这些方法生成图片。
- 使用 `rawPredict` 或 `streamRawPredict` 的 Claude 模型。其他合作伙伴模型不会被记录。如需了解 Claude 字段名称，请参阅 [Claude 模型的词元数](../../index.md#claude-models)。

支持预配吞吐量和所有随用随付选项。

不支持：

- `chatCompletions`。
- `embedContent`、`predict`和`countTokens`。通过 `predict` 生成图片的模型（例如 Imagen）不会被记录。
- 对经过微调的模型（包括使用监督式微调进行调优的 Gemini 模型）的请求。
- 调优作业、批量推理和任何其他长时间运行的操作。
- 您在自定义容器中自行部署的模型。

> **注意：**客户端在完成之前取消的请求不会生成日志条目。

## 启用推理请求元数据日志

您可以为整个项目或特定区域中的特定模型配置推理请求元数据日志。如果您需要在组织级层启用，请与您的客户支持团队联系。日志记录配置可能需要几分钟才能生效。

### 准备工作

- 确保您对项目拥有以下 IAM 权限：`aiplatform.endpoints.setPublisherModelConfig` 和 `aiplatform.endpoints.fetchPublisherModelConfig`（用于更改和读取设置），以及 `logging.buckets.get`、`logging.buckets.list`、`logging.buckets.update` 和 `logging.operations.get`（用于升级日志存储桶）。如需了解包含这些权限的预定义角色，请参阅[访问权限控制](../access-control.md)和 [Logging 的访问权限控制](https://docs.cloud.google.com/logging/docs/access-control?hl=zh-cn)。
- 决定是否[将 `_Default` 日志存储桶升级](https://docs.cloud.google.com/logging/docs/buckets?hl=zh-cn#upgrade-bucket)到 Observability Analytics。您需要升级才能使用 SQL 查询条目或在 Google Cloud 控制台中查看详细指标。升级过程需要几分钟时间，且无法撤销。升级前写入的条目在升级后无法使用 SQL 进行查询。
- 查看 [Cloud Logging 价格](https://cloud.google.com/stackdriver/pricing?hl=zh-cn)。条目会存储至存储桶的保留期限（默认为 30 天），并且会产生 Cloud Logging 提取和存储费用。如需估算费用，请参阅[价格](../../index.md#pricing)。

### 在控制台中启用

在控制台中启用此功能后，系统会为项目中的每个模型（包括 Gemini 和 Claude）启用日志记录，涵盖预配吞吐量和日志支持的每个随用随付选项。如果 `_Default` 日志存储桶尚未升级，它还会升级该存储桶。它会设置[配置优先级](../../index.md#precedence)中介绍的项目级默认值。在开始之前，请检查[权限和存储桶升级](../../index.md#enable-before-you-begin)。

1. 在 Google Cloud 控制台中，前往**预配吞吐量**页面。

   [前往“预配吞吐量”](https://console.cloud.google.com/agent-platform/provisioned-throughput?hl=zh-cn)
2. 执行下列其中一项操作：

   ![“预配吞吐量”页面上的可观测性升级横幅](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-upgrade-banner.png?hl=zh-cn)

   **图 1.** “预配吞吐量”页面上的可观测性升级横幅。

   ![“指标设置”面板，其中已选中“启用详细指标”](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-metrics-settings.png?hl=zh-cn)

   **图 2.** “指标设置”面板，其中已选中“启用详细指标”。

  - 在显示 **Gemini Enterprise Agent Platform 正在升级可观测性**的横幅中，点击**启用**。
  - 在工具栏中，点击**指标设置**。选择**启用详细指标**，然后点击**保存**。

3. 在**是否启用详细指标？**对话框中，查看日志记录和存储桶升级详细信息，然后点击**启用**。

日志记录功能开启后，对话框会立即关闭。存储桶升级会在后台继续进行，可能需要几分钟时间。在升级过程中，横幅会显示“详细指标已启用，并且此项目的 `_Default` 日志存储桶正在升级到 Observability Analytics”。

如果横幅报告存储桶尚未升级，请点击**升级**以重试。如果报告存储桶无法升级，则无法查询每个请求的日志。点击**指标设置**，然后选择**停用详细指标**以停止收费。

> **注意**：如果您缺少[所需权限](../../index.md#enable-before-you-begin)，则**启用**和**升级**按钮不可用。如需仅为一个模型或一个区域启用日志记录，请[使用 REST API](../../index.md#enable-logging)。启用后，[验证日志记录是否正常运行](../../index.md#verify)，然后查看[详细指标](../provisioned-throughput/use-provisioned-throughput.md#detailed-metrics)。

### 配置优先级

Agent Platform 会按以下顺序解析每个请求的设置：

1. 按模型和按区域设置（如果已设置）。
2. 如果未设置每个模型的设置，则使用项目级默认设置。
3. 如果二者都未设置，则日志记录功能处于关闭状态。

每个模型的设置优先于项目默认设置。您可以为整个项目启用日志记录，并为一个区域中的一个高容量模型停用日志记录，反之亦然。

### 使用 REST API 启用

您可以使用 `setPublisherModelConfig` 方法配置推理请求元数据日志，并将 `inferenceEventLoggingConfig.state` 设置为 `ENABLED`。

> **注意：**此配置仅在 REST API 的 `v1beta1` 版本中可用。

> **注意：**设置每个模型的设置时，请发送 `updateMask`。如果省略此参数，该模型上的整个发布商模型配置都会被替换，这会清除该模型上已设置的所有请求-响应日志记录配置。项目级调用仅更新您包含的设置，因此 `updateMask` 在该调用中是可选的。

如需设置项目级默认值，请指定项目：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "ENABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

如需替换一个区域中的一个模型，请指定发布商模型：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "ENABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

对于 Gemini 模型，将 `PUBLISHER` 设置为 `google`；对于
Claude 模型，将 设置为 `anthropic`。例如，如需为全局端点上的 Claude Sonnet 4.5 启用日志记录，请使用 `publishers/anthropic/models/claude-sonnet-4-5`，并将 `LOCATION` 设置为 `global`。如需了解 Claude 模型 ID，请参阅 [Claude 模型](../partner-models/claude.md)。

该方法会返回一个长时间运行的操作。

> **注意：**`LOCATION` 必须与模型端点的位置一致。在全球端点上部署的发布方模型需要 `global`。不匹配会返回 `INVALID_ARGUMENT`，并在错误中指明有效位置。

### 获取日志记录配置

使用 `fetchPublisherModelConfig` 方法读取当前配置。使用项目读取项目级默认值，或使用发布商模型读取其替换值。

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:fetchPublisherModelConfig"
```

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

响应包含在该资源上设置的设置：

```json
{
  "inferenceEventLoggingConfig": {
    "state": "ENABLED"
  }
}
```

> **注意：**响应中不包含从未写入过的设置。如果状态不存在或状态为 `STATE_UNSPECIFIED`，则会被视为已停用。

### 验证日志记录是否正常运行

1. 向您启用的模型发送一个请求。
2. 在 [Logs Explorer](../../index.md#logs-explorer) 中，运行以下查询。大多数条目会在 12 秒内显示；最多可能需要 5 分钟。

   ```
   logName="projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Finference_request"
   ```
3. 如需确认 SQL 是否正常运行，请打开 Observability Analytics 并运行任意[示例查询](../../index.md#observability-analytics)。如果查询报告未找到数据集，则表示[日志存储桶升级](https://docs.cloud.google.com/logging/docs/buckets?hl=zh-cn#upgrade-bucket)尚未完成。

![Logs Explorer 中的 inference_request 条目，已展开为 jsonPayload](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-logs-explorer-entry.png?hl=zh-cn)

**图 3.** Logs Explorer 中的 inference_request 条目，已展开到 jsonPayload。

### 停用日志记录

在 Google Cloud 控制台中，前往**预配吞吐量**页面，点击**指标设置**，选择**停用详细指标**，然后点击**保存**。这会撤消[在控制台中启用](../../index.md#enable-console)的操作。

使用 REST API 时，请按以下步骤操作。

在您启用日志记录的同一资源上，将 `inferenceEventLoggingConfig.state` 设置为 `DISABLED`，以停用日志记录。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "DISABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

由于每个模型的设置优先于项目默认设置，因此在项目级层停用不会关闭已明确启用的模型。同时清除或停用每个模型的设置。

> **注意：**停用后，系统会停止添加新条目。已写入的条目会保留在日志存储桶中，直到其保留期限到期。

## 日志的写入位置

条目会写入以下日志：

```
projects/PROJECT_NUMBER/logs/aiplatform.googleapis.com%2Finference_request
```

然后，您可以选择标准的 Cloud Logging 目标位置：

- **Observability Analytics**：在Google Cloud 控制台的 [Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view?hl=zh-cn) 中使用 SQL 查询条目。
- **关联的 BigQuery 数据集**：关联数据集，以便从 BigQuery 读取相同的数据。如需了解详情，请参阅[查询关联的 BigQuery 数据集](https://docs.cloud.google.com/logging/docs/analyze/query-linked-dataset?hl=zh-cn)。
- **汇总接收器**：使用单个接收器收集文件夹或组织下每个项目的条目。过滤条件：`logName="projects/*/logs/aiplatform.googleapis.com%2Finference_request"`。

如需从文件夹或组织中的每个项目收集条目，请参阅[汇总接收器概览](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks_overview?hl=zh-cn)。

条目在请求完成后不久即可查询。大多数条目可在 12 秒内查询；最多需要 5 分钟。

## 日志条目架构

每个条目都有两个部分，您可以分别查询：受监控的资源及其标签（用于标识处理请求的内容）和 JSON 载荷（用于记录请求执行的操作）。以下部分介绍了这两种方法。

### 资源标签

对于共享发布商模型，受监控的资源类型为 `aiplatform.googleapis.com/PublisherModel`，具有以下标签。

| 标签 | 类型 | 备注 |
| --- | --- | --- |
| `resource_container` | `STRING` | 处理请求的项目。 |
| `location` | `STRING` | 收到请求的端点位置，例如 `us-central1`、`us`、`eu` 或 `global`。发送到 `global` 端点的请求会报告 `global`，而发送到管辖区多区域端点的请求会报告 `us` 或 `eu`。 |
| `publisher` | `STRING` | 模型发布者，例如 `google` 或 `anthropic`。 |
| `model_user_id` | `STRING` | 模型，例如 `gemini-2.5-pro`。 |

> **注意：**`location` 标签会针对发送到全球端点的请求报告 `global`，针对发送到 `us` 或 `eu` 多区域端点的请求报告 `us` 或 `eu`。如需将吞吐量归因于特定单区域，请向该区域的端点发送请求。

### 载荷字段

| 字段名称 | 类型 | 备注 |
| --- | --- | --- |
| `method` | `ENUM` | `GENERATE_CONTENT`、`STREAM_GENERATE_CONTENT`、`RAW_PREDICT` 或 `STREAM_RAW_PREDICT`。 |
| `trafficType` | `ENUM` | 处理请求的使用选项。当前值为 `PROVISIONED_THROUGHPUT`、`ON_DEMAND`、`ON_DEMAND_FLEX` 和 `ON_DEMAND_PRIORITY`。`ON_DEMAND` 涵盖了标准随用随付（含用量层级，`resource.labels.location` = `global`）和标准随用随付（不含用量层级，`resource.labels.location` = `us`、`eu` 或区域端点）。在失败的请求中不存在。 |
| `requestStartTime` | `TIMESTAMP` | 提供服务的前端接受请求的时间。 |
| `requestDuration` | `STRING` | 端到端传送延迟时间，格式为时长字符串，例如 `3.53s`。 |
| `generateContentDetails.usageMetadata` | `JSON` | `generateContent`和`streamGenerateContent`的 token 计数，包括按模态细分的计数。图片输出会以 `candidatesTokensDetails` 中的 `IMAGE` 条目形式显示在此处。 |
| `rawPredictDetails.usageMetadata` | `JSON` | `rawPredict` 和 `streamRawPredict`（包括合作伙伴模型）的 token 数量。 |
| `provisionedThroughput` | `JSON` | 针对预配吞吐量流量显示。 |
| `httpHeaders` | `JSON` | 捕获的请求标头。 |
| `error` | `JSON` | 仅当严重程度为 `ERROR` 时才会显示。 |
| `principal` | `JSON` | 发出请求的服务账号（如果有）。 |

> **注意**：失败的请求会记录其失败，而不是记录其本应消耗的资源。错误条目中不包含 `trafficType` 字段和 `usageMetadata` 对象。您无需使用标签即可找到溢出或降级：这两者都是通过捕获的路由标头和 `trafficType` 从成功条目中识别出来的。如需了解详情，请参阅[识别溢出请求](../../index.md#spillover)和[识别降级请求](../../index.md#downgrades)。失败的条目还会捕获您发送的 `X-Vertex-AI-LLM-Request-Type` 和 `X-Vertex-AI-LLM-Shared-Request-Type` 标头，以便您按请求的消耗选项对失败进行分组。

`LogEntry.labels` 字段包含 `gen_ai.operation.name`，该字段遵循 OpenTelemetry 生成式 AI 语义惯例。`generateContent` 和 `streamGenerateContent` 都会报告 `generate_content`。`rawPredict` 和 `streamRawPredict` 均报告 `raw_predict`。

### 预配吞吐量字段

| 字段名称 | 类型 | 备注 |
| --- | --- | --- |
| `ptChargedInputTokenCount` | `INT64` | 应用消耗率后，计入预配吞吐量配额的输入 token 数。 |
| `ptChargedOutputTokenCount` | `INT64` | 应用消耗率后，计入预配吞吐量配额的输出 token。 |
| `accountingResource` | `STRING` | 请求所使用的预配吞吐量承诺所属的项目。 |

> **重要提示：**这些计数已根据缓存、模态转换和燃尽率进行了调整。这些是权威的燃尽数据。请勿再次对它们应用消耗乘数。

> **注意：**这些是配额计数，而不是结算金额。预配吞吐量按订阅计费，因此这些字段会衡量每个请求使用了多少已购买的吞吐量。

### 识别溢出请求

如果请求符合预配吞吐量的条件，但由于吞吐量已用尽而按需传送，则该请求会溢出。溢出条目的 `trafficType` 为 `ON_DEMAND`，且没有 `provisionedThroughput` 对象。普通的随用随付请求看起来相同，因此请使用以下规则来区分它们：

- 如果您发送了值为 `shared` 的 `X-Vertex-AI-LLM-Request-Type`，则表示您有意将请求路由到随用随付。这不是溢出。
- 如果您未发送 `X-Vertex-AI-LLM-Request-Type` 标头，或发送了 `dedicated` 或 `shared` 以外的值，并且条目报告 `ON_DEMAND`，则请求会溢出，前提是您在该区域中为该模型预配了吞吐量。
- 如果您没有模型的预配吞吐量，则每个 `ON_DEMAND` 条目都是普通的随用随付。

如需了解标头值，请参阅[使用预配吞吐量](../provisioned-throughput/use-provisioned-throughput.md)。

> **注意**：捕获的 `x-vertex-ai-llm-request-type` 标头可以包含多个值。对于 Claude 模型，平台会在您发送的值旁边添加一个 `standard` 值。检查 `values` 数组中的每个值，而不仅仅是第一个值。

如需查看统计溢出请求数的查询，请参阅[每分钟溢出量](../../index.md#query-spillover)。

### 识别降级请求

如果您请求了某个随用随付选项，但系统却使用了另一个选项，则请求会被降级。将您发送的 `X-Vertex-AI-LLM-Shared-Request-Type` 标头与处理请求的 `trafficType` 进行比较：

| 您发送的标头值 | `trafficType`（按请求投放时） |
| --- | --- |
| `priority` | `ON_DEMAND_PRIORITY` |
| `flex` | `ON_DEMAND_FLEX` |

成功条目上的任何其他 `trafficType` 都意味着请求已降级，或者模型不提供您要求的选项。如需查看查询，请参阅[按模型降级](../../index.md#query-downgrades)。

当 Priority PayGo 请求降级为 `ON_DEMAND` 时，请查看 `resource.labels.location`，以确定 Standard PayGo 变体和适用的数据驻留边界：

- **`us` 或 `eu` 多区域端点**：请求在标准 PayGo 下处理，不设用量层级，并且机器学习处理会根据 AI/机器学习数据位置承诺，保持在该端点的管辖范围内，但[数据驻留](../../resources/data-residency.md)和[支持的功能](../../resources/supported-capabilities.md)中的标准功能排除项除外。
- **`global` 端点**：请求在标准 PayGo（含用量层级）下提供，不附带区域级机器学习处理驻留承诺。
- **独立区域端点**（例如 `us-central1` 或 `europe-west4`）：请求在标准 PayGo 下提供，没有用量层级。如需了解区域级机器学习处理资格条件，请参阅[支持的功能](../../resources/supported-capabilities.md)和[数据驻留](../../resources/data-residency.md#ml-processing-google-models)。

### 错误代码

失败的请求会以 `ERROR` 严重级别写入，并带有包含 gRPC 状态代码和规范原因的 `error` 对象。原因为固定字符串。它绝不会包含提示文本、回答文本或您的标头值。

| 代码 | 状态 | 典型 HTTP 状态 |
| --- | --- | --- |
| `8` | 资源已用尽，例如配额限制。 | `429` |
| `4` | 在操作完成之前截止期限已过。 | `504` |
| `14` | 服务不可用。 | `503` |
| `13` | 遇到内部错误。 | `500` |
| `3` | 请求中包含无效的参数。 | `400` |
| `7` | 调用方无权限。 | `403` |
| `5` | 未找到请求的实体。 | `404` |

## 附加自定义标头标签

如需将用量归因于您自己的维度（例如团队、应用或租户），请发送带有前缀 `x-goog-agent-platform-observability-label-` 的请求标头：

```
x-goog-agent-platform-observability-label-team: payments
x-goog-agent-platform-observability-label-application: invoice-ocr
```

每个标头都会显示在 `jsonPayload.httpHeaders` 下的条目中。标头标签适用于采用 `generateContent` 和 `streamGenerateContent` 的 Gemini 模型，以及采用 `rawPredict` 和 `streamRawPredict` 的 Claude 模型，适用于预配吞吐量和每个随用随付选项。

如需查看带有标头标签的 API 调用示例、其生成的日志条目、支持的模型、限制以及标头标签与请求标签的比较，请参阅[自定义元数据标签](add-labels-to-api-calls.md)。如需查询这些数据，请参阅[按自定义标头标签查询用量](../../index.md#query-labels)。

## 使用 Logs Explorer 查询日志

使用 Logs Explorer 查找和检查各个推理请求。除了启用日志记录之外，它不需要任何设置，并且会直接读取日志，因此条目一到达就会显示。

在 Google Cloud 控制台中，前往 **Logs Explorer** 页面，然后使用 Logging 查询语言在查询编辑器字段中输入查询。如需详细了解这些窗格和控件，请参阅 [Logs Explorer 界面](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface?hl=zh-cn)。

从日志名称开始，该名称会选择项目中的每个推理请求条目：

```
logName="projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Finference_request"
```

添加字词可缩小结果范围。不同行中的字词会使用 AND 运算符组合。

- 如需选择从一个区域传送的请求，请添加 `resource.labels.location="us-central1"`。
- 如需选择一种 API 方法，请添加 `jsonPayload.method="GENERATE_CONTENT"`。
- 如需仅选择预配吞吐量流量，请添加 `jsonPayload.trafficType="PROVISIONED_THROUGHPUT"`。
- 如需仅选择配额错误，请添加 `severity=ERROR` 和 `jsonPayload.error.code=8`。
- 如需选择一个自定义标头标签值，请添加 `jsonPayload.httpHeaders."x-goog-agent-platform-observability-label-team".values="payments"`。

> **注意**：包含连字符的字段名称必须用引号括起来，如自定义标头标签示例所示。

Logs Explorer 会过滤并显示条目。它不会汇总这些数据。如需对条目进行计数、分组或绘制图表，请使用 Observability Analytics。在**查询结果**工具栏中，点击**分析结果**以沿用当前查询。只有在日志存储桶升级后，该按钮才会显示。

## 使用 Observability Analytics 查询和分析日志

您可以使用 Observability Analytics 查询和分析日志。

### 准备工作

Observability Analytics 可以回答 Logs Explorer 无法回答的问题。Logs Explorer 会查找并显示各个条目，这正是您在跟踪单个请求时所需要的。Observability Analytics 会对整个数据集运行 SQL，因此可以进行计数、分组、联接和计算百分位数。本部分中的每个问题都需要汇总：每个团队的支出、每个项目的燃尽以及每个区域的 p95 延迟时间都无法通过一次一个条目来回答。

这需要将项目中的 `_Default` 日志存储桶升级为使用 [Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view?hl=zh-cn)。如需了解详情，请参阅[配置日志存储桶](https://docs.cloud.google.com/logging/docs/buckets?hl=zh-cn)。

> **重要提示**：请先升级存储桶，然后再发送要分析的流量。升级前写入的条目不会回填，之后也无法查询。

> **注意：**表路径中的 `global` 是 `_Default` 日志存储桶的位置，而不是服务区域。该存储桶包含来自每个区域的条目。如需按服务区域进行过滤，请使用 `resource.labels.location`，如[按区域和模型划分的吞吐量](../../index.md#query-throughput)中所示。如果您的组织将 `_Default` 存储桶存储在其他位置，请将 `global` 替换为该位置。

以下示例在 Observability Analytics 中运行。将 `PROJECT_ID` 替换为您的项目。

### 按区域和模型列出的吞吐量

```sql
SELECT
  JSON_VALUE(resource.labels.location)      AS region,
  JSON_VALUE(resource.labels.model_user_id) AS model,
  JSON_VALUE(json_payload.trafficType)      AS traffic_type,
  COUNT(*)                                  AS requests,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64))     AS input_tokens,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.candidatesTokenCount) AS INT64)) AS output_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY region, model, traffic_type
ORDER BY requests DESC
```

### 预配吞吐量消耗情况（按项目）

```sql
SELECT
  JSON_VALUE(resource.labels.location) AS region,
  JSON_VALUE(json_payload.provisionedThroughput.accountingResource) AS pt_project,
  COUNTIF(JSON_VALUE(json_payload.trafficType) = "PROVISIONED_THROUGHPUT") AS pt_requests,
  COUNTIF(JSON_VALUE(json_payload.trafficType) = "ON_DEMAND")              AS on_demand_requests,
  SUM(CAST(JSON_VALUE(json_payload.provisionedThroughput.ptChargedInputTokenCount)  AS INT64)) AS pt_input_tokens,
  SUM(CAST(JSON_VALUE(json_payload.provisionedThroughput.ptChargedOutputTokenCount) AS INT64)) AS pt_output_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY region, pt_project
ORDER BY pt_input_tokens DESC
```

### 按自定义标头标签划分的用量

```sql
SELECT
  JSON_VALUE(json_payload.httpHeaders
    ["x-goog-agent-platform-observability-label-team"].values[0]) AS team,
  COUNT(*) AS requests,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.totalTokenCount) AS INT64)) AS total_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
GROUP BY team
ORDER BY total_tokens DESC
```

> **注意：**如果标头名称包含连字符，则需要使用方括号表示法。点表示法不适用于这些键。

### Gemini 和 Claude 每分钟消耗的 token 数对比

此查询会按发布商在单独的列中报告每分钟消耗的 token 数量。每列对令牌类型的加权方式与 `publisher/online_serving/consumed_token_throughput` 指标对该发布商的加权方式相同，因此每列都与 Cloud Monitoring 匹配。Gemini 和 Claude 对输出和缓存词元的权重不同，因此请勿将这两列相加。如需了解 Claude 字段，请参阅 [Claude 模型的词元数](../../index.md#claude-models)。

```sql
SELECT
  TIMESTAMP_TRUNC(timestamp, MINUTE) AS minute_ts,
  SUM(IF(JSON_VALUE(resource.labels.publisher) = "google",
    IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.toolUsePromptTokenCount) AS INT64), 0)
      - 0.9 * IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.candidatesTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.thoughtsTokenCount) AS INT64), 0), 0)) AS gemini_consumed_tokens,
  SUM(IF(JSON_VALUE(resource.labels.publisher) = "anthropic",
    IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.input_tokens) AS INT64), 0)
      + 0.1  * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)
      + 1.25 * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation_input_tokens) AS INT64), 0)
      + 0.75 * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation.ephemeral_1h_input_tokens) AS INT64), 0)
      + 5    * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.output_tokens) AS INT64), 0), 0)) AS claude_consumed_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY minute_ts
ORDER BY minute_ts DESC
```

### Gemini 和 Claude 的缓存命中率

缓存命中率等于缓存的输入 token 数除以输入 token 总数。
Gemini 输入包含工具使用 token，因为缓存可以涵盖这些 token。Claude 输入包括未缓存输入、缓存读取和缓存写入。如需了解每个发布商如何缓存，请参阅[上下文缓存概览](../context-cache/context-cache-overview.md)和 [Claude 提示缓存](../partner-models/claude/prompt-caching.md)。

```sql
SELECT
  JSON_VALUE(resource.labels.model_user_id) AS model,
  JSON_VALUE(json_payload.trafficType)      AS traffic_type,
  ROUND(100 * SAFE_DIVIDE(
    SUM(IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)),
    SUM(GREATEST(
          IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64), 0)
          + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.toolUsePromptTokenCount) AS INT64), 0),
          IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0))
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.input_tokens) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation_input_tokens) AS INT64), 0))), 1) AS cache_hit_rate_pct
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND JSON_VALUE(json_payload.trafficType) IS NOT NULL
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
GROUP BY model, traffic_type
ORDER BY model, traffic_type
```

### 降级（按型号）

此查询会将每个请求要求的随用随付选项与实际提供服务的选项进行比较。如需了解如何识别降级，请参阅[识别降级的请求](../../index.md#downgrades)。

```sql
WITH entries AS (
  SELECT
    JSON_VALUE(resource.labels.model_user_id) AS model,
    severity,
    JSON_VALUE(json_payload.trafficType)      AS served,
    (SELECT LOWER(v)
     FROM UNNEST(JSON_VALUE_ARRAY(json_payload.httpHeaders["x-vertex-ai-llm-shared-request-type"].values)) AS v
     WHERE LOWER(v) IN ("priority", "flex")
     LIMIT 1)                                 AS requested
  FROM `PROJECT_ID.global._Default._Default`
  WHERE log_id = "aiplatform.googleapis.com/inference_request"
    AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
)
SELECT
  model,
  requested,
  COUNTIF(served = CONCAT("ON_DEMAND_", UPPER(requested))) AS served_as_requested,
  COUNTIF(served IS NOT NULL
          AND served != CONCAT("ON_DEMAND_", UPPER(requested))) AS downgraded,
  COUNTIF(severity = "ERROR")                              AS failed
FROM entries
WHERE requested IS NOT NULL
GROUP BY model, requested
ORDER BY downgraded DESC
```

### 按分钟显示的溢出率

此查询会统计在相应时间段内有预配吞吐量流量的每个模型每分钟的溢出请求数。如需了解如何识别溢出，请参阅[识别溢出请求](../../index.md#spillover)。

```sql
WITH entries AS (
  SELECT
    timestamp,
    JSON_VALUE(resource.labels.location)      AS region,
    JSON_VALUE(resource.labels.model_user_id) AS model,
    JSON_VALUE(json_payload.trafficType)      AS traffic_type,
    EXISTS(
      SELECT 1
      FROM UNNEST(JSON_VALUE_ARRAY(json_payload.httpHeaders["x-vertex-ai-llm-request-type"].values)) AS v
      WHERE LOWER(v) IN ("dedicated", "shared")) AS routed_by_header
  FROM `PROJECT_ID.global._Default._Default`
  WHERE log_id = "aiplatform.googleapis.com/inference_request"
    AND severity = "INFO"
    AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
),
pt_models AS (
  SELECT DISTINCT region, model FROM entries WHERE traffic_type = "PROVISIONED_THROUGHPUT"
)
SELECT
  TIMESTAMP_TRUNC(e.timestamp, MINUTE) AS minute_ts,
  e.region,
  e.model,
  COUNTIF(e.traffic_type = "PROVISIONED_THROUGHPUT")              AS pt_requests,
  COUNTIF(e.traffic_type = "ON_DEMAND" AND NOT e.routed_by_header) AS spillover_requests
FROM entries AS e
JOIN pt_models USING (region, model)
GROUP BY minute_ts, e.region, e.model
HAVING spillover_requests > 0
ORDER BY minute_ts DESC
```

### 错误率和延迟时间（按区域）

```sql
SELECT
  JSON_VALUE(resource.labels.location) AS region,
  TIMESTAMP_TRUNC(timestamp, MINUTE)   AS minute_ts,
  COUNT(*)                             AS total,
  COUNTIF(severity = "ERROR")          AS errors,
  COUNTIF(CAST(JSON_VALUE(json_payload.error.code) AS INT64) = 8) AS resource_exhausted,
  APPROX_QUANTILES(
    CAST(REGEXP_REPLACE(JSON_VALUE(json_payload.requestDuration), r"s$", "") AS FLOAT64),
    100)[OFFSET(95)] AS p95_latency_seconds
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 6 HOUR)
GROUP BY region, minute_ts
ORDER BY minute_ts DESC
```

> **注意：**`requestDuration` 字段是时长字符串，例如 `3.53s`。在将其转换为数字之前，请先去除末尾的 `s`。

## Claude 模型的 token 数量

Claude 模型会使用 Claude API 字段名称在 `rawPredictDetails.usageMetadata` 下报告用量。`rawPredict` 和 `streamRawPredict` 都会写入相同的字段；对于流式传输，日志会合并流中报告的用量。

| 字段 | 统计内容 |
| --- | --- |
| `input_tokens` | 未从缓存中读取或未写入缓存的输入 token。 |
| `cache_read_input_tokens` | 从提示缓存中读取的输入 token 数。 |
| `cache_creation_input_tokens` | 写入提示缓存的输入 token 数（两个 TTL 的总和）。 |
| `cache_creation.ephemeral_5m_input_tokens` | TTL 为 5 分钟的缓存写入。 |
| `cache_creation.ephemeral_1h_input_tokens` | 缓存写入，TTL 为 1 小时。 |
| `output_tokens` | 输出 token，包括扩展思考。请勿单独添加思考 Token。 |

Claude 输入总计为 `input_tokens` + `cache_read_input_tokens` + `cache_creation_input_tokens`。Gemini 则不同：`promptTokenCount` 已包含缓存的 token。

Claude 条目不包含模态细分。标头标签在 Gemini 和 Claude 中的工作方式相同；请参阅[附加自定义标头标签](../../index.md#labels)。

> **注意**：对 Claude Count Tokens API 的调用会显示为 `RAW_PREDICT` 条目，其 `model_user_id` 为 `count-tokens`，且没有用量字段。在统计请求数时，请排除这些请求。

## 价格

推理请求元数据日志记录会写入 Cloud Logging，并作为 Cloud Logging 提取和存储进行结算。通过 Observability Analytics 进行查询会作为 Cloud Monitoring 用量计费。关联 BigQuery 数据集不会增加 BigQuery 存储费用。

条目大小取决于您的请求，例如请求携带的标头标签数量。如需估算费用，请为代表性工作负载启用一天的日志记录，使用[日志量分析](https://docs.cloud.google.com/logging/docs/analyze/log-volume?hl=zh-cn)测量注入量，然后在 [Google Cloud 价格计算器](https://cloud.google.com/products/calculator?hl=zh-cn)中预测每月用量。

## 后续步骤

- 了解如何使用指标[监控模型](../model-observability.md)。
- 了解如何[使用自定义元数据标签监控费用](add-labels-to-api-calls.md)。
- 如果您需要提示和回答内容，请使用[请求-回答日志记录](request-response-logging.md)。
- 了解[预配吞吐量](../provisioned-throughput.md)。
- 在 Google Cloud 控制台中查看预配吞吐量的[详细指标](../provisioned-throughput/use-provisioned-throughput.md#detailed-metrics)。
- 排查 [429 错误](../deploy/error-code-429.md)。
- 使用[汇总接收器](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks_overview?hl=zh-cn)收集文件夹或组织中每个项目的条目。
