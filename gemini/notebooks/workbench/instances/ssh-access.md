---
title: "使用 SSH 访问 JupyterLab"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access?hl=zh-cn
---

本指南介绍如何使用 SSH 端口转发访问 Gemini Enterprise Agent Platform Workbench 实例的 JupyterLab
界面。

## 设置 SSH 端口转发并访问 JupyterLab 界面

如需设置 [SSH 端口转发](https://cloud.google.com/solutions/connecting-securely?hl=zh-cn#port-forwarding-over-ssh)，请完成以下步骤，然后通过本地浏览器访问您的 JupyterLab 会话：

1. 使用您的首选终端或 [Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn) 中的 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud?hl=zh-cn) 运行以下命令：

   ```bash
   gcloud compute ssh \
       --project PROJECT_ID \
       --zone ZONE \
       INSTANCE_NAME \
       -- -L 8080:localhost:8080
   ```

   替换以下内容：

   如果使用 Cloud Shell 运行该命令，请将 `-4` 添加到 SSH 标志，以使用 IPv4 进行连接。例如：

   ```bash
   -- -4 -L LOCAL_PORT:localhost:REMOTE_PORT
   ```

  - `PROJECT_ID`：您的 [Google Cloud 项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)
  - `ZONE`：实例所在的[可用区](https://docs.cloud.google.com/compute/docs/regions-zones?hl=zh-cn)
  - `INSTANCE_NAME`：实例的名称

2. 通过本地浏览器访问您的 JupyterLab 会话：

  - 如果您在本地机器上运行该命令，请通过访问 `https://localhost:8080` 来访问 JupyterLab。
  - 如果您使用 [Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn) 运行了该命令，请通过端口 8080 进行

    ![](https://docs.cloud.google.com/static/shell/docs/images/web_preview.svg?hl=zh-cn)

     网页预览来访问 JupyterLab。

## 您可能需要使用 SSH 访问实例的原因

如需获取对 JupyterLab 的 HTTPS 访问权限，您的 Agent Platform Workbench
实例必须能够访问代理服务。
 Google Cloud 该实例启动时，它会尝试向代理服务自行进行注册。如果该实例未能获取代理访问权限，您的实例会提示您通过 SSH 访问 JupyterLab。

以下是您可能不具有对 JupyterLab 的 HTTPS 访问权限的常见原因：

- 您的 JupyterLab 实例的代理模式元数据设置不正确。
- 您的网络配置为阻止对运行 JupyterLab 笔记本的虚拟机 (VM) 的互联网访问。
- 您的实例没有外部 IP 地址。
- 您的 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn) 设置阻止对 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn) 的访问。

以下部分介绍了如何解决这些问题。

为使更改生效，您可能需要在尝试解决这些问题时重启笔记本的虚拟机。

## 您的 JupyterLab 实例的代理模式元数据设置不正确

默认情况下，当您创建 Agent Platform Workbench 实例时，Agent Platform Workbench
会添加代理模式元数据设置。
如果您更改或移除代理模式元数据设置，则实例将无法连接到代理服务。

如需添加或修改元数据以确保代理模式条目设置为正确的值（例如 `project_editors`），请使用 Notebooks API 中的
[`projects.locations.instances.patch`](../reference/rest/v2/projects.locations.instances/patch.md)
方法或 Agent Platform SDK 中的
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update?hl=zh-cn)
命令。

## 网络阻止互联网访问

您的 JupyterLab 实例通过公共网址访问代理服务。
如果您的 Virtual Private Cloud
网络设置阻止访问公共互联网，或者您的防火墙规则阻止出站流量，您必须使用 SSH 才能访问您的 Agent Platform Workbench
实例。
如果可能，建议您与网络和防火墙管理员协作，以允许通过公共互联网访问您的实例。

## 您的实例没有外部 IP 地址

您可能创建了没有外部 IP 地址的 Agent Platform Workbench 实例。如果您需要更改此设置，请完成以下步骤。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击您需要修改的实例的名称。
3. 点击**查看虚拟机详细信息**。
4. 点击**修改**。
5. 在**网络接口**部分中，展开您希望具有外部 IP 地址的网络。
6. 点击**外部 IP 地址**下拉菜单，然后选择所需的选项。如需解决此问题，您不能选择**无**。
7. 在**网络接口**部分中，点击**完成**。
8. 点击**保存**。

## VPC Service Controls 设置阻止对 Artifact Registry 的访问

为了连接到代理服务，您的 Agent Platform Workbench 实例会运行从 Artifact Registry
下载的代理。如果没有此代理，您的实例将无法连接到代理服务。

如果您的 VPC Service Controls 设置阻止了对 Artifact Registry 的访问，您必须将 Artifact Registry 服务添加到您的 VPC Service Controls 的服务边界。
[详细了解服务边界的工作原理以及 VPC Service Controls 可用于确保其安全的服务](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn#capabilities)。

## 更多问题排查

如果连接仍有问题，请尝试查看虚拟机的控制台日志。这些日志可能会帮助您了解 Agent Platform Workbench
实例无法向代理服务注册的原因。

要访问这些日志，请完成以下步骤：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要进行问题排查的实例。
3. 在**日志**中，点击**串行端口 1（控制台）**。

## 后续步骤

如需了解有关解决其他问题的提示，
请参阅有关[Agent Platform Workbench 实例](../../../machine-learning/general/troubleshooting-workbench.md#instances)的问题排查部分。
