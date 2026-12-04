---
title: "Hello 自定义训练：提供自定义图片分类模型的预测结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving?hl=zh-cn
---

本页面逐步演示如何在图片分类模型中执行预测以及如何在 Web 应用中查看预测结果。

本教程包含多个页面：

1. [设置项目和环境](../image-classification-custom.md)。
2. [训练自定义图片分类模型](training.md)。
3. 提供自定义图片分类模型的预测结果。
4. [清理项目](cleanup.md)。

每个页面均假定您已经按照本教程中之前页面的说明操作。

本文档的其余部分假定您使用的是您在[本教程的第一页](../image-classification-custom.md)中创建的 Cloud Shell 环境。如果原始的 Cloud Shell 会话不再处于打开状态，您可以执行以下操作来返回该环境：

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)
2. 在 Cloud Shell 会话中，运行以下命令：

   ```bash
   cd hello-custom-sample
   ```

## 创建端点

如需通过您在按照本教程上一页操作时训练的机器学习模型进行在线预测，请创建一个 Agent Platform *端点*。端点通过一个或多个模型提供在线预测结果。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**模型**页面。

   [转到“模型”](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 找到您在[本教程的上一步](training.md)中训练的模型所在的行，`hello_custom`，然后点击模型的名称以打开模型详情页面。
3. 在**部署和测试**标签页上，点击**部署到端点**，打开**部署到端点**窗格。
4. 在**定义端点**步骤中，为端点添加一些基本信息：

   点击**继续**。

  1. 选择**创建新端点**。
  2. 在**端点名称**字段中，输入 `hello_custom`。
  3. 确保**模型设置**部分中显示模型的名称，也称为 `hello_custom`。指定以下模型设置：

    1. 在**流量拆分**字段中，输入 `100`。Agent Platform 支持将端点的流量拆分到多个模型，但本教程不使用该功能。
    2. 在**计算节点数下限**字段中，输入 `1`。
    3. 在**机器类型**下拉列表中，从**标准**部分选择 **n1-standard-2**。
    4. 点击**完成**。

  4. 在**日志记录**部分中，确保已启用两种类型的预测日志记录。

5. 在**端点详情**步骤中，确认端点将部署到 `us-central1 (Iowa)`。

   请勿选中**使用客户管理的加密密钥 (CMEK)** 复选框。本教程不使用 [CMEK](../../general/cmek.md)。
6. 点击**部署**创建端点并将模型部署到端点。

几分钟后，**端点**表格中新端点旁边会显示 check_circle。同时，您还会收到一封电子邮件，告知您已成功创建端点并将模型部署到端点。

## 部署 Cloud Run 函数

您可以将请求发送到 Agent Platform API 的 REST 接口，从您刚刚创建的 Agent Platform 端点获得预测结果。但是，只有具有 [`aiplatform.endpoints.predict` 权限](../../general/access-control.md)的主账号才能发送在线预测请求。您无法使端点公开，供任何人向其发送请求（例如通过 Web 应用）。

在本部分中，将代码部署到 [Cloud Run 函数](https://docs.cloud.google.com/functions/docs?hl=zh-cn)以处理未经身份验证的请求。您在[本教程的第一页](../image-classification-custom.md)中下载的示例代码包含此 Cloud Run 函数的代码，位于 `function/` 目录中。（可选）运行以下命令来探索 Cloud Run 函数代码：

```bash
less function/main.py
```

部署该函数具有以下用途：

- 您可以配置 Cloud Run 函数以接收未经身份验证的请求。此外，函数使用[默认具有 Editor 角色的服务账号](https://docs.cloud.google.com/functions/docs/securing/function-identity?hl=zh-cn)运行，其中包含从 Agent Platform 端点获取预测结果所需的 `aiplatform.endpoints.predict` 权限。
- 此函数还会对请求执行有用的预处理。Agent Platform 端点期望预测请求采用经过训练的 TensorFlow Keras 图的第一层的格式：具有固定维度的标准化浮点数的张量。该函数将图片的网址作为输入，并将图片预处理为此格式，然后再从 Agent Platform 端点请求预测。

如需部署 Cloud Run 函数，请执行以下操作：

1. 在 Google Cloud 控制台的“智能体平台”部分中，前往**端点**页面。

   [转至 Endpoints](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 找到您在上一个部分中创建的名为 `hello_custom` 的端点所在的行。在该行中，点击**示例请求**以打开**示例请求**窗格。
3. 在**示例请求**窗格中，找到以下格式的 shell 代码行：

   ```bash
   ENDPOINT_ID="ENDPOINT_ID"
   ```

   `ENDPOINT_ID` 是标识此特定端点的编号。

   复制这行代码，并在 Cloud Shell 会话中运行该代码以设置 `ENDPOINT_ID` 变量。
4. 在 Cloud Shell 会话中运行以下命令部署 Cloud Run 函数：

   ```bash
   gcloud functions deploy classify_flower \
     --region=us-central1 \
     --source=function \
     --runtime=python37 \
     --memory=2048MB \
     --trigger-http \
     --allow-unauthenticated \
     --set-env-vars=ENDPOINT_ID=${ENDPOINT_ID}
   ```

## 部署 Web 应用以发送预测请求

最后，在 Cloud Storage 上托管静态 Web 应用，以从经过训练的机器学习模型获取预测结果。Web 应用将请求发送到 Cloud Run 函数，该函数对请求进行预处理并从智能体平台端点获取预测结果。

您下载的示例代码的 `webapp` 目录包含一个示例 Web 应用。在您的 Cloud Shell 会话中，运行以下命令以准备和部署 Web 应用：

1. 设置几个 shell 变量，供后续步骤中的命令使用：

   ```bash
   PROJECT_ID=PROJECT_ID
   BUCKET_NAME=BUCKET_NAME
   ```

   替换以下内容：

  - `PROJECT_ID`：您的 Google Cloud [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
  - `BUCKET_NAME`：您按照[本教程的第一页](../image-classification-custom.md)创建的 Cloud Storage 存储桶的名称。

2. 修改应用，为其提供 Cloud Run 函数的触发器网址：

   ```bash
   echo "export const CLOUD_FUNCTION_URL = 'https://us-central1-${PROJECT_ID}.cloudfunctions.net/classify_flower';" \
     > webapp/function-url.js
   ```
3. 将 `webapp` 目录上传到您的 Cloud Storage 存储桶：

   ```bash
   gcloud storage cp webapp gs://${BUCKET_NAME}/ --recursive
   ```
4. 使刚才上传的 Web 应用文件可[公开可读](https://docs.cloud.google.com/storage/docs/access-control/making-data-public?hl=zh-cn)：

   ```bash
   gcloud storage objects update gs://${BUCKET_NAME}/webapp/** --add-acl-grant=entity=allUsers,role=READER
   ```

   > **注意：**Shell（如 bash、zsh）有时会尝试以出人意料的方式扩展通配符。如需了解详情，请参阅 [URI 通配符](https://docs.cloud.google.com/storage/docs/wildcards?hl=zh-cn#surprising-behavior)。
5. 现在，您可以导航到以下网址以打开 Web 应用并获取预测结果：

   ```
   https://storage.googleapis.com/BUCKET_NAME/webapp/index.html
   ```

   打开 Web 应用，然后点击一个花卉图片，查看机器学习模型对花卉类型的分类结果。Web 应用将预测结果显示为花卉类型以及图片包含每种花卉类型的概率的列表。

   > **注意**：此 Web 应用针对也在模型的训练数据集中的图片获取预测结果。因此，[过拟合](https://developers.google.com/machine-learning/glossary?hl=zh-cn#overfitting)可能导致模型显得比实际准确。

在以下屏幕截图中，Web 应用已经获得了一个预测结果，并且正在发送另一个预测请求。

![包含四张带标签的花卉图片的 Web 应用。一张图片下方显示预测标签的概率。另一张图片下显示正在加载的进度条。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/webapp-screenshot.png?hl=zh-cn)

## 后续步骤

按照[本教程的最后一页](cleanup.md)清理您创建的资源。
