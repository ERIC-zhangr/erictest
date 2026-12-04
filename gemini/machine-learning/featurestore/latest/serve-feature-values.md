---
title: "从在线存储区传送特征"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values?hl=zh-cn
---

借助 Vertex AI Feature Store，您可以从在线存储区中的特征视图实时在线传送特征值。例如，您可以从特征视图提供特征值以进行在线预测。 特征视图必须至少同步一次，然后您才能从该特征在线传送特征。

如果特征视图是根据特征组和特征定义的，则 Vertex AI Feature Store 会提取与特定实体 ID 对应的最新特征值。如果 ID 列中有多条记录具有相同的值，Vertex AI Feature Store 会根据 `feature_timestamp` 列提取最新的非 null 特征值。

如果特征视图与 BigQuery 数据源直接关联，而不与特征组和特征关联，则 Vertex AI Feature Store 会从数据源中提取所有特征值。在这种情况下，数据源中的每一行都必须包含唯一 ID。

根据在线存储区配置的在线传送类型，您可以通过以下任一方式提供特征值：

- [使用 Bigtable 在线传送提取特征值](../../../index.md#bigtable_serving)：只有当在线存储区配置了 Bigtable 在线传送时，才选择此选项。
- [使用优化的在线传送（已弃用）和公共端点来提取特征值](../../../index.md#optimized_serving_public)：仅当在线网店配置为从公共端点优化在线传送（[已弃用](https://docs.cloud.google.com/vertex-ai/docs/deprecations?hl=zh-cn)）时，才选择此选项。
- [使用 Private Service Connect 端点的优化在线传送（已弃用）提取特征值](../../../index.md#optimized_serving_private)：只有当在线存储区配置了通过 Private Service Connect 实现的专用传送端点的优化在线传送（[已弃用](https://docs.cloud.google.com/vertex-ai/docs/deprecations?hl=zh-cn)）时，才选择此选项。

## 准备工作

向 Gemini Enterprise Agent Platform 进行身份验证，除非您已完成此操作。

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

## 使用 Bigtable 在线传送提取特征值

您可以使用 Bigtable 在线传送来执行以下操作：

- [通过指定单个实体 ID 来提取特征值](../../../index.md#bigtable_single_entity)
- [提取一组实体的特征值](../../../index.md#bigtable_multiple_entities)（预览版）

### 提取单个实体的特征值

如果您的特征视图只有一个实体 ID 列，那么您可以通过指定该列中包含的值来提供特征。不过，如果特征视图具有多个实体 ID 列，那么您可以通过指定这些列中的值来构成特征记录的唯一实体 ID，从而找到特征记录。

#### 从只有一个实体 ID 列的特征视图中提取特征值

使用以下示例可提取特定实体 ID 的特征值，其中特征视图只有一个实体 ID 列。

### REST

若要从 [`FeatureView`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView) 实例中获取特定实体 ID 的所有最新特征值，可以使用 [featureViews.fetchFeatureValues](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md) 方法发送一个 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID`：要从中传送最新特征值的特征记录中的 ID 列值。
- `FORMAT`（可选）：要用于提取特征值的格式。
      可支持以下格式：

  - `KEY_VALUE`
  - `PROTO_STRUCT`

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```

请求 JSON 正文：

```
{
  data_key: { key: "ENTITY_ID" },
  data_format: "FORMAT"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> **注意：**您需要安装或升级到最新版本的 Python SDK 才能完成此步骤。如需执行此操作，请运行以下命令：
>
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。
>
> 如需详细了解如何使用 Python SDK 进行在线传送，请参阅[使用 Bigtable 在线传送笔记本教程进行 BigQuery 数据的在线特征传送和提取](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb)

以下示例使用 Bigtable 在线传送功能根据特定实体 ID 提取特征值。

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read("ENTITY_ID")
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID`：要提供最新特征值的 ID 列的值。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON `KEY_VALUE` 对和 proto `PROTO_STRUCT` 格式。

#### 从具有多个实体 ID 列的特征视图中提取特征值

使用以下示例可提取特定实体 ID 的特征值，其中特征视图具有多个实体 ID 列。

### REST

若要从 [`FeatureView`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView) 实例中获取特定实体 ID 的所有最新特征值，可以使用 [featureViews.fetchFeatureValues](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md) 方法发送一个 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID_PART_1`、`ENTITY_ID_PART_2` 和 `ENTITY_ID_PART_3`：为特征视图配置的实体 ID 列中的实体 ID 部分。这些部分构成特征记录的唯一实体 ID。
- `FORMAT`（可选）：要用于提取特征值的格式。
      可支持以下格式：

  - `KEY_VALUE`
  - `PROTO_STRUCT`

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```

请求 JSON 正文：

```
{
  data_key: { composite_key: { parts: ["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"] } },
  data_format: "FORMAT"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> **注意：**您需要安装或升级到最新版本的 Python SDK 才能完成此步骤。如需执行此操作，请运行以下命令：
>
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。
>
> 如需详细了解如何使用 Python SDK 进行在线传送，请参阅[使用 Bigtable 在线传送笔记本教程进行 BigQuery 数据的在线特征传送和提取](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb)

以下示例使用 Bigtable 在线传送功能根据特定实体 ID 提取特征值。

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read(["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"])
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID_PART_1`、`ENTITY_ID_PART_2` 和 `ENTITY_ID_PART_3`：为特征视图配置的实体 ID 列中的实体 ID 部分。这些部分构成特征记录的唯一实体 ID。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON `KEY_VALUE` 对和 proto `PROTO_STRUCT` 格式。

### 提取一组实体的特征值

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

以下示例使用 Bigtable 在线传送从多个实体 ID 列中指定一组 ID 来提取特征值。

### REST

若要从 [`FeatureView`](../../../reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView) 实例中获取特定实体 ID 的所有最新特征值，可以使用 [featureViews.streamingFetchFeatureValues](../../../reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues.md) 方法发送一个 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID_1`、`ENTITY_ID_2`、`ENTITY_ID_3` 和 `ENTITY_ID_4`：要从中传送最新特征值的特征记录中 ID 列内的一组值。请注意，将实体 ID 分组为请求中的多个嵌套列表有助于减少延迟时间，因为 Vertex AI Feature Store 会为每个嵌套的 ID 列表执行单独的读取操作。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues
```

请求 JSON 正文：

```
[
  {
    data_keys: [{key: "ENTITY_ID_1"}, {key: "ENTITY_ID_2"}],
    feature_view: "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  },
  {
    data_keys: [{key: "ENTITY_ID_3"}, {key: "ENTITY_ID_4"}],
    feature_view: "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  }
]
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
[data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_04"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631694494000000
      }
    }
  }
  data_key {
    key: "eve"
  }
}
, data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_03"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631612115000000
      }
    }
  }
  data_key {
    key: "alice"
  }
}
data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_02"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631694494000000
      }
    }
  }
  data_key {
    key: "bob"
  }
}
]
```

### Python

> **注意：**您需要安装或升级到最新版本的 Python SDK 才能完成此步骤。如需执行此操作，请运行以下命令：
>
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。
>
> 如需详细了解如何使用 Python SDK 从多个实体中在线传送特征，请参阅[“提取多个实体”笔记本教程](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_fetching_multiple_entities.ipynb)

使用以下示例通过 Bigtable 在线传送从多个实体 ID 列提取特征值。

```python
from google.cloud.aiplatform_v1beta1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1beta1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"LOCATION_ID-aiplatform.googleapis.com"}
)

feature_view = "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"

keys_list=[
    ["ENTITY_ID_1","ENTITY_ID_2"],
    ["ENTITY_ID_3","ENTITY_ID_4"]
  ]

requests = []

for keys in keys_list:
  requests.append(
    feature_online_store_service_pb2.StreamingFetchFeatureValuesRequest(
      feature_view=feature_view,
      data_keys=[
          feature_online_store_service_pb2.FeatureViewDataKey(key=key)
          for key in keys
      ]
    )
  )

responses = data_client.streaming_fetch_feature_values(
    requests=iter(requests)
)
responses = [response for response in responses]
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID_1`、`ENTITY_ID_2`、`ENTITY_ID_3` 和 `ENTITY_ID_4`：要从中传送最新特征值的实体 ID。请注意，将实体 ID 分组为请求中的多个嵌套列表有助于减少延迟时间，因为 Vertex AI Feature Store 会为每个嵌套的 ID 列表执行单独的读取操作。

## 使用优化的在线传送从公共端点提取特征值

> Gemini Enterprise Agent Platform Feature Store 优化在线传送已弃用。自 2026 年 5 月 17 日起，我们将不再添加新功能，仅提供关键补丁。此功能将于 2027 年 2 月 17 日全面停用，届时 API 将无法再使用。
>
>
>
>
> 如需改进延迟时间和费用优化，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效地存储和提供嵌入，请使用专门构建的 [Vector Search](../../../build/vector-search/overview.md)。

如果您已将在线存储区实例配置为使用公共端点的优化在线传送来提供特征值，则需要执行以下步骤，才能从在线的特征视图中提取特征值存储：

1. [检索 `FeatureOnlineStore` 实例的公共端点域名。](../../../index.md#lowlatency_public_step1)
2. [使用公共端点域名从实体 ID 中提取特征值。](../../../index.md#lowlatency_public_step2)

### 检索在线存储区的公共端点域名

当您使用公共端点创建和配置用于优化在线传送的在线存储区实例时，Vertex AI Feature Store 会为在线存储区生成公共端点域名。您需要先从在线存储区详细信息中检索公共端点域名，然后才能开始从在线存储区中的特征视图提供特征值。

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

您需要来自响应的 `PUBLIC_ENDPOINT_DOMAIN_NAME` 才能在接下来的步骤中提取特征值。

### 从实体 ID 中提取特征值。

检索在线存储区实例的公共端点域名后，使用以下示例通过优化的在线传送提取特定实体 ID 的特征值。

### REST

如需从 [`FeatureView`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView) 实例中获取特定实体 ID 的所有最新特征值，可以使用 [`featureViews.fetchFeatureValues`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md) 方法发送一个 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PUBLIC_ENDPOINT_DOMAIN_NAME`：您使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法检索的在线存储区实例的公共端点域名。
- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID`：要从中传送最新特征值的特征记录中的 ID 列值。
- `FORMAT`（可选）：用于提取特征值的格式。可支持以下格式：

  - `KEY_VALUE`
  - `PROTO_STRUCT`

HTTP 方法和网址：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```

请求 JSON 正文：

```
{
  data_key: { key: "ENTITY_ID" },
  data_format: "FORMAT"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> **注意：**您需要安装或升级到最新版本的 Python SDK 才能完成此步骤。如需执行此操作，请运行以下命令：
>
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。
>
> 如需详细了解如何使用 Python SDK 进行在线传送，请参阅[使用优化的在线传送笔记本教程对 BigQuery 数据进行在线特征传送和提取](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_optimized.ipynb)。

使用以下示例通过优化的在线传送根据特定实体 ID 提取特征值。

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"PUBLIC_ENDPOINT_DOMAIN_NAME"}
)
data_client.fetch_feature_values(
  request=feature_online_store_service_pb2.FetchFeatureValuesRequest(
    feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
    data_key=feature_online_store_service_pb2.FeatureViewDataKey(key=f"ENTITY_ID"),
    data_format=feature_online_store_service_pb2.FeatureViewDataFormat.FORMAT,
  )
)
```

替换以下内容：

- `PUBLIC_ENDPOINT_DOMAIN_NAME`：您使用 [`featureOnlineStores.get`](../../../reference/rest/v1/projects.locations.featureOnlineStores/get.md) 方法检索的在线存储区实例的公共端点域名。
- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID`：要从中传送最新特征值的特征记录中的 ID 列值。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON `KEY_VALUE` 对和 proto `PROTO_STRUCT` 格式。

> **注意：**如果您在同步失败后遇到传送错误，请联系[支持](https://cloud.google.com/support-hub?hl=zh-cn)。

## 使用 Private Service Connect 端点中的优化在线传送提取特征值

> Gemini Enterprise Agent Platform Feature Store 优化在线传送已弃用。自 2026 年 5 月 17 日起，我们将不再添加新功能，仅提供关键补丁。此功能将于 2027 年 2 月 17 日全面停用，届时 API 将无法再使用。
>
>
>
>
> 如需改进延迟时间和费用优化，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效地存储和提供嵌入，请使用专门构建的 [Vector Search](../../../build/vector-search/overview.md)。

如果您已将在线存储区实例配置为使用 Private Service Connect 端点的优化在线传送来提供特征值，则需要执行以下步骤，才能从在线的特征视图中提取特征值存储：

1. [检索 `FeatureOnlineStore` 实例的 Private Service Connect 配置。](../../../index.md#lowlatency_private_step1)
2. [将 Private Service Connect 的端点添加到您的网络配置。](../../../index.md#lowlatency_private_step2)
3. [通过 gRPC 连接到 Private Service Connect 端点。](../../../index.md#lowlatency_private_step3)
4. [从实体 ID 中提取特征值。](../../../index.md#lowlatency_private_step4)

### 检索在线存储区的服务连接字符串

在创建和配置使用 Private Service Connect 端点优化在线传送的在线存储区实例时，Vertex AI Feature Store 会生成服务连接字符串，该字符串可用于设置 Private Service Connect 端点。
您可以从在线存储区详情中检索服务连接字符串。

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
2. 通过将 `SERVICE_ATTACHMENT_STRING` 指定为**目标服务**，为 Private Service Connect 创建端点。如需了解如何为 Private Service Connect 创建端点，请参阅[创建端点](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn#create-endpoint)。

创建端点后，它将显示在 **Private Service Connect** 页面上的**已连接的端点**标签页中。端点的 IP 地址会显示在 **IP 地址**列中。

[转到“已连接的端点”标签页](https://console.cloud.google.com/net-services/psc?hl=zh-cn)

在下一步中，您需要使用此 IP 地址，通过 gRPC 将在线存储区实例的端点连接到 Private Service Connect 端点。

### 通过 gRPC 连接到 Private Service Connect 端点

> **注意：**您需要安装或升级到最新版本的 Python SDK 才能完成此步骤。如需执行此操作，请运行以下命令：
>
> `pip3 install --upgrade --quiet google-cloud-aiplatform`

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

### 从实体 ID 中提取特征值。

通过 gRPC 连接到 Private Service Connect 端点后，请使用以下示例通过优化的在线传送提取特定实体 ID 的特征值。

### Python

```python
data_client.fetch_feature_values(
  request=feature_online_store_service_pb2.FetchFeatureValuesRequest(
  feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
  data_key=feature_online_store_service_pb2.FeatureViewDataKey(ENTITY_ID),
  data_format=feature_online_store_service_pb2.FeatureViewDataFormat.PROTO_STRUCT,
  )
)
```

替换以下内容：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：包含特征视图的在线存储区的名称。
- `FEATUREVIEW_NAME`：要从中提供特征值的特征视图的名称。
- `ENTITY_ID`：要从中传送最新特征值的特征记录中的 ID 列值。
- `FORMAT`（可选）：要用于提取特征值的格式。支持的格式包括 JSON 键值对和 proto `Struct` 格式。 请注意，proto `Struct` 格式不支持字节特征值类型。如果要提取字节格式的特征值，可使用 JSON 作为响应格式。

> **注意：**如果您在同步失败后遇到传送错误，请联系[支持](https://cloud.google.com/support-hub?hl=zh-cn)。

## 后续步骤

- 了解如何[同步特征视图的数据](sync-data.md)。
- 了解如何[更新在线存储区](update-onlinestore.md)。
