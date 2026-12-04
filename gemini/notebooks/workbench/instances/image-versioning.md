---
title: "映像版本控制和生命周期"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning?hl=zh-cn
---

# 映像版本控制和生命周期

本页面介绍了 Agent Platform Workbench 映像版本（包括虚拟机映像和自定义容器映像）的编号方式以及映像在其生命周期中的变化。

如需在特定虚拟机映像版本上创建实例，请参阅[使用特定映像版本创建实例](manage-image-versions.md#create-instance-with-vm-image)。

如需了解每个版本中的变更，请参阅[映像版本说明](release-notes-image.md)。

## 版本控制

Agent Platform Workbench 映像使用主要版本和次要版本。

- **映像系列（主要版本）：**使用日历版本控制 (`YYMM`)；例如 `workbench-instances-2603` (2603)。新的映像系列标志着映像的重大变化，例如新的操作系统、Python 版本或框架基准。较大的或可能具有破坏性的更改会作为新的映像系列发布，而之前的映像系列会继续接收更新。这样，您就有时间进行迁移，而不会造成潜在的破坏性更改。
- **映像名称（次要版本）：**使用 `YYYYMMDD-HHMM-rcX` 形式的日期版本控制，例如 `20260629-1557-rc0`。映像名称是映像系列中的一个次要版本，例如 bug 修复或安全补丁。

每个映像系列都指向其最新映像名称。如需升级或更改版本，请参阅[管理映像版本](manage-image-versions.md)。

### 旧版里程碑版本控制

基于 Debian 11 及更早版本构建的发布 build 使用里程碑版本控制，例如 `m144`。基于 Debian 12 及更高版本的发布 build 使用前面所述的日历和日期版本控制。

### 发布频率

Google 会定期（大约每周一次）更新主动维护的映像名称（次要版本）。任何给定版本的确切发布时间可能会有所不同，并且某些版本仅包含安全或依赖项更新。此节奏为近似值。如需查看实际版本历史记录，请参阅[映像版本说明](release-notes-image.md)。

如果您需要为部署使用已知、稳定的映像名称，请固定到特定的次要版本，而不是跟踪系列，并按照自己的时间表进行升级。

## 生命周期

Agent Platform Workbench 实例映像会经历以下状态：

**有效**：映像系列受到全面支持，并会收到安全和 bug 修复。映像系列指向其最新的有效映像名称。

**支持终止：**映像系列不再接收新版本或修复。您仍然可以从特定的已弃用映像名称创建实例，但应升级到活跃映像系列。

每个映像系列都有两个日期：

- **发布日期**：主要版本的发布时间。
- **弃用日期：**映像系列被标记为已弃用的日期。在此日期之后，该版本将不再收到新版本或修复。

## 虚拟机映像

Agent Platform Workbench 虚拟机映像是 Google 构建的启动映像，发布在 `projects/cloud-notebooks-managed/global/images/family/IMAGE_FAMILY` 的 `cloud-notebooks-managed` 映像项目中。每个映像系列都包含多个映像名称，每个版本一个。如需查看完整的版本历史记录，请参阅[映像版本说明](release-notes-image.md)。如需列出最新的可用映像名称，请参阅[列出可用的虚拟机映像](manage-image-versions.md#retrieve-image-list)。

### 活跃虚拟机映像

下表列出了活跃的虚拟机映像：

| 映像系列 | 操作系统 | Python | 内核 | CUDA | 发布日期 | 停止提供支持 |
| --- | --- | --- | --- | --- | --- | --- |
| `workbench-instances-2603` (26.03) | Debian 12 | 3.12 | 单内核：Python 3.12、TensorFlow 2.21.0、PyTorch 2.12.1 | 13.0 | 2026 年 3 月 | 2028 年 3 月 |
| `workbench-instances`（旧版） | Debian 11 | 3.10 | 多个内核：Python 3.10、TensorFlow 2.11.0、PyTorch 1.13.1 | 11.8 | July 2023 | 2026 年 12 月 |

## 自定义容器映像

自定义容器在两个映像上运行：您可以对其进行版本控制和扩展的基础容器映像，以及运行该映像的 Google 管理的容器主机映像。

### 基础容器映像

基础容器映像使用与虚拟机映像相同的映像系列（主要）和映像名称（次要）版本控制。映像系列是容器名称上的日期后缀，例如 `workbench-container-2606`。映像已命名的版本是基于日期的标记，例如 `workbench-container-2606:20260629-1557-rc0`。

Agent Platform Workbench 提供两种 Google 构建的基础容器映像：标准版和精简版。详细了解如何[使用自定义容器创建 Agent Platform Workbench 实例](create-custom-container.md#base-containers)。

| 映像系列 | 变体 | 操作系统 | Python | 内核 | CUDA | 发布日期 | 停止提供支持 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `workbench-container-2606` | 标准 | Ubuntu 24.04 | 3.12 | 单内核：Python 3.12、TensorFlow 2.21.0、PyTorch 2.12.1 | 12.8.1 | 2026 年 6 月 | 2028 年 6 月 |
| `workbench-container-slim-2606` | 简约 | Ubuntu 24.04 | 3.12 | 单内核：Python 3.12、TensorFlow 2.21.0、PyTorch 2.12.1 | 不适用 | 2026 年 6 月 | 2028 年 6 月 |
| `workbench-container` | 标准 | Ubuntu 24.04 | 3.10 | 多个内核：Python 3.10、TensorFlow 2.11.0、PyTorch 1.13.1 | 12.8.1 | 2024 年 8 月 | 2026 年 12 月 |
| `workbench-container-slim` | 简约 | Ubuntu 24.04 | 3.10 | 单内核：Python 3.10、TensorFlow 2.11.0、PyTorch 1.13.1 | 不适用 | 2024 年 8 月 | 2026 年 12 月 |

### 容器主机映像

容器主机有一个映像系列，该系列会密切跟踪最新的可用于生产用途的 Container-Optimized OS (COS) 版本。它在 `cloud-notebooks-managed` 映像项目的 `workbench-container-host` 系列下发布，每个版本都使用日期版本，例如 `20260701-2130-rc0`。创建实例时，您无法固定主机版本。新实例会使用最新的主机映像。如需了解主机操作系统变更，请参阅 [Container-Optimized OS 版本说明](https://docs.cloud.google.com/container-optimized-os/docs/release-notes?hl=zh-cn)。

## 后续步骤

- [管理映像版本](manage-image-versions.md)：在特定版本上创建实例、升级和回滚。
- [映像版本说明](release-notes-image.md)：了解每个映像版本中的变更。
- [支持政策](support-policy.md)：了解 CVE 处理、软件包、支持窗口和弃用通知。
