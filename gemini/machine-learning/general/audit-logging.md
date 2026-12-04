---
title: "Agent Platform 审核日志记录信息"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging?hl=zh-cn
---

本文档介绍 [Cloud Audit Logs](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn) 中由 Gemini Enterprise Agent Platform 创建的审核日志。

## 概览

Google Cloud 服务会写入审核日志，便于您了解在您的 Google Cloud 资源中“谁在何时何地执行了什么操作”。

Google Cloud 项目只包含直接属于 Google Cloud 项目的资源的审核日志。其他 Google Cloud 资源（例如文件夹、组织和结算账号）包含实体本身的审核日志。

如需大致了解 Cloud Audit Logs，请参阅 [Cloud Audit Logs 概览](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn)。如需深入了解审核日志格式，请参阅[了解审核日志](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn)。

## 可用的审核日志

Agent Platform 提供以下类型的审核日志：

- 管理员活动审核日志

  包括写入元数据或配置信息的“管理员写入”操作。

  您无法停用管理员活动审核日志。
- 数据访问审核日志

  包括读取元数据或配置信息的“管理员读取”操作。

   此外，还包括读取或写入用户提供的数据的“数据读取”和“数据写入”操作。

  如需接收数据访问审核日志，您必须[明确启用](https://docs.cloud.google.com/logging/docs/audit/configure-data-access?hl=zh-cn#config-console-enable)这些日志。
- 系统事件审核日志

  标识修改资源配置的自动 Google Cloud 操作。

  您无法停用系统事件审核日志。

如需查看审核日志类型的完整说明，请参阅[审核日志类型](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#types)。

## 审核的操作

下表汇总了与 Agent Platform 中的每种审核日志类型相对应的 API 操作：

| 审核日志类别 | Agent Platform 操作 |
| --- | --- |
| 管理员活动审核日志 | batchPredictionJobs.cancel batchPredictionJobs.create batchPredictionJobs.delete customJobs.cancel customJobs.create customJobs.delete dataLabelingJobs.cancel dataLabelingJobs.create dataLabelingJobs.delete datasets.create datasets.delete datasets.export datasets.import datasets.patch endpoints.create endpoints.delete endpoints.deployModel endpoints.patch endpoints.undeployModel featurestores.create featurestores.delete featurestores.patch featurestores.setIamPolicy featurestores.entityTypes.create featurestores.entityTypes.delete featurestores.entityTypes.patch featurestores.entityTypes.setIamPolicy featurestores.entityTypes.features.batchCreate featurestores.entityTypes.features.create featurestores.entityTypes.features.delete featurestores.entityTypes.features.patch hyperparameterTuningJobs.cancel hyperparameterTuningJobs.create hyperparameterTuningJobs.delete indexEndpoints.create indexEndpoints.delete indexEndpoints.deployIndex indexEndpoints.mutateDeployedIndex indexEndpoints.patch indexEndpoints.undeployIndex memories.create memories.delete memories.generate memories.purge memories.update memoryRevisions.rollback metadataStores.create metadataStores.delete metadataStores.artifacts.create metadataStores.artifacts.delete metadataStores.artifacts.patch metadataStores.artifacts.purge metadataStores.contexts.addContextArtifactsAndExecutions metadataStores.contexts.addContextChildren metadataStores.contexts.create metadataStores.contexts.delete metadataStores.contexts.patch metadataStores.contexts.purge metadataStores.executions.addExecutionEvents metadataStores.executions.create metadataStores.executions.delete metadataStores.executions.patch metadataStores.executions.purge metadataStores.metadataSchemas.create migratableResources.batchMigrate modelDeploymentMonitoringJobs.create modelDeploymentMonitoringJobs.delete modelDeploymentMonitoringJobs.patch modelDeploymentMonitoringJobs.pause modelDeploymentMonitoringJobs.resume modelDevelopmentClusters.create modelDevelopmentClusters.delete modelDevelopmentClusters.get modelDevelopmentClusters.list modelDevelopmentClusters.update models.delete models.deleteVersion models.export models.mergeVersionAliases models.patch models.upload models.evaluations.import models.evaluations.slices.batchImport modelMonitors.create modelMonitors.delete modelMonitors.update modelMonitoringJobs.create modelMonitoringJobs.delete operations.cancel pipelineJobs.cancel pipelineJobs.create pipelineJobs.delete ragCorpora.create ragCorpora.delete ragEngineConfigs.update sandboxEnvironments.create sandboxEnvironments.delete sandboxEnvironments.snapshot sandboxEnvironmentSnapshots.delete sandboxEnvironmentTemplates.create sandboxEnvironmentTemplates.delete schedules.create schedules.delete schedules.update specialistPools.create specialistPools.delete specialistPools.patch studies.create studies.delete studies.trials.addTrialMeasurement studies.trials.complete studies.trials.create studies.trials.delete studies.trials.stop studies.trials.suggest tensorboards.create tensorboards.delete tensorboards.patch tensorboards.experiments.create tensorboards.experiments.delete tensorboards.experiments.patch tensorboards.experiments.write tensorboards.experiments.runs.batchCreate tensorboards.experiments.runs.create tensorboards.experiments.runs.delete tensorboards.experiments.runs.patch tensorboards.experiments.runs.write tensorboards.experiments.runs.timeSeries.batchCreate tensorboards.experiments.runs.timeSeries.create tensorboards.experiments.runs.timeSeries.delete tensorboards.experiments.runs.timeSeries.patch trainingPipelines.cancel trainingPipelines.create trainingPipelines.delete tuningJobs.cancel tuningJobs.create deploymentResourcePool.create deploymentResourcePool.delete semanticGovernancePolicies.create semanticGovernancePolicies.update semanticGovernancePolicies.delete |
| 数据访问 (ADMIN_READ) 审核日志 | batchPredictionJobs.get batchPredictionJobs.list customJobs.get customJobs.list dataLabelingJobs.get dataLabelingJobs.list datasets.get datasets.list datasets.annotationSpecs.get datasets.annotations.list datasets.savedQueries.list endpoints.get endpoints.list featurestores.get featurestores.getIamPolicy featurestores.list featurestores.searchFeatures featurestores.entityTypes.get featurestores.entityTypes.getIamPolicy featurestores.entityTypes.list featurestores.entityTypes.features.get featurestores.entityTypes.features.list hyperparameterTuningJobs.get hyperparameterTuningJobs.list indexEndpoints.get indexEndpoints.list indexes.get indexes.delete memories.get memories.list memoryRevisions.get memoryRevisions.list metadataStores.get metadataStores.list metadataStores.artifacts.get metadataStores.artifacts.list metadataStores.artifacts.queryArtifactLineageSubgraph metadataStores.contexts.get metadataStores.contexts.list metadataStores.contexts.queryContextLineageSubgraph metadataStores.executions.get metadataStores.executions.list metadataStores.executions.queryExecutionInputsAndOutputs metadataStores.metadataSchemas.get metadataStores.metadataSchemas.list migratableResources.search modelDeploymentMonitoringJobs.get modelDeploymentMonitoringJobs.list models.get models.list models.listVersions models.evaluations.get models.evaluations.list models.evaluations.slices.get models.evaluations.slices.list modelMonitors.get modelMonitors.list modelMonitoringJobs.get modelMonitoringJobs.list pipelineJobs.get pipelineJobs.list ragCorpora.get ragCorpora.list ragEngineConfigs.get sandboxEnvironments.get sandboxEnvironments.list sandboxEnvironmentSnapshots.get sandboxEnvironmentSnapshots.list sandboxEnvironmentTemplates.get sandboxEnvironmentTemplates.list schedules.get schedules.list specialistPools.get specialistPools.list studies.get studies.list studies.lookup studies.trials.checkTrialEarlyStoppingState studies.trials.get studies.trials.list studies.trials.listOptimalTrials tensorboards.get tensorboards.list tensorboards.experiments.get tensorboards.experiments.list tensorboards.experiments.runs.get tensorboards.experiments.runs.list tensorboards.experiments.runs.timeSeries.batchRead tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries tensorboards.experiments.runs.timeSeries.get tensorboards.experiments.runs.timeSeries.list tensorboards.experiments.runs.timeSeries.read tensorboards.experiments.runs.timeSeries.readBlobData trainingPipelines.get trainingPipelines.list tuningJobs.get tuningJobs.list deploymentResourcePool.get deploymentResourcePool.list deploymentResourcePool.queryDeployedModels semanticGovernancePolicies.list semanticGovernancePolicies.get |
| 数据访问 (DATA_READ) 审核日志 | datasets.dataItems.list endpoints.chatCompletions endpoints.computeTokens endpoints.countTokens endpoints.directPredict endpoints.directRawPredict endpoints.explain endpoints.fetchPredictOperation endpoints.generateContent endpoints.invoke endpoints.predict endpoints.predictLongRunning endpoints.rawPredict endpoints.serverStreamingPredict endpoints.streamDirectPredict endpoints.streamDirectRawPredict endpoints.streamGenerateContent endpoints.streamRawPredict featurestores.batchReadFeatureValues featurestores.entityTypes.exportFeatureValues featurestores.entityTypes.readFeatureValues featurestores.entityTypes.streamingReadFeatureValues indexEndpoints.findNeighbors memories.retrieve modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies modelMonitors.searchModelMonitoringAlerts modelMonitors.searchModelMonitoringStats onlineEvaluators.get onlineEvaluators.list publishers.models.batchEmbedContents publishers.models.computeTokens publishers.models.countTokens publishers.models.embedContent publishers.models.fetchPredictOperation publishers.models.generateContent publishers.models.predict publishers.models.predictLongRunning publishers.models.rawPredict publishers.models.serverStreamingPredict publishers.models.streamGenerateContent publishers.models.streamRawPredict ragFiles.get ragFiles.list sessions.get sessions.list sessionEvents.list |
| 数据访问 (DATA_WRITE) 审核日志 | featurestores.entityTypes.importFeatureValues indexes.create indexes.patch indexes.removeDatapoints indexes.upsertDatapoints onlineEvaluators.create onlineEvaluators.update onlineEvaluators.delete ragFiles.delete ragFiles.import ragFiles.upload sandboxEnvironments.execute sessions.create sessions.update sessions.delete sessionEvents.append |
| 系统事件审核日志 | InstanceVerification.LogEvidence |

## 审核日志格式

审核日志条目包含以下对象：

- 日志条目本身，即类型为 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn) 的对象。以下是一些实用的字段：

  - `logName` 包含资源 ID 和审核日志类型。 资源可以是项目、文件夹、组织或结算账号。
  - `resource` 包含所审核操作的目标。
  - `timeStamp` 包含所审核操作的时间。
  - `protoPayload` 包含审核的信息。

- 审核日志记录数据，即保存在日志条目的 `protoPayload` 字段中的 [`AuditLog`](https://docs.cloud.google.com/logging/docs/reference/audit/auditlog/rest/Shared.Types/AuditLog?hl=zh-cn) 对象。

  - `@type` 字段设置为 `"type.googleapis.com/google.cloud.audit.AuditLog"`。
  - `serviceName` 字段可标识写入审核日志的服务。此字段的格式因服务而异。

- （可选）服务专属的审核信息，即服务专属对象。对于早期集成，此对象保存在 `AuditLog` 对象的 `serviceData` 字段中；之后的集成使用 `metadata` 字段。

如需了解上述对象中的其他字段以及如何解读这些字段，请参阅[了解审核日志](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn)。

### 日志名称

Cloud Audit Logs 日志名称包含资源标识符，指明了审核日志所属的Google Cloud 项目或其他 Google Cloud 实体，以及日志是包含管理员活动、数据访问、政策拒绝还是系统事件审核日志记录数据。

以下是审核日志名称，包括资源标识符的变量：

```
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Factivity
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Factivity
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Factivity
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fpolicy
```

> **注意**：日志名称中 `/logs/` 后面的部分必须采用网址编码。正斜杠字符 `/` 必须写作 `%2F`。

### 服务名称

Agent Platform 审核日志使用服务名称 `aiplatform.googleapis.com`。

如需查看所有 Cloud Logging API 服务名称及其相应受监控的资源类型的列表，请参阅[服务与资源的映射](https://docs.cloud.google.com/logging/docs/api/v2/resource-list?hl=zh-cn#service-names)。

### 资源类型

Agent Platform 审核日志全部都使用资源类型 `audited_resource`。

如需查看所有 Cloud Logging 受监控资源类型和说明信息的完整列表，请参阅[受监控的资源类型](https://docs.cloud.google.com/logging/docs/api/v2/resource-list?hl=zh-cn#resource-types)。

### 调用方身份

调用方的 IP 地址保存在 [`AuditLog`](https://docs.cloud.google.com/logging/docs/reference/audit/auditlog/rest/Shared.Types/AuditLog?hl=zh-cn) 对象的 `RequestMetadata.caller_ip` 字段中。Logging 可能会隐去某些调用方身份和 IP 地址。

如需了解在审核日志中隐去的信息，请参阅[审核日志中的调用方身份](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#user-id)。

## 启用审核日志记录

系统在任何情况下都会启用系统事件审核日志，无法停用。

系统在任何情况下都会启用管理员活动审核日志，无法停用。

数据访问审核日志默认处于停用状态，除非明确启用，否则无法向其中写入数据（BigQuery 数据访问审核日志是一个例外，无法停用）。

如需了解如何启用部分或全部数据访问审核日志，请参阅[启用数据访问审核日志](https://docs.cloud.google.com/logging/docs/audit/configure-data-access?hl=zh-cn)。

## 权限和角色

[IAM](https://docs.cloud.google.com/iam/docs?hl=zh-cn) 权限和角色决定了您能否访问 Google Cloud 资源中的审核日志数据。

在决定哪些[特定于 Logging 的权限和角色](https://docs.cloud.google.com/logging/docs/access-control?hl=zh-cn#permissions_and_roles)适用于您的使用场景时，请考虑以下因素：

- Logs Viewer 角色 (`roles/logging.viewer`) 为您提供对管理员活动、政策拒绝和系统事件审核日志的只读权限。如果您只具有此角色，则无法查看 `_Default` 存储桶中的数据访问审核日志。
- Private Logs Viewer 角色 (`(roles/logging.privateLogViewer`) 包含 `roles/logging.viewer` 具有的权限，以及读取 `_Default` 存储桶中的数据访问审核日志的权限。

  请注意，如果这些私密日志存储在用户定义的存储桶中，有权读取这些存储桶中的日志的任何用户都可以读取这些私密日志。如需详细了解日志存储桶，请参阅[路由和存储概览](https://docs.cloud.google.com/logging/docs/routing/overview?hl=zh-cn)。

如需详细了解适用于审核日志数据的 IAM 权限和角色，请参阅[使用 IAM 进行访问权限控制](https://docs.cloud.google.com/logging/docs/access-control?hl=zh-cn)。

## 查看日志

您可以查询所有审核日志，也可以按其审核日志名称来查询日志。审核日志名称包含您要查看审核日志记录信息的 Google Cloud 项目、文件夹、结算账号或组织的[资源标识符](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。您的查询可以指定已编入索引的 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn) 字段。如需详细了解如何查询日志，请参阅[在 Logs Explorer 中构建查询](https://docs.cloud.google.com/logging/docs/view/building-queries?hl=zh-cn)

您可以使用 Logs Explorer 查看过滤后的各个日志条目。如果您想使用 SQL 分析一组日志条目，请使用 **Log Analytics** 页面。有关详情，请参阅：

- [在 Observability Analytics 中查询和查看日志](https://docs.cloud.google.com/logging/docs/analyze/query-and-view?hl=zh-cn)。
- [安全性数据分析的示例查询](https://docs.cloud.google.com/logging/docs/analyze/analyze-audit-logs?hl=zh-cn)。
- [图表查询结果](https://docs.cloud.google.com/logging/docs/analyze/charts?hl=zh-cn)。

您可以使用Google Cloud 控制台、Google Cloud CLI 或 Logging API 在 Cloud Logging 中查看大多数审核日志。不过，对于与结算功能相关的审核日志，您只能使用 Google Cloud CLI 或 Logging API。

### 控制台

在 Google Cloud 控制台中，您可以使用 Logs Explorer 来检索 Google Cloud 项目、文件夹或组织的审核日志条目：

1. 在 Google Cloud 控制台中，前往 segment
   **Logs Explorer** 页面：

   [前往 **Logs Explorer**](https://console.cloud.google.com/logs/query?hl=zh-cn)

   如果您使用搜索栏查找此页面，请选择子标题为 **Logging** 的结果。
2. 选择现有的 Google Cloud 项目、文件夹或组织。
3. 如需显示所有审核日志，请在查询编辑器字段中输入以下任一查询，然后点击**运行查询**：

   ```
   logName:"cloudaudit.googleapis.com"
   ```

   ```
   protoPayload."@type"="type.googleapis.com/google.cloud.audit.AuditLog"
   ```
4. 如需显示特定资源和审核日志类型的审核日志，请在**查询构建器**窗格中执行以下操作：

   如果您没有看到这些选项，则表示 Google Cloud 项目、文件夹或组织中没有该类型的任何审核日志。

   如果您在尝试从 Logs Explorer 中查看日志时遇到问题，请参阅[问题排查](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface?hl=zh-cn#troubleshooting)信息。

   如需详细了解如何使用 Logs Explorer 进行查询，请参阅[在 Logs Explorer 中构建查询](https://docs.cloud.google.com/logging/docs/view/building-queries?hl=zh-cn)。

  - 在**资源类型**中，选择要查看其审核日志的 Google Cloud 资源。
  - 在**日志名称**中，选择要查看的审核日志类型：

    - 对于管理员活动审核日志，选择 **activity**。
    - 对于数据访问审核日志，选择 **data_access**。
    - 对于系统事件审核日志，选择 **system_event**。
    - 对于政策拒绝审核日志，选择 **policy**。

  - 点击**运行查询**。

### gcloud

Google Cloud CLI 为 Logging API 提供了命令行界面。在每个日志名称中提供有效的资源标识符。例如，如果您的查询包含 `PROJECT_ID`，则您提供的项目标识符必须引用当前选定的Google Cloud 项目。

如需读取 Google Cloud 项目级审核日志条目，请运行以下命令：

```
gcloud logging read "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com" \
    --project=PROJECT_ID
```

如需读取文件夹级审核日志条目，请运行以下命令：

```
gcloud logging read "logName : folders/FOLDER_ID/logs/cloudaudit.googleapis.com" \
    --folder=FOLDER_ID
```

如需读取组织级审核日志条目，请运行以下命令：

```
gcloud logging read "logName : organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com" \
    --organization=ORGANIZATION_ID
```

如需读取 Cloud Billing 账号级层审核日志条目，请运行以下命令：

```
gcloud logging read "logName : billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com" \
    --billing-account=BILLING_ACCOUNT_ID
```

向命令添加 [`--freshness` 标志](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read?hl=zh-cn#--freshness)可读取超过 1 天的日志。

如需详细了解如何使用 gcloud CLI，请参阅 [`gcloud logging read`](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read?hl=zh-cn)。

### REST

构建查询时，请在每个日志名称中提供有效的资源标识符。例如，如果您的查询包含 `PROJECT_ID`，则您提供的项目标识符必须引用当前选定的Google Cloud 项目。

例如，要使用 Logging API 查看项目级的审核日志条目，请执行以下操作：

1. 转到 [`entries.list`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/list?hl=zh-cn) 方法文档中的**试用此 API** 部分。
2. 将以下内容添加到**试用此 API** 表单的**请求正文**部分。点击此[预填充的表单](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/list?apix_params=%7B%22resource%22%3A%7B%22resourceNames%22%3A%5B%22projects%2F%5BPROJECT_ID%5D%22%5D%2C%22pageSize%22%3A5%2C%22filter%22%3A%22logName%3D%28projects%2F%5BPROJECT_ID%5D%2Flogs%2Fcloudaudit.googleapis.com%252Factivity+OR+projects%2F%5BPROJECT_ID%5D%2Flogs%2Fcloudaudit.googleapis.com%252Fsystem_events+OR+projects%2F%5BPROJECT_ID%5D%2Flogs%2Fcloudaudit.googleapis.com%252Fdata_access%29%22%7D%7D&hl=zh-cn)后，系统会自动填充请求正文，但您需要在每个日志名称中提供一个有效的 `PROJECT_ID`。

   ```
   {
     "resourceNames": [
       "projects/PROJECT_ID"
     ],
     "pageSize": 5,
     "filter": "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com"
   }
   ```
3. 点击**执行**。

## 路由审核日志

您可以[将审核日志路由到受支持的目标位置](https://docs.cloud.google.com/logging/docs/routing/overview?hl=zh-cn)，方式与路由其他类型的日志相同。以下是您可能需要路由审核日志的一些原因：

- 如需长时间保留审核日志或使用更强大的搜索功能，您可以将审核日志的副本路由到 Cloud Storage、BigQuery 或 Pub/Sub。您可以使用 Pub/Sub 将内容路由到其他应用、其他代码库和第三方工具。
- 如需管理整个组织范围内与您相关的审核日志，您可以创建一个[聚合接收器](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks?hl=zh-cn)，以便从组织中的任何或所有 Google Cloud 项目路由日志。

- 如果启用的数据访问审核日志会导致Google Cloud 项目超出日志配额，您可以创建接收器，从 Logging 中排除数据访问审核日志。

如需了解如何路由日志，请参阅[将日志路由到支持的目的地](https://docs.cloud.google.com/logging/docs/export/configure_export_v2?hl=zh-cn)。

## 价格

如需详细了解价格，请参阅 [Google Cloud Observability 价格](https://cloud.google.com/products/observability/pricing?hl=zh-cn)页面中的 Cloud Logging 部分。
