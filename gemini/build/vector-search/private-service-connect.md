---
title: "使用 Private Service Connect 设置 Vector Search"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect?hl=zh-cn
---

Private Service Connect 允许跨属于不同群组、团队、项目和组织的 VPC 网络以不公开方式使用服务。您可以使用由您定义且位于您的 VPC 网络内部的 IP 地址发布和使用服务，以便 Vector Search 端点执行向量相似度搜索。

在 Vector Search 端点上启用 Private Service Connect 适用于以下使用场景：

1. 要求低延迟，并与 Vector Search 服务后端建立安全连接。
2. 专用 VPC 对等互连预留的 IP 空间有限。
3. 需要从多个用户 VPC 网络访问服务后端。

如需详细了解如何设置 Private Service Connect，请参阅虚拟私有云 (VPC) 文档中的 [Private Service Connect 概览](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn)。

## 创建索引端点

您必须在创建端点时启用 Private Service Connect。这个过程与在 Gemini Enterprise Agent Platform 中创建其他端点类似。

### REST

- `PROJECT`：要在其中创建 Gemini Enterprise Agent Platform 资源的服务项目的 ID。
- `REGION`：网络区域。
- `DISPLAY_NAME`：为端点指定的显示名称。此名称用于为端点创建 ID，以后无法更新。
- `VPC_PROJECTS`：对于共享 VPC 设置，这是一个以英文逗号分隔的 VPC 宿主项目列表。对于独立 VPC 设置，这与 `PROJECT` 相同。

```bash
PROJECT=PROJECT_ID
VPC_PROJECT=VPC_PROJECT_ID
REGION=us-central1
VERTEX_ENDPOINT=REGION-aiplatform.googleapis.com
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer `gcloud auth print-access-token`" \
  https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/REGION/indexEndpoints \
  -d '{
     "displayName": "DISPLAY_NAME",
     "privateServiceConnectConfig": {
       "enablePrivateServiceConnect": true,
       "projectAllowlist": [ "VPC_PROJECT_1", "VPC_PROJECT_2", "VPC_PROJECT_N"]
     }
   }
```

### 控制台

如需创建端点，请执行以下操作：

1. 点击以下按钮前往 Google Cloud 控制台中的 Vector Search。这里会显示活跃索引的列表。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 选择**索引端点**标签页。这里会显示索引端点。
3. 点击 add_box**创建新端点**。此时会打开**新建索引端点**面板。
4. 在**显示名称**中，输入索引端点的显示名称。此名称用于为端点创建 ID，以后无法更新。
5. 从**区域**下拉列表中选择一个区域。
6. 在**访问权限**下，点击 **Private Service Connect（预览版）**。
7. 此时会显示一个文本字段，您可以在其中指定要使用的 VPC 项目。添加您要使用的 VPC 项目的 ID 或编号。
8. 点击**创建**。

## 索引部署选项简介

> **注意**： 如果 `DeployedIndex` 使用的每个分片的副本数小于 2，则会从 [Agent Platform 服务等级协议](https://cloud.google.com/terms/vector-search/sla?hl=zh-cn)中排除。如要让 SLA 涵盖 `DeployedIndex`，您必须将 `minReplicaCount` 设置为不小于 2 的值，并且必须根据工作负载大小进行充分的预配。为了充分预配资源，我们建议在 CPU/内存使用率持续达到 60% 时添加更多副本。

您可以使用自动或手动服务连接部署索引。

- [通过 Private Service Connect 自动化进行部署](../../index.md#automate)：设置服务连接政策并部署索引。设置服务连接政策后，您无需每次都创建计算地址和转发规则，即可部署到特定网络。
- [通过手动连接进行部署](../../index.md#manual-connect)：部署索引并手动创建计算地址和转发规则。如果您需要为同一服务连接 URI 使用多个 IP 地址，可以选择此选项，但这并非常见的使用情形。

## 使用 Private Service Connect 自动化功能进行部署

您可以设置服务连接政策，这样就不必在每次部署索引后手动创建计算地址和转发规则。

1. 首先，[创建服务连接政策](../../index.md#create-scp)，指定要将索引部署到的网络、服务类和区域。此设置是一次性的。如果您已完成此步骤，请跳至下一个步骤。
2. [部署索引](../../index.md#deploy-index-automatic)。

### 限制

自动化仅允许每个网络每个项目有一个 IP 地址。如果您需要使用多个 IP 地址，请参阅[手动部署索引](../../index.md#manual-connect)。

### 创建服务连接政策

您必须是网络管理员才能创建服务连接政策，以自动部署索引。

如需自动部署索引，请按以下步骤操作：

1. 创建服务连接政策。

   ```bash
   gcloud network-connectivity service-connection-policies create <policy_name> \
   --project=<vpc_project> --network=<network_name> # in the format projects/<project_id>/global/networks/<network_name> \
   --service-class=gcp-vertexai --region=<region> --subnets=<psc subnets>
   ```

  - `PROJECT`：服务项目，您将在其中创建 Gemini Enterprise Agent Platform 资源。
  - `VPC_PROJECT`：您的客户端 VPC 所在的项目。对于独立 VPC 设置，这与 $PROJECT 相同。对于共享 VPC 设置，这是 VPC 宿主项目。
  - `NETWORK_NAME`：要部署到的网络的名称，格式为 `projects//global/networks/`。
  - `REGION`：网络区域。
  - `PSC_SUBNETS`：要使用的 Private Service Connect 子网。

2. 查看服务连接政策。

   ```bash
   gcloud network-connectivity service-connection-policies list --project=<vpc_project> -–region=<region>
   ```

如需详细了解服务连接政策，请参阅[配置服务连接政策](https://docs.cloud.google.com/vpc/docs/configure-service-connection-policies?hl=zh-cn)。

### 部署索引

### REST

- `PROJECT`：服务项目，您将在其中创建 Gemini Enterprise Agent Platform 资源。
- `VPC_PROJECT`：您的客户端 VPC 所在的项目。对于共享 VPC 设置，这是 VPC 宿主项目。
- `DISPLAY_NAME`：为端点指定的显示名称。此名称用于为端点创建 ID，以后无法更新。
- `NETWORK_NAME`：要部署到的网络的名称，格式为 `projects//global/networks/`。
- `REGION`：网络区域。
- `PSC_SUBNETS`：要使用的 Private Service Connect 子网。

```bash
PROJECT=PROJECT
VPC_PROJECTS=VPC_PROJECTS
REGION=REGION
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)"
-H "Content-Type: application/json; charset=utf-8" "https://LOCATIONAL_ENDPOINT.googleapis.com/v1/projects/PROJECT_NUMBER/locations/REGION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
-d '{
  "deployedIndex": {
    "id": "DEPLOYED_INDEX_ID",
    "index": "projects/PROJECT/locations/us-central1/indexes/INDEX_ID ",
    "displayName": "DISPLAY_NAME",
    "psc_automation_configs": [
      { "project_id": "PROJECT_1", "network": "NETWORK_NAME_1" },
      { "project_id": "PROJECT_2", "network": "NETWORK_NAME_2" },
      { "project_id": "PROJECT_N", "network": "NETWORK_NAME_N" }]
    }
}'
```

### 控制台

如需部署端点，请执行以下操作：

1. 点击以下按钮前往 Google Cloud 控制台中的 Vector Search。这里会显示活跃索引的列表。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)
2. 点击要部署的已启用 Private Service Connect 的 Vector Search 端点的**部署**按钮。此时会显示**部署索引**滑动面板。
3. 在**显示名称**中，输入已部署的索引的显示名称。此名称用于创建 ID，以后无法更新。
4. 点击**端点**，然后选择要部署到的索引端点。
5. （可选）点击**机器类型**，手动选择要将索引部署到的机器类型。默认情况下，系统会根据索引分片大小自动选择机器类型。

您现在需要添加 Private Service Connect 自动化配置。为此，请执行以下操作：

1. 在 **PSC 自动化配置**部分中，点击 add_box**添加新配置**。
2. 输入要连接的 VPC 项目的名称。
3. 输入要连接的 VPC 项目的网络名称。必须采用以下格式：`projects/`**`<project_number>`**`/global/networks/`**`<network_name>`**。
4. （可选）点击 add_box**添加新配置**，然后继续添加 Private Service Connect 自动化配置。
5. 点击**部署**以完成。

> **注意**： 部署可能需要 30 分钟以上才能完成。

### 删除服务连接政策

如果您需要删除服务连接政策，请运行以下命令：

```bash
gcloud network-connectivity service-connection-policies delete --project=<vpc_project> –-region=<region> <policy_name>
```

如需详细了解服务连接政策，请参阅[配置服务连接政策](https://docs.cloud.google.com/vpc/docs/configure-service-connection-policies?hl=zh-cn)。

## 通过手动连接进行部署

部署索引并在 VPC 项目中创建转发规则。

### 部署索引

现在索引已准备就绪，在此步骤中，您可以将索引部署到您在启用 Private Service Connect 的情况下创建的端点。

### gcloud

本示例使用 [`gcloud ai index-endpoints deploy-index` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/deploy-index?hl=zh-cn)。

在使用下面的命令数据之前，请先进行以下替换：

- `INDEX_ENDPOINT_ID`：索引端点的 ID。
- `DEPLOYED_INDEX_ID`：用户指定的字符串，用于唯一标识已部署的索引。必须以字母开头，并且只包含字母、数字或下划线。如需了解格式准则，请参阅 [DeployedIndex.id](../../reference/rpc/google.cloud.aiplatform.v1.md#google.cloud.aiplatform.v1.DeployedIndex)。
- `DEPLOYED_INDEX_ENDPOINT_NAME`：已部署索引端点的显示名称。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID \
    --deployed-index-id=DEPLOYED_INDEX_ID \
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME \
    --index=INDEX_ID \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID `
    --deployed-index-id=DEPLOYED_INDEX_ID `
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME `
    --index=INDEX_ID `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME ^
    --index=INDEX_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `INDEX_ENDPOINT_ID`：索引端点的 ID。
- `DEPLOYED_INDEX_ID`：用户指定的字符串，用于唯一标识已部署的索引。必须以字母开头，并且只包含字母、数字或下划线。如需了解格式准则，请参阅 [DeployedIndex.id](../../reference/rpc/google.cloud.aiplatform.v1.md#google.cloud.aiplatform.v1.DeployedIndex)。
- `DEPLOYED_INDEX_ENDPOINT_NAME`：已部署索引端点的显示名称。
- `INDEX_ID`：索引的 ID。
- `LOCATION`：您使用 Agent Platform 的区域。
- `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex
```

请求 JSON 正文：

```
{
 "deployedIndex": {
   "id": "DEPLOYED_INDEX_ID",
   "index": "projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID",
   "displayName": "DEPLOYED_INDEX_ENDPOINT_NAME"
 }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-10-19T17:53:16.502088Z",
     "updateTime": "2022-10-19T17:53:16.502088Z"
   },
   "deployedIndexId": "DEPLOYED_INDEX_ID"
 }
}
```

### Terraform

以下示例使用 [`vertex_ai_index_endpoint_deployed_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index_endpoint_deployed_index) Terraform 资源创建所部署的索引端点。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```hcl
provider "google" {
  region = "us-central1"
}

resource "google_vertex_ai_index_endpoint_deployed_index" "default" {
  depends_on        = [google_vertex_ai_index_endpoint.default]
  index_endpoint    = google_vertex_ai_index_endpoint.default.id
  index             = google_vertex_ai_index.default.id
  deployed_index_id = "deployed_index_for_psc"
}

resource "google_vertex_ai_index_endpoint" "default" {
  display_name = "sample-endpoint"
  description  = "A sample index endpoint with Private Service Connect enabled"
  region       = "us-central1"
  private_service_connect_config {
    enable_private_service_connect = true
    project_allowlist = [
      data.google_project.project.project_id,
    ]
  }
}

data "google_project" "project" {}

# Cloud Storage bucket name must be unique
resource "random_id" "default" {
  byte_length = 8
}

# Create a Cloud Storage bucket
resource "google_storage_bucket" "bucket" {
  name                        = "vertex-ai-index-bucket-${random_id.default.hex}"
  location                    = "us-central1"
  uniform_bucket_level_access = true
}

# Create index content
resource "google_storage_bucket_object" "data" {
  name    = "contents/data.json"
  bucket  = google_storage_bucket.bucket.name
  content = <<EOF
{"id": "42", "embedding": [0.5, 1.0], "restricts": [{"namespace": "class", "allow": ["cat", "pet"]},{"namespace": "category", "allow": ["feline"]}]}
{"id": "43", "embedding": [0.6, 1.0], "restricts": [{"namespace": "class", "allow": ["dog", "pet"]},{"namespace": "category", "allow": ["canine"]}]}
EOF
}

resource "google_vertex_ai_index" "default" {
  region       = "us-central1"
  display_name = "sample-index-batch-update"
  description  = "A sample index for batch update"
  labels = {
    foo = "bar"
  }

  metadata {
    contents_delta_uri = "gs://${google_storage_bucket.bucket.name}/contents"
    config {
      dimensions                  = 2
      approximate_neighbors_count = 150
      distance_measure_type       = "DOT_PRODUCT_DISTANCE"
      algorithm_config {
        tree_ah_config {
          leaf_node_embedding_count    = 500
          leaf_nodes_to_search_percent = 7
        }
      }
    }
  }
  index_update_method = "BATCH_UPDATE"

  timeouts {
    create = "2h"
    update = "1h"
  }
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```verilog
def vector_search_deploy_index(
    project: str,
    location: str,
    index_name: str,
    index_endpoint_name: str,
    deployed_index_id: str,
) -> None:
    """Deploy a vector search index to a vector search index endpoint.

    Args:
        project (str): Required. Project ID
        location (str): Required. The region name
        index_name (str): Required. The index to update. A fully-qualified index
          resource name or a index ID.  Example:
          "projects/123/locations/us-central1/indexes/my_index_id" or
          "my_index_id".
        index_endpoint_name (str): Required. Index endpoint to deploy the index
          to.
        deployed_index_id (str): Required. The user specified ID of the
          DeployedIndex.
    """
    # Initialize the Vertex AI client
    aiplatform.init(project=project, location=location)

    # Create the index instance from an existing index
    index = aiplatform.MatchingEngineIndex(index_name=index_name)

    # Create the index endpoint instance from an existing endpoint.
    index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
        index_endpoint_name=index_endpoint_name
    )

    # Deploy Index to Endpoint
    index_endpoint = index_endpoint.deploy_index(
        index=index, deployed_index_id=deployed_index_id
    )

    print(index_endpoint.deployed_indexes)
```

### 控制台

按照以下说明部署索引。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**部署和使用**部分。选择**Vector Search**。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes?hl=zh-cn)。系统会显示活跃索引列表。
2. 选择您要部署的索引的名称。系统会打开索引详情页面。
3. 在索引详情页面中，点击 **add_box 部署到端点**。系统会打开索引部署面板。
4. 输入显示名称，此名称充当 ID 且无法更新。
5. 从**端点**下拉列表中，选择要将此索引部署到的端点。注意：如果索引已部署到该端点，则该端点不可用。
6. 可选：在**机器类型**字段中，选择标准内存或高内存。
7. 可选。选择**启用自动扩缩功能**，以根据工作负载的需求自动调整节点数量。如果停用自动扩缩，则默认副本数为 2。
8. 点击**部署**以将索引部署到端点。注意：部署过程大约需要 30 分钟。

### 在 VPC 项目中创建转发规则

索引部署完成后，索引端点会返回服务连接 URI，而不是 IP 地址。您需要创建计算地址，并使用创建的计算地址在 VPC 项目中创建以服务连接为目标的转发规则。如需创建计算地址，请使用以下示例：

```bash
gcloud compute addresses create ${ADDRESS_NAME:?} \
    --region=${REGION:?} \
    --subnet=${SUBNET_NAME:?} \
    --project=${VPC_PROJECT:?}
```

如需使用创建的计算地址创建以服务连接 URI 为目标的转发规则，请使用以下示例：

```bash
SERVICE_ATTACHMENT_URI=`gcloud ai index-endpoints describe {INDEX_ENDPOINT_ID}
--format="value(deployedIndexes.privateEndpoints.serviceAttachment)"`

gcloud compute forwarding-rules create ${ENDPOINT_NAME:?} \
    --network=${NETWORK_NAME:?} \
    --address=${ADDRESS_NAME:?} \
    --target-service-attachment=${SERVICE_ATTACHMENT_URI:?} \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}
```

#### （可选）为 IP 地址创建 DNS 记录

如果您想连接和加载而不记住实际 IP 地址，则可以创建 DNS 记录。这是可选步骤。

```bash
DNS_NAME_SUFFIX=matchingengine.vertexai.goog. # Don't forget the "." in the end.
DNS_NAME=${INDEX_ENDPOINT_ID:?}.${REGION:?}.${DNS_NAME_SUFFIX:?}

gcloud dns managed-zones create ${DNS_ZONE_NAME:?} \
    --dns-name=${DNS_NAME_SUFFIX:?} \
    --visibility=private \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}

gcloud dns record-sets create ${DNS_NAME:?} \
    --rrdatas=${IP_ADDRESS:?} \
    --type=A --ttl=60 \
    --zone=${DNS_ZONE_NAME:?} \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}
```

## 将查询发送到索引端点

现在，您已使用 Private Service Connect 创建了端点并创建了索引，可以开始运行查询了。

如需查询索引，请参阅[查询索引以获取最近的邻居](query-index-vpc.md)。

## 后续步骤

- 了解如何[更新和重建索引](update-rebuild-index.md)
- 了解如何[监控索引端点](monitor.md)
