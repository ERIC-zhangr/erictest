---
title: "Dataflow 组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataflow-component?hl=zh-cn
---

借助 Dataflow 组件，您可以将 Apache Beam 作业提交到 Dataflow 来执行。在 Dataflow 中，[`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs?hl=zh-cn#Job) 资源表示 Dataflow 作业。

Google Cloud SDK 包含以下运算符，用于创建 `Job` 资源并监控其执行：

- [`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#preview.dataflow.DataflowFlexTemplateJobOp)
- [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp)

此外， Google Cloud SDK 还包含 [`WaitGcpResourcesOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/wait_gcp_resources.html#v1.wait_gcp_resources.WaitGcpResourcesOp) 组件，您可以使用该组件来降低运行 Dataflow 作业时的费用。

## `DataflowFlexTemplateJobOp`

借助 [`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowFlexTemplateJobOp) 运算符，您可以创建 Gemini Enterprise Agent Platform Pipelines 组件以启动 [Dataflow Flex 模板](https://docs.cloud.google.com/dataflow/docs/guides/templates/using-flex-templates?hl=zh-cn)。

在 Dataflow 中，[`LaunchFlexTemplateParameter`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.flexTemplates/launch?hl=zh-cn#LaunchFlexTemplateParameter) 资源表示要启动的 Flex 模板。此组件将创建一个 `LaunchFlexTemplateParameter` 资源，然后通过启动模板来请求 Dataflow 创建作业。如果模板成功启动，Dataflow 将返回 [`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs?hl=zh-cn#Job) 资源。

Dataflow Flex 模板组件在收到来自 Dataflow 的 `Job` 资源时终止。该组件将 `job_id` 输出为[序列化 `gcp_resources` proto](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/proto/README.md#usage)。您可以将此参数传递给 [`WaitGcpResourcesOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/wait_gcp_resources.html#v1.wait_gcp_resources.WaitGcpResourcesOp) 组件，以等待 Dataflow 作业完成。

## `DataflowPythonJobOp`

借助 [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 运算符，您可以创建 Gemini Enterprise Agent Platform Pipelines 组件，以通过向 Dataflow 提交基于 Python 的 Apache Beam 作业来执行数据准备。

Apache Beam 作业的 Python 代码与 Dataflow Runner 一起运行。使用 Dataflow 服务运行流水线时，运行程序会将可执行代码上传到由 `python_module_path` 参数指定的位置和依赖项上传到 Cloud Storage 存储桶（由 `temp_location` 指定），然后创建一个 Dataflow 作业，以便对 Google Cloud中的托管式资源执行 Apache Beam 流水线。

如需详细了解 Dataflow Runner，请参阅[使用 Dataflow Runner](https://beam.apache.org/documentation/runners/dataflow/)。

Dataflow Python 组件接受通过 Beam 运行程序传递到 Apache Beam 代码的参数列表。这些参数由 `args` 指定。例如，您可以使用这些参数设置 [`apache_beam.options.pipeline_options`](https://beam.apache.org/releases/pydoc/2.33.0/apache_beam.options.pipeline_options.html#apache_beam.options.pipeline_options.PipelineOptions) 以在运行 Dataflow 作业时指定网络、子网、客户管理的加密密钥 (CMEK) 和其他选项。

## `WaitGcpResourcesOp`

Dataflow 作业通常需要很长时间才能完成。`busy-wait` 容器（启动 Dataflow 作业并等待结果的容器）的费用可能会昂贵。

通过 Beam 运行程序提交 Dataflow 作业后，[`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 组件会立即终止并返回 `job_id` 输出参数作为[序列化 `gcp_resources` proto](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/proto/README.md#usage)。您可以将此参数传递给 `WaitGcpResourcesOp` 组件，以等待 Dataflow 作业完成。

```python
    dataflow_python_op = DataflowPythonJobOp(
        project=project_id,
        location=location,
        python_module_path=python_file_path,
        temp_location = staging_dir,
        requirements_file_path = requirements_file_path,
        args = ['--output', OUTPUT_FILE],
    )

    dataflow_wait_op =  WaitGcpResourcesOp(
        gcp_resources = dataflow_python_op.outputs["gcp_resources"]
    )
```

Gemini Enterprise Agent Platform Pipelines 优化了 `WaitGcpResourcesOp` 以无服务器方式执行，并且费用为零。

如果 `DataflowPythonJobOp` 和 `DataflowFlexTemplateJobOp` 不符合您的要求，您还可以创建自己的组件，该组件会输出 `gcp_resources` 参数并将其传递给 `WaitGcpResourcesOp` 组件。

如需详细了解如何创建 `gcp_resources` 输出参数，请参阅[编写组件以显 示 Google Cloud 控制台链接](build-own-components.md#show-console-link)。

## API 参考文档

- 如需了解组件参考，请参阅 [Dataflow 组件的Google Cloud SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html)。
- 如需查看 Dataflow 资源参考文档，请参阅以下 API 参考文档页面：

  - [`LaunchFlexTemplateParameter`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.flexTemplates/launch?hl=zh-cn#LaunchFlexTemplateParameter) 资源
  - [`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs?hl=zh-cn#Job) 资源

### 教程

- [Dataflow Flex 模板组件使用入门](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/fe7d3e4b8edc137d90ec061789b879b7cc8d3854/notebooks/community/ml_ops/stage3/get_started_with_dataflow_flex_template_component.ipynb)
- [Dataflow Python 作业组件使用入门](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/139d805c9fac45f3a663d4f4651fbca4bb0932b7/notebooks/community/ml_ops/stage3/get_started_with_dataflow_pipeline_components.ipynb)
- [指定网络和子网](https://docs.cloud.google.com/dataflow/docs/guides/specifying-networks?hl=zh-cn#network_parameter)
- [使用客户管理的加密密钥 (CMEK)](https://docs.cloud.google.com/dataflow/docs/guides/customer-managed-encryption-keys?hl=zh-cn)

## 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技术支持联系人

如果您有任何疑问，请联系 [kubeflow-pipelines-components@google.com](mailto:%20kubeflow-pipelines-components@google.com)。
