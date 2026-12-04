实时日志用于查看沙箱实例在运行过程中产生的标准输出与错误输出。当需要排查实例运行问题、监控任务执行状态或调试沙箱中的应用程序时，可通过实时日志获取信息。本文为您介绍如何查看沙箱实例日志。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”，单击目标工具名称，在“日志”页签下，查看实例的实时日志。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7b8fb194402b3ec86c3f968a99c5cca7.png)

3. 如需更详细的日志分析，可结合 [观测服务](https://www.volcengine.com/docs/agentkit/observability-overview) 查看监控指标与历史日志。如发现实例异常，可通过 [更新生命周期](https://docs.volcengine.com/docs/agentkit/modify-the-lifecycle-duration-of-a-tool-instance?lang=zh) 延长实例存活时间进行排查，或通过 [删除工具](https://docs.volcengine.com/docs/agentkit/delete-a-tool-instance?lang=zh) 实例释放资源。
