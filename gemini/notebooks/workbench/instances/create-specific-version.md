---
title: "创建特定版本的 Agent Platform Workbench 实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version?hl=zh-cn
---

本页面介绍了如何创建特定版本的 Gemini Enterprise Agent Platform Workbench 实例。

## 您可能希望创建特定版本的原因

为确保您的 Agent Platform Workbench 实例具有与您的代码或应用兼容的软件，您可能需要创建特定的版本。

Agent Platform Workbench 实例映像会频繁更新，预安装的软件和软件包的特定版本因版本而异。

如需详细了解特定 Agent Platform Workbench 版本，
请参阅 [Agent Platform 版本说明](../release-notes.md)。

创建特定版本的 Agent Platform Workbench 实例后，您可以升级该实例。
升级实例会更新预装的软件和软件包。
如需了解详情，请参阅[升级实例的环境](upgrade.md)。

## 准备工作

## 创建特定版本

您可以使用
控制台或 Google Cloud CLI Google Cloud 创建特定版本的 Agent Platform Workbench 实例。

### 控制台

如需创建特定版本的 Agent Platform Workbench 实例，请执行以下操作：

1. ****[创建实例时，请在**环境** 部分中选择**使用先前版本** 。](create.md)****
2. 点击**版本**列表，然后选择一个版本。版本按如下格式进行编号：`M`，后跟发布版本号，例如 `M123`。
3. 完成实例创建对话框的其余部分，然后点击**创建** 。

   Agent Platform Workbench 会创建实例并自动启动该实例。
   当实例可供使用时，Agent Platform Workbench 会激活一个**打开 JupyterLab** 链接。

### gcloud

在使用下面的命令数据之前，
请先进行以下替换：

- `INSTANCE_NAME`：Agent Platform Workbench 实例的名称；必须以字母开头，后面最多可跟 62 个小写字母、数字或连字符 (-)，但不能以连字符结尾
- `PROJECT_ID`：您的项目 ID
- `LOCATION`：您希望实例所在的可用区
- `VM_IMAGE_NAME`：映像名称；如需获取可用映像名称的列表，请使用 [`get-config` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/get-config?hl=zh-cn)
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
    --vm-image-project="cloud-notebooks-managed" \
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
    --vm-image-project="cloud-notebooks-managed" `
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
    --vm-image-project="cloud-notebooks-managed" ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA
```

如需详细了解用于从命令行创建
示例的命令，请参阅 [gcloud CLI 文档](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create?hl=zh-cn)。

Agent Platform Workbench 会创建实例并自动启动该实例。
当实例可供使用时，Agent Platform Workbench
会在 Google Cloud 控制台中激活**打开 JupyterLab** 链接。

## 后续步骤

- 详细了解 [升级 Agent Platform Workbench 实例](upgrade.md)
  ，以确保您的实例仅在准备就绪时升级。
- 了解如何对 [Agent Platform Workbench 实例监控健康状况](monitor-health.md)。
