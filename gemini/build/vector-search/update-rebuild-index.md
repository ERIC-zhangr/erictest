---
title: "更新和重建活跃索引"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index?hl=zh-cn
---

对于大型搜索查询，更新索引对于始终拥有最准确的信息非常重要。您可以通过以下几种不同的方式更新 Vector Search 索引：

- [替换整个索引](../../index.md#replace-index)
- [部分更新批量索引](../../index.md#update-batch)
- [部分更新流式索引](../../index.md#update-streaming)
- [更新索引元数据](../../index.md#update-metadata)

## 替换整个索引

如需替换现有批量更新或流式 `Index` 的内容，请使用 `IndexService.UpdateIndex` 方法。

- 将 `Index.metadata.contentsDeltaUri` 设置为包含要更新的向量的 Cloud Storage URI。
- 将 `Index.metadata.isCompleteOverwrite` 设置为 true。设置为 true 时，整个索引会完全被您提供的新元数据文件覆盖。

### gcloud

1. [更新索引元数据文件](create-manage-index.md#index-metadata-file)，以设置 `contentsDeltaUri` 和 `isCompleteOverwrite=true`。
2. 使用 [`gcloud ai indexes update` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update?hl=zh-cn)。

在使用下面的命令数据之前，请先进行以下替换：

- `LOCAL_PATH_TO_METADATA_FILE`：元数据文件的本地路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INPUT_DIR`：索引内容的 Cloud Storage 目录路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```

请求 JSON 正文：

```
{
 "metadata": {
   "contentsDeltaUri": "INPUT_DIR",
   "isCompleteOverwrite": true
 }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X PATCH \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method PATCH `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

调用以下方法时，请将 `is_complete_overwrite=True` 设置为完全替换索引的内容。

```transact-sql
def vector_search_update_index_embeddings(
    project: str,
    location: str,
    index_name: str,
    gcs_uri: str,
    is_complete_overwrite: Optional[bool] = None,
) -> None:
    """Update a vector search index.

    Args:
        project (str): Required. Project ID
        location (str): Required. The region name
        index_name (str): Required. The index to update. A fully-qualified index
          resource name or a index ID.  Example:
          "projects/123/locations/us-central1/indexes/my_index_id" or
          "my_index_id".
        gcs_uri (str): Required. The Google Cloud Storage uri for index content
        is_complete_overwrite (bool): Optional. If true, the index content will
          be overwritten wth the contents at gcs_uri.
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index
    index = aiplatform.MatchingEngineIndex(index_name=index_name)

    index.update_embeddings(
        contents_delta_uri=gcs_uri, is_complete_overwrite=is_complete_overwrite
    )
```

### 控制台

使用以下说明更新批量索引内容。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**部署和使用**部分。选择 **Vector Search**。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择要更新的索引。此时会打开**索引信息**页面。
3. 选择**修改索引**。此时会打开修改索引窗格。
4. 在 Cloud Storage 字段中，搜索并选择存储向量数据的 Cloud Storage 文件夹。
5. 选中“完全覆盖”复选框以覆盖所有现有数据。
6. 点击**更新**
7. 点击**完成**以关闭面板。

## 部分更新批量索引

如需更新现有批量 `Index` 的嵌入，请使用 `IndexService.UpdateIndex` 方法。

- 将 `Index.metadata.contentsDeltaUri` 设置为包含要更新的向量的 Cloud Storage URI。
- 将 `Index.metadata.isCompleteOverwrite` 设置为 false。

系统将仅更新、插入或删除 `Index.metadata.contentsDeltaUri` 中指定的向量。索引中的其他现有嵌入保持不变。

### gcloud

1. [更新索引元数据文件](create-manage-index.md#index-metadata-file)，以设置 `contentsDeltaUri`。
2. 使用 [`gcloud ai indexes update` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update?hl=zh-cn)。

在使用下面的命令数据之前，请先进行以下替换：

- `LOCAL_PATH_TO_METADATA_FILE`：元数据文件的本地路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INPUT_DIR`：索引内容的 Cloud Storage 目录路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```

请求 JSON 正文：

```
{
 "metadata": {
   "contentsDeltaUri": "INPUT_DIR",
   "isCompleteOverwrite": false
 }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X PATCH \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method PATCH `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

调用以下方法时，请设置 `is_complete_overwrite=False`。

```transact-sql
def vector_search_update_index_embeddings(
    project: str,
    location: str,
    index_name: str,
    gcs_uri: str,
    is_complete_overwrite: Optional[bool] = None,
) -> None:
    """Update a vector search index.

    Args:
        project (str): Required. Project ID
        location (str): Required. The region name
        index_name (str): Required. The index to update. A fully-qualified index
          resource name or a index ID.  Example:
          "projects/123/locations/us-central1/indexes/my_index_id" or
          "my_index_id".
        gcs_uri (str): Required. The Google Cloud Storage uri for index content
        is_complete_overwrite (bool): Optional. If true, the index content will
          be overwritten wth the contents at gcs_uri.
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index
    index = aiplatform.MatchingEngineIndex(index_name=index_name)

    index.update_embeddings(
        contents_delta_uri=gcs_uri, is_complete_overwrite=is_complete_overwrite
    )
```

### 控制台

使用以下说明更新批量索引内容。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**部署和使用**部分。选择 **Vector Search**。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择要更新的索引。此时会打开**索引信息**页面。
3. 选择**修改索引**。此时会打开修改索引窗格。
4. 在 Cloud Storage 字段中，搜索并选择存储向量数据的 Cloud Storage 文件夹。
5. 确保“完全覆盖”框处于未选中状态。
6. 点击**更新**
7. 点击**完成**以关闭面板。

如果 `Index` 具有任何关联的部署（请参阅 `Index.deployed_indexes` 字段），那么对原始 `Index` 进行某些更改后，`DeployedIndex` 会在后台中自动异步进行更新以反映这些更改。

如需检查更改是否已传播，请比较更新索引操作的完成时间和 `DeployedIndex.index_sync_time`。

> **注意**：对于批量索引，系统会延迟删除数据点，直到发生[压缩](../../index.md#index-compaction)。此外，对批量索引进行的数据点更新会暂时增加嵌入次数，直到发生压缩。

## 部分更新流式索引

利用流式更新，您可以在几秒钟内更新和查询索引。目前，您不能对现有批量更新索引使用流式更新，必须创建新索引。 如需了解详情，请参阅[为流式更新创建索引](create-manage-index.md)。

流式更新按 0.45 美元/GB 收费。如需详细了解价格，请参阅 [Agent Platform 价格页面](../../generative-ai/pricing.md)。
流式更新会直接应用于内存中已部署的索引，然后在短暂延迟后体现在查询结果中。

> **注意：**为流式更新创建索引后，您无法在此索引上执行批量更新。您可以执行完全覆盖以使用索引，也可以创建为批量更新准备的新索引。如需了解详情，请参阅[创建索引](create-manage-index.md#create-index)。

### 更新/插入数据点

通过这些示例了解如何更新/插入数据点。请注意，`upsert-datapoints` 仅接受数组格式的 JSON。

### Python

### Python

```transact-sql
def vector_search_upsert_datapoints(
    project: str,
    location: str,
    index_name: str,
    datapoints: Sequence[aiplatform.compat.types.index_v1beta1.IndexDatapoint],
) -> None:
    """Upsert datapoints to the index.

    Args:
      project (str): Required. The Project ID
      location (str): Required. The region name, e.g. "us-central1"
      index_name (str): Required. The index to update. A fully-qualified index
        resource name or a index ID.  Example:
        "projects/123/locations/us-central1/indexes/my_index_id" or
        "my_index_id".
      datapoints: Sequence[IndexDatapoint]: Required. The datapoints to be
        updated. For example:
        [IndexDatapoint(datapoint_id="1", feature_vector=[1.0, 2.0, 3.0]),
        IndexDatapoint(datapoint_id="2", feature_vector=[4.0, 5.0, 6.0])]
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index with stream_update
    # enabled
    my_index = aiplatform.MatchingEngineIndex(index_name=index_name)

    # Upsert the datapoints to the index
    my_index.upsert_datapoints(datapoints=datapoints)
```

### Curl

吞吐量配额限制与更新/插入操作包含的数据量有关。
 如果索引中存在数据点 ID，则系统会更新嵌入，否则会添加新嵌入。

```
  DATAPOINT_ID_1=
  DATAPOINT_ID_2=
  curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
  -d '{datapoints: [{datapoint_id: "'${DATAPOINT_ID_1}'", feature_vector: [...]},
  {datapoint_id: "'${DATAPOINT_ID_2}'", feature_vector: [...]}]}'

```

混合搜索支持对数据点采用稀疏和密集嵌入表示。在 upsert 操作中，省略密集嵌入会删除密集表示，省略稀疏嵌入会删除稀疏表示。

此示例同时更新密集嵌入和稀疏嵌入。

```
    curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111", feature_vector: [0.111, 0.111], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}}]}'

```

此示例更新了密集嵌入，并移除了稀疏嵌入。

```
      curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111", feature_vector: [0.111, 0.111]}]}'

```

此示例更新稀疏嵌入并移除密集嵌入。

```
      curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111",  "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}}]}'

```

### 控制台

### 控制台

按照以下说明将内容更新为流式索引。

1. 在 Google Cloud 控制台中，前往 **Vector Search** 页面。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择要更新的索引。此时会打开**索引信息**页面。
3. 点击**修改索引**。此时会打开修改索引窗格。
4. 在该窗格中，选择 **Upsert 数据点**标签页以添加内容。
5. 输入数据点 ID。
6. 请至少输入一种嵌入类型：
7. 可选：如需启用对此数据点的词元限制过滤，请点击**添加词元限制**，然后输入命名空间和以逗号分隔的字符串作为词元。
8. 可选：如要启用按此数据点的数字限制进行过滤，请点击**添加数字限制**，输入命名空间，选择数字类型，然后输入值。
9. 可选：为避免出现许多类似结果，请输入拥挤标记字符串。
10. 点击 **Upsert**。
11. 点击**完成**以关闭面板。

吞吐量配额限制与更新/插入操作包含的数据量有关。如果索引中存在数据点 ID，则会更新嵌入，否则将添加新嵌入。

### 更新嵌入元数据

您可能出于各种各样的原因而需要更新流式传输限制或数字限制。例如，在处理大量快速变化的数据时，您可能需要优先处理某些数据流。直接更新限制或数字限制可让您实时优化焦点，确保立即处理或突出显示最重要的数据。

您可以直接更新流式索引中的数据点限制和数字限制，而无需进行完整更新的压缩。

如需执行这些仅涉及元数据的更新，您需要向请求添加 `update_mask` 字段。`update_mask` 的值必须设置为 `all_restricts`。在数据点中设置的限制和数值限制值应为您要在更新中应用的新值。

以下示例展示了如何对两个现有数据点添加限制。

```json
DATAPOINT_ID_1=
DATAPOINT_ID_2=

curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
-d '{datapoints:
[{datapoint_id: "'${DATAPOINT_ID_1}'", feature_vector: [...],  restricts:[{namespace: "color", allow_list: ["red"]}]},
{datapoint_id: "'${DATAPOINT_ID_2}'", feature_vector: [...],  restricts:[{namespace: "color", allow_list: ["red"]}]}
], update_mask: "all_restricts"}'
```

### 移除数据点

您可能需要从流式索引中移除数据点。您可以使用 curl 或通过 Google Cloud 控制台执行此操作。

从索引中删除数据点的一个关键应用场景是保持索引与其真实来源之间的对等性。假设有一个图书销售商使用向量嵌入表示其图书库存，以进行搜索和推荐。当某本书售罄或下架时，从索引中删除其对应的数据点可确保搜索结果和推荐保持准确和最新。

### Curl

```
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{REGION}/indexes/{INDEX_ID}:removeDatapoints -d '{datapoint_ids: ["'{DATAPOINT_ID_1}'", "'{DATAPOINT_ID_2}'"]}'
```

### 控制台

### 控制台

按照以下说明从流式索引中删除数据点。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**部署和使用**部分。选择 **Vector Search**。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择要更新的流式索引。此时会打开**索引信息**页面。
3. 选择**修改索引**。此时会打开修改索引窗格。
4. 在该窗格中，选择**移除数据点**标签页。
5. 通过提供数据点 ID 的逗号分隔列表，最多可以添加 20 个数据点
6. 点击**移除**。
7. 点击**完成**以关闭面板。

### Python

### Python

```transact-sql
def vector_search_remove_datapoints(
    project: str,
    location: str,
    index_name: str,
    datapoint_ids: Sequence[str],
) -> None:
    """Remove datapoints from a vector search index.

    Args:
        project (str): Required. Project ID
        location (str): Required. The region name
        index_name (str): Required. The index to update. A fully-qualified index
          resource name or a index ID.  Example:
          "projects/123/locations/us-central1/indexes/my_index_id" or
          "my_index_id".
        datapoint_ids (Sequence[str]): Required. The datapoint IDs to remove.
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index
    index = aiplatform.MatchingEngineIndex(index_name=index_name)

    index.remove_datapoints(datapoint_ids=datapoint_ids)
```

## 更新索引元数据

`IndexService.UpdateIndex` 还可用于更新批量索引和流式索引的元数据字段 `display_name`、`description` 和 `labels`。请注意，在单次 `UpdateIndex` 调用中，可以更新索引嵌入或这些元数据字段，但不能同时更新这两者。

### gcloud

1. [更新索引元数据文件](create-manage-index.md#index-metadata-file)。
2. 使用 [`gcloud ai indexes update` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update?hl=zh-cn)。

在使用下面的命令数据之前，请先进行以下替换：

- `LOCAL_PATH_TO_METADATA_FILE`：元数据文件的本地路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INPUT_DIR`：索引内容的 Cloud Storage 目录路径。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```

请求 JSON 正文：

```
{
 "metadata": {
   "description": "Updated description",
   "display_name": "Updated display name"
 }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X PATCH \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method PATCH `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

```transact-sql
def vector_search_update_index_metadata(
    project: str,
    location: str,
    index_name: str,
    display_name: Optional[str] = None,
    description: Optional[str] = None,
    labels: Optional[Dict[str, str]] = None,
) -> None:
    """Update a vector search index.

    Args:
        project (str): Required. Project ID
        location (str): Required. The region name
        index_name (str): Required. The index to update. A fully-qualified index
          resource name or a index ID.  Example:
          "projects/123/locations/us-central1/indexes/my_index_id" or
          "my_index_id".
        display_name (str): Optional. The display name of the Index. The name
          can be up to 128 characters long and can be consist of any UTF-8
          characters.
        description (str): Optional. The description of the Index.
        labels (Dict[str, str]): Optional. The labels with user-defined
          metadata to organize your Indexs. Label keys and values can be no
          longer than 64 characters (Unicode codepoints), can only contain
          lowercase letters, numeric characters, underscores and dashes.
          International characters are allowed. See https://goo.gl/xmQnxf for
          more information on and examples of labels. No more than 64 user
          labels can be associated with one Index (System labels are excluded).
          System reserved label keys are prefixed with
          "aiplatform.googleapis.com/" and are immutable.
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index
    index = aiplatform.MatchingEngineIndex(index_name=index_name)

    index.update_metadata(
        display_name=display_name,
        description=description,
        labels=labels,
    )
```

### 控制台

按照以下说明更新索引元数据（控制台仅限更新 `display_name` 和 `description`）。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**部署和使用**部分。选择 **Vector Search**。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择要更新的索引。此时会打开**索引信息**页面。
3. 选择**修改索引**。此时会打开修改索引窗格。
4. 更新所需的元数据字段。
5. 点击**更新**
6. 点击**完成**以关闭面板。

## 压缩

索引会定期重建，以将自上次重建以来的所有新更新纳入在内。这种重建（也称为“压缩”）可以提高查询性能和可靠性。流式更新和批量更新均执行压缩操作。

- **流式更新**：Vector Search 使用基于启发法的指标来确定何时触发压缩。如果最早的未压缩数据存在时间超过 5 天，则始终会触发压缩。除了流式更新费用外，您还需要按与批量更新相同的费率支付重建索引的费用。
- **批量更新**：当增量数据集大小超过基本数据集大小的 20% 时进行压缩。

> **注意**：这些压缩操作会自动执行，一旦执行完毕，您的账号收件箱就会收到电子邮件。如果您使用服务账号创建索引，则不会收到压缩的电子邮件通知。

## 重新构建和查询索引

您可以使用 grpc cli、客户端库或 Agent Platform SDK for Python 照常发送匹配或批量匹配请求。重新构建查询时，您应该会在几秒钟内看到更新。如需了解如何查询索引，请参阅[查询索引以获取最近邻](query-index-public-endpoint.md)。

## 可选字段

创建索引时，您可以使用一些可选字段来微调查询。

### 包含限制的更新/插入

更新/插入索引并添加限制是标记数据点的方法，以便在查询时标识它们进行过滤。建议您添加限制标记，以在发送查询之前限制数据中显示的结果。例如，一位客户想要对索引运行查询，但希望确保结果在搜索鞋类时仅显示与“red”匹配的项。在以下示例中，索引正在更新/插入，并且正在过滤所有红色鞋子，但拒绝蓝色鞋子。这可确保搜索在运行前从一个多元化的大型索引中筛选出最佳特定选项。

除了词元限制之外，示例还使用数值限制。在本例中，数据点关联的价格 20，长度为 0.3，宽度为 0.5。在查询时，您可以使用这些数值限制来过滤结果，以按照价格、长度和宽度的值来限制查询结果。例如，此数据点会出现在按以下条件过滤的查询中：价格 > 25、长度 < 1 且宽度 < 1。

如需详细了解过滤，请参阅[使用 Vector Search 进行索引](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb)。

### Python

```python
# Upsert datapoints
_TEST_DATAPOINT_1 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="3",
    feature_vector=[0.00526886899, -0.0198396724],
    restricts=[
        aiplatform_v1.types.index.IndexDatapoint.Restriction(namespace="Color", allow_list=["red"])
    ],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_int=1,
        )
    ],
)
_TEST_DATAPOINT_2 =  aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="4",
    feature_vector=[0.00526886899, -0.0198396724],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_double=0.1,
        )
    ],
    crowding_tag=aiplatform_v1.types.index.IndexDatapoint.CrowdingTag(crowding_attribute="crowding"),
)
_TEST_DATAPOINT_3 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="5",
    feature_vector=[0.00526886899, -0.0198396724],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_float=1.1,
        )
    ],
)

_TEST_DATAPOINTS = [_TEST_DATAPOINT_1, _TEST_DATAPOINT_2, _TEST_DATAPOINT_3]

my_streaming_index = my_streaming_index.upsert_datapoints(datapoints=_TEST_DATAPOINTS)

# Dynamic metadata update
_TEST_DATAPOINT_4 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="-2",
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_float=1.1,
        )
    ],
)
my_streaming_index = my_streaming_index.upsert_datapoints(datapoints=[_TEST_DATAPOINT4], update_mask=["all_restricts"])
```

### curl

```json
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/us-central1/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints: [
  {
    datapoint_id: "'${DATAPOINT_ID_1}'",
    feature_vector: [...],
    restricts: { namespace: "color", allow_list: ["red"], deny_list: ["blue"]},
    numeric_restricts: [{namespace: "price", value_int: 20}, {namespace: "length", value_float: 0.3}, {namespace: "width", value_double: 0.5}]
  }
]}'
```

### 包含数量上限的更新/插入

拥挤标记通过改善结果多样性来限制类似结果。
数量上限是对最近邻搜索生成的邻居列表的限制，要求一组结果中不超过某个值返回相同的 `crowding_attribute` 值。例如，假设您再次网购鞋子。您希望在结果中看到各种颜色，但希望它们属于单一款式，例如足球鞋。您可以通过在查询中设置 `per_crowding_attribute_num_neighbors` = 3 来要求返回不超过 3 双相同颜色的鞋子（假设您在插入数据点时将 crowding_attribute 设置为鞋子的颜色）。

此字段表示允许的具有相同拥挤标记的匹配数量上限。

```json
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/us-central1/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints: [
  {
    datapoint_id: "'${DATAPOINT_ID_1}'",
    feature_vector: [...],
    restricts: { namespace: "type", allow_list: ["cleats"]}
    crowding_tag: { crowding_attribute: "red-shoe"},
  }
]}'
```

## 后续步骤

- 了解[索引配置参数](configuring-indexes.md)。
- 了解如何[监控索引](monitor.md)。
