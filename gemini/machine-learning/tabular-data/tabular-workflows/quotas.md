---
title: "管理表格工作流的配额"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/quotas?hl=zh-cn
---

如果您在运行端到端 AutoML 表格工作流时收到与配额相关的错误消息，您可以考虑申请更高的配额。如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn)。

下表列出了建议的配额值。我们建议根据并发训练作业的数量 (`num_concurrent_pipeline`) 和所请求区域中的 CPU 数量来设置配额值。这些建议值仅适用于使用默认 Compute Engine 资源配置的工作流。

| 服务 | 配额 | 建议 |
| --- | --- | --- |
| Compute Engine API | CPU | `num_concurrent_pipeline` x 440 个 CPU |
| Compute Engine API | 永久性磁盘（标准，单位为 GB） | `num_concurrent_pipeline` x 5TB 永久性磁盘 |
| Agent Platform API | 每个区域的受限映像训练 CPU（适用于 N1/E2 机器类型） | `num_concurrent_pipeline` x 440 个 CPU |
| Agent Platform API | 每个区域的受限图片训练总永久性磁盘 SSD 存储空间 (GB) | `num_concurrent_pipeline` x 8 TB 永久性磁盘 |
| Agent Platform API | 每个区域每分钟的资源管理 (CRUD) 请求数 | `num_concurrent_pipeline` x 150 |
| Agent Platform API | 每个区域每分钟的作业或 LRO 提交请求数 | `num_concurrent_pipeline` x 6 |

## 后续步骤

- [使用端到端 AutoML 训练模型](e2e-automl-train.md)。
