---
title: "为 Ray on Agent Platform 进行设置"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up?hl=zh-cn
---

> 如需查看开始使用 Ray on 集群管理的示例，
> 请在以下任一环境中运行“Ray on 集群管理”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/ray_cluster_management.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fray_cluster_management.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fray_cluster_management.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/ray_cluster_management.ipynb)

在开始使用 Ray on Agent Platform 之前，请按照以下步骤设置您的
Google 项目和 Agent Platform SDK for Python：

1. 为您的项目设置结算功能，[安装 gcloud CLI](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn)并启用 Agent Platform API。如需执行此操作，
   请按照[设置项目和开发 环境](../../start/cloud-environment.md)中的步骤操作。

   [启用 Agent Platform API](https://console.cloud.google.com/apis/enableflow?apiid=aiplatform.googleapis.com&hl=zh-cn)
2. 前提条件：您必须知道如何使用[开源 Ray](https://docs.ray.io/en/latest/ray-overview/index.html)开发程序。
3. 此处使用的 Python 版 Ray on Agent Platform SDK 是 Python 版 Agent Platform SDK 的一个版本
   ，其中包含 [Ray 客户端](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html)、
   Ray BigQuery 连接器、Gemini Enterprise Agent Platform 上的 Ray
   集群管理和 Gemini Enterprise Agent Platform 上的预测。

  - 如果您在 Google Cloud 控制台中使用 Ray on Agent Platform，则
    Colab Enterprise
    笔记本将在您[创建 Ray 集群](create-cluster.md)后指导您完成 Python 版 Agent Platform SDK 安装
    过程。
  - 如果您在 Vertex AI Workbench 或其他交互式 Python 环境中使用 Ray on Agent Platform，请安装 Python 版 Agent Platform SDK：

    ```
    # The latest image in the Ray cluster includes Ray 2.47
    # The latest supported Python version is Python 3.11.
    $ pip install google-cloud-aiplatform[ray]
    ```

    安装 SDK 后，请先重启内核，然后再导入软件包。

    > **注意** ：如果您将 Vertex AI Workbench 笔记本用作客户端环境并使用
    > [Deep Learning VM](https://docs.cloud.google.com/deep-learning-vm/docs/introduction?hl=zh-cn)作为机器
    > 映像，则 TensorFlow 企业版已预装 Ray 和 Python 版 Agent Platform SDK

4. 可选：如果您计划从 BigQuery 读取数据，请创建新的 BigQuery 数据集或使用现有数据集。如需执行此操作，请参阅[创建新的 BigQuery 数据集](https://docs.cloud.google.com/bigquery/docs/datasets?hl=zh-cn)。

   > ****注意**： 如果您在 Gemini Enterprise Agent Platform 上的 Ray 集群中运行与 BigQuery 等 Google 服务交互的代码，则
   >  [Gemini Enterprise Agent Platform Custom Code Service Agent](../../general/access-control.md#service-agents) 会进行身份验证。**
5. （可选）如需降低 Agent Platform 中发生数据渗漏的风险，请在创建集群时启用 VPC Service Controls 并指定 VPC 网络。如需了解详情，请参阅将 [VPC Service Controls 与 Agent Platform](../../general/vpc-service-controls.md) 搭配使用。

   如果启用 VPC Service Controls，您将无法访问边界外的资源，例如 Cloud Storage 存储桶中的文件。

   > **注意**： 对于 Ray on Agent Platform，最佳设置是每个项目一个自动模式 VPC 网络
   > 。如果您使用自定义模式 VPC 网络或使用多个 VPC 网络在同一项目中创建集群，可能会遇到问题。
6. （可选）如需使用自定义容器映像，请将其托管在 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn) 上。借助自定义映像，您可以添加预构建容器映像中未包含的 Python 依赖项。如需构建自定义映像，请参阅 [Docker 文档](https://docs.docker.com/build/building/packaging/)中的“打包软件”。
7. （可选）如果您在 Gemini Enterprise Agent Platform 上创建 Ray 集群时指定 VPC 网络，强烈建议您在项目中使用一个自动模式 VPC 网络。自定义模式 VPC 网络和同一项目中的多个 VPC 网络不受支持，并且可能会导致集群创建失败。

## 确保集群安全

遵循 [Ray 最佳实践和准则](https://docs.ray.io/en/latest/ray-security/index.html#best-practices)，包括在受信任的网络上运行受信任的代码，以保护您的 Ray 工作负载。在云实例中部署 ray.io 属于[责任共担](../../shared-responsibility.md)模型。

如需详细了解 Google Cloud 最佳实践，请参阅
[GCP-2024-020 安全公告](https://docs.cloud.google.com/support/bulletins?hl=zh-cn#gcp-2024-020)。

## 支持的位置

[功能可用性](../../general/locations.md#available-regions)表列出了 Ray on Agent Platform for Custom
模型训练的可用位置。

## 后续步骤

- [在 Gemini Enterprise Agent Platform 上创建 Ray 集群](create-cluster.md)
