---
title: "创建 Agent Platform Workbench 实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create?hl=zh-cn
---

本页面介绍了如何使用 Google Cloud 控制台或 Google Cloud CLI 创建 Gemini Enterprise Agent Platform Workbench 实例。创建实例时，您可以配置实例的硬件、加密类型、网络和以及其他详细信息。

## 准备工作

在创建 Agent Platform Workbench 实例之前，您必须完成以下步骤：

> **注意：**[Notebooks API](../reference/rest.md) 可让您管理 Agent Platform Workbench 资源。如需管理 Agent Platform 资源，请参阅 [Agent Platform API](../../../reference/rest.md)。

### 所需的角色

如需获得创建和管理 Agent Platform Workbench 实例所需的权限，请让您的管理员为您授予项目的 [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.admin) (`roles/notebooks.admin`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建实例

您可以使用 Google Cloud 控制台、gcloud CLI 或 Terraform 创建 Agent Platform Workbench 实例：

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。 名称必须以字母开头，后面最多可跟 62 个小写字母、数字或连字符 (-)，但不能以连字符结尾。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    查看可用的 [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#instances)。
  - **标签**：可选。为实例提供自定义键值对标签。
  - **网络标记**：可选。为实例提供[网络标记](../../../index.md#network-tags)。

5. 在**环境**部分中，提供以下信息：

  - **JupyterLab 版本**：选择 JupyterLab 版本。
  - **版本**：使用最新版本或前一版本的 Agent Platform Workbench 实例。
  - **启动后脚本**：可选。点击**浏览**，选择在实例创建后运行一次的脚本。该路径必须是网址或 Cloud Storage 路径，例如：`gs://PATH_TO_FILE/FILE_NAME`。
  - **元数据**：可选。为实例提供自定义元数据键。

6. 在**机器类型**部分中，提供以下信息：

  - **机器类型**：为新实例选择 CPU 数量和 RAM 容量。Agent Platform Workbench 会为您选择的每种机器类型提供每月估算费用。
  - **GPU**：可选。如果您需要 GPU，请为新实例选择 **GPU 类型**和 **GPU 数量**。所需的加速器类型必须在实例的可用区中可用。如需了解各可用区的加速器可用性，请参阅 [GPU 区域和可用区可用性](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones?hl=zh-cn)。如需了解各种 GPU，请参阅 [Compute Engine 上的 GPU](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn)。

    > **注意**：您可以在创建实例后修改其机器类型和 GPU 配置。
    > 如需了解详情，请参阅[更改 Agent Platform Workbench 实例的机器类型并配置 GPU](change-machine-type.md)。
  - **安全强化型虚拟机**：可选。选中或清除以下复选框：

    > **注意：****安全启动**与最新版本的 `workbench-instances-YYMM` 虚拟机映像和 `workbench-container-YYMM` 自定义容器上的 GPU 兼容。

    - **安全启动**
    - **虚拟可信平台模块 (vTPM)**
    - **完整性监控**

  - **空闲机器关停：**可选。

    - 如需更改关停前的分钟数，请在**关停前保持非活跃状态的时间（分钟）**字段中，将值更改为 10 到 1440 之间的整数。
    - 如需关闭空闲机器关停，请清除**启用空闲机器关停**。

7. 在**磁盘**部分中，提供以下信息：

  - **磁盘：**可选。如需更改默认数据磁盘设置，请选择**数据磁盘类型**和**数据磁盘大小 (GB)**。如需详细了解磁盘类型，请参阅[存储选项](https://docs.cloud.google.com/compute/docs/disks?hl=zh-cn#introduction)。
  - **Delete to trash**（删除到回收站）：可选。选中此复选框以使用操作系统的默认回收站行为。如果您使用默认回收站行为，则使用 JupyterLab 界面删除的文件可以恢复，但这些已删除的文件会占用磁盘可用空间。
  - **加密**：选择 **Google-managed encryption key** 或**客户管理的加密密钥 (CMEK)**。如需使用 CMEK，请参阅[客户管理的加密密钥](cmek.md)。

8. 在**网络**部分中，提供以下信息：

  - **网络：**调整网络选项，以在宿主项目中使用当前项目的网络或[共享 VPC 网络](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn)（如果已配置）。如果您在宿主项目中使用[共享 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc?hl=zh-cn)，则还必须在服务项目中向 [Notebooks Service Agent](https://docs.cloud.google.com/iam/docs/service-agents?hl=zh-cn#cloud-ai-platform-notebooks-service-account) 授予 [Compute Network User 角色](https://docs.cloud.google.com/compute/docs/access/iam?hl=zh-cn#compute.networkUser) (`roles/compute.networkUser`)。

    1. 在**网络**字段中，选择所需的网络。您可以选择 VPC 网络，只要该网络启用了[专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/private-google-access?hl=zh-cn)或者可以访问互联网即可。如需了解详情，请参阅[网络配置选项](../../../index.md#network-options)。
    2. 在**子网**字段中，选择所需的子网。
    3. 如需关闭外部 IP 地址，请清除**分配外部 IP 地址**复选框。

       > **注意**：如果您停用**分配外部 IP 地址**，请务必添加[网络配置选项](../../../index.md#network-options)部分中的 DNS 条目。
    4. 如需关闭代理访问权限，请清除**允许代理访问权限**复选框。

       > **注意：**如果您关闭代理访问权限，则必须[使用 SSH 连接到实例的 JupyterLab 界面](ssh-access.md)。

9. 在 **IAM 和安全**部分，提供以下信息：

  - **IAM 和安全**：如需授予对实例的 JupyterLab 界面的访问权限，请完成以下步骤之一：

    > **注意**：如需通过服务账号或单用户选项授予对实例的访问权限，您必须使用个人用户账号电子邮件地址。不支持群组访问。

    如需详细了解如何授予访问权限，请参阅[管理访问权限](manage-access.md)。

    - 如需通过服务账号向 JupyterLab 授予访问权限，请选择**服务账号**。

      > **注意**：创建实例后，您无法直接或通过修改底层 Compute Engine 虚拟机来更改指定的服务账号。如需使用其他服务账号，您必须创建一个指定所需服务账号的新实例。

      - 如需使用默认的 Compute Engine 服务账号，请选择 **Use default Compute Engine service account**。
      - 如需使用自定义服务账号，请清除 **Use default Compute Engine service account**，然后在**服务账号电子邮件地址**字段中输入您的自定义服务账号电子邮件地址。

    - 如需为单个用户授予对 JupyterLab 界面的访问权限，请执行以下操作：

      1. 选择**单个用户**，然后在**用户电子邮件**字段中输入要授予访问权限的用户账号。如果指定用户不是实例的创建者，您必须向指定用户授予实例的服务账号的 [Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions?hl=zh-cn#user-role) (`roles/iam.serviceAccountUser`)。
      2. 您的实例使用服务账号与Google Cloud 服务和 API 进行交互。

        - 如需使用默认的 Compute Engine 服务账号，请选择**使用默认 Compute Engine 服务账号**。
        - 如需使用自定义服务账号，请清除**使用默认的 Compute Engine 服务账号**，然后在**服务账号电子邮件地址**字段中输入您的自定义服务账号电子邮件地址。

  - **安全选项**：选中或清除以下复选框：

    - **对实例的根访问权限**
    - **nbconvert**
    - **文件下载**
    - **终端访问权限**

10. 在**系统健康状况**部分中，提供以下信息：

  - **环境升级和系统健康状况**：如需自动升级到新发布的环境版本，请选择**环境自动升级**并完成**升级时间表**。
  - 在**报告**中，选中或清除以下复选框：

    - **报告系统健康状况**
    - **向 Cloud Monitoring 报告自定义指标**
    - **安装 Cloud Monitoring**
    - **报告所需 Google 域名的 DNS 状态**

11. 点击**创建**。

    Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会激活一个**打开 JupyterLab** 链接。

### gcloud

在使用下面的命令数据之前，请先进行以下替换：

- `INSTANCE_NAME`：Agent Platform Workbench 实例的名称；必须以字母开头，后面最多可跟 62 个小写字母、数字或连字符 (-)，但不能以连字符结尾
- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `VM_IMAGE_PROJECT`：虚拟机映像所属的 Google Cloud 项目的 ID；受支持映像的默认 Google Cloud 项目 ID 为 `cloud-notebooks-managed`
- `VM_IMAGE_NAME`：映像名称；如需查找特定版本的映像名称，请参阅[查找特定版本](create-specific-version.md#find_the_specific_version_that_you_want)
- `MACHINE_TYPE`：实例虚拟机的[机器类型](https://docs.cloud.google.com/compute/docs/machine-resource?hl=zh-cn)
- `METADATA`：要应用于此实例的自定义元数据；例如，如需指定 post-startup-script，您可以使用 `post-startup-script` 元数据标记，格式为 `--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh`

  > 如需启用 JupyterLab 4 预览版，请使用 `--metadata=enable-jupyterlab4-preview=true`。如需了解详情，请参阅 [JupyterLab 4 预览版](create.md#jupyterlab-preview)。

执行以下命令：

#### Linux、macOS 或 Cloud Shell

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA
```

#### Windows (PowerShell)

> **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --vm-image-project=VM_IMAGE_PROJECT `
    --vm-image-name=VM_IMAGE_NAME `
    --machine-type=MACHINE_TYPE `
    --metadata=METADATA
```

#### Windows (cmd.exe)

> **注意**：通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --vm-image-project=VM_IMAGE_PROJECT ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA
```

如需详细了解用于从命令行创建示例的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create?hl=zh-cn)。

Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会在 Google Cloud 控制台中激活**打开 JupyterLab** 链接。

### Terraform

以下示例使用 [`google_workbench_instance`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/workbench_instance) Terraform 资源创建名为 `workbench-instance-example` 的 Agent Platform Workbench 实例。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    accelerator_configs {
      type       = "NVIDIA_TESLA_T4"
      core_count = 1
    }
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
  }
}
```

## 更改现有实例上的 JupyterLab 版本

本部分介绍如何使用 Google Cloud 控制台或 gcloud CLI 更改实例上的 JupyterLab 版本。

### 控制台

如需更改现有实例上的 JupyterLab 版本，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. [关停实例](shut-down.md)。
3. 点击实例名称，打开**实例详情**页面。
4. 在**系统**标签页中，执行以下操作之一：

  - 如需启用 JupyterLab 3，请取消选中**启用 JupyterLab 4** 复选框。
  - 如需启用 JupyterLab 4，请保持**启用 JupyterLab 4** 复选框处于选中状态。

5. 点击**提交**。
6. 如需重启实例，请选择相应实例，然后点击 arrow_right **启动**。

### gcloud

您可以使用以下命令更改现有实例上的 JupyterLab 版本：

```bash
gcloud workbench instances update INSTANCE_NAME \
    --project="PROJECT_ID" \
    --location="LOCATION" \
    --metadata=enable-jupyterlab4=ENABLEMENT_BOOLEAN
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `INSTANCE_NAME`：Agent Platform Workbench 实例的名称
- `ENABLEMENT_BOOLEAN`：使用以下任一选项：

  - `false`：改为使用 JupyterLab 3。
  - `true`：改为使用 JupyterLab 4。JupyterLab 4 默认处于启用状态。

## JupyterLab 4 的限制

当在 JupyterLab 4 中安排笔记本运行时，Agent Platform Workbench 会将笔记本在当前状态下的副本存储在 Cloud Storage 中，然后按时间表运行该笔记本副本。如果您修改了原始笔记本，则必须创建新时间表才能运行更新后的笔记本版本。

## 网络配置选项

Agent Platform Workbench 实例必须访问 VPC 网络之外的服务端点。

您可以通过以下方式之一提供此访问权限：

- 为实例分配外部 IP 地址。当您创建新实例时，系统会默认执行此操作。确保您的环境符合[访问 Google API 和服务的要求](https://docs.cloud.google.com/vpc/docs/access-apis-external-ip?hl=zh-cn#requirements)。
- 将该实例连接到启用了[专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn)的子网。确保您的环境符合[专用 Google 访问通道的要求](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn#requirements)。

如果您使用 `private.googleapis.com` 或 `restricted.googleapis.com` VIP 地址来提供对服务端点的访问权限，请[为每个必需的服务端点添加 DNS 条目](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn#config-domain)：

- `notebooks.cloud.google.com`
- `notebooks.googleapis.com`
- `*.notebooks.byoid.googleusercontent.com`
- `*.notebooks.cloud.google.com`
- `*.notebooks.googleusercontent.com`
- `*.kernels.googleusercontent.com`

如果您使用 Private Service Connect，则必须为这些网域（例如 `kernels.googleusercontent.com`）创建专用 DNS 区域。将网域和通配符（例如 `*.kernels.googleusercontent.com`）映射到 Private Service Connect 端点的内部 IP 地址。

如果您使用[第三方凭证](create-third-party-instance.md)，则必须使用 `restricted.googleapis.com` 并添加以下 DNS 条目：

- `*.byoid.googleusercontent.com`

### Private Service Connect 的 VPC Service Controls 注意事项

如果您的环境使用 VPC Service Controls，则必须将托管 Private Service Connect 端点的项目与服务项目包含在同一服务边界内。此端点宿主项目可以是您的共享 VPC 宿主项目或全球中转中心项目。

如果不进行此配置，VPC Service Controls 会阻止从 JupyterLab 界面连接到所需网域（例如 `*.kernels.googleusercontent.com`）。发生此屏蔽是因为 JupyterLab 界面使用 Kernels Mixer 反向代理，这会触发 `NETWORK_NOT_IN_SAME_SERVICE_PERIMETER` 违规。

> **注意：**将 Agent Platform 与专用 Google 访问通道搭配使用来访问 Google Cloud API 时，必须将实例配置为绕过任何 Web 代理或其他网络流量检查或过滤设备（例如下一代防火墙），以访问[专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn)文档中列出的网域中的任何主机名。

## 网络标记

新的 Agent Platform Workbench 实例自动分配有 `deeplearning-vm` 和 `notebook-instance` 网络标记。

![控制台导航菜单的“虚拟机”部分，其中已选择了虚拟机实例，并显示当前分配的网络标记。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/notebook-network-tags.png?hl=zh-cn)

这些标记可让您通过在 VPC 网络防火墙规则中引用该标记来管理进出 Agent Platform Workbench 实例的网络访问权限。如需详细了解网络标记，请参阅[添加网络标记](https://docs.cloud.google.com/vpc/docs/add-remove-network-tags?hl=zh-cn)。

如需查看 Agent Platform Workbench 实例的网络标记，请执行以下操作：

1. 在 Google Cloud 控制台中，转到**虚拟机实例**页面。

   [进入“虚拟机实例”](https://console.cloud.google.com/compute/instances?hl=zh-cn)
2. 点击实例的名称。
3. 在**网络**部分中，找到**网络标记**。

## 问题排查

如果在创建实例时遇到问题，请参阅[Agent Platform Workbench 问题排查](../../../machine-learning/general/troubleshooting-workbench.md#instances)以获取常见问题的帮助。

## 后续步骤

- 如需使用笔记本帮助您开始使用 Gemini Enterprise Agent Platform 和其他 Google Cloud 服务，请参阅 [Agent Platform 笔记本教程](../../../machine-learning/tutorials/jupyter-notebooks.md)。
- [创建启用了机密计算功能的实例](create-confidential-computing.md)。
- 如需检查 Agent Platform Workbench 实例的健康状况，请参阅[监控健康状况](monitor-health.md)。
- 如需了解用于简化 Agent Platform 网络设置的 Terraform 解决方案，请参阅[简化的 Cloud 网络配置解决方案](https://github.com/GoogleCloudPlatform/cloudnetworking-config-solutions)。
- 您可以使用专用 IP 创建 Agent Platform Workbench 实例。如需了解 Terraform 解决方案，请参阅[工作台](https://github.com/GoogleCloudPlatform/cloudnetworking-config-solutions/tree/main/execution/06-consumer/Workbench)。
- 如需详细了解如何授予访问权限，请参阅[管理访问权限](manage-access.md)。
- 如需使用 CMEK，请参阅 [CMEK](cmek.md)。
