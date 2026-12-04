---
title: "使用嵌入进行搜索"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search?hl=zh-cn
---

> Gemini Enterprise Agent Platform Feature Store 优化在线传送已弃用。自 2026 年 5 月 17 日起，我们将不再添加新功能，仅提供关键补丁。此功能将于 2027 年 2 月 17 日全面停用，届时 API 将无法再使用。
>
>
>
>
> 如需改进延迟时间和费用优化，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效地存储和提供嵌入，请使用专门构建的 [Vector Search](../../../build/vector-search/overview.md)。

对于为优化在线传送创建的在线存储区实例，您可以执行矢量相似性搜索来检索在语义上相似或相关的实体（也称为近似最近邻）的列表。您可以根据实体 ID 或嵌入进行搜索。

根据为在线存储区实例配置的端点类型，您可以执行以下任一操作：

- [使用公共端点搜索最近邻匹配项](../../../index.md#public-endpoint)：仅当配置了在线存储区以便从公共端点进行优化在线传送时，才选择此选项。
- [使用 Private Service Connect 端点搜索最近邻匹配项](../../../index.md#private-endpoint)：仅当配置了在线存储区以便通过 Private Service Connect 从专用传送端点进行优化在线传送时，才选择此选项。

## 准备工作

要搜索近似最近邻，首先需要执行以下操作：

- 通过添加 `embedding` 列，设置 BigQuery 数据源以支持嵌入。（可选）添加过滤和数量上限列。如需了解详情，请参阅[数据源准备准则](prepare-data-source.md#guidelines)。
- [为优化在线传送创建在线存储区实例](create-onlinestore.md#create_fos_optimized)。
- 通过直接关联 BigQuery 数据源，创建支持嵌入的特征视图。在创建特征视图时指定 `embedding` 列。如需详细了解如何创建支持嵌入的特征视图，请参阅[为特征视图配置向量检索](create-featureview.md#configure-vectorretrieval)。
- 如果您想使用 Private Service Connect 端点搜索最近邻匹配项，请安装或升级到最新版本的 Python SDK。运行以下命令：
  `pip3 install --upgrade --quiet google-cloud-aiplatform`
- 按照以下说明向 Agent Platform 进行身份验证，除非您已完成此操作。

  选择标签页以了解您打算如何使用本页面上的示例：

  ### Python

  如需在本地开发环境中使用本页面上的 Python 示例，请安装并初始化 gcloud CLI，然后使用您的用户凭据设置应用默认凭据。

  1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。
  2. 如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
  3. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

     ```bash
     gcloud auth application-default login
     ```

     如果您使用的是 Cloud Shell，则无需执行此操作。

     如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

  如需了解详情，请参阅[为本地开发环境设置身份验证](../../authentication.md#local-development)。

  ### REST

  如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

  如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 使用公共端点搜索最近邻匹配项

如果您已将在线存储区实例配置为使用来自公共端点的优化在线传送来传送特征值，则必须执行以下操作才能检索近似最近邻匹配项：

1. [检索在线存储区的公共端点域名](../../../index.md#retrieve-publicendpoint)
2. [检索嵌入或实体的最近邻匹配项](../../../index.md#search-embeddingvalue)

### 检索在线存储区的公共端点域名

当您为优化在线传送创建在线存储区实例时，Vertex AI Feature Store 会为在线存储区生成公共端点域名。必须先从在线存储区详细信息中检索公共端点域名，然后才能开始从在线存储区中的特征视图搜索最近邻。

使用以下示例检索在线存储区实例的详细信息。

### REST

如需检索项目中 [`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源的详细信息，请使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法发送 `GET` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：在线存储区实例的名称。

HTTP 方法和网址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME_1",
  "createTime": "2023-09-06T23:25:04.256314Z",
  "updateTime": "2023-09-06T23:25:04.256314Z",
  "etag": "AMEw9yMgoV0bAsYuKwVxz4Y7lOmxV7riNVHg217KaQAKORqvdqGCrQ1DIt8yHgoGXf8=",
  "state": "STABLE",
  "dedicatedServingEndpoint": {
    "publicEndpointDomainName": "PUBLIC_ENDPOINT_DOMAIN_NAME"
  },
  "optimized": {}
}
```

您需要来自响应的 `PUBLIC_ENDPOINT_DOMAIN_NAME` 才能在接下来的步骤中检索近似最近邻。

### 使用公共端点检索近似最近邻

检索在线存储区的公共端点域名后，您可以使用该域名来搜索嵌入或实体的近似最近邻。

#### 检索嵌入的近似最近邻

使用以下示例，可在使用公共端点时通过指定嵌入来搜索语义相关实体。

### REST

如需搜索嵌入的最近邻，请使用 [featureViews.searchNearestEntities](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PUBLIC_ENDPOINT_DOMAIN_NAME`：您使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法检索的在线存储区实例的公共端点域名。
- `PROJECT_ID`：您的项目 ID。
- `LOCATION_ID`：在线存储区实例所在的区域，例如 `us-central1`。
- `FEATUREONLINESTORE_NAME`：包含您要在其中搜索近似最近邻匹配项的特征视图的在线存储区实例的名称。
- `FEATUREVIEW_NAME`：您要在其中搜索近似最近邻匹配项的特征视图的名称。
- `EMBEDDING`：要为其检索近似最近邻匹配项的嵌入。嵌入由 `double` 值数组表示。
- `RETURN_FULL_ENTITY`（可选）：指定要在响应中包含还是排除实体的特征。如需在响应中添加特征以及实体，请输入 `true`。默认值为 `false`。
- `NEIGHBOR_COUNT`：要检索的近似最近邻的数量。

HTTP 方法和网址：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities
```

请求 JSON 正文：

```
{
  "query": {
    "embedding": {
      "value": EMBEDDING
    },
    "neighbor_count": NEIGHBOR_COUNT
  },
  "return_full_entity": RETURN_FULL_ENTITY
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "nearestNeighbors": {
    "neighbors": [
    {
      "entityId": "305281",
      "distance": -41.115459442138672
    },
    {
      "entityId": "80280",
      "distance": -38.703567504882812
    },
    {
      "entityId": "80280",
      "distance":-38.703567504882812
    },
    {
      "entityId": "903779",
      "distance": -38.214759826660156
    },
    {
      "entityId": "1008145",
      "distance": -36.271354675292969
    },
    {
      "entityId": "606431",
      "distance": -34.791431427001953
    } ]
  }
}
```

#### 检索实体的近似最近邻

使用以下示例，可在使用公共端点时通过指定实体 ID 来搜索语义相关实体。

### REST

如需搜索实体 ID 的最近邻，请使用 [featureViews.searchNearestEntities](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PUBLIC_ENDPOINT_DOMAIN_NAME`：您使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法检索的在线存储区实例的公共端点域名。
- `PROJECT_ID`：您的项目 ID。
- `LOCATION_ID`：在线存储区实例所在的区域，例如 `us-central1`。
- `FEATUREONLINESTORE_NAME`：包含您要在其中搜索近似最近邻匹配项的特征视图的在线存储区实例的名称。
- `FEATUREVIEW_NAME`：您要在其中搜索近似最近邻匹配项的特征视图的名称。
- `ENTITY_ID`：您要检索其近似最近邻匹配项的实体的实体 ID。
- `RETURN_FULL_ENTITY`（可选）：指定要在响应中包含还是排除实体的特征。如需在响应中添加特征以及实体，请输入 `true`。默认值为 `false`。
- `NEIGHBOR_COUNT`：要检索的近似最近邻的数量。

HTTP 方法和网址：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities
```

请求 JSON 正文：

```
{
  "query": {
    "entity_id": ENTITY_ID,
    "neighbor_count": NEIGHBOR_COUNT
  },
  "return_full_entity": RETURN_FULL_ENTITY
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "nearestNeighbors": {
    "neighbors": [
    {
      "entityId": "305281",
      "distance": -41.115459442138672
    },
    {
      "entityId": "80280",
      "distance": -38.703567504882812
    },
    {
      "entityId": "80280",
      "distance":-38.703567504882812
    },
    {
      "entityId": "903779",
      "distance": -38.214759826660156
    },
    {
      "entityId": "1008145",
      "distance": -36.271354675292969
    },
    {
      "entityId": "606431",
      "distance": -34.791431427001953
    } ]
  }
}
```

## 使用 Private Service Connect 端点搜索最近邻匹配项

如果您已将在线存储区实例配置为使用来自 Private Service Connect 端点的优化在线传送来传送特征值，则必须执行以下操作才能检索近似最近邻匹配项：

1. [检索在线存储区的服务连接字符串。](../../../index.md#private-serviceattachmentstring)
2. [将 Private Service Connect 的端点添加到您的网络配置。](../../../index.md#private-addendpoint)
3. [通过 gRPC 连接到 Private Service Connect 端点。](../../../index.md#private-connect)
4. [检索嵌入或实体的最近邻匹配项](../../../index.md#private-search-embeddingvalue)

### 检索在线存储区的服务连接字符串

在创建在线存储区实例以便使用 Private Service Connect 端点进行优化在线传送时，Vertex AI Feature Store 会生成服务连接字符串。您可以从在线存储区详情中检索服务连接字符串，并使用此字符串设置 Private Service Connect 端点。

使用以下示例检索在线存储区实例的详细信息。

### REST

如需检索项目中 [`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源的详细信息，请使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法发送 `GET` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：在线存储区实例的名称。

HTTP 方法和网址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME_1",
  "createTime": "2023-09-06T23:25:04.256314Z",
  "updateTime": "2023-09-06T23:25:04.256314Z",
  "etag": "AMEw9yMgoV0bAsYuKwVxz4Y7lOmxV7riNVHg217KaQAKORqvdqGCrQ1DIt8yHgoGXf8=",
  "state": "STABLE",
  "dedicatedServingEndpoint": {
    "privateServiceConnectConfig": {
      "enablePrivateServiceConnect": "true",
      "projectAllowlist": [
        "PROJECT_NAME"
      ]
    },
    serviceAttachment: "SERVICE_ATTACHMENT_STRING"
  },
  "optimized": {}
}
```

您需要来自响应的 `SERVICE_ATTACHMENT_STRING` 才能在接下来的步骤中提取特征值。

### 为 Private Service Connect 添加端点

如需将用于优化在线传送的 Private Service Connect 端点添加到您的网络配置，请执行以下步骤：

1. 在 Google Cloud 控制台中，选择包含在线存储区实例的项目。
2. 通过将 `SERVICE_ATTACHMENT_STRING` 指定为**目标服务**，[为 Private Service Connect 创建端点](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn#create-endpoint)。

创建端点后，它将显示在 **Private Service Connect** 页面上的**已连接的端点**标签页中。端点的 IP 地址会显示在 **IP 地址**列中。

[转到“已连接的端点”标签页](https://console.cloud.google.com/net-services/psc?hl=zh-cn)

在下一步中，您需要使用此 IP 地址，通过 gRPC 将在线存储区实例的端点连接到 Private Service Connect 端点。

### 通过 gRPC 连接到 Private Service Connect 端点

> **注意**：如需完成此步骤，您必须安装或升级到最新版本的 Python SDK，如[准备工作](../../../index.md#before-you-begin)部分中所述。

使用以下代码示例通过 gRPC 连接到为在线存储区创建的 Private Service Connect 端点。

### Python

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.services.feature_online_store_service.transports.grpc import FeatureOnlineStoreServiceGrpcTransport
import grpc

data_client = FeatureOnlineStoreServiceClient(
  transport = FeatureOnlineStoreServiceGrpcTransport(
    # Add the IP address of the Endpoint you just created.
    channel = grpc.insecure_channel("ENDPOINT_IP:10002")
  )
)
```

替换以下内容：

- `ENDPOINT_IP`：端点在 **Private Service Connect** 页面上的 **IP 地址**列中。

### 使用 Private Service Connect 端点检索近似最近邻

通过 gRPC 连接到 Private Service Connect 端点后，您可以搜索嵌入或实体的近似最近邻。

#### 检索嵌入的近似最近邻

使用以下示例，可在使用专用端点时通过指定嵌入来搜索语义相关实体。

### Python

```python
data_client.search_nearest_entities(
  request=feature_online_store_service_pb2.SearchNearestEntitiesRequest(
      feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      query=feature_online_store_service_pb2.NearestNeighborQuery(
          embedding = "EMBEDDING",
          neighbor_count = NEIGHBOR_COUNT,
      ),
      return_full_entity=RETURN_FULL_ENTITY
  ))
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：您要在其中搜索近似最近邻匹配项的特征视图的名称。
- `EMBEDDING`：要为其检索近似最近邻匹配项的嵌入。嵌入由 `double` 值数组表示。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON 键值对和 proto `Struct` 格式。请注意，proto `Struct` 格式不支持字节特征值类型。如果要提取字节格式的特征值，可使用 JSON 作为响应格式。
- `RETURN_FULL_ENTITY`（可选）：指定要在响应中包含还是排除实体的特征。如需在响应中包含特征以及实体，请输入 `true`。默认值为 `false`。
- `NEIGHBOR_COUNT`：要检索的近似最近邻的数量。

#### 检索实体的近似最近邻

使用以下示例，可在使用专用端点时通过指定实体 ID 来搜索语义相关实体。

### Python

```python
data_client.search_nearest_entities(
  request=feature_online_store_service_pb2.SearchNearestEntitiesRequest(
      feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      query=feature_online_store_service_pb2.NearestNeighborQuery(
          entity_id = "ENTITY_ID",
          neighbor_count = NEIGHBOR_COUNT,
      ),
      return_full_entity=RETURN_FULL_ENTITY
  ))
 ```
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：您要在其中搜索近似最近邻匹配项的特征视图的名称。
- `ENTITY_ID`：您要检索其近似最近邻匹配项的实体的实体 ID。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON 键值对和 proto `Struct` 格式。请注意，proto `Struct` 格式不支持字节特征值类型。如果要提取字节格式的特征值，可使用 JSON 作为响应格式。
- `RETURN_FULL_ENTITY`（可选）：指定要在响应中包含还是排除实体的特征。如需在响应中包含特征以及实体，请输入 `true`。默认值为 `false`。
- `NEIGHBOR_COUNT`：要检索的近似最近邻的数量。

> **注意：**如果您在同步失败后遇到传送错误，请联系[支持](https://cloud.google.com/support-hub?hl=zh-cn)。
