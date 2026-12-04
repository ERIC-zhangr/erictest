---
title: "删除 Gemini Enterprise Agent Platform 上的 Ray 集群"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster?hl=zh-cn
---

在 Gemini Enterprise Agent Platform 上完成 Ray 集群的[应用开发](develop-application.md)后，删除集群以避免产生不必要的计费。

> **注意**：删除集群后，您在最长两小时内无法重新使用该集群名称。

### 控制台

1. 在 Google Cloud 控制台中，前往“Ray on Agent Platform”页面。

   [前往“Ray”页面](https://console.cloud.google.com/vertex-ai/ray?hl=zh-cn)
2. 选择要删除的 Gemini Enterprise Agent Platform 上的 Ray 集群。
3. 点击**删除**。

### Agent Platform SDK for Python

在连接到 Gemini Enterprise Agent Platform 上的 Ray 集群的 Python 环境中，运行以下命令：

```python
# Shut down the Ray on Agent Platform if currently connected
ray.shutdown()

# Delete cluster
vertex_ray.delete_ray_cluster(CLUSTER_RESOURCE_NAME)
```

其中：

- `CLUSTER_RESOURCE_NAME`: CLUSTER_RESOURCE_NAME='projects/{}/locations/{}/persistentResources/{}'.format(`PROJECT_ID`, `LOCATION`, `CLUSTER_NAME`).
