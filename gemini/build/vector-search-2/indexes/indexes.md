---
title: "集合索引"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes?hl=zh-cn
---

为了让应用做好准备，以应对生产规模和性能要求，您需要创建集合索引。如果没有索引，ANN 搜索会很慢，因为它们会执行暴力扫描。创建索引后，针对已编入索引的向量字段的搜索速度会非常快。

## 索引配置

创建索引时，您需要设置要编入索引的向量字段，并可选择设置距离指标、专用基础设施和密集 ScaNN 配置。

下表列出了您在创建索引时可以设置的顶级字段。

| 字段 | 必填 | 不可更改 | 说明 |
| --- | --- | --- | --- |
| 索引字段 | 是 | 是 | 要编入索引的集合向量架构字段。必须引用集合中定义的密集向量或稀疏向量字段。 |
| 显示名称 | 否 | 否 | 索引的显示名称。 |
| 说明 | 否 | 否 | 索引的说明。 |
| 标签 | 否 | 否 | 用于为资源添加标签的键值对。 |
| 过滤字段 | 否 | 是 | 推送到索引中的数据字段，以便在近似最近邻 (ANN) 搜索期间实现快速内嵌过滤。 |
| 存储字段 | 否 | 是 | 推送到索引中的数据字段，用于通过搜索结果实现内嵌数据检索。 |
| 距离指标 | 否 | 是 | 用于索引编制的距离指标。默认值为 `DOT_PRODUCT`。 |
| 密集 ScaNN | 否 | 是 | 使用性能优化型基础设施时，密集向量字段的特征归一化。 |

> **注意**： 该服务会分配只读字段 `name`、`create_time` 和 `update_time`。

### 专用基础架构

可选的专用基础设施字段可控制索引的优化模式和伸缩行为。

下表列出了可用的字段。

| 字段 | 必需 | 说明 |
| --- | --- | --- |
| 自动扩缩规范 | 否 | 索引副本的自动扩缩边界。 |
| 模式 | 否 | 基础设施性能模式。可以是性能优化型（默认）或存储优化型 |

### 自动扩缩

可选的自动扩缩字段定义了执行自动扩缩时的最小和最大副本数。

下表列出了可用的字段。

| 字段 | 必需 | 说明 |
| --- | --- | --- |
| 副本数下限 | 否 | 副本数下限。如果未指定或设置为 0，则默认为 2。必须大于或等于 1 且小于或等于 1000。 |
| 副本数上限 | 否 | 副本数上限。必须大于或等于副本数下限，且小于或等于 1000。如果未指定或设置为 0，则设置为以下两者中的较大者：副本数下限或 2（对于 v1beta，则为 5）。 |

### 基础架构优化模式

可选的基础设施优化模式字段指定是针对性能还是存储优化服务硬件。

下表列出了可用的模式。

| 模式 | 值 | 说明 |
| --- | --- | --- |
| 效果优化（默认） | `PERFORMANCE_OPTIMIZED` | 服务硬件已针对性能进行优化。 |
| 存储优化 | `STORAGE_OPTIMIZED` | 传送硬件针对存储进行了优化。如果索引很大，且存储费用比最低延迟更重要，建议使用此选项。仅密集向量支持此功能。 |

### 距离指标

可选的距离指标字段决定了向量相似度的衡量方式。

下表列出了可用的距离指标。

| 指标 | 支持的优化模式 | 值 | 说明 |
| --- | --- | --- | --- |
| 点积（默认） | 性能、存储 | `DOT_PRODUCT` | 点积距离。如果未指定距离指标字段，则此值为默认值。 |
| 余弦相似度 | 性能 | `COSINE_DISTANCE` | 余弦距离。使用此指标时，您无需设置特征归一化类型；单位 L2 归一化用作底层优化。 |

#### 选择距离指标

为索引选择正确的距离指标对于获得准确且相关的相似度搜索结果至关重要。最佳选择主要取决于向量嵌入的特征和数据的性质。

最关键的规则是使用训练嵌入模型时所用的距离指标。嵌入模型经过优化，可生成向量表示，其中相似性通过特定距离计算得到最佳捕获。使用其他指标可能会导致搜索结果不理想或不正确。

- **查看嵌入模型的文档**：这是确定预期距离指标的最可靠方法。
- **考虑您的应用场景**：如需查找语义相似的文本或图片，余弦相似度通常是最佳选择。如果向量的模所表示的“强度”很重要，请考虑使用 L2 距离。
- **分析向量**：确定向量是否已标准化。
  如果是，您可以使用余弦相似度或点积，并预期相似的排名。

通过仔细考虑这些因素，您可以为索引选择最合适的距离指标，从而获得更准确、更有意义的相似度搜索结果。

### 密集 ScaNN 和特征归一化

对于密集向量字段，可选的密集 ScaNN 配置字段可让您控制在编制索引之前如何对特征进行归一化。密集向量字段包含可选的特征归一化类型字段。仅当您需要特定标准化且基础架构模式已针对性能进行优化时，才设置此参数。如果未指定，服务会应用合适的默认值。

下表提供了可用的特征归一化值。

| 特征归一化 | 值 | 说明 |
| --- | --- | --- |
| 无 | `NONE` | 不应归一化任何特征。 |
| 单位 L2 | `UNIT_L2_NORM` | 将向量归一化为单位 L2 范数。 |

> **注意** ：如果基础架构模式是存储优化，请勿指定特征归一化。

## 创建 ANN 索引

数据对象字符串、数字和布尔值字段会下推到索引，以便进行内嵌过滤。

为了优化计算费用，您可以确切指定哪些字段应可过滤 (`filter_fields`)，哪些字段应仅存储为载荷 (`store_fields`)。

> **注意**： 索引始终引用您在集合的向量架构中声明的单个向量字段。请先创建集合及其向量架构，然后再为其向量字段创建索引。

以下示例演示了如何在 ID 为 `COLLECTION_ID` 的集合中创建索引 `INDEX_ID`。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

HTTP 方法和网址：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID
```

请求 JSON 正文：

```
{
    "index_field": "plot_embedding",
    "filter_fields": [
      "year",
      "genre"
    ],
    "store_fields": [
      "title"
    ]
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770302393524-64a14a54fa197-0dea326c-5a90efda",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-02-05T14:39:53.558308609Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud vector-search collections indexes create INDEX_ID \
  --collection=COLLECTION_ID \
  --index-field=plot_embedding \
  --filter-fields=year,genre \
  --store-fields=title \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud vector-search collections indexes create INDEX_ID `
  --collection=COLLECTION_ID `
  --index-field=plot_embedding `
  --filter-fields=year,genre `
  --store-fields=title `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud vector-search collections indexes create INDEX_ID ^
  --collection=COLLECTION_ID ^
  --index-field=plot_embedding ^
  --filter-fields=year,genre ^
  --store-fields=title ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您应该会收到类似如下所示的响应：

```
Created index [INDEX_ID].
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create a client
client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request argument(s)
index = vectorsearch_v1.Index(
    index_field="plot_embedding",
    filter_fields=["year", "genre"],
    store_fields=["title"],
)
request = vectorsearch_v1.CreateIndexRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    index_id="INDEX_ID",
    index=index,
)

# Make the request
operation = client.create_index(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

在此示例中，请求指定 `year` 和 `genre` 可过滤（作为过滤字段传递给索引），而载荷字段 `title` 不可过滤。

## 获取索引

以下示例演示了如何获取存储在 ID 为 `COLLECTION_ID` 的集合中的现有索引 `INDEX_ID`。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

HTTP 方法和网址：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
  "createTime": "2026-02-05T14:39:53.550302019Z",
  "updateTime": "2026-02-05T14:39:53.550302019Z",
  "distanceMetric": "DOT_PRODUCT",
  "indexField": "plot_embedding",
  "filterFields": [
    "year",
    "genre"
  ],
  "storeFields": [
    "title"
  ]
}
```

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes describe INDEX_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes describe INDEX_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes describe INDEX_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您应该会收到类似如下所示的响应：

```
createTime: '2026-02-05T1T14:39:53.550302019Z'
distanceMetric: DOT_PRODUCT
filterFields:
- year
- genre
indexField: plot_embedding
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
storeFields:
- title
updateTime: '2026-02-05T14:39:53.550302019Z'
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.GetIndexRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
)

# Make the request
response = vector_search_service_client.get_index(request=request)

# Handle the response
print(response)
```

## 列出索引

以下示例演示了如何列出 ID 为 `COLLECTION_ID` 的集合中的所有索引。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

HTTP 方法和网址：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "indexes": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
      "createTime": "2026-02-05T14:39:53.550302019Z",
      "updateTime": "2026-02-05T14:39:53.550302019Z",
      "distanceMetric": "DOT_PRODUCT",
      "indexField": "plot_embedding",
      "filterFields": [
        "year",
        "genre"
      ],
      "storeFields": [
        "title"
      ]
    }
  ]
}
```

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes list \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes list `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes list ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您应该会收到类似如下所示的响应：

```
---
createTime: '2026-02-05T14:39:53.550302019Z'
distanceMetric: DOT_PRODUCT
filterFields:
- year
- genre
indexField: plot_embedding
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
storeFields:
- title
updateTime: '2026-02-05T14:39:53.550302019Z'
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.ListIndexesRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
)

# Make the request
page_result = vector_search_service_client.list_indexes(request=request)

# Handle the response
for response in page_result:
    print(response)
```

## 删除索引

以下示例演示了如何从 ID 为 `COLLECTION_ID` 的集合中删除现有索引 `INDEX_ID`。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

HTTP 方法和网址：

```
DELETE https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X DELETE \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770303323075-64a14dcb7734e-eb6a75d5-6798cef3",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-02-05T14:55:23.086771813Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
    "verb": "delete",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `INDEX_ID`：索引的 ID。
- `COLLECTION_ID`：集合的 ID。
- `LOCATION`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes delete INDEX_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes delete INDEX_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes delete INDEX_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您应该会收到类似如下所示的响应：

```
Deleted index [INDEX_ID].
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.DeleteIndexRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
)

# Make the request
operation = vector_search_service_client.delete_index(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

## 接下来怎么做？

- 了解如何[查询](../query-search/query.md)数据对象。
- 了解如何使用语义搜索或混合搜索[搜索数据对象](../query-search/search.md)。
