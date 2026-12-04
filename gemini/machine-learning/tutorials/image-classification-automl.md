---
title: "Hello 图片数据：设置项目和环境"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl?hl=zh-cn
---

如果您计划使用 Python 版 Agent Platform SDK，请确保初始化客户端的服务账号具有 [Vertex AI Service Agent](../general/access-control.md#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`) IAM 角色。

您将设置 Google Cloud 项目，以便使用 Gemini Enterprise Agent Platform。然后创建 Cloud Storage 存储桶并复制图片文件以用于训练 AutoML 图片分类模型。

本教程包含多个页面：

1. 设置您的项目和环境。
2. [创建图片分类数据集并导入图片。](image-classification-automl/dataset.md)
3. [训练 AutoML Image 分类模型。](image-classification-automl/training.md)
4. [评估和分析模型性能。](image-classification-automl/error-analysis.md)
5. [将模型部署到端点并发送预测。](image-classification-automl/deploy-predict.md)
6. [清理您的项目。](image-classification-automl/cleanup.md)

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 准备工作

在使用 Gemini Enterprise Agent Platform 功能之前，请完成以下步骤。

1. 在 Google Cloud 控制台中，前往项目选择器页面。

   [转到“项目选择器”](https://console.cloud.google.com/projectselector2/home/dashboard?hl=zh-cn)
2. 选择或创建 Google Cloud 项目。

   **选择或创建项目所需的角色**

   - **选择项目**：选择项目不需要特定的 IAM 角色，您可以选择已获授角色的任何项目。
   - **创建项目**：如需创建项目，您需要拥有 Project Creator 角色 (`roles/resourcemanager.projectCreator`)，该角色包含 `resourcemanager.projects.create` 权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   > **注意**：如果您不打算保留在此过程中创建的资源，请创建新的项目，而不要选择现有的项目。完成本教程介绍的步骤后，您可以删除所创建的项目，并移除与该项目关联的所有资源。
3. 验证是否已为您的 Google Cloud 项目[启用结算功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled?hl=zh-cn#confirm_billing_is_enabled_on_a_project)。
4. 打开 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor?hl=zh-cn)。
       Cloud Shell 是 Google Cloud 的互动式 shell 环境，可让您通过网络浏览器管理项目和资源。
5. 在 Cloud Shell 中，将当前项目设置为您的 Google Cloud项目 ID，并将其存储在 `projectid` shell 变量中：

   ```
     gcloud config set project PROJECT_ID &&
     projectid=PROJECT_ID &&
     echo $projectid
   ```

     将 `PROJECT_ID` 替换为您的项目 ID。您可以在 Google Cloud 控制台中找到项目 ID。如需了解详情，请参阅[查找项目 ID](tabular-bq-prediction/prerequisites.md#find-project-id)。
6. 启用 IAM、Compute Engine、Notebooks、Cloud Storage 和 Agent Platform API（如果尚未启用）：

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   ```bash
   gcloud services enable iam.googleapis.com  compute.googleapis.com notebooks.googleapis.com storage.googleapis.com aiplatform.googleapis.com
   ```
7. 向您的用户账号授予角色。对以下每个 IAM 角色运行以下命令一次：
    `roles/aiplatform.user, roles/storage.admin`

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替换以下内容：

  - `PROJECT_ID`：您的项目 ID。
  - `USER_IDENTIFIER`：您的用户账号的标识符。 例如 `myemail@example.com`。
  - `ROLE`：您向用户账号授予的 IAM 角色。

## 后续步骤

按照[本教程的下一页](image-classification-automl/dataset.md)，使用Google Cloud 控制台创建图片分类数据集并导入托管在 Cloud Storage 公共存储桶中的图片。
