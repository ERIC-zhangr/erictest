---
title: "Managed Service for Apache Spark 组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataproc-component?hl=zh-cn
---

通过 Managed Service for Apache Spark 组件，您可以从 Gemini Enterprise Agent Platform Pipelines 中的流水线运行 Apache Spark 批处理工作负载。Managed Service for Apache Spark 在托管式计算基础架构上运行批处理工作负载，根据需要自动扩缩资源。

详细了解 [Managed Service for Apache Spark](https://docs.cloud.google.com/dataproc-serverless/docs/overview?hl=zh-cn) 和[支持的 Spark 工作负载](https://docs.cloud.google.com/dataproc-serverless/docs/overview?hl=zh-cn#for_spark_workload_capabilities)。

在 Managed Service for Apache Spark 中，`Batch` 资源表示批量工作负载。
 Google Cloud SDK 包含以下运算符，用于创建 `Batch` 资源并监控其执行：

- [`DataprocPySparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocPySparkBatchOp)
- [`DataprocSparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkBatchOp)
- [`DataprocSparkRBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkRBatchOp)
- [`DataprocSparkSqlBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkSqlBatchOp)

## API 参考文档

- 如需了解组件参考，请参阅 [Google Cloud Managed Service for Apache Spark 组件的 SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html)。
- 如需查看 Managed Service for Apache Spark 资源参考文档，请参阅以下 API 参考文档页面：

  - [`Batch`](https://docs.cloud.google.com/dataproc-serverless/docs/reference/rest/v1/projects.locations.batches?hl=zh-cn#resource:-batch) 资源

## 教程

- [Managed Service for Apache Spark 流水线组件使用入门](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage3/get_started_with_dataproc_serverless_pipeline_components.ipynb)

## 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技术支持联系人

如果您有任何疑问，请联系 [kfp-dataproc-components@google.com](mailto:%20kfp-dataproc-components@google.com)。
