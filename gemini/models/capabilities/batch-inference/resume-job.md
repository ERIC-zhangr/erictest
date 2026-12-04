---
title: "继续执行未完成的批量推理作业"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/resume-job?hl=zh-cn
---

如果 Agent Platform 批量推理作业失败、被取消或过期，您可以通过创建新的批量作业来恢复该作业。新作业只会处理之前作业中未完成或失败的请求，并将新结果与之前已完成请求的结果合并。
例如，如果未完成的批量作业已完成 90%，则新作业会处理剩余 10% 的请求。

如需恢复批量作业，请创建新的批量作业，并将
[Cloud Storage 文件](new-job-from-cloud-storage.md)
或 [BigQuery 表格输出](new-job-from-bigquery.md)
作为新作业的输入。

> **注意** ：在极少数情况下，如果用户在恢复作业之前修改了作业的输出文件，系统会从修改后的输出文件恢复。系统不会验证输出文件是否已修改。

## 后续步骤

- 详细了解如何从 Cloud Storage 进行[批量推理](new-job-from-cloud-storage.md)。
- 详细了解如何对 BigQuery 进行[批量推理](new-job-from-bigquery.md)。
