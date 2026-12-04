---
title: "Notebooks API"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc?hl=zh-cn
---

借助 Notebooks API，您可以在 Google Cloud 中管理 Agent Platform Workbench 资源。

## 服务：notebooks.googleapis.com

创建 RPC 客户端存根需要名为 `notebooks.googleapis.com` 的服务。

## `google.cloud.location.Locations`

| 方法 |  |
| --- | --- |
| `GetLocation` | 获取位置相关信息。 |
| `ListLocations` | 列出有关此服务所支持位置的信息。 |

## `google.cloud.notebooks.v1.ManagedNotebookService`

| 方法 |  |
| --- | --- |
| `CreateRuntime` | 在给定的项目和位置中创建一个新运行时。 |
| `DeleteRuntime` | 删除单个运行时。 |
| `GetRuntime` | 获取单个运行时的详细信息。 |
| `ListRuntimes` | 列出给定项目和位置中的运行时。 |
| `MigrateRuntime` | 将现有运行时迁移到新的 Workbench 实例。 |
| `ReportRuntimeEvent` | 报告和处理运行时事件。 |
| `ResetRuntime` | 重置托管式笔记本运行时。 |
| `StartRuntime` | 启动托管式笔记本运行时。 |
| `StopRuntime` | 停止托管式笔记本运行时。 |
| `SwitchRuntime` | 切换托管式笔记本运行时。 |
| `UpdateRuntime` | 更新笔记本运行时配置。 |

## `google.cloud.notebooks.v1.NotebookService`

| 方法 |  |
| --- | --- |
| `CreateEnvironment` | 创建新环境。 |
| `CreateExecution` | 在给定的项目和位置中创建新执行。 |
| `CreateInstance` | 在给定的项目和位置中创建一个新实例。 |
| `CreateSchedule` | 在给定的项目和位置中创建新的已安排笔记本。 |
| `DeleteEnvironment` | 删除单个环境。 |
| `DeleteExecution` | 删除执行 |
| `DeleteInstance` | 删除单个实例。 |
| `DeleteSchedule` | 删除时间表和所有底层作业 |
| `DiagnoseInstance` | 给定实例后，创建诊断文件并运行诊断工具。 |
| `GetEnvironment` | 获取单个环境的详细信息。 |
| `GetExecution` | 获取执行的详细信息 |
| `GetInstance` | 获取单个实例的详细信息。 |
| `GetInstanceHealth` | 检查笔记本实例的运行状况是否良好。 |
| `GetSchedule` | 获取时间表的详细信息 |
| `IsInstanceUpgradeable` | 检查笔记本实例是否可升级。 |
| `ListEnvironments` | 列出项目中的环境。 |
| `ListExecutions` | 列出给定项目和位置中的执行 |
| `ListInstances` | 列出给定项目和位置中的实例。 |
| `ListSchedules` | 列出给定项目和位置中的时间表。 |
| `MigrateInstance` | 将现有的用户管理的笔记本迁移到 Workbench 实例。 |
| `RegisterInstance` | 向 Notebooks API 服务器注册现有的旧版笔记本实例。 |
| `ReportInstanceInfo` | 允许笔记本实例向 Notebooks API 服务器报告其最新的实例信息。 |
| `ResetInstance` | 重置笔记本实例。 |
| `RollbackInstance` | 将笔记本实例回滚到先前版本。 |
| `SetInstanceAccelerator` | 更新单个实例的访客加速器。 |
| `SetInstanceLabels` | 替换实例的所有标签。 |
| `SetInstanceMachineType` | 更新单个实例的机器类型。 |
| `StartInstance` | 启动笔记本实例。 |
| `StopInstance` | 停止笔记本实例。 |
| `UpdateInstanceConfig` | 更新笔记本实例配置。 |
| `UpdateInstanceMetadataItems` | 为实例添加/更新元数据项。 |
| `UpdateShieldedInstanceConfig` | 更新单个实例的受防护的实例配置。 |
| `UpgradeInstance` | 将笔记本实例升级到最新版本。 |

## `google.cloud.notebooks.v2.NotebookService`

| 方法 |  |
| --- | --- |
| `CheckInstanceUpgradability` | 检查笔记本实例是否可升级。 |
| `CreateInstance` | 在给定的项目和位置中创建一个新实例。 |
| `DeleteInstance` | 删除单个实例。 |
| `DiagnoseInstance` | 给定实例后，创建诊断文件并运行诊断工具。 |
| `GetConfig` | 返回各种配置参数。 |
| `GetInstance` | 获取单个实例的详细信息。 |
| `ListInstances` | 列出给定项目和位置中的实例。 |
| `ResetInstance` | 重置笔记本实例。 |
| `ResizeDisk` | 将笔记本实例磁盘的大小调整为更高的容量。 |
| `RestoreInstance` | RestoreInstance 从 BackupSource 恢复实例。 |
| `RollbackInstance` | 将笔记本实例回滚到先前版本。 |
| `StartInstance` | 启动笔记本实例。 |
| `StopInstance` | 停止笔记本实例。 |
| `UpdateInstance` | UpdateInstance 会更新实例。 |
| `UpgradeInstance` | 将笔记本实例升级到最新版本。 |

## `google.iam.v1.IAMPolicy`

| 方法 |  |
| --- | --- |
| `GetIamPolicy` | 获取资源的访问权限控制政策。 |
| `SetIamPolicy` | 设置指定资源的访问权限控制政策。 |
| `TestIamPermissions` | 返回调用者对指定资源拥有的权限。 |

## `google.longrunning.Operations`

| 方法 |  |
| --- | --- |
| `CancelOperation` | 对长时间运行的操作启动异步取消。 |
| `DeleteOperation` | 删除长时间运行的操作。 |
| `GetOperation` | 获取长时间运行的操作的最新状态。 |
| `ListOperations` | 列出与请求中指定的过滤条件匹配的操作。 |
| `WaitOperation` | 等到指定的长时间运行的操作完成，或最多达到指定的超时，从而返回最新状态。 |
