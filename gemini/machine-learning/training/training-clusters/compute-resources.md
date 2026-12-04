---
title: "计算资源"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/compute-resources?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

Gemini Enterprise Agent Platform 训练集群支持各种机器类型，以适应不同的工作负载。配置集群节点池时，您可以从以下选项中进行选择。

## 加速器优化机器类型

| 机器类型 | GPU | 每个节点的 GPU 数量 |
| --- | --- | --- |
| `a4x-highgpu-4g` | NVIDIA GB200 | 4 |
| `a4-highgpu-8g` | NVIDIA B200 | 8 |
| `a3-ultragpu-8g` | NVIDIA H200 | 8 |
| `a3-megagpu-8g` | NVIDIA H100 | 8 |
| `a3-highgpu-8g` | NVIDIA H100 | 8 |
| `g4-standard-48` | NVIDIA RTX PRO 6000 Blackwell | 1 |
| `g4-standard-96` | NVIDIA RTX PRO 6000 Blackwell | 2 |
| `g4-standard-192` | NVIDIA RTX PRO 6000 Blackwell | 4 |
| `g4-standard-384` | NVIDIA RTX PRO 6000 Blackwell | 8 |

> **注意：**除了授予对 Gemini Enterprise Agent Platform 训练集群的访问权限的许可清单之外，`a3-highgpu-8g` 机器类型还需要单独的许可清单。如需申请 A3 High 的访问权限，请与您的销售代表联系。

## CPU 和 HPC 机器类型

| 机器类型 | 说明 |
| --- | --- |
| N2 系列：`n2-standard-*`、`n2-highmem-*`、`n2-highcpu-*` | 用于数据预处理、作业编排和其他不需要加速器的工作的通用节点。Slurm 登录节点也支持 N2。 |
| N4 系列：`n4-standard-*`、`n4-highmem-*`、`n4-highcpu-*` | 通用节点，适用于与 N2 相同的工作负载。您还可以将 N4 用于 Slurm 登录节点。N4 仅支持 Hyperdisk Balanced (`hyperdisk-balanced`) 启动磁盘。如果您未设置 `boot_disk.boot_disk_type`，则会使用 `hyperdisk-balanced`。 |
| N4D 系列：`n4d-standard-*`、`n4d-highmem-*`、`n4d-highcpu-*` | 通用 AMD EPYC 节点，适用于与 N2 相同的工作负载。Slurm 登录节点也支持 N4D。N4D 仅支持 Google Cloud Hyperdisk Balanced (`hyperdisk-balanced`) 启动磁盘，如果未设置 `boot_disk.boot_disk_type`，则默认使用该磁盘。 |
| C4 系列：`c4-standard-*`、`c4-highmem-*`、`c4-highcpu-*` | 通用节点，适用于计算密集型预处理、编排和 CPU 工作负载。Slurm 登录节点也支持 C4。C4 仅支持 Google Cloud Hyperdisk Balanced (`hyperdisk-balanced`) 启动磁盘，这是未设置 `boot_disk.boot_disk_type` 时的默认设置。不支持 `-lssd` 和 `-metal` 变体。 |
| C4D 系列：`c4d-standard-*`、`c4d-highmem-*`、`c4d-highcpu-*` | 通用 AMD EPYC 节点，适用于计算密集型预处理、编排和 CPU 工作负载。C4D 仅支持 Google Cloud Hyperdisk Balanced (`hyperdisk-balanced`) 启动磁盘，这是未设置 `boot_disk.boot_disk_type` 时的默认设置。不支持 `-lssd` 和 `-metal` 变体。 |
| C4A 系列：`c4a-standard-*`、`c4a-highmem-*`、`c4a-highcpu-*` | 基于 Arm 的 (Axion) 节点，仅支持 Slurm 登录节点，并且仅在计算节点池也基于 Arm 的集群中受支持。不支持 `-lssd` 和 `-metal` 变体。 |
| H4D 系列：`h4d-standard-*`，`h4d-highmem-*` | 采用 RDMA 网络的 HPC 优化节点，适用于紧密耦合的模拟和预处理工作负载。 |

### C4A 登录节点

C4A 登录节点基于 Arm，并且仅在每个计算节点池也基于 Arm 的集群（例如 [A4X](../../../index.md#a4x-machine-type)）中受支持。如果您在创建集群时将 C4A 登录节点与 x86 计算节点池（例如 N2 或 A3）配对，则该集群会被拒绝。

由于登录节点和计算节点具有相同的架构，因此您在登录节点上构建的二进制文件和容器映像会在您提交到的计算节点上运行。

C4A 仅支持 `hyperdisk-balanced` 启动磁盘，这是默认设置。

## A4X 机器类型

Gemini Enterprise Agent Platform 训练集群支持 [A4X 加速器优化型机器类型](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines?hl=zh-cn#a4x-machine-type) (a4x-highgpu-4g)，这是一种基于 [NVIDIA GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) 机架级架构的艾级平台。

### 架构比较

下表概述了 A4X 系列与其他加速器优化系列之间的基本硬件差异。

| 功能 | A4X (a4x-highgpu-4g) | A3 / A4H |
| --- | --- | --- |
| **CPU 架构** | ARM | X86 |
| **GPU 数量** | 每个节点 4 个 GPU | 每个节点 8 个 GPU |
| **预留类型** | 全容量模式 | 托管模式 |
| **布置政策** | 严格（紧凑） | 灵活 |

### A4X 具体指南

- A4X 节点池虚拟机数量必须是 18 的倍数（例如 18、36、54）。这是必需的，因为 A4X 容量是以固定的、不可共享的 18 节点块（称为 NVLink 网域）进行预配的。这些网域受严格的紧凑布置政策约束，任何部分分配的块都不能供其他集群使用。
- 由于 A4X 节点采用基于 ARM 的架构，因此您必须对训练工作负载进行两项关键更改：

  - 使用 ARM 兼容映像：所有训练作业都必须使用为 ARM 架构构建的容器映像。
  - 适配 4 个 GPU：必须更新分布式训练逻辑，以正确识别和使用每个 A4X 节点上可用的 4 个 GPU。

- 主机故障报告流程和停机时间
  当您将主机报告为有故障时，请注意以下恢复流程：

  - 无备用容量：系统不会使用备用池进行即时节点替换。
  - 基于修复的恢复：在底层物理主机修复之前，节点将一直不可用。
  - 停用时间较长：此维修流程通常需要 3 到 14 天。

## 容量预配

选择合适的预配模型对于平衡成本、速度和资源可用性至关重要。请参阅以下预配选项：

- `RESERVATION`：从您提前创建的特定 Compute Engine 预留中分配节点。此模型可确保容量，是需求量较高的资源的推荐选择。
- `FLEX_START`：利用动态工作负载调度器将作业加入队列。一旦请求的计算资源可用，作业就会自动开始，从而提供灵活的开始时间，而无需预留。
- `SPOT`：使用 Spot 虚拟机预配节点池。这是性价比最高的选项，但只能用于容错且可以处理中断的工作负载，因为虚拟机可能随时被抢占。
- `ON_DEMAND`：这是仅 CPU 节点池的默认选项，最适合不稀缺的机器类型。它提供标准虚拟机实例，采用可预测的随用随付价格模式。

请根据以下指南进行选择：

- 对于高需求 GPU 资源（例如 A3 和 A4）：强烈建议使用 `RESERVATION` 模型。它可确保您拥有关键训练作业所需的容量的专用访问权限。
- 对于突发性或灵活的工作负载：请考虑使用 `FLEX_START` 或 `SPOT`。
  `FLEX_START` 会将您的作业排入队列，直到资源可用，而 `SPOT` 则可为能够处理抢占的容错作业显著节省费用。
- 对于资源充足的机器类型：建议选择 `ON_DEMAND` 模型。
  对于不稀缺且无需立即提供的机器类型，请使用此类型。

## 使用共享预留（可选）

如果您想使用共享预留而非本地预留，则需要先执行一些额外步骤，然后才能创建集群。

在将共享预留与 Gemini Enterprise Agent Platform 训练集群搭配使用之前，请先手动创建一个使用该共享预留的虚拟机，以确保共享预留正常运行。
如果此虚拟机创建成功，请继续执行下一步。
在集群创建配置中，使用以下格式的预留名称：`projects/RESERVATION_HOST_PROJECT_ID/zones/RESERVATION_ZONE/reservations/RESERVATION_NAME`。

## 后续步骤

为训练集群选择计算和预配选项后，您就可以创建集群并在其上运行工作负载了。

- 创建 Compute Engine 预留：`RESERVATION` 模型用于分配 GPU 等高需求资源。了解如何在 Compute Engine 中创建新预留，以获得对所需资源的专用访问权限。

  - [了解如何创建预留](../use-reservations.md)

- 创建训练集群：按照分步指南，使用 Agent Platform API 或 `gcloud` 创建您的首个永久性训练集群，应用您已了解的配置。

  - [了解如何创建训练集群](create-cluster.md)

- 向集群提交训练作业：集群处于活跃状态后，下一步是运行工作负载。提交一个以您的永久性集群为执行目标的 `CustomJob`。

  - [了解如何在训练集群上运行作业](../create-custom-job.md)

- 调整代码以进行分布式训练：为了充分利用多节点集群，请调整训练代码以适应分布式环境。

  - [了解 Gemini Enterprise Agent Platform 上的分布式训练](../distributed-training.md)
