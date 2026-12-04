---
title: "升级 Agent Platform Workbench 实例的环境"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade?hl=zh-cn
---

Gemini Enterprise Agent Platform Workbench 实例是
[已启用 JupyterLab 笔记本环境且可供使用的](https://docs.cloud.google.com/ai-platform/deep-learning-vm/docs/introduction?hl=zh-cn)
Deep Learning VM Image 实例。
本页介绍了如何升级 Agent Platform Workbench 实例的环境。

## 升级原因

您可能出于以下任何原因想要升级 Agent Platform Workbench 实例的环境：

- 使用仅在较新版本的环境中提供的新功能。
- 受益于在较新版本的环境中实现的框架更新、软件包更新和 bug 修复。

## 升级方法

您可以通过以下两种方式升级 Agent Platform Workbench 实例：

- **自动升级**：在创建
  Agent Platform Workbench 实例时启用自动升级。在您指定的定期时间段内，Agent Platform Workbench 会检查您的实例是否可以升级，如果可以，Agent Platform Workbench 会升级您的实例。
- **手动升级**：如果
  现有 Agent Platform Workbench 实例
  满足升级的[要求](../../../index.md#requirements)
  ，您可以手动升级实例。

## 要求和限制

不保证与 Agent Platform Workbench 的向后兼容性。[在升级 Agent Platform Workbench 实例之前，请 创建数据的副本](../../../machine-learning/general/troubleshooting-workbench.md#copy-user-data)
。

如需确定是否可以升级特定的 Agent Platform Workbench 实例，请参阅以下要求和限制：

- 实例的
  项目中必须[启用 Notebooks APIGoogle Cloud 。](https://console.cloud.google.com/apis/library/notebooks.googleapis.com?hl=zh-cn)如需了解详情，请参阅
  [列出已启用的服务](https://docs.cloud.google.com/service-usage/docs/list-services?hl=zh-cn#enabled)和
  [启用 API](https://docs.cloud.google.com/endpoints/docs/openapi/enable-api?hl=zh-cn#enabling_an_api)。
- 如果您的 Agent Platform Workbench 实例基于容器，则 Agent Platform Workbench 将升级操作系统。映像版本取决于 Dockerfile 拉取的特定映像。

  为了帮助确保升级使用最新版本的映像，请考虑在 Dockerfile 中使用 `latest` 标记。

如果您无法升级实例，
请考虑[将数据迁移到 新的 Agent Platform Workbench 实例](migrate.md)。

## 升级的工作原理

可升级的 Agent Platform Workbench 实例为双磁盘实例，包含一个启动磁盘和一个数据磁盘。
升级过程会将启动磁盘升级到新映像，同时将数据保留在数据磁盘上。

### 哪些组件会进行升级或予以保留？

下表显示了 Agent Platform Workbench 实例的哪些组件会进行升级，哪些组件会予以保留。

| 组件 | 升级结果 |
| --- | --- |
| 机器学习框架 | 已升级 |
| 机器学习数据 | 保留 |
| 预安装的依赖项 | 已升级 |
| 用户安装的库 | 默认情况下，必须重新安装（请参阅[用户安装的库](../../../index.md#user-installed-libraries)） |
| `/home/jupyter` 目录中的本地文件 | 保留 |
| 任何其他 `/home/` 目录中的本地文件 | 不保留 |
| 预安装的操作系统软件包 | 已升级 |
| 用户安装的操作系统软件包 | 不保留 |
| GPU 驱动程序 | 已升级 |
| 笔记本 | 保留 |
| 用户配置 | 保留 |

#### 用户安装的库

默认情况下，Agent Platform Workbench 实例会将 pip 和 Conda 库存储在启动磁盘中，该磁盘在升级期间会被替换。
安装 pip 库时，您可以添加 `--user` 标志以将其安装在 `/home/jupyter/` 目录中；升级期间，这些库将保留在该目录中。

默认情况下，如果您在根据自定义容器创建的内核中安装 pip 或 Conda 库，则这些库仅在内核运行时才会保留。
每次重启内核时，都需要重新安装这些库。如需在自定义容器中安装永久性库，请将库的安装添加到 Dockerfile 中。在根据自定义容器创建的内核中安装 pip 库时，您可以添加 `--user` 标志，以便这些库在实例重启之前一直保留。

### 环境版本

您的 Agent Platform Workbench 实例具有环境版本号，您可以进行验证：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在实例列表中，在**版本** 列中找到实例环境的版本号。

Agent Platform Workbench 会定期更新环境（请参阅
[版本说明](../release-notes.md)），但对于每个
已发布的版本，并非所有环境都会更新。
只有当实例所基于的虚拟机映像有较新版本的环境时，Agent Platform Workbench 才会升级实例。

如需了解如何使用特定版本创建
Agent Platform Workbench 实例，请参阅
[创建特定版本的 Agent Platform Workbench 实例](create-specific-version.md)。

## 准备工作

在升级之前，请完成以下步骤。

1. 查看[版本说明](../release-notes.md)，了解新版本中的更新。
2. [创建数据副本](../../../machine-learning/general/troubleshooting-workbench.md#copy-user-data)作为备份。

## 自动升级

Agent Platform Workbench 可以自动升级正在运行的实例。如果您的实例已停止，那么即使您在创建该实例时启用了自动升级，它也不会自动升级。

启用自动环境升级后，您可以指定一个定期时间段，在此期间，Agent Platform Workbench 会检查实例是否可以升级，如果可以，则会升级实例。

您指定的时间段以 `notebook-upgrade-schedule`
元数据条目的形式存储，采用 [unix-cron 格式](https://man7.org/linux/man-pages/man5/crontab.5.html)，格林威治标准时间 (GMT)。

如需检查实例是否可以升级，
Agent Platform Workbench 会使用 API 方法
[`checkUpgradability`](../reference/rest/v2/projects.locations.instances/checkUpgradability.md)。
此方法会在实例的启动磁盘上检查是否有新的映像版本。

如果实例可以升级，Agent Platform Workbench 会使用内部升级方法升级实例。

### 创建启用了自动升级的 Agent Platform Workbench 实例

如需创建启用了自动升级的 Agent Platform Workbench 实例，请选中**启用环境自动升级** 复选框，并在创建该实例时设置时间表。

您可以使用 Google Cloud 控制台指定自动升级。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    请参阅可用的
    [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#instances)。

5. 在**系统健康状况** 部分中，选择**环境自动升级** 。
6. 选择**每周**还是**每月**升级一次笔记本。
7. 在**星期几**字段中，选择所需的选项。
8. 在**小时**字段中，选择一天中的某个小时。
9. 完成实例创建对话框的其余部分，然后点击**创建**。

### 修改自动升级时间表

如需在创建 Agent Platform Workbench 实例后修改自动升级时间表，请完成以下步骤：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击需要更改时间表的实例名称。
3. 在**实例详情**页面的**环境自动升级**部分中，修改时间表。
4. 点击**提交**，保存您做的修改。

## 手动升级

您可以手动升级满足 [要求的](../../../index.md#requirements) Agent Platform Workbench 实例
。

### 检查实例环境的较新版本

如需检查是否有较新版本的实例环境，请从 Google Cloud 控制台访问实例。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击您要检查较新环境版本可用性的实例名称。
3. 在**实例详情**页面上，点击**虚拟机详情**旁边的**在 Compute Engine 中查看**。

   如果有较新版本的环境，则会显示“此实例需要升级”消息。

### 将实例的环境升级到新版本

您可以在
控制台 Google Cloud 中手动升级 Agent Platform Workbench 实例。

> ****注意**： 升级可能会影响正在运行的用户操作。**

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 如果实例未运行，请[启动 实例](create-console-quickstart.md#start_your_instance)。
   Agent Platform Workbench 只能在实例运行时升级实例。
3. 点击要升级的实例名称。
4. 在**实例详情**页面上，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/upgrade.png?hl=zh-cn)

    **升级**。
5. 继续操作之前，请确保已[创建实例上数据的副本](../../../machine-learning/general/troubleshooting-workbench.md#copy-user-data)。
6. 备份数据后，点击**升级** 。
   Agent Platform Workbench 会升级并启动您的实例。

## 回滚升级

如需回滚升级，请完成以下步骤：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击要回滚的实例名称。
3. 在**实例详情**页面的**升级历史记录**下，
   点击**回滚**。
4. Agent Platform Workbench 会将您的实例回滚到之前的版本。
