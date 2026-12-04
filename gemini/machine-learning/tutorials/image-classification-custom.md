---
title: "Hello 自定义训练：设置项目和环境"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom?hl=zh-cn
---

本页面逐步演示了如何设置 Google Cloud 项目以使用 Gemini Enterprise Agent Platform，以及如何下载一些 TensorFlow 代码以进行训练。您还将下载获取预测结果的 Web 应用的代码。

本教程包含多个页面：

1. 设置项目和环境。
2. [训练自定义图片分类模型](image-classification-custom/training.md)。
3. [提供自定义图片分类模型的预测结果](image-classification-custom/serving.md)。
4. [清理项目](image-classification-custom/cleanup.md)。

每个页面均假定您已经按照本教程中之前页面的说明操作。

## 准备工作

在本教程中，您将使用 Google Cloud 控制台和 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn) 与 Google Cloud进行互动。或者，您也可以使用其他安装了 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs?hl=zh-cn) 的 Bash Shell（而不是 Cloud Shell）。

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。
2. 如果 Cloud Shell 未在提示符中显示 `(PROJECT_ID)$`（其中 `PROJECT_ID` 已替换为您的 Google Cloud 项目 ID），请运行以下命令将 Cloud Shell 配置为使用您的项目：

   ```bash
   gcloud config set project PROJECT_ID
   ```

## 创建 Cloud Storage 存储桶

在 `us-central1` 区域创建区域 [Cloud Storage](https://docs.cloud.google.com/storage/docs?hl=zh-cn) 存储桶，供本教程的其余部分使用。在本教程中，存储桶有以下用途：

- 存储训练代码，供 Agent Platform 在自定义训练作业中使用。
- 存储自定义训练作业输出的模型工件。
- 托管从 Agent Platform 端点获取预测结果的 Web 应用。

要创建 Cloud Storage 存储桶，请在 Cloud Shell 会话中运行以下命令：

```bash
gcloud storage buckets create gs://BUCKET_NAME --project=PROJECT_ID --location=us-central1
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目的 ID。
- `BUCKET_NAME`：您为存储桶选择的名称。例如 `hello_custom_PROJECT_ID`。了解[存储桶名称要求](https://docs.cloud.google.com/storage/docs/buckets?hl=zh-cn#naming)。

## 下载示例代码

下载示例代码供本教程的其余部分使用。

```bash
gcloud storage cp gs://cloud-samples-data/ai-platform/hello-custom/hello-custom-sample-v1.tar.gz - | tar -xzv
```

（可选）如需查看示例代码文件，请运行以下命令：

```bash
ls -lpR hello-custom-sample
```

`hello-custom-sample` 目录包含四项：

- `trainer/`：用于训练花卉分类模型的 TensorFlow Keras 代码的目录。
- `setup.py`：用于将 `trainer/` 目录封装为 Agent Platform 可以使用的 Python 源分发软件包的配置文件。
- `function/`：[Cloud Run 函数](https://docs.cloud.google.com/functions/docs?hl=zh-cn)的 Python 代码的目录，可以从网络浏览器接收和预处理预测请求，将其发送到 Agent Platform，处理预测响应，并将其发送回浏览器。
- `webapp/`：包含从 Agent Platform 获取花卉分类预测的 Web 应用的代码和标记的目录。

## 后续步骤

按照[本教程的下一页](image-classification-custom/training.md)，在 Agent Platform 上运行自定义训练作业。
