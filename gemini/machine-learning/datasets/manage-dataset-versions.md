---
title: "管理图片数据集版本（仅限 API）"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/manage-dataset-versions?hl=zh-cn
---

> **预览版**
>
>
>
>
> [此产品或功能受服务专用条款的“通用服务条款”部分中的“正式发布前产品条款”的约束。](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅
> [发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **注意**： 此功能仅适用于图片数据集，并且只能通过 Gemini Enterprise Agent Platform REST API 访问。它面向需要以编程方式进行版本控制以实现沿袭和可重现性的高级用户。

借助 Gemini Enterprise Agent Platform，您可以为数据集创建版本。此功能可用于可重复性、可追溯性和数据集沿袭管理。

您可以为图片数据集创建版本。创建数据集版本时，如果不存在
[BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction?hl=zh-cn)数据集，Agent Platform 会创建一个。
BigQuery 数据集存储关联 Gemini Enterprise Agent Platform 数据集的所有版本。

恢复版本时，您会覆盖关联的数据集。在恢复操作结束之前，数据集暂时不适用于其他请求。

## 创建数据集版本

您可以使用 Agent Platform API 创建数据集版本。
请按照相应标签页中的步骤操作：

### REST

### 获取数据集的 ID

如需创建版本，您必须知道数据集的数字 ID。
如果您知道数据集的显示名，但不知道 ID，请展开以下部分，了解如何使用 API 获取 ID：

#### 从数据集的显示名称获取 `Dataset` ID

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION`：`Dataset` 的存储位置。例如 `us-central1`。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `DATASET_DISPLAY_NAME`：`Dataset` 的显示名。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME"
```

#### PowerShell

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME" | Select-Object -Expand Content
```

以下示例响应已使用 `...` 截断，以强调您可以在何处找到您的 `Dataset` 的 ID，即取代 `DATASET_ID` 的编号。

```
{
  "datasets": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID",
      "displayName": "DATASET_DISPLAY_NAME",
      ...
    }
  ]
}
```

或者，您也可以通过 Google Cloud 控制台获取数据集的 ID：
前往 Agent Platform **数据集** 页面，然后在
**ID** 列中找到该编号。

[转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION`：存储数据集版本的区域。
  例如 `us-central`。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `DATASET_ID`：数据集的数字 ID。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d "" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions"
```

#### PowerShell

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetVersionOperationMetadata",
    "genericMetadata": {
      "createTime": "2021-02-17T00:54:58.827429Z",
      "updateTime": "2021-02-17T00:54:58.827429Z"
    },
  }
}
```

某些请求会启动需要一些时间才能完成的长时间运行的操作。这些请求会返回操作名称，您可以使用该名称查看操作状态或取消操作。Agent Platform 提供辅助方法来调用长时间运行的操作。如需了解详情，请参阅[处理长时间运行的操作](../general/long-running-operations.md)。

## 恢复数据集版本

您可以使用 Agent Platform API 恢复数据集版本。
请按照相应标签页中的步骤操作：

### REST

### 获取数据集版本的 ID

如需恢复某个版本，您必须知道该版本的数字 ID。
您可以使用以下 API 列出所有数据集版本：

#### 列出 `Dataset` 的 `DatasetVersion`

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION`：存储数据集版本的区域。
  例如 `us-central`。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `DATASET_ID`：数据集的数字 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions"
```

#### PowerShell

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions" | Select-Object -Expand Content
```

以下示例响应已使用 `...` 截断，以强调您可以在何处找到数据集版本的 ID，即取代 `DATASET_VERSION_ID` 的编号。

```
{
  "datasetVersions": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID",
      ...
    }
  ]
}
```

在使用任何请求数据之前，
请先进行以下替换：

- `LOCATION`：存储数据集版本的区域。
  例如 `us-central`。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `DATASET_ID`：数据集的数字 ID。
- `DATASET_VERSION_ID`：数据集版本的数字 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore"
```

#### PowerShell

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.RestoreDatasetVersionOperationMetadata",
    "genericMetadata": {
      "createTime": "2021-02-17T00:54:58.827429Z",
      "updateTime": "2021-02-17T00:54:58.827429Z"
    },
  }
}
```

某些请求会启动需要一些时间才能完成的长时间运行的操作。这些请求会返回操作名称，您可以使用该名称查看操作状态或取消操作。Agent Platform 提供辅助方法来调用长时间运行的操作。如需了解详情，请参阅[处理长时间运行的操作](../general/long-running-operations.md)。

## 后续步骤

详细了解如何在 [Agent Platform](../training/using-managed-datasets.md) 中使用数据集。
