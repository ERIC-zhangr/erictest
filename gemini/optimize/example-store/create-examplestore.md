---
title: "创建或重复使用存储区示例实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore?hl=zh-cn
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
>  如需了解详情，请参阅
> [发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本页面介绍了如何创建新的 Example Store 实例或重复使用现有的 Example Store 实例。您可以在开发 LLM 应用时将示例存储在 Example Store 中，并动态检索这些示例以在 LLM 提示中使用。

如需使用少样本示例来训练 LLM 或代理，您必须先为您的项目和位置创建或重复使用 Example Store 实例，然后将示例上传到相应实例。

对于每个项目和位置，您最多可以有 50 个 Example Store 实例。创建 Example Store 实例后，您可以在多个 LLM 应用和代理之间共享该实例。

您可以通过以下两种方式预配 Example Store 实例：

- **创建新的 Example Store 实例**：创建新的 Example Store 实例时，您需要指定嵌入模型，Example Store 会使用该模型来确定哪些示例与用户的查询相关。Example Store 支持以下嵌入模型：

  创建 Example Store 实例后，您无法更改嵌入模型。如果您想使用其他嵌入模型，则必须创建另一个 Example Store 实例。如需详细了解文本嵌入，请参阅[获取文本嵌入](../../models/embeddings/get-text-embeddings.md)。

  - `text-embedding-005`
  - `text-multilingual-embedding-002`

- **重复使用现有的 Example Store 实例**：Example Store 实例设计为可供多个代理使用，因此您可以在不同的 LLM 应用中访问存储的示例。重复使用现有的 Example Store 实例时，您无法更改嵌入模型。

## 前提条件

在使用本页面上的 Python 示例之前，请在本地 Python 环境中安装并初始化 Agent Platform SDK。

1. 运行以下命令以安装适用于 Example Store 的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform>=1.87.0
   ```
2. 使用以下代码示例导入并初始化适用于 Example Store 的 SDK。

   ```python
   import vertexai
   from vertexai.preview import example_stores

   vertexai.init(
     project="PROJECT_ID",
     location="LOCATION"
   )
   ```

   替换以下内容：

  - `PROJECT_ID`：您的项目 ID。
  - `LOCATION`：您的区域。 仅支持 `us-central1`。

## 创建 Example Store 实例

使用以下示例可为指定项目和位置创建 Example Store 实例。请注意，创建 Example Store 实例需要几分钟时间。

### Python

试用此示例之前，请按照 Python 设置说明进行操作，请参阅
 [Agent Platform 快速入门：使用 客户端库](../../machine-learning/start/client-libraries.md)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅

 [为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
import vertexai
from vertexai.preview import example_stores

vertexai.init(
    project="PROJECT_ID",
    location="LOCATION"
)

my_example_store = example_stores.ExampleStore.create(
    example_store_config=example_stores.ExampleStoreConfig(
        vertex_embedding_model="EMBEDDING_MODEL"
    )
)
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：要在其中创建示例商店的区域。仅支持区域 `us-central1`。
- `EMBEDDING_MODEL`：Example Store 实例用于确定哪些示例与用户查询相关的嵌入模型。Example Store 支持以下嵌入模型：

  - `text-embedding-005`
  - `text-multilingual-embedding-002`

### REST

如需创建 [`ExampleStore`](../../reference/rest/v1beta1/projects.locations.exampleStores.md) 资源，请使用 [`exampleStores.create`](../../reference/rest/v1beta1/projects.locations.exampleStores/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：要在其中创建 Example Store 实例的区域。仅支持区域 `us-central1`。
- `DISPLAY_NAME`：Example Store 实例的名称。
- `EMBEDDING_MODEL`：Example Store 实例用于确定哪些示例与用户查询相关的嵌入模型。Example Store 支持以下嵌入模型：

  - `textembedding-gecko@003`
  - `text-embedding-004`
  - `text-multilingual-embedding-002`

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores
```

请求 JSON 正文：

```
{
  "display_name": "DISPLAY_NAME",
  "example_store_config": {"vertex_embedding_model": EMBEDDING_MODEL}
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores" | Select-Object -Expand Content
```

您应该会收到类似以下内容的 JSON 响应，其中 `EXAMPLE_STORE_ID` 表示 Example Store 实例的 ID。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID/operations/",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateExampleStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2024-10-10T02:06:10.417111Z",
      "updateTime": "2024-10-10T02:06:10.417111Z"
    }
  }
}
```

## 重复使用现有的 Example Store 实例

使用以下示例可对指定项目和位置重复使用现有的 Example Store 实例。

### Python

试用此示例之前，请按照 Python 设置说明进行操作，请参阅
 [Agent Platform 快速入门：使用 客户端库](../../machine-learning/start/client-libraries.md)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅

 [为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
import vertexai
from vertexai.preview import example_stores

vertexai.init(
    project="PROJECT_ID",
    location="LOCATION"
)

example_store = example_stores.ExampleStore(
    "EXAMPLE_STORE_NAME")
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：要在其中创建示例商店的区域。仅支持区域 `us-central1`。
- `EXAMPLE_STORE_NAME`：要重复使用的 Example Store 实例的名称。

## 后续步骤

- [将示例上传到 Example Store 实例。](upload-examples.md)
