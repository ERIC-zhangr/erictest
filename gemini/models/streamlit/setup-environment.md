---
title: "第 1 步：设置项目和源代码库"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/setup-environment?hl=zh-cn
---

在此步骤中，您将在 Cloud Shell 中设置 Google Cloud 项目和 Python 环境，启用所需的 API，并分配完成本教程所需的 Identity and Access Management (IAM) 角色。您还需要通过复刻和克隆 [`GoogleCloudPlatform/generative-ai`](https://github.com/GoogleCloudPlatform/generative-ai) 代码库来设置一个包含应用源代码文件的 GitHub 代码库。完成这些步骤后，您可以在 Cloud Shell 中本地运行并测试应用，以验证设置。

## 准备工作

## 设置源代码库

1. 在 GitHub 中，派生 [GoogleCloudPlatform/generative-ai](https://github.com/GoogleCloudPlatform/generative-ai) 代码库。[详细了解如何在 GitHub 中派生代码库](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)。

   [在 GitHub 中复刻代码库](https://github.com/GoogleCloudPlatform/generative-ai/fork)

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。
2. 在 Cloud Shell 终端中，运行以下命令来克隆复刻的代码库并将 `gemini-streamlit-cloudrun` 目录设置为当前目录：

   ```
   cdgit clone https://github.com/GIT_USER_NAME/FORK_NAME/cd FORK_NAME/gemini/sample-apps/gemini-streamlit-cloudrun
   ```

   替换以下内容：

  - `GIT_USER_NAME`：您的 GitHub 用户名。
  - `FORK_NAME`：您刚刚在 GitHub 中创建的分支代码库的名称。

## 设置环境和依赖项

1. 在 Cloud Shell 终端中，运行以下命令以设置虚拟环境：

   ```bash
   python3 -m venv gemini-streamlit
   source gemini-streamlit/bin/activate
   pip install -r requirements.txt
   ```
2. 运行以下命令，设置 Agent Platform 初始化所需的环境变量：

   ```bash
   export GCP_PROJECT=$GOOGLE_CLOUD_PROJECT
   export GCP_REGION='us-central1'
   ```

## 在本地测试应用

1. 在 Cloud Shell 终端中，运行以下命令来运行应用：

   ```bash
   streamlit run app.py \
     --browser.serverAddress=localhost \
     --server.enableCORS=false \
     --server.enableXsrfProtection=false \
     --server.port 8080
   ```
2. 如需预览应用，请在 Cloud Shell 任务栏中点击

   ![网页预览按钮](https://docs.cloud.google.com/static/shell/docs/images/web_preview.svg?hl=zh-cn)

   ，然后点击**在端口 8080 上预览**。

   如需详细了解如何使用网页预览功能，请参阅[预览 Web 应用](https://docs.cloud.google.com/shell/docs/using-web-preview?hl=zh-cn)。
