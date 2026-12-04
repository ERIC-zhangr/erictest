---
title: "设置 Vertex AI TensorBoard"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup?hl=zh-cn
---

设置 Vertex AI TensorBoard 需要具备以下条件：

1. [创建具有所需权限的服务账号](tensorboard-setup.md#create-service-account)。
2. [创建 Cloud Storage 存储桶以存储 Vertex AI TensorBoard 日志](tensorboard-setup.md#create_storage_bucket)。
3. [创建 Vertex AI TensorBoard 实例](tensorboard-setup.md#create-tensorboard-instance)。

### 创建具有所需权限的服务账号

如需将 Vertex AI TensorBoard 与自定义训练进行集成，您需要[关联一个服务账号](../general/custom-service-account.md)。

> **注意**：如果您已有用于自定义训练的服务账号，则可以跳过此步骤。确保该服务账号具有与之关联的 [Storage Admin 角色](https://docs.cloud.google.com/storage/docs/access-control/iam-roles?hl=zh-cn) (`roles/storage.admin`) 和 [Agent Platform User 角色](../general/access-control.md#predefined-roles) (`roles/aiplatform.user`)。

1. 创建服务账号：

   ```bash
   gcloud --project=PROJECT_ID iam service-accounts create USER_SA_NAME
   ```

   请替换以下内容：

  - `PROJECT_ID`：您要在其中创建服务账号的项目的 ID。
  - `USER_SA_NAME`：您要创建的服务账号的唯一名称。

2. Gemini Enterprise Agent Platform 训练服务会使用该新的服务账号来访问 Google Cloud 服务和资源。如果需要，请使用以下命令授予相应角色：

   > **注意**：您至少需要项目级 setIamPolicy 权限才能运行这些命令。如需了解详情，请参阅[所需权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#required-permissions)。

   ```bash
   SA_EMAIL="USER_SA_NAME@PROJECT_ID.iam.gserviceaccount.com"

   gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:${SA_EMAIL}" \
      --role="roles/storage.admin"

   gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:${SA_EMAIL}" \
      --role="roles/aiplatform.user"
   ```

### 创建 Cloud Storage 存储桶以存储 Vertex AI TensorBoard 日志

您需要使用 Cloud Storage 存储桶来存储训练脚本生成的 Vertex AI TensorBoard 日志。该存储桶必须是[单区域](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn#location-r)（非多区域或双区域），并且以下资源必须位于同一区域：

- Cloud Storage 存储桶
- Gemini Enterprise Agent Platform 训练作业
- Vertex AI TensorBoard 实例

您可以使用现有存储桶，而不是按照此处所述的存储桶创建步骤执行操作。使用现有存储桶时，该存储桶的位置必须是[在其中创建 Vertex AI TensorBoard 实例](tensorboard-setup.md#create-tensorboard-instance)的位置。

```bash
UNIQUE_SUFFIX=$(python3 -c "import uuid; print(uuid.uuid4().hex[:8])")
GCS_BUCKET_NAME="PROJECT_ID-tb-logs-LOCATION_ID-${UNIQUE_SUFFIX}"
gcloud storage buckets create "gs://${GCS_BUCKET_NAME}" --location=LOCATION_ID
```

替换以下内容：

- `LOCATION_ID`：在其中创建 Vertex AI TensorBoard 实例的位置，例如 `us-central1`。

> **注意**：在为存储桶命名时使用唯一后缀有助于防止[存储桶抢注](https://cloud.google.com/storage/docs/best-practices?hl=zh-cn#naming)，即攻击者预先创建具有可预测名称的存储桶。在向存储桶写入数据之前，请务必验证您是否拥有该存储桶。

`GCS_BUCKET_NAME` 用于通过 REST [创建自定义训练作业](tensorboard-training.md#aiplatform_sdk_create_training_pipeline_custom_job_sample-drest)。

### 创建 Vertex AI TensorBoard 实例

必须先存在 Vertex AI TensorBoard 实例（该实例是存储 Vertex AI TensorBoard 实验的区域化资源），然后才能直观呈现实验。具体有两种方案可供选择。您可以使用默认实例，也可以手动创建一个。您可以在项目和区域中创建多个实例，但大多数用户只需要单个实例。

#### 使用默认 Vertex AI TensorBoard 实例

初始化 [Gemini Enterprise Agent Platform 实验](create-experiment.md#vertex-ai-sdk-for-python)时，系统会自动创建默认的 TensorBoard 实例。此支持性 TensorBoard 与 Gemini Enterprise Agent Platform 实验关联，并与所有后续 Gemini Enterprise Agent Platform Experiments 运行搭配使用。`tensorboard_resource_name` 可以直接从实验中检索。这是 Vertex AI TensorBoard 的最简单入门方式，应满足大多数用户的需求。

### Agent Platform SDK for Python

使用 Python 版 Agent Platform SDK 通过默认实例创建 Vertex AI TensorBoard 实验。从实验中检索 `tensorboard_resource_name`。
 请参阅 Agent Platform SDK 参考文档中的 [init](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_init) 和 [Experiment](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_Experiment)。

### Python

```python
from google.cloud import aiplatform

def create_experiment_default_tensorboard_sample(
    experiment_name: str,
    experiment_description: str,
    project: str,
    location: str,
):
    aiplatform.init(
        experiment=experiment_name,
        experiment_description=experiment_description,
        project=project,
        location=location,
    )

    tensorboard = aiplatform.Experiment(experiment_name).get_backing_tensorboard_resource()
    print(f"Tensorboard resource name: {tensorboard.name}")
```

  experiment_name：str，experiment_description：str，project：str，location：str，

- `experiment_name`：实验的名称。
- `experiment_description`：实验的说明。
- `project`：要在其中创建 TensorBoard 实例的项目的 `PROJECT_ID`。
- `location`：要在其中创建 TensorBoard 实例的位置。Vertex AI TensorBoard 位置是区域级位置。请务必[选择支持 Vertex AI TensorBoard 的区域](../general/locations.md)。

#### 手动创建 Vertex AI TensorBoard 实例

您可以手动创建 Vertex AI TensorBoard。这对于更适合 Google Cloud 控制台的用户、需要启用 CMEK 的 TensorBoard（请参阅 [CMEK](../general/cmek.md)）的用户或希望使用多个 TensorBoard 的用户非常有用。然后，您可以在初始化 Gemini Enterprise Agent Platform 实验、启动实验运行或配置训练代码时直接指定此实例。

### Agent Platform SDK for Python

使用 Python 版 Agent Platform SDK 创建 Vertex AI TensorBoard 实例。

### Python

```transact-sql
def create_tensorboard_sample(
    project: str,
    location: str,
    display_name: Optional[str] = None,
):
    aiplatform.init(project=project, location=location)

    tensorboard = aiplatform.Tensorboard.create(
        display_name=display_name,
        project=project,
        location=location,
    )

    aiplatform.init(
        project=project,
        location=location,
        experiment_tensorboard=tensorboard
    )

    return tensorboard
```

- `project`：要在其中创建 TensorBoard 实例的项目的 `PROJECT_ID`。
- `display_name`：Vertex AI TensorBoard 实例的描述性名称。
- `location`：要在其中创建 TensorBoard 实例的位置。Vertex AI TensorBoard 位置是区域级位置。请务必[选择支持 Vertex AI TensorBoard 的区域](../general/locations.md)

### Google Cloud CLI

使用 Google Cloud CLI 创建 Vertex AI TensorBoard 实例。

1. [安装 gcloud CLI](https://cloud.google.com/sdk/docs/install?hl=zh-cn)
2. 通过运行 `gcloud init` 初始化 Google Cloud CLI。
3. 如需确认安装，请探索以下命令。

   ```
    gcloud ai tensorboards --help
   ```

          这些命令包括 `create`、`describe`、`list`、`update` 和 `delete`。如果需要，您可以先[按照这些步骤](https://cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)设置项目和位置的默认值，然后再继续操作。
4. 向 gcloud CLI 进行身份验证。

   ```
   gcloud auth application-default login
   ```
5. 通过提供项目名称和显示名称来创建 Vertex AI TensorBoard 实例。第一次在项目中执行此步骤时，可能需要几分钟时间才能完成。记下将在以下命令结束时输出的 Vertex AI TensorBoard 实例名称（例如 `projects/123/locations/us-central1/tensorboards/456`）。您将在后续步骤中用到此名称。

   ```
   gcloud ai tensorboards create --display-name DISPLAY_NAME \
          --project PROJECT_NAME

   ```

        替换以下内容：

  - `PROJECT_NAME`：要在其中创建 TensorBoard 实例的项目。
  - `DISPLAY_NAME`：TensorBoard 实例的描述性名称。

### Google Cloud 控制台

如果您希望对 Vertex AI TensorBoard 数据进行加密，则必须在创建实例时启用 [CMEK 密钥](../general/cmek.md)。

按照以下步骤使用 Google Cloud 控制台创建已启用 Vertex AI TensorBoard CMEK 的实例。

1. 如果您刚开始接触 Gemini Enterprise Agent Platform 或要启动新项目，请[设置项目和开发环境](../start/cloud-environment.md)。
2. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**实验**页面。

   [前往“实验”页面](https://console.cloud.google.com/agent-platform/experiments/?hl=zh-cn)
3. 转到 **TensorBoard 实例**标签页。
4. 点击页面顶部的**创建**。
5. 从**区域**下拉列表中选择一个位置。
6. （可选）添加说明。
7. （可选）在**加密**下，选择**客户管理的加密密钥 (CMEK)**，然后选择客户管理的密钥。
8. 点击**创建**以创建 TensorBoard 实例。

![创建 TensorBoard 实例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-create-instance-cmek.png?hl=zh-cn)

### Terraform

以下示例使用 [`google_vertex_ai_tensorboard`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_tensorboard) Terraform 资源创建未加密的 Vertex AI TensorBoard 实例。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

### Terraform

```hcl
resource "google_vertex_ai_tensorboard" "default" {
  display_name = "vertex-ai-tensorboard-sample-name"
  region       = "us-central1"
}
```

### 删除 TensorBoard 实例

删除 TensorBoard 实例会删除该 TensorBoard 以及所有关联的 TensorBoard 实验和 TensorBoard 运行。与实例关联的 Vertex AI Experiments 不会删除。

如需删除 Vertex AI Experiments 及其关联的 Vertex AI TensorBoard 实验，请参阅[删除实验](create-experiment.md#delete_experiment)。

### Agent Platform SDK for Python

使用 Python 版 Agent Platform SDK 删除 Vertex AI TensorBoard 实例。

### Python

```scdoc
def delete_tensorboard_instance_sample(
    tensorboard_resource_name: str,
    project: str,
    location: str,
):
    aiplatform.init(project=project, location=location)

    tensorboard = aiplatform.Tensorboard(
        tensorboard_name=tensorboard_resource_name
    )

    tensorboard.delete()
```

- `tensorboard_resource_name`：提供 [TensorBoard 资源名称](tensorboard-setup.md#tensorboard_resource_name)。
- `project`：您的 TensorBoard 实例所在的 `PROJECT_ID`。
- `location`：TensorBoard 实例所在的位置。

### Google Cloud 控制台

按照以下步骤使用 Google Cloud 控制台删除 Vertex AI TensorBoard 实例。

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**实验**页面。

   [前往“实验”页面](https://console.cloud.google.com/agent-platform/experiments/?hl=zh-cn)
2. 选择 **TensorBoard 实例**标签页。系统会显示 TensorBoard 实例列表。
3. 选择 ，并点击**删除**。

![删除 TensorBoard 实例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tensorboard-delete-tb-instance.png?hl=zh-cn)

### 相关术语

许多示例中都提及了这些术语：“TensorBoard 资源名称”和“TensorBoard 实例 ID”。

#### TensorBoard 资源名称

TensorBoard 资源名称用于完全标识 Vertex AI TensorBoard 实例。其格式如下所示：

`projects/PROJECT_ID_OR_NUMBER/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID`

使用 gcloud CLI 或 Vertex AI SDK 创建 TensorBoard 资源名称时，它会输出到日志消息，或者通过为占位符提供适当的值来创建。

### Agent Platform SDK for Python

您可以使用 Vertex AI SDK 从 Vertex AI Experiments 中检索 TensorBoard 资源名称。

### Python

```python
from google.cloud import aiplatform

def get_experiment_backing_tensorboard_sample(
    experiment_name: str,
    project: str,
    location: str,
):
    backing_tensorboard = aiplatform.Experiment(
        project=project,
        location=location,
        experiment_name=experiment_name
    ).get_backing_tensorboard_resource()

    return backing_tensorboard.name
```

- `experiment_name`：实验的名称。
- `project`：实验的 `PROJECT_ID`。
- `location`：实验所在的位置。

#### TensorBoard 实例 ID

TensorBoard 实例 ID 是与 TensorBoard 实例关联的生成的 ID 值。如需查找 `TENSORBOARD_INSTANCE_ID`，请前往 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中的“实验”页面，然后选择 **TensorBoard 实例**标签页。

您还可以从 [TensorBoard 资源名称](../../index.md#tensorboard_resource_name)中检索实例 ID。

![TensorBoard ID](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tensorboard-id.png?hl=zh-cn)
