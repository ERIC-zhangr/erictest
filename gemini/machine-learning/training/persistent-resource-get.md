---
title: "获取永久性资源信息"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get?hl=zh-cn
---

本页面介绍如何获取永久性资源的列表，以及如何获取
特定永久性资源的相关信息，可通过 Google Cloud 控制台、
Google Cloud CLI、Python 版 Agent Platform SDK 和 REST API 获取。

## 所需的角色

如需获得获取永久性资源信息所需的权限，请让管理员向您授予项目的[Agent Platform Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.viewer) (`roles/aiplatform.viewer`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

此预定义角色可提供获取永久性资源信息所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

获取永久性资源信息需要以下权限：

- `aiplatform.persistentResources.get`
- `aiplatform.persistentResources.list`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

## 获取永久性资源列表

选择以下标签页之一，了解如何获取现有永久性资源的列表。

### 控制台

如需在 Google Cloud 控制台中查看永久性资源列表，请前往
**永久性资源** 页面。

[转到“永久性资源”](https://console.cloud.google.com/agent-platform/training/persistent-resources?hl=zh-cn)

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `PROJECT_ID`：您要获取永久性资源列表的 Google Cloud 项目
   ID。
- `LOCATION`：要创建永久性资源的区域。如需查看受支持区域的列表，请参阅[功能可用性](../general/locations.md#feature-availability)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources list \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources list `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources list ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

您应该会收到类似如下所示的响应：

#### 响应

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
---
createTime: '2023-09-12T20:45:33.220989Z'
displayName: test
name: projects/123456789012/locations/us-central1/persistentResources/test-persistent-resource
resourcePools:
- autoscalingSpec:
    maxReplicaCount: '4'
    minReplicaCount: '1'
  diskSpec:
    bootDiskSizeGb: 100
    bootDiskType: pd-standard
  id: n1-highmem-2-nvidia-tesla-t4-1
  machineSpec:
    acceleratorCount: 1
    acceleratorType: NVIDIA_TESLA_T4
    machineType: n1-highmem-2
  replicaCount: '1'
startTime: '2023-09-12T20:50:36.992739253Z'
state: RUNNING
updateTime: '2023-09-12T20:50:42.813723Z'
---
createTime: '2023-09-12T20:37:21.691977Z'
displayName: my-persistent-resource
name: projects/123456789012/locations/us-central1/persistentResources/my-persistent-resource
resourcePools:
- autoscalingSpec:
    maxReplicaCount: '12'
    minReplicaCount: '4'
  diskSpec:
    bootDiskSizeGb: 200
    bootDiskType: pd-standard
  id: n1-highmem-2-nvidia-tesla-t4-1
  machineSpec:
    acceleratorCount: 1
    acceleratorType: NVIDIA_TESLA_T4
    machineType: n1-highmem-2
  replicaCount: '4'
- diskSpec:
    bootDiskSizeGb: 100
    bootDiskType: pd-ssd
  id: n1-standard-4
  machineSpec:
    machineType: n1-standard-4
  replicaCount: '4'
startTime: '2023-09-12T20:42:46.495575169Z'
state: RUNNING
updateTime: '2023-09-12T20:42:51.519271Z'
```

### Python

试用此示例之前，请按照 Python 设置说明进行操作，请参阅
 [Agent Platform 快速入门：使用 客户端库](../start/client-libraries.md)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅

 [为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

列表中的每个永久性资源的状态都由一个数值表示。如需了解详情，请参阅 Agent Platform SDK 中的[状态定义](https://github.com/googleapis/python-aiplatform/blob/c76ac624a4b708dc5980ec64eb52661eb7c8061d/google/cloud/aiplatform/preview/persistent_resource.py#L95-L113)。

```python
from google.cloud.aiplatform.preview import persistent_resource

# Optional arguments:
# filter (str): An expression for filtering the results of the request. For
#   field names both snake_case and camelCase are supported.
# order_by (str): A comma-separated list of fields to order by, sorted in
#   ascending order. Use "desc" after a field name for descending. Supported
#   fields: `display_name`, `create_time`, `update_time`

# List the persistent resource on the project.

resource_list = persistent_resource.PersistentResource.list()

for i in range(len(resource_list)):
    print(resource_list[i].name)
    print(resource_list[i].state)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您要获取永久性资源列表的 Google Cloud 项目
   ID。
- `LOCATION`：要创建永久性资源的区域。如需查看受支持区域的列表，请参阅[功能可用性](../general/locations.md#feature-availability)。

HTTP 方法和网址：

```
GET https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "persistentResources": [
    {
      "name": "projects/123456789012/locations/us-central1/persistentResources/test-persistent-resource",
      "displayName": "test",
      "resourcePools": [
        {
          "id": "n1-highmem-2-nvidia-tesla-t4-1",
          "machineSpec": {
            "machineType": "n1-highmem-2",
            "acceleratorType": "NVIDIA_TESLA_T4",
            "acceleratorCount": 1
          },
          "replicaCount": "1",
          "diskSpec": {
            "bootDiskType": "pd-standard",
            "bootDiskSizeGb": 100
          },
          "autoscalingSpec": {
            "minReplicaCount": "1",
            "maxReplicaCount": "4"
          }
        }
      ],
      "state": "RUNNING",
      "createTime": "2023-09-12T20:45:33.220989Z",
      "startTime": "2023-09-12T20:50:36.992739253Z",
      "updateTime": "2023-09-12T20:50:42.813723Z"
    },
    {
      "name": "projects/123456789012/locations/us-central1/persistentResources/my-persistent-resource",
      "displayName": "my-persistent-resource",
      "resourcePools": [
        {
          "id": "n1-highmem-2-nvidia-tesla-t4-1",
          "machineSpec": {
            "machineType": "n1-highmem-2",
            "acceleratorType": "NVIDIA_TESLA_T4",
            "acceleratorCount": 1
          },
          "replicaCount": "4",
          "diskSpec": {
            "bootDiskType": "pd-standard",
            "bootDiskSizeGb": 200
          },
          "autoscalingSpec": {
            "minReplicaCount": "4",
            "maxReplicaCount": "12"
          }
        },
        {
          "id": "n1-standard-4",
          "machineSpec": {
            "machineType": "n1-standard-4"
          },
          "replicaCount": "4",
          "diskSpec": {
            "bootDiskType": "pd-ssd",
            "bootDiskSizeGb": 100
          }
        }
      ],
      "state": "RUNNING",
      "createTime": "2023-09-12T20:37:21.691977Z",
      "startTime": "2023-09-12T20:42:46.495575169Z",
      "updateTime": "2023-09-12T20:42:51.519271Z"
    },
  ]
}
```

## 获取永久性资源的相关信息

选择以下标签页之一，了解如何获取永久性资源的相关信息，包括其状态、硬件配置和可用副本。

### 控制台

如需在 Google Cloud 控制台中查看有关永久性资源的信息，请执行以下
操作：

1. 在 Google Cloud 控制台中，前往**永久性资源**页面。

   [转到“永久性资源”](https://console.cloud.google.com/agent-platform/training/persistent-resources?hl=zh-cn)
2. 点击要查看的永久性资源的名称。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `PROJECT_ID`：要获取相关信息的永久性资源的项目 ID。
- `LOCATION`：要获取相关信息的永久性资源所在的区域。
- `PERSISTENT_RESOURCE_ID`：要获取相关信息的永久性资源的 ID。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources describe PERSISTENT_RESOURCE_ID \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources describe PERSISTENT_RESOURCE_ID `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud ai persistent-resources describe PERSISTENT_RESOURCE_ID ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

您应该会收到类似如下所示的响应：

#### 响应

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
createTime: '2023-07-06T18:47:42.098296Z'
displayName: Test-Persistent-Resource
name: projects/123456789012/locations/us-central1/persistentResources/my-persistent-resource
resourcePools:
- diskSpec:
    bootDiskSizeGb: 100
    bootDiskType: pd-ssd
  machineSpec:
    machineType: n1-highmem-4
  replicaCount: '4'
- diskSpec:
    bootDiskSizeGb: 100
    bootDiskType: pd-ssd
  machineSpec:
    acceleratorCount: 1
    acceleratorType: NVIDIA_TESLA_P4
    machineType: n1-standard-4
  replicaCount: '4'
  usedReplicaCOunt: '2'
startTime: '2023-07-06T18:51:53.209127117Z'
state: RUNNING
updateTime: '2023-07-06T18:52:01.545109Z'
```

### Python

试用此示例之前，请按照 Python 设置说明进行操作，请参阅
 [Agent Platform 快速入门：使用 客户端库](../start/client-libraries.md)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅

 [为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
from google.cloud.aiplatform.preview import persistent_resource

resource_to_get = persistent_resource.PersistentResource(
    PERSISTENT_RESOURCE_ID
)

print(resource_to_get.display_name)
print(resource_to_get.state)
print(resource_to_get.start_time)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：要获取相关信息的永久性资源的项目 ID。
- `LOCATION`：要获取相关信息的永久性资源所在的区域。
- `PERSISTENT_RESOURCE_ID`：要获取相关信息的永久性资源的 ID。

HTTP 方法和网址：

```
GET https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/123456789012/locations/us-central1/persistentResources/test-persistent-resource",
  "displayName": "test",
  "resourcePools": [
    {
      "id": "n1-highmem-2-nvidia-tesla-t4-1",
      "machineSpec": {
        "machineType": "n1-highmem-2",
        "acceleratorType": "NVIDIA_TESLA_T4",
        "acceleratorCount": 1
      },
      "replicaCount": "1",
      "diskSpec": {
        "bootDiskType": "pd-standard",
        "bootDiskSizeGb": 100
      },
      "autoscalingSpec": {
        "minReplicaCount": "1",
        "maxReplicaCount": "4"
      }
    }
  ],
  "state": "RUNNING",
  "createTime": "2023-09-12T20:45:33.220989Z",
  "startTime": "2023-09-12T20:50:36.992739253Z",
  "updateTime": "2023-09-12T20:50:42.813723Z"
}
```

## 后续步骤

- [了解永久性资源](persistent-resource-overview.md)。
- [在永久性资源上运行训练作业](persistent-resource-train.md)。
- [获取永久性资源的相关信息](persistent-resource-get.md)。
- [重新启动永久性资源](persistent-resource-reboot.md)。
- [删除永久性资源](persistent-resource-delete.md)。
