---
title: "第 2 步：创建 Cloud Run 服务"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/create-cloudrun-service?hl=zh-cn
---

在此步骤中，您将创建一个 Cloud Run 服务，以便从您在上一步中复刻的代码库部署应用。您还可以设置自动 Cloud Build 触发器，以便在每次将新提交推送到代码库时构建应用并将其部署到 Google Cloud。

## 创建具有持续构建功能的 Cloud Run 服务

1. 在 Google Cloud 控制台中，前往 Cloud Run。

   [转到 Cloud Run](https://console.cloud.google.com/run?hl=zh-cn)
2. 点击**创建服务**。
3. 选择**从代码库持续部署**。
4. 点击**设置 Cloud Build**。
5. 在**代码库**列表中，选择您为应用创建的已复刻的 GitHub 代码库。

   如果代码库未列出，请点击**管理关联的代码库**。完成此步骤时，请在看到提示后执行以下操作：

  - 向 GitHub 进行身份验证。
  - 在您的 GitHub 账号中安装 Cloud Build。

6. 如果您是首次在项目中选择与 Cloud Build 搭配使用的代码库，请选中相应的复选框以同意使用条款政策。
7. 点击**下一步**。
8. 在 **Build 配置**部分中，输入以下详细信息：

  - **分支**：默认分支为 `^main$`。请勿更新此信息。
  - **Build 类型**：点击 **Dockerfile**。
  - **来源位置**：输入以下内容：

    ```
    /gemini/sample-apps/gemini-streamlit-cloudrun/Dockerfile
    ```

9. 点击**保存**。
10. 在**创建服务**页面上的**配置**部分中，输入以下详细信息：

  - **服务名称**：输入 `gemini-streamlit-cloudrun`。
  - **身份验证**：点击**允许公开访问**。
  - **服务自动扩缩**：将**实例数下限**设置为 `1`。

11. 点击**容器、卷、网络、安全性**。
12. 在**修订版本自动扩缩**部分中，输入以下内容：

  - **实例数下限**：输入 `1`。
  - **实例数上限**：输入 `3`。

13. 点击**创建**。
14. 可选：如需测试应用部署到 Cloud Run 的情况，请执行以下操作：

  1. 在 Cloud Run 的**服务**页面上，点击服务名称。

     [转到“服务”页面](https://console.cloud.google.com/run?hl=zh-cn)
  2. 在**服务详情**页面上，点击服务名称旁边显示的**网址**。

## 设置自动 Cloud Build 构建触发器

1. 前往 Cloud Build 中的**触发器**页面。

   [转到“触发器”页面](https://console.cloud.google.com/cloud-build/triggers?hl=zh-cn)
2. 点击新触发器的名称。
3. 在**来源**下，点击以展开**显示包含的和忽略的文件过滤条件**。
4. 在**包含的文件过滤条件**框中，输入 `gemini-streamlit-cloudrun/**`。
5. 点击**保存**。

   > **提示：**如果您要再次手动构建 Cloud Run 服务，请前往**触发器**页面，然后点击**运行**。
