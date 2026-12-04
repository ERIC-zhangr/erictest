---
title: "管理对 Agent Platform Workbench 实例的访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access?hl=zh-cn
---

本指南介绍如何授予对特定 Gemini Enterprise Agent Platform Workbench 实例的访问权限。如需了解如何管理对 Gemini Enterprise Agent Platform 资源的访问权限，请参阅[有关访问权限控制的 Agent Platform 页面](../../../machine-learning/general/access-control.md)。

您可以通过在 Agent Platform Workbench 实例上设置[身份和访问权限管理 (IAM) 政策](https://docs.cloud.google.com/iam/docs/policies?hl=zh-cn)来授予对该实例的访问权限。该政策会将一个或多个主账号（例如一个用户或一个服务账号）绑定到一个或多个[角色](iam.md#iam-roles)。每个角色都包含一系列可让主账号与实例互动的权限。

您可以授予实例（而非项目、文件夹或组织等父资源）的访问权限，以执行[最小权限](https://docs.cloud.google.com/iam/docs/using-iam-securely?hl=zh-cn#least_privilege)原则。

如果您授予对[父资源](https://docs.cloud.google.com/iam/docs/resource-hierarchy-access-control?hl=zh-cn)（例如，一个项目）的访问权限，则也隐含授予了对其所有子资源（例如，该项目中的所有实例）的访问权限。如需限制对资源的访问权限，请尽可能针对较低级层的资源设置 IAM 政策，而不是在项目级层或更高级层设置。

如需大致了解如何授予、更改和撤消对与 Agent Platform Workbench 无关的资源的访问权限（例如，授予对 Google Cloud 项目的访问权限），请参阅 IAM 文档中有关[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)的内容。

### 访问权限限制

对实例的访问权限可以包括各种功能，具体取决于您分配给主账号的角色。例如，您可以向主账号授予启动、停止、升级和监控实例运行状况的权限。如需查看可用 IAM 权限的完整列表，请参阅[预定义的 Agent Platform Workbench IAM 角色](iam.md#iam_roles)。

但是，即使为主账号授予对 Agent Platform Workbench 实例的完整访问权限，也不会授予使用该实例的 JupyterLab 界面的权限。
如需授予对 JupyterLab 界面的访问权限，请参阅[管理对实例的 JupyterLab 界面的访问权限](manage-access-jupyterlab.md)。

## 授予对 Agent Platform Workbench 实例的访问权限

如需向用户授予访问特定 Agent Platform Workbench 实例的权限，请对实例设置 [IAM 政策](https://docs.cloud.google.com/iam/docs/policies?hl=zh-cn)。

### gcloud

如需向主账号授予 Agent Platform Workbench 实例上的角色，请使用 [`get-iam-policy`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/get-iam-policy?hl=zh-cn) 命令检索当前政策，修改当前政策的访问权限，然后使用 [`set-iam-policy`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/set-iam-policy?hl=zh-cn) 命令更新实例上的政策。

### 检索当前政策

在使用下面的命令数据之前，请先进行以下替换：

- `INSTANCE_NAME`：实例的名称
- `PROJECT_ID`：您的 Google Cloud 项目 ID
- `LOCATION`：实例所在的可用区

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION
```

#### Windows (cmd.exe)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION
```

响应是实例的 IAM 政策的文本。请查看以下示例。

```
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

### 修改政策

1. 使用文本编辑器修改该政策，以添加或移除主账号及其关联的角色。例如，如需向 `eve@example.com` 授予 `notebooks.admin` 角色，请将以下新绑定添加到政策中的 `"bindings"` 部分：

   ```transact-sql
   {
     "role": "roles/notebooks.admin",
     "members": [
       "user:eve@example.com"
     ]
   }
   ```

   添加新绑定后，政策可能如下所示：

   ```transact-sql
   {
     "bindings": [
       {
         "role": "roles/notebooks.viewer",
         "members": [
           "user:email@example.com"
         ]
       },
       {
         "role": "roles/notebooks.admin",
         "members": [
           "user:eve@example.com"
         ]
       }
     ],
     "etag": "BwWWja0YfJA=",
     "version": 3
   }
   ```
2. 将更新后的政策保存在名为 `request.json` 的文件中。

### 更新实例的政策

在请求正文中，提供上一步中更新后的 IAM 政策，并嵌套在 `"policy"` 部分内。

在使用下面的命令数据之前，请先进行以下替换：

- `INSTANCE_NAME`：实例的名称
- `PROJECT_ID`：您的 Google Cloud 项目 ID
- `LOCATION`：实例所在的可用区

将以下内容保存在名为 `request.json` 的文件中：

```json
{
  "policy": {
    "bindings": [
      {
        "role": "roles/notebooks.viewer",
        "members": [
          "user:email@example.com"
        ]
      },
      {
        "role": "roles/notebooks.admin",
        "members": [
          "user:eve@example.com"
        ]
      }
    ],
    "etag": "BwWWja0YfJA=",
    "version": 3
  }
}
```

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    request.json --format=json
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    request.json --format=json
```

#### Windows (cmd.exe)

> **注意**：通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    request.json --format=json
```

### 授予对 JupyterLab 接口的访问权限

向主账号授予对 Agent Platform Workbench 实例的访问权限不会授予使用该实例的 JupyterLab 界面的权限。如需授予对 JupyterLab 界面的访问权限，请参阅[管理对 Agent Platform Workbench 实例的 JupyterLab 界面的访问权限](manage-access-jupyterlab.md)。

### API

如需向主账号授予 Agent Platform Workbench 实例上的角色，请使用 [`getIamPolicy`](../reference/rest/v2/projects.locations.instances/getIamPolicy.md) 方法检索当前政策，修改当前政策的访问权限，然后使用 [`setIamPolicy`](../reference/rest/v2/projects.locations.instances/setIamPolicy.md) 方法更新实例上的政策。

### 检索当前政策

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID
- `LOCATION`：实例所在的可用区
- `INSTANCE_NAME`：实例的名称

HTTP 方法和网址：

```
GET https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy" | Select-Object -Expand Content
```

响应是实例的 IAM 政策的文本。请查看以下示例。

```
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

### 修改政策

使用文本编辑器修改该政策，以添加或移除主账号及其关联的角色。例如，如需向 eve@example.com 授予 `notebooks.admin` 角色，请将以下新绑定添加到政策中的 `"bindings"` 部分：

```transact-sql
{
  "role": "roles/notebooks.admin",
  "members": [
    "user:eve@example.com"
  ]
}
```

添加新绑定后，政策可能如下所示：

```transact-sql
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    },
    {
      "role": "roles/notebooks.admin",
      "members": [
        "user:eve@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

### 更新实例的政策

在请求正文中，提供上一步中更新后的 IAM 政策，并嵌套在 `"policy"` 部分内。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID
- `LOCATION`：实例所在的可用区
- `INSTANCE_NAME`：实例的名称

HTTP 方法和网址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy
```

请求 JSON 正文：

```
{
  "policy": {
    "bindings": [
      {
        "role": "roles/notebooks.viewer",
        "members": [
          "user:email@example.com"
        ]
      },
      {
        "role": "roles/notebooks.admin",
        "members": [
          "user:eve@example.com"
        ]
      }
    ],
    "etag": "BwWWja0YfJA=",
    "version": 3
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### 授予对 JupyterLab 接口的访问权限

向主账号授予对 Agent Platform Workbench 实例的访问权限不会授予使用该实例的 JupyterLab 界面的权限。如需授予对 JupyterLab 界面的访问权限，请参阅[管理对实例的 JupyterLab 界面的访问权限](manage-access-jupyterlab.md)。

## 后续步骤

- [为主账号授予对 JupyterLab 的访问权限。](manage-access-jupyterlab.md)
- 如需了解 Identity and Access Management (IAM) 以及 IAM 角色如何帮助授予和限制访问权限，请参阅 [IAM 文档](https://docs.cloud.google.com/iam/docs?hl=zh-cn)。
- 了解[适用于 Agent Platform Workbench 的 IAM 角色](iam.md)。
- 了解如何创建和管理[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)。
- 如需了解如何授予对其他 Google 资源的访问权限，请参阅[管理对其他资源的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。
