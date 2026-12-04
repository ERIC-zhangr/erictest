---
title: "CustomJob 组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/customjob-component?hl=zh-cn
---

[自定义训练作业](../training/create-custom-job.md)让您可以在 Gemini Enterprise Agent Platform 中运行自定义机器学习 (ML) 训练代码。

## `CustomTrainingJobOp`

[`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp) 组件公开了 [`CustomJob` 资源](../../reference/rest/v1/projects.locations.customJobs.md) 的全部功能，以允许使用 [`ContainerSpec`](../../reference/rest/Shared.Types/ContainerSpec.md) 或 [`PythonPackageSpec`](../../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec) 实例进行单一和分布式训练。

## `create_custom_training_job_from_component` 函数

The [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component) utility
converts a given container or Python component to a component that runs a
custom job in Gemini Enterprise Agent Platform. 这样可以简化自定义训练作业的创建。所提供组件的所有输入和输出都将复制到构造的训练作业运算符中。

请注意，此实用程序会构建 `ClusterSpec`，其中主实例和所有工作器使用相同的规范，这意味着所有磁盘和机器规范相关参数将应用于所有副本。这适用于一些使用场景，例如，您使用 [`MultiWorkerMirroredStrategy`](https://www.tensorflow.org/api_docs/python/tf/distribute/experimental/MultiWorkerMirroredStrategy?hl=zh-cn) 或 [`MirroredStrategy`](https://www.tensorflow.org/api_docs/python/tf/distribute/MirroredStrategy?hl=zh-cn) 进行训练。

此组件不支持 `CustomJob` Python 软件包训练，也不支持使用不同工作器池规范的分布式训练。

## API 参考文档

- 如需了解组件参考，请参阅
  [Google Cloud CustomJob 组件的 SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html)。
- 如需了解 Agent Platform API 参考文档，请参阅 [`CustomJob` 资源](../../reference/rest/v1/projects.locations.customJobs.md) 页面。

## 版本记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技术支持联系人

如果您有任何疑问，请联系 [kubeflow-pipelines-components@google.com](mailto:%20kubeflow-pipelines-components@google.com)。
