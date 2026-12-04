---
title: "跟踪 Vertex ML 元数据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/tracking?hl=zh-cn
---

通过 Vertex ML Metadata，您可以跟踪和分析机器学习 (ML) 工作流生成的元数据。如果您刚开始接触 Vertex ML Metadata，请参阅 Vertex ML Metadata 简介以[详细了解](introduction.md)如何跟踪和分析机器学习工作流的元数据。

本指南演示了如何通过以下流程记录元数据：

1. [创建](../../index.md#create-execution)一个执行作业，表示机器学习工作流中的一个步骤。
2. [查询](../../index.md#look-up-artifact)现有制品以找到任何已写入元数据存储区的输入*制品*。
3. 为执行作业尚未写入元数据存储区的输入以及此执行作业生成的任何输出[创建制品](../../index.md#create-artifact)。
4. [创建](../../index.md#create-event)事件以表示执行作业与其输入和输出制品之间的关系。
5. （可选）为上下文[添加执行作业和制品](../../index.md#add-to-context)。使用上下文将执行作业和制品集组合在一起。例如，如果您要通过实验找到最佳的超参数集来训练模型，则每个实验都可能是不同的使用其各自参数和指标集的执行作业。您可以比较上下文中的执行作业，以找到生成最佳模型的实验。

   您必须先[创建上下文](../../index.md#create-context)，然后才能为上下文添加执行作业和制品。

您可以通过以下两种方法创建 Vertex ML Metadata 资源。您可以使用 REST 命令或 Agent Platform SDK for Python。Python SDK 简化了各种资产类型的创建和发现。使用 Python 创建执行作业时，无需手动构建载荷。

## 准备工作

第一次在Google Cloud 项目中使用 Vertex ML Metadata 时，Gemini Enterprise Agent Platform 会创建项目的 Vertex ML Metadata 存储区。

如果您希望使用客户管理的加密密钥 (CMEK) 对元数据进行加密，则需要先使用 CMEK 创建元数据存储区，然后再使用 Vertex ML Metadata 跟踪或分析元数据。按照[创建使用 CMEK 的元数据存储区](configure.md)中的说明配置项目的元数据存储区。

## 创建执行任务

执行作业代表机器学习工作流中的一个步骤。按照以下说明创建执行作业。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `METADATA_STORE`：在其中创建执行作业的元数据存储区的 ID。
  默认元数据存储区名为 `default`。
- `EXECUTION_ID`：执行记录的 ID。如果未指定执行作业 ID，则 Vertex ML Metadata 会为执行作业创建一个唯一标识符。
- `DISPLAY_NAME`：执行作业的显示名称。此字段最多可包含 128 个 Unicode 字符。
- `EXECUTION_STATE`：（可选）[状态枚举](../../reference/rest/v1/projects.locations.metadataStores.executions.md#Execution.State)中的值，表示执行作业的当前状态。此字段由客户端应用管理。Vertex ML Metadata 不会检查状态转换的有效性。
- `METADATA_SCHEMA_TITLE`：描述元数据字段的架构的标题。架构的标题必须符合格式“.”。命名空间必须以小写字母开头，可以包含小写字符和数字，并且长度可以是 2 到 20 个字符。架构名称必须以大写字母开头，可以包含字母和数字，并且长度可以是 2 到 49 个字符。
- `METADATA_SCHEMA_VERSION`：（可选）描述元数据字段的架构的版本。 `schema_version` 必须是用句点分隔的 3 个数字的字符串，例如 1.0.0、1.0.1。此格式有助于对版本进行排序和比较。
- `METADATA`：（可选）描述执行作业的属性，例如执行作业参数。
- `DESCRIPTION`：（可选）人类可读的字符串，用于描述要创建的执行的用途。
- `LABELS`：可选。用于整理执行的用户定义元数据。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions?executionId=EXECUTION_ID
```

请求 JSON 正文：

```
{
  "displayName": "DISPLAY_NAME",
  "state": "EXECUTION_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "displayName": "DISPLAY_NAME",
  "state": "EXECUTION_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions?executionId=EXECUTION_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "displayName": "DISPLAY_NAME",
  "state": "EXECUTION_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions?executionId=EXECUTION_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID",
  "displayName": "Example Execution",
  "etag": "67891011",
  "labels": {
    "test_label": "test_label_value"
  },
  "createTime": "2021-05-18T00:04:49.659Z",
  "updateTime": "2021-05-18T00:04:49.659Z",
  "schemaTitle": "system.Run",
  "schemaVersion": "0.0.1",
  "metadata": {},
  "description": "Description of the example execution."
}
```

### Python

### Python

```python
from typing import Any, Dict, List, Optional

from google.cloud import aiplatform
from google.cloud.aiplatform.metadata.schema.system import execution_schema

def create_execution_sample(
    display_name: str,
    input_artifacts: List[aiplatform.Artifact],
    output_artifacts: List[aiplatform.Artifact],
    project: str,
    location: str,
    execution_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
    schema_version: Optional[str] = None,
    description: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    with execution_schema.ContainerExecution(
        display_name=display_name,
        execution_id=execution_id,
        metadata=metadata,
        schema_version=schema_version,
        description=description,
    ).create() as execution:
        execution.assign_input_artifacts(input_artifacts)
        execution.assign_output_artifacts(output_artifacts)
        return execution
```

- `display_name`：执行作业的显示名称。此字段最多可包含 128 个 Unicode 字符。
- `input_artifacts`：表示输入制品的一个或多个 aiplatform.Artifact 实例的列表。
- `output_artifacts`：表示输出制品的一个或多个 aiplatform.Artifact 实例的列表。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。
- `execution_id`：执行记录的 ID。如果未指定执行作业 ID，则 Vertex ML Metadata 会为执行作业创建一个唯一标识符。
- `metadata`：描述执行作业的属性，例如执行参数。
- `schema_version`：描述元数据字段的架构的版本。
- `description`：（可选）人类可读的字符串，用于描述要创建的执行的用途。

## 查询现有制品

制品代表机器学习工作流使用或生成的数据，例如数据集和模型。按照以下说明查询现有制品。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：。
- `METADATA_STORE`：在其中创建制品的元数据存储区的 ID。
  默认元数据存储区名为 `default`。
- `PAGE_SIZE`：（可选）要返回的最大制品数。如果未指定此值，服务最多返回 100 条记录。
- `PAGE_TOKEN`：（可选）来自之前 [MetadataService.ListArtifacts](../../reference/rest/v1/projects.locations.metadataStores.artifacts/list.md) 调用的页面令牌。指定此令牌可获取下一页结果。
- `FILTER`：指定将制品包括在结果集中所需的条件。

HTTP 方法和网址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?pageSize=PAGE_SIZE&pageToken=PAGE_TOKEN&filter=FILTER
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?pageSize=PAGE_SIZE&pageToken=PAGE_TOKEN&filter=FILTER"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?pageSize=PAGE_SIZE&pageToken=PAGE_TOKEN&filter=FILTER" | Select-Object -Expand Content
```

您应该会看到类似如下所示的输出。
`ARTIFACT_ID` 是工件记录的 ID。

```
{
  "artifacts": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/default/artifacts/ARTIFACT_ID",
      "displayName": "Example artifact",
      "uri": "gs://your_bucket_name/artifacts/dataset.csv",
      "etag": "67891011",
      "createTime": "2021-05-18T00:33:13.833Z",
      "updateTime": "2021-05-18T00:33:13.833Z",
      "state": "LIVE",
      "schemaTitle": "system.Dataset",
      "schemaVersion": "0.0.1",
      "metadata": {
        "payload_format": "CSV"
      },
      "description": "Description of the example artifact."
    },
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID",
      "displayName": "Another example artifact",
      "uri": "gs://your_bucket_name/artifacts/dataset-2.csv",
      "etag": "67891012",
      "createTime": "2021-05-18T00:29:24.344Z",
      "updateTime": "2021-05-18T00:29:24.344Z",
      "state": "LIVE",
      "schemaTitle": "system.Dataset",
      "schemaVersion": "0.0.1",
      "metadata": {
        "payload_format": "CSV"
      },
      "description": "Description of the other example artifact."
    }
  ]
}
```

### Python

### Python

```python
from typing import Optional

from google.cloud import aiplatform

def list_artifact_sample(
    project: str,
    location: str,
    display_name_filter: Optional[str] = "display_name=\"my_model_*\"",
    create_date_filter: Optional[str] = "create_time>\"2022-06-11\"",
    order_by: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    combined_filters = f"{display_name_filter} AND {create_date_filter}"
    return aiplatform.Artifact.list(
        filter=combined_filters,
        order_by=order_by,
    )
```

- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。
- `display_name_filter`：在列出资源时应用于显示名称的过滤条件，格式为“display_name=\"my_filter\"”。
- `create_date_filter`：在列出资源时应用于 create_date 名称的过滤条件，格式为“create_time>\"2022-06-11T12:30:00-08:00\"”，

## 创建制品

按照以下说明创建制品。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：。
- `METADATA_STORE`：在其中创建制品的元数据存储区的 ID。
  默认元数据存储区名为 `default`。
- `ARTIFACT_ID`：（可选）制品记录的 ID。如果未指定制品 ID，Vertex ML Metadata 会为此制品创建一个唯一标识符。
- `DISPLAY_NAME`：（可选）用户定义的制品名称。
- `URI`：（可选）制品的存储位置。
- `ARTIFACT_STATE`：（可选）[状态枚举](../../reference/rest/v1/projects.locations.metadataStores.artifacts.md#Artifact.State)中的值，表示制品的当前状态。此字段由客户端应用管理。Vertex ML Metadata 不会检查状态转换的有效性。
- `METADATA_SCHEMA_TITLE`：描述元数据字段的架构的标题。架构的标题必须符合格式“.”。命名空间必须以小写字母开头，可以包含小写字符和数字，并且长度可以是 2 到 20 个字符。架构名称必须以大写字母开头，可以包含字母和数字，并且长度可以是 2 到 49 个字符。
- `METADATA_SCHEMA_VERSION`：（可选）描述元数据字段的架构的版本。 `schema_version` 必须是用句点分隔的 3 个数字的字符串，例如 1.0.0、1.0.1。此格式有助于对版本进行排序和比较。
- `METADATA`：（可选）描述制品的属性，例如数据集类型。
- `DESCRIPTION`：（可选）人类可读的字符串，用于描述要创建的执行的用途。
- `LABELS`：可选。用于整理制品的用户定义元数据。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?artifactId=ARTIFACT_ID
```

请求 JSON 正文：

```
{
  "displayName": "DISPLAY_NAME",
  "uri": "URI",
  "state": "ARTIFACT_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "displayName": "DISPLAY_NAME",
  "uri": "URI",
  "state": "ARTIFACT_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?artifactId=ARTIFACT_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "displayName": "DISPLAY_NAME",
  "uri": "URI",
  "state": "ARTIFACT_STATE",
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts?artifactId=ARTIFACT_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/default/artifacts/ARTIFACT_ID",
  "displayName": "Example artifact",
  "uri": "gs://your_bucket_name/artifacts/dataset.csv",
  "etag": "67891011",
  "labels": {
    "test_label": "test_label_value"
  },
  "createTime": "2021-05-18T00:29:24.344Z",
  "updateTime": "2021-05-18T00:29:24.344Z",
  "state": "LIVE",
  "schemaTitle": "system.Dataset",
  "schemaVersion": "0.0.1",
  "metadata": {
    "payload_format": "CSV"
  },
  "description": "Description of the example artifact."
}
```

### Python

### Python

```python
from typing import Dict, Optional

from google.cloud.aiplatform.metadata.schema.system import artifact_schema

def create_artifact_sample(
    project: str,
    location: str,
    uri: Optional[str] = None,
    artifact_id: Optional[str] = None,
    display_name: Optional[str] = None,
    schema_version: Optional[str] = None,
    description: Optional[str] = None,
    metadata: Optional[Dict] = None,
):
    system_artifact_schema = artifact_schema.Artifact(
        uri=uri,
        artifact_id=artifact_id,
        display_name=display_name,
        schema_version=schema_version,
        description=description,
        metadata=metadata,
    )
    return system_artifact_schema.create(project=project, location=location,)
```

- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。
- `uri`：（可选）制品文件的统一资源标识符（如果存在）。如果没有实际的制品文件，则可能为空。
- `artifact_id`：（可选）制品记录的 ID。如果未指定制品 ID，Vertex ML Metadata 会为此制品创建一个唯一标识符。
- `display_name`：（可选）用户定义的制品名称。
- `schema_version`：描述元数据字段的架构的版本。
- `description`：（可选）人类可读的字符串，用于描述要创建的制品的用途。
- `metadata`：描述制品的属性，例如制品参数。

## 创建事件以将制品与执行作业关联

事件代表执行作业与其输入和输出制品之间的关系。按照以下说明创建事件以将制品与执行作业关联。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：。
- `METADATA_STORE`：在其中创建执行作业的元数据存储区的 ID。
  默认元数据存储区名为 `default`。
- `EXECUTION_ID`：执行记录的 ID。
- `ARTIFACT`：制品的资源名称。资源名称的格式如下：`projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID`
- `EVENT_TYPE`：（可选）[EventType 枚举](../../reference/rest/v1/Event.md#type)中的值，指定制品是执行作业的输入还是输出。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID:addExecutionEvents
```

请求 JSON 正文：

```
{
  "events": [
    {
      "artifact": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID",
      "type": "EVENT_TYPE"
    }
  ]
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "events": [
    {
      "artifact": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID",
      "type": "EVENT_TYPE"
    }
  ]
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID:addExecutionEvents"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "events": [
    {
      "artifact": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID",
      "type": "EVENT_TYPE"
    }
  ]
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID:addExecutionEvents" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### Python

### Python

```python
from typing import Any, Dict, List, Optional

from google.cloud import aiplatform
from google.cloud.aiplatform.metadata.schema.system import execution_schema

def create_execution_sample(
    display_name: str,
    input_artifacts: List[aiplatform.Artifact],
    output_artifacts: List[aiplatform.Artifact],
    project: str,
    location: str,
    execution_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
    schema_version: Optional[str] = None,
    description: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    with execution_schema.ContainerExecution(
        display_name=display_name,
        execution_id=execution_id,
        metadata=metadata,
        schema_version=schema_version,
        description=description,
    ).create() as execution:
        execution.assign_input_artifacts(input_artifacts)
        execution.assign_output_artifacts(output_artifacts)
        return execution
```

- `input_artifacts`：表示输入制品的一个或多个 aiplatform.Artifact 实例的列表。
- `output_artifacts`：表示输出制品的一个或多个 aiplatform.Artifact 实例的列表。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。
- `execution_id`：执行记录的 ID。如果未指定执行作业 ID，则 Vertex ML Metadata 会为执行作业创建一个唯一标识符。
- `metadata`：描述执行作业的属性，例如执行参数。
- `schema_version`：描述元数据字段的架构的版本。
- `description`：（可选）人类可读的字符串，用于描述要创建的执行的用途。

## 创建上下文

借助上下文，您可以将制品和执行作业集组合在一起。按照以下说明创建上下文。请注意，Vertex AI Experiments 会创建一个上下文，以根据该上下文自动记录制品和执行（请参阅[创建或删除实验](../experiments/create-experiment.md)）。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：。
- `METADATA_STORE`：在其中创建执行作业的元数据存储区的 ID。默认元数据存储区名为 `default`。
- `CONTEXT_ID`：（可选）上下文记录的 ID。如果未指定上下文 ID，则 Vertex ML Metadata 会为此上下文创建一个唯一标识符
- `DISPLAY_NAME`：上下文的显示名称。此字段最多可包含 128 个 Unicode 字符。
- `PARENT_CONTEXT`：为任何父级上下文指定资源名称。一个上下文包含的父级上下文不能超过 10 个。
- `METADATA_SCHEMA_TITLE`：描述元数据字段的架构的标题。架构的标题必须符合格式“.”。命名空间必须以小写字母开头，可以包含小写字符和数字，并且长度可以是 2 到 20 个字符。架构名称必须以大写字母开头，可以包含字母和数字，并且长度可以是 2 到 49 个字符。
- `METADATA_SCHEMA_VERSION`：（可选）描述元数据字段的架构的版本。 `schema_version` 必须是用句点分隔的 3 个数字的字符串，例如 1.0.0、1.0.1。此格式有助于对版本进行排序和比较。
- `METADATA`：描述上下文的属性，例如上下文参数。
- `DESCRIPTION`：（可选）人类可读的字符串，用于描述要创建的执行的用途。
- `LABELS`：可选。用于整理上下文的用户定义元数据。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts?contextId=CONTEXT_ID
```

请求 JSON 正文：

```
{
  "displayName": "DISPLAY_NAME:",
  "parentContexts": [
    "PARENT_CONTEXT_1",
    "PARENT_CONTEXT_2"
  ],
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "displayName": "DISPLAY_NAME:",
  "parentContexts": [
    "PARENT_CONTEXT_1",
    "PARENT_CONTEXT_2"
  ],
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts?contextId=CONTEXT_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "displayName": "DISPLAY_NAME:",
  "parentContexts": [
    "PARENT_CONTEXT_1",
    "PARENT_CONTEXT_2"
  ],
  "schemaTitle": "METADATA_SCHEMA_TITLE",
  "schemaVersion": "METADATA_SCHEMA_VERSION",
  "metadata": {
    METADATA
  },
  "labels": {"LABEL_1":"LABEL_2"},
  "description": "DESCRIPTION"

}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts?contextId=CONTEXT_ID" | Select-Object -Expand Content
```

您应该会看到类似如下所示的输出。
`CONTEXT_ID` 是上下文记录的 ID。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts/CONTEXT_ID",
  "displayName": "Example context:",
  "etag": "67891011",
  "labels": {
    "test_label": "test_label_value"
  },
  "createTime": "2021-05-18T01:52:51.642Z",
  "updateTime": "2021-05-18T01:52:51.642Z",
  "schemaTitle": "system.Experiment",
  "schemaVersion": "0.0.1",
  "metadata": {},
  "description": "Description of the example context."
}
```

### Python

### Python

```python
from typing import Any, Dict, Optional

from google.cloud import aiplatform
from google.cloud.aiplatform.metadata.schema.system import context_schema

def create_context_sample(
    display_name: str,
    project: str,
    location: str,
    context_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
    schema_version: Optional[str] = None,
    description: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    return context_schema.Experiment(
        display_name=display_name,
        context_id=context_id,
        metadata=metadata,
        schema_version=schema_version,
        description=description,
    ).create()
```

- `display_name`：上下文的显示名称。此字段最多可包含 128 个 Unicode 字符。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。
- `context_id`：（可选）上下文记录的 ID。
- `metadata`：描述上下文的属性，例如上下文参数。
- `schema_version`：描述元数据字段的架构的版本。
- `description`：（可选）人类可读的字符串，用于描述要创建的上下文的用途。

## 为上下文添加制品和执行作业

按照以下说明为上下文添加制品和执行作业。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：。
- `METADATA_STORE`：在其中创建执行作业的元数据存储区的 ID。
  默认元数据存储区名为 `default`。
- `CONTEXT`：（可选）上下文记录的 ID。
- 为要添加到此上下文的任何制品指定 `ARTIFACT` 资源名称。资源名称的格式如下：

  `projects/PROJECT_ID/locations/location/metadataStores/metadata-store/artifacts/artifact`
- 为要添加到此上下文的任何执行指定 `EXECUTION` 资源名称。资源名称的格式如下：

  `projects/PROJECT_ID/locations/location/metadataStores/metadata-store/executions/execution`

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts/CONTEXT:addContextArtifactsAndExecutions
```

请求 JSON 正文：

```
{
  "artifacts": [
    "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID"
  ],
  "executions": [
  "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID"
  ]
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
cat > request.json << 'EOF'
{
  "artifacts": [
    "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID"
  ],
  "executions": [
  "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID"
  ]
}
EOF
```

然后，执行以下命令以发送 REST 请求：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts/CONTEXT:addContextArtifactsAndExecutions"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

```
@'
{
  "artifacts": [
    "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/artifacts/ARTIFACT_ID"
  ],
  "executions": [
  "projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/executions/EXECUTION_ID"
  ]
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然后，执行以下命令以发送 REST 请求：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores/METADATA_STORE/contexts/CONTEXT:addContextArtifactsAndExecutions" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

## 笔记本

> 如需了解详情，请在您选择的环境中运行以下笔记本：
>
>
>
> - “跟踪 自定义训练作业的指标和参数，并执行详细分析”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)
> - “使用 跟踪机器学习训练作业的指标和参数并分析此元数据”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-locally-trained-models.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-locally-trained-models.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-locally-trained-models.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-locally-trained-models.ipynb)
> - “使用 Vertex ML Metadata 在 流水线运行之间跟踪工件和指标”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/vertex-pipelines-ml-metadata.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fvertex-pipelines-ml-metadata.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fvertex-pipelines-ml-metadata.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/vertex-pipelines-ml-metadata.ipynb)

## 后续步骤

- [开始分析 Vertex ML Metadata](analyzing.md)。
