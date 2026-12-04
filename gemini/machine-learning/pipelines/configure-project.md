---
title: "为 Gemini Enterprise Agent Platform Pipelines 配置 Google Cloud 项目"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project?hl=zh-cn
---

在使用 Agent Platform Pipelines 编排机器学习 (ML) 流水线之前，您必须设置 Google Cloud 项目。第一次运行流水线时，系统会在您的Google Cloud 项目中创建一些资源，例如 Vertex ML Metadata 使用的元数据存储区。

请按照以下说明为 Agent Platform Pipelines 配置项目。

1. [创建 Google Cloud 项目并将其配置为与 Agent Platform Pipelines 搭配使用](../../index.md#project)。
2. 如果您未指定服务账号，Agent Platform Pipelines 将使用 Compute Engine 默认服务账号来运行流水线。如需详细了解 Compute Engine 默认服务账号，请参阅[使用 Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances?hl=zh-cn#using_the_default_service_account)。

   我们建议您[创建服务账号以运行流水线，然后向此账号授予运行流水线所需的 Google Cloud 资源的精细权限](../../index.md#service-account)。
3. Agent Platform Pipelines 使用 Cloud Storage 来存储流水线运行的工件。[创建 Cloud Storage 存储桶并向您的服务账号授予对此存储桶的访问权限](../../index.md#storage)。
4. Agent Platform Pipelines 使用 Vertex ML Metadata 存储流水线运行创建的元数据。当您首次运行流水线时，如果项目的元数据存储区不存在，Gemini Enterprise Agent Platform 会创建项目的元数据存储区。

   如果您希望使用客户管理的加密密钥 (CMEK) 来加密数据，则可以在运行流水线之前手动[创建使用 CMEK 密钥的元数据存储区](../../index.md#create-metadata-store)。否则，如果项目中没有现有的默认元数据存储区，Gemini Enterprise Agent Platform 会使用您首次运行流水线时使用的 CMEK 密钥创建项目的元数据存储区。创建元数据存储区后，它使用的 CMEK 密钥与流水线运行中使用的 CMEK 密钥不同。

## 设置 Google Cloud 项目

请按照以下说明创建 Google Cloud 项目，并将其配置为与 Agent Platform Pipelines 搭配使用。

## 配置具有精细权限的服务账号

运行流水线时，您可以指定服务账号。您的流水线运行以此服务账号的权限执行。

如果您未指定服务账号，则流水线运行将使用 Compute Engine [默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)。如需详细了解 Compute Engine 默认服务账号，请参阅[使用 Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances?hl=zh-cn#using_the_default_service_account)。

- 请按照以下说明创建服务账号，并向此账号授予对 Google Cloud 资源的精细权限。

  1. 运行以下命令以创建服务账号。

     ```
     gcloud iam service-accounts create SERVICE_ACCOUNT_ID \
         --description="DESCRIPTION" \
         --display-name="DISPLAY_NAME" \
         --project=PROJECT_ID
     ```

     替换以下值：

     详细了解如何[创建服务账户](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts?hl=zh-cn)。

    - `SERVICE_ACCOUNT_ID`：服务账号的 ID。
    - `DESCRIPTION`：（可选。）服务账号的说明。
    - `DISPLAY_NAME`：此服务账号的显示名。
    - `PROJECT_ID`：要在其中创建服务账号的项目。

  2. 向您的服务账号授予对 Gemini Enterprise Agent Platform 的访问权限。
     请注意，访问权限更改可能需要一段时间才能拓展。如需了解详情，请参阅[访问权限更改传播](https://docs.cloud.google.com/iam/docs/access-change-propagation?hl=zh-cn)。

     ```
     gcloud projects add-iam-policy-binding PROJECT_ID \
         --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
         --role="roles/aiplatform.user"
     ```

     替换以下值：

     > **注意**： 使用 Agent Platform Pipelines 运行流水线所需的一组最低权限为 **aiplatform.metadataStores.get**、**storage.buckets.get**、**storage.objects.create** 和 **storage.objects.get**。首次在新项目中运行流水线时，您还必须添加 **aiplatform.metadataStores.create** 权限。要运行权限最少的流水线，请使用 Identity and Access Management [创建具有这些权限的自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)，并向您的服务账号授予此角色的访问权限（而不是 **roles/aiplatform.user**）。

    - `PROJECT_ID`：在其中创建您的服务账号的项目。
    - `SERVICE_ACCOUNT_ID`：服务账号的 ID。

  3. 您可以使用 Artifact Registry 托管容器映像和 Kubeflow Pipelines 模板。

     如需详细了解 Artifact Registry，请参阅 [Artifact Registry 文档](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn)。
  4. 向您的服务账号授予对在流水线中使用的任何 Google Cloud 资源的访问权限。

     ```
     gcloud projects add-iam-policy-binding PROJECT_ID \
         --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
         --role="ROLE_NAME"
     ```

     替换以下值：

    - `PROJECT_ID`：在其中创建您的服务账号的项目。
    - `SERVICE_ACCOUNT_ID`：服务账号的 ID。
    - `ROLE_NAME`：要授予此服务账号的 Identity and Access Management 角色。

  5. 如需使用 Agent Platform Pipelines 通过此服务账号运行流水线，请运行以下命令，为您的用户账号授予服务账号的 **roles/iam.serviceAccountUser** 角色。

     ```
     gcloud iam service-accounts add-iam-policy-binding \
         SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
         --member="user:USER_EMAIL" \
         --role="roles/iam.serviceAccountUser"
     ```

     替换以下值：

    - `SERVICE_ACCOUNT_ID`：服务账号的 ID。
    - `PROJECT_ID`：在其中创建您的服务账号的项目。
    - `USER_EMAIL`：以此服务账号身份运行流水线的用户的电子邮件地址。

- 如果您希望使用 Compute Engine 默认服务账号来运行流水线，请启用 Compute Engine API 并向默认服务账号授予对 Gemini Enterprise Agent Platform 的访问权限。请注意，访问权限更改可能需要一段时间才能拓展。如需了解详情，请参阅[访问权限更改传播](https://docs.cloud.google.com/iam/docs/access-change-propagation?hl=zh-cn)。

  ```
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
      --role="roles/aiplatform.user"
  ```

  替换以下值：

  **启用 API 所需的角色**

  如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

  [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=compute.googleapis.com&hl=zh-cn)

  - `PROJECT_ID`：在其中创建您的默认服务账号的项目。
  - `PROJECT_NUMBER`：创建默认服务账号的项目的编号。

## 为流水线工件配置 Cloud Storage 存储桶

Agent Platform Pipelines 使用 Cloud Storage 存储流水线运行的制品。按照以下说明创建 Cloud Storage 存储桶，并向您的服务账号（或 Compute Engine 默认服务账号）授予读取和写入该存储桶中的对象的权限。

1. 运行以下命令，在要在其中运行流水线的区域中创建 Cloud Storage 存储桶。

   ```
   gcloud storage buckets create gs://BUCKET_NAME --location=BUCKET_LOCATION --project=PROJECT_ID
   ```

   替换以下值：

   详细了解如何[创建 Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)。

  - `PROJECT_ID`：指定与您的存储桶关联的项目。
  - `BUCKET_LOCATION`：指定存储桶的[位置](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn)，例如 `US-CENTRAL1`。
  - `BUCKET_NAME`：您要为存储桶指定的名称（须遵循[命名要求](https://docs.cloud.google.com/storage/docs/buckets?hl=zh-cn#naming)）。例如 `my-bucket`。

2. 运行以下命令，向您的服务账号授予读写您在上一步创建的存储桶中的流水线工件的访问权限。

   ```
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
   --member=serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
   --role=roles/storage.objectUser
   ```

   替换以下值：

   或者，如果您希望使用 Compute Engine 默认服务账号运行流水线，请运行 [`gcloud iam service-accounts list`](https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/list?hl=zh-cn) 命令来查找该账号的项目编号。

   ```
   gcloud iam service-accounts list
   ```

   Compute Engine 默认服务账号的名称如下：`PROJECT_NUMBER-compute@developer.gserviceaccount.com`

   运行以下命令，向 Compute Engine 默认服务账号授予读取和写入您在上一步创建的存储桶中的流水线工件的权限。

   ```
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
   --member=serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com \
   --role=roles/storage.objectUser
   ```

   替换以下值：

   详细了解如何[控制对 Cloud Storage 存储桶的访问权限](https://docs.cloud.google.com/storage/docs/access-control?hl=zh-cn)。

  - `SERVICE_ACCOUNT_ID`：服务账号的 ID。
  - `PROJECT_ID`：在其中创建您的服务账号的项目。
  - `BUCKET_NAME`：您要向服务账号授予其访问权限的存储桶的名称。

  - `PROJECT_NUMBER`：Compute Engine 默认服务账号的项目编号。
  - `BUCKET_NAME`：您要向服务账号授予其访问权限的存储桶的名称。

## 创建使用 CMEK 的元数据存储区（可选）

请按照以下说明创建 CMEK 并设置使用此 CMEK 的 Vertex ML Metadata 元数据存储区。

1. [使用 Cloud Key Management Service 配置客户管理的加密密钥。](../general/cmek.md#configure-cmek)
2. 使用以下 REST 调用来创建使用 CMEK 的项目默认元数据存储。

   在使用任何请求数据之前，请先进行以下替换：

   HTTP 方法和网址：

   ```
   POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default
   ```

   请求 JSON 正文：

   ```
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   ```

   如需发送您的请求，请展开以下选项之一：

   #### curl（Linux、macOS 或 Cloud Shell）

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

   将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

   ```
   cat > request.json << 'EOF'
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   EOF
   ```

   然后，执行以下命令以发送 REST 请求：

   ```
   curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default"
   ```

   #### PowerShell (Windows)

   > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以通过运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前的活跃账号。

   将请求正文保存在名为 `request.json` 的文件中。在终端中运行以下命令，在当前目录中创建或覆盖此文件：

   ```
   @'
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   '@  | Out-File -FilePath request.json -Encoding utf8
   ```

   然后，执行以下命令以发送 REST 请求：

   ```
   $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default" | Select-Object -Expand Content
   ```

   您应该收到类似以下内容的 JSON 响应：

   ```
   {
     "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATIONS_ID",
     "metadata": {
       "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateMetadataStoreOperationMetadata",
       "genericMetadata": {
         "createTime": "2021-05-18T18:47:14.494997Z",
         "updateTime": "2021-05-18T18:47:14.494997Z"
       }
     }
   }
   ```

  - `LOCATION_ID`：您的区域。
  - `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
    。
  - `KEY_RING`：加密密钥所在的 Cloud KMS 密钥环的名称。
  - `KEY_NAME`：您要用于此元数据存储区的加密密钥的名称。
