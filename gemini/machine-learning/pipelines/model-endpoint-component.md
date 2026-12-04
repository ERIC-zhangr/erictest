---
title: "模型和端点组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-endpoint-component?hl=zh-cn
---

`Model`，此资源可在 Gemini Enterprise Agent Platform 中使用。您可以将此 `Model` 部署到 `Endpoint`，然后将预测请求发送到此资源。

详细了解如何[将模型导入 Agent Platform](../model-registry/import-model.md) 和[请求预测](../predictions/get-online-predictions.md)。

## 模型运算符

Google Cloud SDK 包含以下与 `Model` 资源相关的操作函数：

- [`ModelDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelDeleteOp)
- [`ModelExportOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelExportOp)
- [`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp)

## 端点运算符

Google Cloud SDK 包含以下与 `Endpoint` 资源相关的操作函数：

- [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp)
- [`EndpointDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointDeleteOp)
- [`ModelDeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelDeployOp)
- [`ModelUndeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelUndeployOp)

## API 参考文档

- 如需了解组件参考，请参阅以下 [Google Cloud SDK 参考文档](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html)页面：

  - [模型组件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html)
  - [端点组件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html)

- 如需查看 Agent Platform API 资源参考文档，请参阅以下 API 参考文档页面：

  - [`model`](../../reference/rest/v1/projects.locations.models.md) 资源参考文档
  - [`endpoint`](../../reference/rest/v1/projects.locations.endpoints.md) 资源参考文档

## 版本历史记录和版本说明

如需详细了解 Google Cloud 流水线组件 SDK 的版本历史记录和更改，请参阅[Google Cloud 流水线组件 SDK 版本说明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技术支持联系人

如果您有任何疑问，请联系 [kubeflow-pipelines-components@google.com](mailto:%20kubeflow-pipelines-components@google.com)。
