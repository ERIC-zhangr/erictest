---
title: "创建自定义组织政策限制条件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-constraints?hl=zh-cn
---

本页面介绍了如何使用 Organization Policy Service 自定义限制条件来限制对以下 Google Cloud 资源执行的特定操作：

- `aiplatform.googleapis.com/CustomJob`
- `aiplatform.googleapis.com/HyperparameterTuningJob`
- `aiplatform.googleapis.com/NasJob`

如需详细了解组织政策，请参阅[自定义组织政策](https://docs.cloud.google.com/organization-policy/overview?hl=zh-cn#custom-organization-policies)。

## 组织政策和限制条件简介

借助 Google Cloud 组织政策服务，您可以对组织的资源进行程序化集中控制。作为[组织政策管理员](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy?hl=zh-cn#orgpolicy.policyAdmin)，您可以定义组织政策，这是一组称为限制条件的限制，会应用于 [Google Cloud 资源层次结构](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy?hl=zh-cn)中的Google Cloud 资源及其后代。您可以在组织、文件夹或项目级强制执行组织政策。

组织政策为各种 Google Cloud 服务提供内置的[托管式限制](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints?hl=zh-cn)。但是，如果您想要更精细地控制和自定义组织政策中受限的特定字段，还可以创建自定义限制条件并在组织政策中使用这些自定义限制条件。

### 政策继承

如果您对资源强制执行政策，默认情况下，该资源的后代会继承组织政策。例如，如果您对某个文件夹强制执行一项政策， Google Cloud 会对该文件夹中的所有项目强制执行该政策。如需详细了解此行为及其更改方式，请参阅[层次结构评估规则](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation?hl=zh-cn#disallow_inheritance)。

### 优势

您可以使用自定义组织政策来允许或拒绝 Agent Platform 训练资源的特定值。例如，如果创建 Gemini Enterprise Agent Platform 无服务器训练作业的请求未能满足组织政策设置的自定义约束条件验证，则请求会失败，并且会向调用方返回错误。

## 限制

与所有组织政策限制条件一样，政策更改不会以追溯方式应用于现有资源。

- 新政策不会影响现有资源配置。
- 除非您将配置中的值从合规值更改为不合规值，否则现有资源配置仍然有效。

## 准备工作

1. 请确保您知道您的[组织 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization?hl=zh-cn#retrieving_your_organization_id)。

### 所需的角色

如需获得管理自定义组织政策所需的权限，请让您的管理员为您授予组织资源的 [Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy?hl=zh-cn#orgpolicy.policyAdmin) (`roles/orgpolicy.policyAdmin`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## Gemini Enterprise Agent Platform 支持的资源

下表列出了您可以在自定义限制条件中引用的 Gemini Enterprise Agent Platform 资源。

| 资源 | 字段 |
| --- | --- |
| aiplatform.googleapis.com/CustomJob | `resource.displayName` |
| `resource.encryptionSpec.kmsKeyName` | |
| `resource.jobSpec.baseOutputDirectory.outputUriPrefix` | |
| `resource.jobSpec.enableDashboardAccess` | |
| `resource.jobSpec.enableWebAccess` | |
| `resource.jobSpec.experiment` | |
| `resource.jobSpec.experimentRun` | |
| `resource.jobSpec.models` | |
| `resource.jobSpec.network` | |
| `resource.jobSpec.persistentResourceId` | |
| `resource.jobSpec.protectedArtifactLocationId` | |
| `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` | |
| `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` | |
| `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` | |
| `resource.jobSpec.pscInterfaceConfig.networkAttachment` | |
| `resource.jobSpec.reservedIpRanges` | |
| `resource.jobSpec.scheduling.disableRetries` | |
| `resource.jobSpec.scheduling.maxWaitDuration` | |
| `resource.jobSpec.scheduling.restartJobOnWorkerRestart` | |
| `resource.jobSpec.scheduling.strategy` | |
| `resource.jobSpec.scheduling.timeout` | |
| `resource.jobSpec.serviceAccount` | |
| `resource.jobSpec.tensorboard` | |
| `resource.jobSpec.workerPoolSpecs.containerSpec.args` | |
| `resource.jobSpec.workerPoolSpecs.containerSpec.command` | |
| `resource.jobSpec.workerPoolSpecs.containerSpec.imageUri` | |
| `resource.jobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` | |
| `resource.jobSpec.workerPoolSpecs.diskSpec.bootDiskType` | |
| `resource.jobSpec.workerPoolSpecs.lustreMounts.filesystem` | |
| `resource.jobSpec.workerPoolSpecs.lustreMounts.instanceIp` | |
| `resource.jobSpec.workerPoolSpecs.lustreMounts.volumeHandle` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.acceleratorCount` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.acceleratorType` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.machineType` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` | |
| `resource.jobSpec.workerPoolSpecs.machineSpec.tpuTopology` | |
| `resource.jobSpec.workerPoolSpecs.nfsMounts.mountPoint` | |
| `resource.jobSpec.workerPoolSpecs.nfsMounts.path` | |
| `resource.jobSpec.workerPoolSpecs.nfsMounts.server` | |
| `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.args` | |
| `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` | |
| `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` | |
| `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` | |
| `resource.jobSpec.workerPoolSpecs.replicaCount` | |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.displayName` |
| `resource.encryptionSpec.kmsKeyName` | |
| `resource.maxFailedTrialCount` | |
| `resource.maxTrialCount` | |
| `resource.parallelTrialCount` | |
| `resource.studySpec.algorithm` | |
| `resource.studySpec.convexAutomatedStoppingSpec.learningRateParameterName` | |
| `resource.studySpec.convexAutomatedStoppingSpec.maxStepCount` | |
| `resource.studySpec.convexAutomatedStoppingSpec.minMeasurementCount` | |
| `resource.studySpec.convexAutomatedStoppingSpec.minStepCount` | |
| `resource.studySpec.convexAutomatedStoppingSpec.updateAllStoppedTrials` | |
| `resource.studySpec.convexAutomatedStoppingSpec.useElapsedDuration` | |
| `resource.studySpec.decayCurveStoppingSpec.useElapsedDuration` | |
| `resource.studySpec.measurementSelectionType` | |
| `resource.studySpec.medianAutomatedStoppingSpec.useElapsedDuration` | |
| `resource.studySpec.metrics.goal` | |
| `resource.studySpec.metrics.metricId` | |
| `resource.studySpec.metrics.safetyConfig.desiredMinSafeTrialsFraction` | |
| `resource.studySpec.metrics.safetyConfig.safetyThreshold` | |
| `resource.studySpec.observationNoise` | |
| `resource.studySpec.parameters.categoricalValueSpec.defaultValue` | |
| `resource.studySpec.parameters.categoricalValueSpec.values` | |
| `resource.studySpec.parameters.conditionalParameterSpecs.parentCategoricalValues.values` | |
| `resource.studySpec.parameters.conditionalParameterSpecs.parentDiscreteValues.values` | |
| `resource.studySpec.parameters.conditionalParameterSpecs.parentIntValues.values` | |
| `resource.studySpec.parameters.discreteValueSpec.defaultValue` | |
| `resource.studySpec.parameters.discreteValueSpec.values` | |
| `resource.studySpec.parameters.doubleValueSpec.defaultValue` | |
| `resource.studySpec.parameters.doubleValueSpec.maxValue` | |
| `resource.studySpec.parameters.doubleValueSpec.minValue` | |
| `resource.studySpec.parameters.integerValueSpec.defaultValue` | |
| `resource.studySpec.parameters.integerValueSpec.maxValue` | |
| `resource.studySpec.parameters.integerValueSpec.minValue` | |
| `resource.studySpec.parameters.parameterId` | |
| `resource.studySpec.parameters.scaleType` | |
| `resource.studySpec.studyStoppingConfig.maxDurationNoProgress` | |
| `resource.studySpec.studyStoppingConfig.maximumRuntimeConstraint.endTime` | |
| `resource.studySpec.studyStoppingConfig.maximumRuntimeConstraint.maxDuration` | |
| `resource.studySpec.studyStoppingConfig.maxNumTrials` | |
| `resource.studySpec.studyStoppingConfig.maxNumTrialsNoProgress` | |
| `resource.studySpec.studyStoppingConfig.minimumRuntimeConstraint.endTime` | |
| `resource.studySpec.studyStoppingConfig.minimumRuntimeConstraint.maxDuration` | |
| `resource.studySpec.studyStoppingConfig.minNumTrials` | |
| `resource.studySpec.studyStoppingConfig.shouldStopAsap` | |
| `resource.trialJobSpec.baseOutputDirectory.outputUriPrefix` | |
| `resource.trialJobSpec.enableDashboardAccess` | |
| `resource.trialJobSpec.enableWebAccess` | |
| `resource.trialJobSpec.experiment` | |
| `resource.trialJobSpec.experimentRun` | |
| `resource.trialJobSpec.models` | |
| `resource.trialJobSpec.network` | |
| `resource.trialJobSpec.persistentResourceId` | |
| `resource.trialJobSpec.protectedArtifactLocationId` | |
| `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` | |
| `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` | |
| `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` | |
| `resource.trialJobSpec.pscInterfaceConfig.networkAttachment` | |
| `resource.trialJobSpec.reservedIpRanges` | |
| `resource.trialJobSpec.scheduling.disableRetries` | |
| `resource.trialJobSpec.scheduling.maxWaitDuration` | |
| `resource.trialJobSpec.scheduling.restartJobOnWorkerRestart` | |
| `resource.trialJobSpec.scheduling.strategy` | |
| `resource.trialJobSpec.scheduling.timeout` | |
| `resource.trialJobSpec.serviceAccount` | |
| `resource.trialJobSpec.tensorboard` | |
| `resource.trialJobSpec.workerPoolSpecs.containerSpec.args` | |
| `resource.trialJobSpec.workerPoolSpecs.containerSpec.command` | |
| `resource.trialJobSpec.workerPoolSpecs.containerSpec.imageUri` | |
| `resource.trialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` | |
| `resource.trialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` | |
| `resource.trialJobSpec.workerPoolSpecs.lustreMounts.filesystem` | |
| `resource.trialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` | |
| `resource.trialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.machineType` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` | |
| `resource.trialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` | |
| `resource.trialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` | |
| `resource.trialJobSpec.workerPoolSpecs.nfsMounts.path` | |
| `resource.trialJobSpec.workerPoolSpecs.nfsMounts.server` | |
| `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.args` | |
| `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` | |
| `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` | |
| `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` | |
| `resource.trialJobSpec.workerPoolSpecs.replicaCount` | |
| aiplatform.googleapis.com/NasJob | `resource.displayName` |
| `resource.encryptionSpec.kmsKeyName` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.metric.goal` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.metric.metricId` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.multiTrialAlgorithm` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxFailedTrialCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxParallelTrialCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxTrialCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.baseOutputDirectory.outputUriPrefix` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.enableDashboardAccess` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.enableWebAccess` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.experiment` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.experimentRun` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.models` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.network` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.persistentResourceId` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.protectedArtifactLocationId` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.networkAttachment` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.reservedIpRanges` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.disableRetries` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.maxWaitDuration` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.restartJobOnWorkerRestart` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.strategy` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.timeout` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.serviceAccount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.tensorboard` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.args` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.command` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.imageUri` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.filesystem` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.machineType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.path` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.server` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.args` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.replicaCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.frequency` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.maxParallelTrialCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.baseOutputDirectory.outputUriPrefix` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.enableDashboardAccess` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.enableWebAccess` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.experiment` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.experimentRun` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.models` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.network` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.persistentResourceId` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.protectedArtifactLocationId` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.networkAttachment` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.reservedIpRanges` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.disableRetries` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.maxWaitDuration` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.restartJobOnWorkerRestart` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.strategy` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.timeout` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.serviceAccount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.tensorboard` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.args` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.command` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.imageUri` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.filesystem` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.machineType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.path` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.server` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.args` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` | |
| `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.replicaCount` | |
| `resource.nasJobSpec.resumeNasJobId` | |
| `resource.nasJobSpec.searchSpaceSpec` | |

## 设置自定义限制条件

自定义限制条件是在 YAML 文件中，由实施组织政策的服务所支持的资源、方法、条件和操作定义的。自定义限制条件的条件使用[通用表达式语言 (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 进行定义。如需详细了解如何使用 CEL 构建自定义限制条件中的条件，请参阅[创建和管理自定义限制条件](https://docs.cloud.google.com/organization-policy/create-custom-constraints?hl=zh-cn#common_expression_language)的 CEL 部分。

### 控制台

如需创建自定义限制条件，请执行以下操作：

1. 在 Google Cloud 控制台中，转到**组织政策**页面。

 [转到组织政策](https://console.cloud.google.com/iam-admin/orgpolicies?hl=zh-cn)
2. 在项目选择器中，选择要为其设置组织政策的项目。
3. 点击 add **自定义限制条件**。
4. 在**显示名称**框中，为限制条件输入一个人类可读名称。此名称会在错误消息中使用，并可用于识别和调试用途。请勿在显示名称中使用个人身份信息 (PII) 或敏感数据，因为此名称可能会在出错提示中公开。此字段最多可包含 200 个字符。
5. 在**限制条件 ID** 框中，为新的自定义限制条件输入所需的 ID。自定义限制条件只能包含字母（包括大写和小写）或数字，例如 `custom.restrictMachineType`。此字段最多可包含 70 个字符，不计算前缀 (`custom.`)，例如 `organizations/123456789/customConstraints/custom`。请勿在限制条件 ID 中包含个人身份信息或敏感数据，因为该 ID 可能会在错误消息中公开。
6. 在**说明**框中，输入人类可读的限制条件说明。当违反政策时，此说明将用作错误消息。请包含有关发生违规的原因以及如何解决违规问题的详细信息。请勿在说明中包含个人身份信息或敏感数据，因为该说明可能会在错误消息中公开。
 此字段最多可包含 2000 个字符。
7. 在**资源类型**框中，选择包含要限制的对象和字段的 Google Cloud REST 资源的名称，例如 `container.googleapis.com/Cluster`。大多数资源类型最多支持 20 个自定义限制条件。如果您尝试创建更多自定义限制条件，操作将会失败。
8. 在**强制执行方法**下，选择是对 REST `CREATE` 方法强制执行限制条件，还是同时对 `CREATE` 和 `UPDATE` 方法强制执行限制条件。如果您对违反限制条件的资源使用 `UPDATE` 方法强制执行限制条件，除非更改解决了违规问题，否则组织政策会阻止对该资源的更改。
9. 如需定义条件，请点击 edit **修改条件**。
10. 在**操作**下，选择在满足条件时是允许还是拒绝评估的方法。
11. 点击**创建限制条件**。

### gcloud

1. 如需创建自定义限制条件，请使用以下格式创建 YAML 文件：
2. 为新的自定义限制条件创建 YAML 文件后，您必须对其进行设置，以使其可用于组织中的组织政策。如需设置自定义限制条件，请使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint?hl=zh-cn) 命令：
3. 如需验证自定义限制条件是否存在，请使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints?hl=zh-cn) 命令：

## 强制执行自定义组织政策

如需强制执行限制条件，您可以创建引用该限制条件的组织政策，并将该组织政策应用于 Google Cloud 资源。

### 控制台

1. 在 Google Cloud 控制台中，前往**组织政策**页面。

 [转到组织政策](https://console.cloud.google.com/iam-admin/orgpolicies?hl=zh-cn)
2. 在项目选择器中，选择要为其设置组织政策的项目。
3. 从**组织政策**页面上的列表中选择您的限制条件，以查看该限制条件的**政策详情**页面。
4. 如需为该资源配置组织政策，请点击**管理政策**。
5. 在**修改政策**页面，选择**覆盖父级政策**。
6. 点击**添加规则**。
7. 在**强制执行**部分中，选择是否强制执行此组织政策。
8. （可选）如需使组织政策成为基于某个标记的条件性政策，请点击**添加条件**。请注意，如果您向组织政策添加条件规则，则必须至少添加一个无条件规则，否则无法保存政策。如需了解详情，请参阅[使用标记限定组织政策的范围](https://docs.cloud.google.com/organization-policy/scope-policies?hl=zh-cn)。
9. 点击**测试更改**以模拟组织政策的效果。如需了解详情，请参阅[使用 Policy Simulator 测试组织政策更改](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies?hl=zh-cn)。
10. 如需在试运行模式下强制执行组织政策，请点击**设置试运行政策**。如需了解详情，请参阅[测试组织政策](https://docs.cloud.google.com/organization-policy/test-policies?hl=zh-cn)。
11. 验证试运行模式下的组织政策按预期运行后，点击**设置政策**来设置现行政策。

### gcloud

1. 如需创建包含布尔值规则的组织政策，请创建引用该限制条件的 YAML 政策文件：
2. 如需在[试运行模式](https://docs.cloud.google.com/organization-policy/test-policies?hl=zh-cn)下强制执行组织政策，请运行以下带有 `dryRunSpec` 标志的命令：
3. 验证试运行模式下的组织政策按预期运行后，使用 `org-policies set-policy` 命令和 `spec` 标志设置现行政策：

## 测试自定义组织政策

以下示例创建了一个自定义限制条件和政策，用于限制机器类型。

在开始之前，您必须了解以下信息：

- 您的组织 ID
- 项目 ID

### 创建限制条件

1. 将以下文件保存为 `constraint-custom-job.yaml`：

 ```yaml
 name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictMachineType
 resourceTypes:
 - aiplatform.googleapis.com/CustomJob
 methodTypes:
 - CREATE
 condition: "resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != \"n1-standard-4\")"
 actionType: DENY
 displayName: Restrict machine type custom training jobs
 description: All new custom training jobs must use n1-standard-4 machines.
 ```

 这定义了一个限制条件，即每个新的无服务器训练作业都必须使用 `n1-standard-4` 机器类型。如果无服务器训练作业未使用此机器类型，则系统会拒绝创建该作业。
2. 应用限制条件：

 ```bash
 gcloud org-policies set-custom-constraint ~/constraint-custom-job.yaml
 ```
3. 验证限制条件存在：

 ```bash
 gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
 ```

 输出类似于以下内容：

 ```
 CUSTOM_CONSTRAINT ACTION_TYPE METHOD_TYPES RESOURCE_TYPES DISPLAY_NAME
 custom.restrictMachineType DENY CREATE aiplatform.googleapis.com/CustomJob Restrict machine type custom training jobs
 ...
 ```

### 创建政策

1. 将以下文件保存为 `policy-deny-custom-job.yaml`：

 ```yaml
 name: projects/PROJECT_ID/policies/custom.restrictMachineType
 spec:
 rules:
 - enforce: true
 ```

 将 `PROJECT_ID` 替换为您的项目 ID。
2. 应用政策：

 ```bash
 gcloud org-policies set-policy ~/policy-deny-custom-job.yaml
 ```
3. 验证政策存在：

 ```bash
 gcloud org-policies list --project=PROJECT_ID
 ```

 输出类似于以下内容：

 ```
 CONSTRAINT LIST_POLICY BOOLEAN_POLICY ETAG
 custom.restrictMachineType - SET CLj9zMIGEIiS3K4D-
 ```

应用政策后，请等待大约两分钟，以便 Google Cloud 开始强制执行政策。

### 测试政策

尝试创建具有受限机器类型的无服务器训练作业：

```bash
gcloud ai custom-jobs create \
 --region=LOCATION \
 --display-name=JOB_NAME \
 --worker-pool-spec=machine-type=n1-standard-8,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

输出如下所示：

```
Operation denied by org policy on resource 'projects/PROJECT_ID/locations/LOCATION': ["customConstraints/custom.restrictMachineType": "All new custom training jobs must use n1-standard-4 machines."]
```

## 常见用例的自定义组织政策示例

下表提供了一些常见自定义限制条件的语法示例。

| 说明 | 限制条件语法 |
| --- | --- |
| 限制 Agent Platform 自定义训练作业的机器类型 | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictMachineType resourceTypes: - aiplatform.googleapis.com/CustomJob methodTypes: - CREATE condition: "resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != "n1-standard-4")" actionType: DENY displayName: Restrict machine type custom training jobs description: All new custom training jobs must use n1-standard-4 machines. ``` |

## 后续步骤

- 详细了解[组织政策服务](https://docs.cloud.google.com/organization-policy/overview?hl=zh-cn)。
- 详细了解如何[创建和管理组织政策](https://docs.cloud.google.com/organization-policy/create-organization-policies?hl=zh-cn)。
- 查看托管式[组织政策限制条件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints?hl=zh-cn)的完整列表。
