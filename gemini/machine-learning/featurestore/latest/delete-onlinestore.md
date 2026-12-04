---
title: "删除在线存储区"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-onlinestore?hl=zh-cn
---

您可以删除现有的在线存储区实例，即使它包含特征视图实例也是如此。如果在线存储区实例包含现有的特征视图实例，则可以使用 `force` 查询参数删除在线存储区及其特征视图。

> **注意：**在删除包含特征视图的在线存储区之前，请停止这些特征视图中正在进行的任何在线传送操作。

## 准备工作

向 Gemini Enterprise Agent Platform 进行身份验证，除非您已完成此操作。

选择标签页以了解您打算如何使用本页面上的示例：

### 控制台

当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

### REST

如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

## 删除在线存储区实例

使用以下示例可从项目中删除在线存储区及其组成特征视图。

### 控制台

请按照以下说明，使用 Google Cloud 控制台删除网店及其所有特征视图。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往 **Feature Store** 页面。

   [转到 Feature Store 页面](https://console.cloud.google.com/agent-platform/feature-store?hl=zh-cn)
2. 点击**在线存储区**。
3. 选中您要删除的在线存储区旁边的复选框。
4. 点击**删除**，然后点击**确认**。

### REST

如需删除 [`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源，请使用 [featureOnlineStores.delete](../../../reference/rest/v1/projects.locations.featureOnlineStores/delete.md) 方法发送 `DELETE` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：在线存储区所在的区域，例如 `us-central1`。
- `PROJECT_ID`：您的项目 ID。
- `FEATUREONLINESTORE_NAME`：您要删除的在线存储区实例的名称。
- `BOOLEAN`：可选。如需删除在线实例（即使其包含特征视图），请输入 `true`。默认值为 `false`。

HTTP 方法和网址：

```
DELETE https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME?force=BOOLEAN
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X DELETE \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME?force=BOOLEAN"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME?force=BOOLEAN" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T17:30:31.741064Z",
      "updateTime": "2023-09-15T17:30:31.741064Z"
    }
  }
}
```

## 后续步骤

- 了解如何[更新在线存储区](update-onlinestore.md)。
- 了解如何[删除特征视图](delete-featureview.md)。
