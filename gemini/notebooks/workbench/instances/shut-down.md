---
title: "关停 Agent Platform Workbench 实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down?hl=zh-cn
---

# 关停 Agent Platform Workbench 实例

如需停止 Agent Platform Workbench 实例的任何处理，您可以关停实例。

除了其他潜在费用之外，还会产生运行实例的费用
（请参阅[价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#notebooks)）。
为避免因运行实例而产生费用，请关停实例。但是，您仍需支付其他潜在费用。

如需关停 Agent Platform Workbench 实例，请完成以下步骤：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要打开的实例。
3. 点击**打开 JupyterLab** 。

   如果您要执行需要在关停 Agent Platform Workbench 实例前完成的操作，请务必停止所有正在运行的进程，例如正在写入磁盘的 I/O 进程。

   要停止所有正在运行的进程，请执行以下操作：

  1. 如需显示所有正在运行的进程，请选择

     ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-running-terminals.png?hl=zh-cn)

      **正在运行的终端和内核**标签页。
  2. 在每个正在运行的进程旁边，点击**全部关停** 。

4. 关闭 Agent Platform Workbench 实例的浏览器标签页或窗口。
5. 在 Google Cloud 控制台中，返回到 **实例** 页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
6. 选择要关停的实例，然后点击 square **停止**。
