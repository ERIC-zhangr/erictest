---
title: "为 Agent Platform Workbench 实例更改机器类型和配置 GPU"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/change-machine-type?hl=zh-cn
---

本页面介绍了如何更改 Gemini Enterprise Agent Platform Workbench 实例的机器类型和 GPU 配置。

## 概览

机器类型决定了 Agent Platform Workbench 实例的某些规范，例如内存量、虚拟核心数和永久性磁盘限额。更改机器类型可以提高性能或帮助避免由高内存利用率引起的错误。

GPU 提供硬件加速，可以提高笔记本代码的性能。您可能想要添加或增加 GPU 的数量以获得更高的性能，或者，为了降低运行 Agent Platform Workbench 实例的费用，您可能想要移除 GPU。

## 更改机器类型或 GPU 配置之前

在对 Agent Platform Workbench 实例的机器类型或 GPU 配置进行任何更改之前，请考虑以下事项。

### 结算影响

每种机器类型和 GPU 配置的费用都不同。确保您了解进行更改的[价格](../../../generative-ai/pricing.md#notebooks)影响。例如，`e2-highmem-2` 机器类型的费用高于 `e2-standard-2` 机器类型。

### 不支持在 G2 和非 G2 机器类型之间进行更改

不支持在 [G2 机器类型](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines?hl=zh-cn#g2-vms)和非 G2 机器类型之间进行更改。如果您的实例具有 G2 机器类型，则只能将机器类型更改为其他 G2 机器类型。如果您的实例使用非 G2 机器类型，您可以将机器类型更改为其他非 G2 机器类型，例如 E2 或 N2 机器类型。

### 改用较小的机器类型

如果您弃用配备更多资源的机器类型而改用配备较少资源的机器类型（如弃用 `e2-standard-8` 机器类型而改用 `e2-standard-2`），可能会遇到硬件资源问题或性能限制，因为较小机器类型不如较大机器类型功能强大。

### 备份

使用快照定期对实例的永久性磁盘数据进行备份是一种很好的做法。在更改机器类型之前，考虑[截取永久性磁盘数据的快照](https://docs.cloud.google.com/compute/docs/disks/create-snapshots?hl=zh-cn#creating_snapshots)。如果您要确保新机器类型能够支持现有实例上的数据，可以截取永久性磁盘快照，并使用该快照启动具有新机器类型的第二个实例，以确认该实例将成功启动。

## 更改机器类型并配置 GPU

> **注意**： 如需更改 Agent Platform Workbench 实例的机器类型或 GPU，您必须[关停 Agent Platform Workbench 实例](shut-down.md)。

如需对 Agent Platform Workbench 实例更改机器类型或配置 GPU，请完成以下步骤。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在**笔记本名称**列中，点击要修改的实例的名称。

   **笔记本详情**页面会打开。
3. 点击**硬件**标签页。
4. 在**修改硬件配置**部分中，选择要使用的**机器类型**。
5. 如果实例的可用区、环境和机器类型组合都有 GPU，则可以配置 GPU。在 **GPU** 部分中，选择要使用的 **GPU 类型**和 **GPU 数量**。[详细了解 GPU 区域和可用区可用性](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones?hl=zh-cn)。
6. 如果您尚未在实例上安装所需的 GPU 驱动程序，请选择**自动为我安装 NVIDIA GPU 驱动程序**，以便在下次启动时自动安装驱动程序。
7. 在 Agent Platform Workbench 更新机器类型和 GPU 配置后，您可以启动 Agent Platform Workbench 实例。

## 后续步骤

- 详细了解可用的 [GPU 平台](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn)。
