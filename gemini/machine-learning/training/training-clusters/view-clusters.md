---
title: "查看集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

本页面介绍了如何使用 Google Cloud 控制台或 Agent Platform API（不支持 Google Cloud CLI）列出和查看项目中的训练集群。

通过查看集群，您可以确认以下信息：

- 集群配置
- 集群和节点状态
- 登录节点信息
- 集群资源用量

如果您要查找有关更新集群的说明，请参阅[管理集群](manage-cluster.md)。

## 准备工作

向 Gemini Enterprise Agent Platform 进行身份验证，除非您已完成此操作。

选择标签页以了解您打算如何使用本页面上的示例：

### 控制台

当您使用 Google Cloud 控制台访问 Google Cloud 服务和 API 时，无需设置身份验证。

### REST

如需在本地开发环境中使用本页面上的 REST API 示例，请使用您提供给 gcloud CLI 的凭证。

如需了解详情，请参阅 Google Cloud 身份验证文档中的[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。

### 所需的角色

如需获得查看训练集群所需的权限，请让您的管理员为您授予项目的 [Agent Platform Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.viewer) (`roles/aiplatform.viewer`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

此预定义角色包含查看训练集群所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

如需查看训练集群，您需要具备以下权限：

- 如需查看集群列表，请执行以下操作：
                    `aiplatform.modelDevelopmentClusters.list`
- 如需查看单个集群的详细信息，请执行以下操作：
                    `aiplatform.modelDevelopmentClusters.get`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

### 控制台公开范围

仅凭 IAM 权限无法在 Google Cloud 控制台中显示训练集群。**Training Clusters** 页面仅针对已加入 Gemini Enterprise Agent Platform 训练集群的项目显示。如果您没有看到该页面，请与您的销售代表联系。

Google Cloud 控制台还要求在项目中启用以下 API。如果缺少其中任何一个，**训练集群**页面会显示**启用 API** 按钮，而不是您的集群：

- `aiplatform.googleapis.com`
- `compute.googleapis.com`
- `file.googleapis.com`
- `hypercomputecluster.googleapis.com`
- `lustre.googleapis.com`
- `servicenetworking.googleapis.com`
- `storage.googleapis.com`

### API 的身份验证

本页面上的 Agent Platform API 示例使用以下别名，该别名会调用 Google Cloud CLI 来生成访问令牌：

```text only
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

## 查看集群列表

这两个界面一次列出一个区域的集群。在 Google Cloud 控制台中，您可以从列表中选择区域；使用 Agent Platform API 时，区域是请求网址的一部分。

### 控制台

1. 在 Google Cloud 控制台中，前往**训练集群**页面。

   [前往“训练集群”](https://console.cloud.google.com/agent-platform/training-clusters/clusters?hl=zh-cn)
2. 在**区域**列表中，选择要查看集群的区域。

   该页面会列出该区域中的集群。表的每一列都描述了集群的一个属性：

   | 列 | 说明 |
   | --- | --- |
   | **ID** | 集群 ID，在 Agent Platform API 请求中用作 `CLUSTER_ID`。 |
   | **名称** | 集群的显示名称。 |
   | **状态** | 集群的状态：`Creating`、`Running`、`Updating`、`Stopping` 或 `Error`。 |
   | **节点** | 集群中的节点数量。 |
   | **创建日期** | 集群的创建时间。 |
   | **机器类型** | 集群的节点池使用的机器类型。 |
   | **使用模式** | 集群容量的获取方式：`Reservation`、`Spot`、`Flex-start` 或 `On-demand`。 |
3. 如需打开某个集群，请在**名称**列中点击其名称。

### REST

如需查看一个区域中的集群列表，请向 `modelDevelopmentClusters` 集合发送 `GET` 请求：

```scdoc
gcurl -X GET https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters
```

替换以下内容：

- `PROJECT_ID`：您的项目的 ID。
- `REGION`：集群所在的区域。

`list` 方法支持以下可选查询参数来控制分页：

- `pageSize`（整数，可选）：响应中要返回的集群数量上限。即使存在更多项，服务返回的项数也可能小于此值。如果未指定，则使用默认页面大小。
- `pageToken`（字符串，可选）：从上一个列表调用收到的令牌。提供此令牌可检索后续结果页面。

以下示例请求第一页结果，每页最多包含 5 个聚类：

```scdoc
gcurl "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?pageSize=5"
```

成功的响应包含一个 `modelDevelopmentClusters` 数组，其中最多包含 5 个集群资源，还可能包含一个 `nextPageToken` 字符串。

## 查看集群的详细信息

Google Cloud 控制台和 Agent Platform API 都会报告集群的配置及其当前状态，包括其每个节点的状态。Cloud Monitoring 信息中心仅在 Google Cloud 控制台中提供。

### 控制台

1. 在 Google Cloud 控制台中，前往**训练集群**页面。

   [前往“训练集群”](https://console.cloud.google.com/agent-platform/training-clusters/clusters?hl=zh-cn)
2. 在**区域**列表中，选择集群所在的区域。
3. 在**名称**列中，点击要查看的集群的名称。
   系统会打开**集群详情**页面，并显示**概览**标签页。
4. 选择一个标签页即可查看相应详情：

  - **概览**：集群的名称、说明和位置，以及其配置的计算、网络和编排设置、其登录节点及其 Slurm 分区。
  - **节点**：两个描述集群中节点的表格。
  - **登录节点**，包含**状态**、**名称**、**可用区**、**机器类型**、**内部 IP**、**外部 IP** 和**连接**列。使用**连接**在登录节点上打开 SSH 会话。
  - **计算节点**，包含**状态**、**名称**、**可用区**、**机器类型**、**内部 IP** 和**分区**列。
  - **可观测性**：预构建的 Cloud Monitoring 信息中心，涵盖整个集群的 CPU、内存和网络用量，以及 GPU 利用率、NVIDIA 数据中心 GPU 管理器 (DCGM) 指标、GPU 网络和 GPU 健康状况。

如需使用集群的当前状态重新加载页面，请点击 refresh **刷新**。如需删除集群，请点击 delete **删除**。

> **注意：**您无法在**集群详情**页面中修改集群。如需更改集群，请使用 Agent Platform API，如[管理集群](manage-cluster.md)中所述。

### REST

如需查看单个集群的详细信息，请向集群资源发送 `GET` 请求：

```scdoc
gcurl -X GET https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID
```

替换以下内容：

- `PROJECT_ID`：您的项目的 ID。
- `REGION`：集群所在的区域。
- `CLUSTER_ID`：您要查看的集群的 ID。这是Google Cloud 控制台中**训练集群**页面的 **ID** 列中显示的值。

响应是一个 `ModelDevelopmentCluster` 资源。除了集群的配置之外，其 `clusterStatus` 字段还会报告集群及其每个节点的当前状态：

- `clusterStatus.state`：集群的状态，可以是 `PROVISIONING`、`RUNNING`、`UPDATING`、`STOPPING` 或 `ERROR` 之一。 Google Cloud 控制台会将 `PROVISIONING` 显示为**正在创建**。
- `clusterStatus.nodesStatus[]`：集群中每个节点的一个条目，提供节点的 `nodeState`（`PREPARING`、`RUNNING`、`UPDATING` 或 `ERROR`）、其 Compute Engine 实例名称、其节点池以及其状态上次更改的时间。
- `clusterStatus.detail`：集群状态的人类可读说明（如果有）。
- `clusterStatus.infrastructureNotices[]`：集群的有效基础设施维护通知（如有）。如需了解详情，请参阅[集群维护](../../../index.md#cluster-maintenance)。

如需查看配置字段的说明，请参阅[参数参考文档](create-cluster.md#param-reference)。

## 集群维护

Gemini Enterprise Agent Platform 训练集群会定期更新正在运行的集群上的集群管理软件，例如 Slurm 控制器。在维护更新期间或之后， Google Cloud 控制台会在**训练集群**页面的**状态**列中以及**集群详情**页面的横幅中显示通知。在 Agent Platform API 中，有效通知会显示在 `clusterStatus.infrastructureNotices` 字段中。

系统可能会显示以下维护通知：

- **正在进行维护**：集群正在进行基础设施维护，可能暂时无法使用。请等待维护更新完成，然后再提交新的 Slurm 作业或更新集群。
- **维护未完成**：意外问题导致维护更新无法完成。集群仍可正常运行，如果您的工作负载运行正常，则无需执行任何操作。如果集群部分无法访问或 Slurm 命令失败，请与您的 Google 代表或Google Cloud 支持团队联系，并提供您的项目 ID、集群 ID 和区域。

维护完成后，维护通知会自动清除。

## 后续步骤

- [修改或删除集群](manage-cluster.md)
- [连接到集群并从节点故障中恢复](cluster-resiliency.md)
- [在集群上运行预构建的工作负载](run-prebuilt-workloads.md)
- [在训练集群上编排作业](orchestration.md)
