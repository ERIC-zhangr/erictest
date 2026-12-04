---
title: "创建在线存储区实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore?hl=zh-cn
---

如需设置在线传送，您需要先为 Bigtable 在线传送或优化的在线传送（[已弃用](https://docs.cloud.google.com/vertex-ai/docs/deprecations?hl=zh-cn)）创建在线存储区实例。

请注意，创建在线存储区时，选择 Bigtable 在线传送或优化的在线传送后，您便无法更改在线传送的类型。但是，您可以更改为优化的在线传送创建的在线存储区实例的服务端点配置。

创建在线存储区后，您可以[添加特征视图](create-featureview.md)，并将这些特征视图与 BigQuery 中的特征数据源关联。

您可以在创建网店实例时指定[客户管理的加密密钥 (CMEK)](../../general/cmek.md)，以加密网店实例。只有 Bigtable 在线传送支持使用 CMEK 进行加密。如需详细了解使用 CMEK 的好处，以及了解 CMEK 是否适合您的在线存储区，请参阅[使用 CMEK 的好处](../../general/cmek.md#benefits)。

使用 CMEK 可能会产生额外的使用费用，具体取决于所使用的密钥类型。如需详细了解价格，请参阅 [Cloud Key Management Service 价格](https://cloud.google.com/kms/pricing?hl=zh-cn)。

## 准备工作

向 Gemini Enterprise Agent Platform 进行身份验证，除非您已完成此操作。

选择标签页以了解您打算如何使用本页面上的示例：

### 控制台

当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

### Python

如需在本地开发环境中使用本页面上的 Python 示例，请安装并初始化 gcloud CLI，然后使用您的用户凭证设置应用默认凭据。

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

## 为 Bigtable 在线传送创建在线存储区

使用 Bigtable 在线传送时，您可以选择使用 [CMEK](../../general/cmek.md) 对在线存储区进行加密。

### 为 Bigtable 在线传送创建不使用 CMEK 的在线存储区

如需为具有自动扩缩的 Bigtable 在线传送创建在线存储区实例，而不指定 CMEK，请使用 Google Cloud 控制台或 REST API。

> **注意**：Bigtable 在线传送不支持嵌入。如果您想提供嵌入，请改用 [Vector Search](../../../build/vector-search/overview.md)。

### 控制台

请按照以下说明使用 Google Cloud 控制台为 Bigtable 在线传送创建在线存储区。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往 **Feature Store** 页面。

   [转到 Feature Store 页面](https://console.cloud.google.com/agent-platform/feature-store?hl=zh-cn)
2. 点击**在线存储区**以转到**在线存储区**部分。
3. 点击**创建**，打开**创建在线存储区**页面。
4. 指定在线存储区的名称。
5. 可选：若要添加标签，请点击**添加标签**，然后指定标签名称和值。您可以为在线存储区添加多个标签。
6. 在**为您的在线存储区选择存储解决方案**字段中，点击 **Bigtable**。
7. 根据需要修改**节点数下限**、**节点数上限**和 **CPU 利用率目标**。
8. 点击**创建**。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

def create_bigtable_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_bigtable_store(
        feature_online_store_id
    )
    return fos
```

- `project`：您的项目 ID。
- `location`：在线存储区所在的区域，例如 `us-central1`。
- `feature_online_store_id`：新 `FeatureOnlineStore` 实例的名称。

### REST

如需创建 [`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源，请使用 [featureOnlineStores.create](../../../reference/rest/v1/projects.locations.featureOnlineStores/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：要在其中创建在线存储区的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：新的在线存储区实例的名称。
- `BOOLEAN`（可选）：如需创建支持嵌入管理的在线存储区，请输入 `true`。默认值为 `false`。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```

请求 JSON 正文：

```
{
  "bigtable": {
    "auto_scaling": {
      "min_node_count": 1,
      "max_node_count": 3,
      "cpu_utilization_target": 50
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

### 创建使用 CMEK 的在线存储区

按照以下步骤创建在线存储区实例，用于通过 CMEK 加密的 Bigtable 在线传送。

使用 CMEK 加密可能会产生额外的使用费用，具体取决于所使用的密钥类型。如需详细了解价格，请参阅 [Cloud KMS 价格](https://cloud.google.com/kms/pricing?hl=zh-cn)。

> **注意**：Bigtable 在线传送不支持嵌入。如果您想提供嵌入，请改用 [Vector Search](../../../build/vector-search/overview.md)。

1. [使用 Cloud KMS 配置客户管理的加密密钥。](../../general/cmek.md#configure-cmek)
2. 如需创建 [`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源，请使用 [featureOnlineStores.create](../../../reference/rest/v1/projects.locations.featureOnlineStores/create.md) 方法发送以下 `POST` 请求并指定 CMEK。

   在使用任何请求数据之前，请先进行以下替换：

   HTTP 方法和网址：

   ```
   POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
   ```

   请求 JSON 正文：

   ```
   {
     "bigtable": {
       "auto_scaling": {
         "min_node_count": 1,
         "max_node_count": 3,
         "cpu_utilization_target": 50
       }
     },
     "encryption_spec": {
       "kms_key_name": "KEY_NAME"
     }
   }
   ```

   如需发送请求，请选择以下方式之一：

   #### curl

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
   ```

   #### PowerShell

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

   将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

   ```
   $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
   ```

   您应该收到类似以下内容的 JSON 响应：

   ```
   {
     "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
     "metadata": {
       "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
       "genericMetadata": {
         "createTime": "2023-09-18T17:49:23.847496Z",
         "updateTime": "2023-09-18T17:49:23.847496Z"
       }
     }
   }
   ```

  - `LOCATION_ID`：要在其中创建在线存储区的区域，例如 `us-central1`。
  - `PROJECT_ID`：您的项目 ID。
  - `FEATUREONLINESTORE_NAME`：新的在线存储区实例的名称。
  - `BOOLEAN`（可选）：如需创建支持嵌入管理的在线存储区，请输入 `true`。默认值为 `false`。
  - `KEY_NAME`：您要用于此元数据存储区的加密密钥的名称。

## 为优化的在线传送创建在线存储区

> Gemini Enterprise Agent Platform Feature Store 优化在线传送功能已弃用。
>  自 2026 年 5 月 17 日起，我们将不再添加新功能，仅提供关键补丁。2027 年 2 月 17 日，该功能将完全停用，API 将不再可用。
>
>
>
>
> 如需缩短延迟时间并优化费用，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效存储和提供嵌入，请使用专用的 [Vector Search](../../../build/vector-search/overview.md)。

使用优化的在线传送时，您可以将网店配置为从公共端点或专用 Private Service Connect 端点传送特征。

### 为通过公共端点进行优化的在线传送创建在线存储区

使用以下示例创建在线存储区，用于通过公共端点进行优化的在线传送。

### 控制台

请按照以下说明使用 Google Cloud 控制台为优化的在线传送创建在线存储区。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往 **Feature Store** 页面。

   [转到 Feature Store 页面](https://console.cloud.google.com/agent-platform/feature-store?hl=zh-cn)
2. 点击**在线存储区**以转到**在线存储区**部分。
3. 点击**创建**，打开**创建在线存储区**页面。
4. 指定在线存储区的名称。
5. 可选：若要添加标签，请点击**添加标签**，然后指定标签名称和值。您可以为在线存储区添加多个标签。
6. 在**为您的在线存储区选择存储解决方案**字段中，点击**优化**。
7. 点击**创建**。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

def create_optimized_public_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_optimized_store(
        feature_online_store_id
    )
    return fos
```

- `project`：您的项目 ID。
- `location`：要在其中创建 `FeatureOnlineStore` 实例的区域，例如 `us-central1`。
- `feature_online_store_id`：新 `FeatureOnlineStore` 实例的名称。

### REST

如需创建在线存储区实例，请使用 [featureOnlineStores.create](../../../reference/rest/v1/projects.locations.featureOnlineStores/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：要在其中创建 `FeatureOnlineStore` 实例的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：新 `FeatureOnlineStore` 实例的名称。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```

请求 JSON 正文：

```
{
  "optimized": {}
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

### 为通过 Private Service Connect 端点进行优化的在线传送创建在线存储区

使用以下示例为通过 [Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn) 进行优化的在线传送创建在线存储区。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from typing import List

from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

def create_optimized_private_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
    project_allowlist: List[str],
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_optimized_store(
        name=feature_online_store_id,
        enable_private_service_connect=True,
        project_allowlist=project_allowlist,
    )
    return fos
```

- `project`：您的项目 ID。
- `location`：要在其中创建 `FeatureOnlineStore` 实例的区域，例如 `us-central1`。
- `feature_online_store_id`：新 `FeatureOnlineStore` 实例的名称。
- `project_allowlist`：要列入 Private Service Connect (PSC) 许可名单的项目名称列表。

### REST

如需创建在线存储区实例，请使用 [featureOnlineStores.create](../../../reference/rest/v1/projects.locations.featureOnlineStores/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：要在其中创建 `FeatureOnlineStore` 实例的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：新 `FeatureOnlineStore` 实例的名称。
- `PROJECT_NAMES`：要列入 Private Service Connect (PSC) 许可名单的项目名称列表。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```

请求 JSON 正文：

```
{
  "optimized": {},
  "dedicated_serving_endpoint": {
    "private_service_connect_config": {
      "enable_private_service_connect": true,
      "project_allowlist": ["PROJECT_NAMES"]
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

## 后续步骤

- 了解如何[创建特征视图](create-featureview.md)。
- 了解如何[更新在线存储区](update-onlinestore.md)。
