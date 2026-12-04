---
title: "快速入门：将 Agent Studio 提示部署为 Web 应用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

在 Agent Studio 中，您可以设计和迭代提示，并比较不同配置和模型的结果。完成提示工程后，您可以将提示部署为 Web 应用，以便与协作者或目标用户分享，让他们测试该 Web 应用。Web 应用托管在 Cloud Run 上，可在 Google Cloud 控制台之外使用。

在本快速入门中，您会执行以下操作：

- 创建包含提示变量的提示
- 将提示部署为 Web 应用
- 监控部署进度并测试已部署的应用
- 更新并重新部署提示
- 测试多模态提示提交

## 前期准备

如果您之前从未使用过 Agent Studio，可以按照[另一份快速入门指南](quickstart.md)操作，或参加 [Google Cloud Skills Boost 课程](https://www.cloudskillsboost.google/course_templates/552?hl=zh-cn)，了解 Agent Studio 的基础知识。在本指南中，您应具备以下条件：

1. 启用了结算功能和 Agent Platform API 的 Google Cloud 项目。
2. 将 Agent Studio 提示部署为 Web 应用[所需的角色](../index.md#required-roles)。如果您为本指南创建了新项目，则您已拥有所需的权限。

（可选）您还可以确保 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)具有[部署服务账号所需的角色](../index.md#service-account-required-roles)。如果您有权授予角色，则可以在部署应用时授予这些角色。

### 所需的角色

如需获得将 Agent Studio 提示部署为 Web 应用所需的权限，请让管理员向您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- 启用所需的 API：[Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageAdmin) (`roles/serviceusage.serviceUsageAdmin`)
- 向 Compute Engine 默认服务账号授予所需角色：[Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager?hl=zh-cn#resourcemanager.projectIamAdmin) (`roles/resourcemanager.projectIamAdmin`)
- 部署 Cloud Run 应用：

  - [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run?hl=zh-cn#run.admin) (`roles/run.admin`)
  - [Cloud Run Source Developer](https://docs.cloud.google.com/iam/docs/roles-permissions/run?hl=zh-cn#run.sourceDeveloper) (`roles/run.sourceDeveloper`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

### 部署服务账号所需的角色

为确保 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)具有代表您执行构建所需的权限，请让您的管理员为 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)授予项目的以下 IAM 角色：

> **重要提示：**您必须向 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)（而不是向您的用户账号）授予这些角色。如果未能向正确的主账号授予这些角色，可能会导致权限错误。

- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`)
- [Cloud Build 服务账号](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudbuild?hl=zh-cn#cloudbuild.builds.builder) (`roles/cloudbuild.builds.builder`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)授予所需的权限。

如果您有权授予角色，则可以在部署应用时授予这些角色。

## 创建包含提示变量的提示

前往 Agent Studio 的[创建提示页面](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)，然后点击提示输入框中的 data_object **添加变量**。

在**管理提示变量**对话框中，输入变量名称并为其指定值。然后点击**应用**。

![“管理提示变量”对话框](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/02-prompt-variable-dialog.png?hl=zh-cn)

在提示输入框中，使用变量撰写提示，然后调整其他参数。例如，您可以启用**依托 Google 搜索进行接地**，并将“始终从网络获取当前天气”设置为系统指令。

## 将提示部署为 Web 应用

如需将提示部署为 Web 应用，请点击 rocket_launch，然后点击**部署为应用**。

![点击“使用代码构建”按钮，然后点击“部署为应用”](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/04-click-build-with-code-button.png?hl=zh-cn)

### 保存提示。

系统会弹出提示保存对话框，因为必须先保存提示，然后才能部署。保存提示后，部署对话框便会自动打开。

![请先保存提示，然后再进行部署](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/05-save-prompt.png?hl=zh-cn)

> **注意：**首次在某个区域中保存提示可能需要 2-3 分钟才能完成。1 分钟后，系统会显示一个警告框。这应该是一次性的缓慢操作。使用同一项目和区域时，任何后续提示保存操作都只需几秒钟。

### 为首次部署启用 API 并授予权限

1. 保存提示后，部署流程将继续。如果这是您首次部署，您会看到一个对话框，提示您启用所需的 API。点击**启用所需的 API**。
2. 启用 API 后，系统会显示**创建 Web 应用**对话框。您可以选择**需要进行身份验证（通过 [Identity-Aware Proxy](https://docs.cloud.google.com/iap/docs/enabling-cloud-run?hl=zh-cn)）**或**允许公开访问**。

  - 如果选择“需要身份验证”，请按照[指南授予访问权限](../index.md#grant-access)（包括您自己）。
  - 选择**允许公开访问**意味着任何人都可以访问该应用。因此，**请勿在提示中包含敏感信息或个人身份信息 (PII)**。勾选**我了解此应用将公开部署**复选框以确认。

3. 点击**创建应用**以开始部署。
4. 如果这是您首次部署，系统会弹出另一个对话框，要求您向服务账号授予所需角色。点击**全部授予**以继续。

   > **注意：**如果您没有启用 API 或授予访问权限的权限，请让项目管理员为您授予必要的权限。如需了解详情，请参阅[部署服务账号所需的角色](../index.md#service-account-required-roles)。

### 部署开始时间

Agent Studio 将创建一个包含 Web 应用源代码的 ZIP 文件，并将该 ZIP 文件上传到 Cloud Storage 存储桶。部署开始后，系统会弹出**管理 Web 应用**对话框，其中包含有关部署的信息，例如应用的名称、上次部署的时间、部署状态等。

![“管理应用”对话框](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/10-manage-app-dialog.png?hl=zh-cn)

## 监控部署状态

部署需要 2-3 分钟才能完成，部署状态会显示在**管理 Web 应用**对话框的**状态**列中。如果您关闭了**管理 Web 应用**对话框，可以从**使用代码构建**按钮下的菜单中重新打开该对话框。

部署完成后，状态列将更改为**就绪**，并且应用名称旁边会显示**打开**按钮。

![“打开应用”按钮显示在应用名称旁边](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/12-open-app.png?hl=zh-cn)

### 访问权限控制和密钥

您的 Web 应用在部署时默认启用了**允许未经身份验证的访问**访问权限控制。您可以点击 edit 铅笔图标按钮将其关闭。如需了解详情，请参阅[关闭公开访问权限部分](../index.md#turn-off-public-access)。

为了提供基本保护，Web 应用需要将密钥附加到网址中，以便提交提示。您可以在**密钥**列中找到密钥。如果您从 Agent Studio 打开 Web 应用，系统会将密钥附加到网址。

### 打开 Web 应用并提交提示

点击**管理 Web 应用**对话框中的**打开**，以访问已部署的应用。打开应用时，应将密钥以 `?key=SECRET_KEY` 格式附加到网址。

![从“管理应用”对话框中打开 Web 应用。密钥会附加到网址中。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/13-web-app.png?hl=zh-cn)

为变量输入一个值，然后点击**提交**。您应该能在右侧看到结果。

![通过 Web 应用提交提示](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/13-2-web-applications-results.png?hl=zh-cn)

### 从“使用代码构建”按钮菜单中打开 Web 应用

如果您的 Web 应用已准备就绪，您也可以从**使用代码构建**按钮菜单中打开它。

![从“使用代码构建”按钮菜单中打开应用](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/16-open-app-from-build-with-code.png?hl=zh-cn)

Cloud Run 是一项无服务器服务，这意味着如果应用的容器未被主动使用，则会被关停。因此，Web 应用有时可能需要几秒钟才能加载，或者如果您让 Web 应用闲置太久，提交操作将无法正常运行。刷新页面应该可以解决此问题。

### 通过通知铃监控状态

您还可以通过点击铃铛图标，在**通知**菜单中监控状态。如果部署成功完成，铃铛图标将停止加载动画并显示一个绿色圆圈。

![通过通知铃监控状态](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/14-notification-bell.png?hl=zh-cn)

如果您点击该通知，系统会将您重定向到 Cloud Run 页面。Cloud Run 页面中的网址未附加密钥。您需要手动附加该参数，格式为 `?key=SECRET_KEY`。

![Cloud Run 页面中的应用链接未附加密钥](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/15-cloud-run-page.png?hl=zh-cn)

## 更新并重新部署提示

您可以在 Agent Studio 中进一步修改提示，并将其转换为对话。然后，点击**使用代码构建**按钮，再点击**管理受管理的应用**，打开**管理 Web 应用**对话框。点击**更新应用**，使用更新后的提示重新部署 Web 应用。

系统会显示一个确认对话框。它会告知您，如果您重新部署，则会丢失在 Agent Studio 之外（例如在 [Cloud Run 源代码编辑器](../index.md#edit-source-code)中）对已部署的 Web 应用所做的任何更改。点击**确认**以继续操作。

**管理 Web 应用**对话框会再次弹出。此过程与初始部署类似。您可以[采用与首次部署相同的方式](../index.md#monitoring_the_deployment_status)监控进度。

更新完成后，您可以再次打开该 Web 应用。您将看到包含提示变量的对话界面。填写值并输入任何非空内容，即可继续对话。

![更新后的应用具有聊天界面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/20-updated-app.png?hl=zh-cn)

## 插入多模态内容

您可以在对话界面中插入图片、视频、音频和文档等输入内容。支持哪些输入取决于为提示选择的模型。请参阅[每个模型的多模态支持文档](../models/google-models.md)。

如需插入文件，请点击对话输入框中的 回形针图标按钮。

![插入多模态输入](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/21-multimodal.png?hl=zh-cn)

您将能够通过提供的输入与模型进行互动。

![使用多模态输入与模型互动](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/22-multimodal-image.png?hl=zh-cn)

## 高级主题

熟悉部署流程后，您可以考虑执行以下操作。

### 在 Cloud Run 中修改源代码

如果您想自定义 Web 应用，可以在 Cloud Run 中更改源代码。在**管理 Web 应用**对话框中，点击行末的 more_vert 更多图标按钮，打开 Cloud Run 源代码页面。

![从“管理 Web 应用”对话框中打开源代码编辑器](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-edit-01-open-source-code.png?hl=zh-cn)

或者，您也可以通过点击**源代码编辑器**链接，从 Web 应用导航到安全页面。

在 Cloud Run 源代码页面中，点击**修改源代码**以启动修改模式。完成后，点击**保存并重新部署**。

> **注意：**Cloud Run 不直接支持版本控制。如果您从 Agent Studio 重新部署，更改也会被覆盖。如需保存某个版本，您可以点击左下角的**下载 ZIP**，以在重新部署之前保存当前版本。

重新部署完成后，您需要从 Agent Studio 打开应用。您可以通过**从代理平台部署**标记中的链接前往 Agent Studio 页面。

### 授予访问权限

如需向用户或群组授予对应用的访问权限，请按以下步骤操作：

1. 打开**管理 Web 应用**对话框。
2. 点击**访问权限控制**列中的 edit 铅笔图标。Cloud Run 安全页面会在新标签页中打开。
3. 在 Cloud Run 安全页面上，找到 Identity-Aware Proxy (IAP) 复选框。确保已选中该政策，然后点击**修改政策**。
4. 系统会显示一个子任务，供您修改访问权限。在**主账号**字段中输入用户或群组邮箱。
       如果您是组织中的用户，则只能添加同一组织中的用户。

   ![用于修改 IAP 的子任务](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-07-edit-iap.png?hl=zh-cn)
5. 将访问权限级别字段留空。
6. 点击**保存**。
7. 子任务关闭后，在 Cloud Run 页面中再次点击**保存**。

   ![在 Cloud Run 界面中再次保存](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-08-edit-iap-cloudrun-save.png?hl=zh-cn)

   > 必须执行第二次点击**保存**的步骤，更改才能生效。政策修改也可能需要几分钟才能生效。

### 关闭公开访问权限

当您不需要公开访问 Web 应用时，可以在 Cloud Run 中将其关闭。打开**管理 Web 应用**对话框，然后点击**访问权限控制**列中的 edit 铅笔图标。Cloud Run 安全页面将在新标签页中打开。

您还可以通过点击**安全设置**链接，从 Web 应用导航到安全页面。

在 Web 应用对应的 Cloud Run 服务的“安全”页面中，勾选**使用 Cloud IAM 对传入请求进行身份验证**，然后选择**需要进行身份验证**。点击**保存**。

这将导致您的 Web 应用无法再通过该网址访问。如果您尝试访问该页面，则会看到**错误：禁止**页面。

### 重新开启公开访问权限

如果您想恢复公开访问权限，请清除**使用 Cloud IAM 对传入请求进行身份验证**复选框，然后保存。如果您选择**允许未通过身份验证的调用**，则当您的项目位于组织中时，该选项将不起作用。
 如需了解详情，请参阅 [Cloud Run 中的身份验证](https://docs.cloud.google.com/run/docs/authenticating/overview?hl=zh-cn)。

### 设置本地访问权限以进行开发

公开预览版尚不支持访问权限控制。因此，一旦您关闭公开访问权限，访问该 Web 应用的唯一方法就是设置本地代理。您可以通过 gcloud 命令执行此操作。首先，点击 Google Cloud 控制台右上角的 terminal 终端图标按钮，打开 Cloud Shell。

 系统会要求您为 Cloud Shell 授权。点击**授权**继续。

完成后，打开**管理 Web 应用**对话框，然后点击行末的 more_vert 更多图标按钮，查看更多操作。点击**通过 Cloud Shell 设置本地访问权限**。

![从“管理 Web 应用”对话框中获取设置本地访问权限的命令](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-05-cloud-shell-command.png?hl=zh-cn)

系统会将一条命令添加到您的 Cloud Shell 中。按 Enter 键，然后等待其完成打印。点击以 `Click on the link to preview` 开头的行中的链接。您将能够查看自己的申请。此链接仅在您运行 gcloud 命令时有效。

![Cloud Shell 中的本地访问链接](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-06-local-access.png?hl=zh-cn)

## 常见问题

#### 身份验证错误：没有密钥

如果您看到以下错误，则表示没有将密钥附加到网址。按照[说明](../index.md#open-web-app)从 Agent Studio 打开 Web 应用，或从**管理应用**对话框中复制密钥，并以 `?key=SECRET_KEY` 格式将其附加到网址。

![无密钥错误](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-01-no-secret-key.png?hl=zh-cn)

#### 身份验证错误：密钥无效

以下错误表示附加到网址的密钥无效。
 每个提示的密钥都是唯一的。如果您有来自其他提示的密钥，该密钥将无法使用。按照[说明](../index.md#open-web-app)正确打开 Web 应用。

![密钥无效错误](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-02-invalid-key.png?hl=zh-cn)

#### 400 参数无效：输入为空

如果提示变量中有输入内容，但对话为空，则会发生以下错误；系统会显示 400 出错提示。您可以通过输入任何非空内容并重新提交来解决此问题。

![内容为空时出错](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-03-invalid-input.png?hl=zh-cn)

#### 400 参数无效：不支持 mimeType

如果您选择模型不支持的文件类型，则会返回 400 错误。这是正常现象，您必须使用模型支持的其他类型的文件。请参阅[每个模型的多模态支持文档](../models/google-models.md)。

![针对不受支持的 MIME 类型的错误](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-03-invalid-input.png?hl=zh-cn)

## 后续步骤

        概览

### [构建概览](../build.md)

了解如何在 Google Agent Platform 中构建代理。

        指南

### [Agent Studio 功能](agent-studio-capabilities.md)

了解 Agent Studio 的功能。

        快速入门

### [Agent Studio 快速入门：向 Gemini 发送文本提示词](quickstart.md)

了解如何使用 Agent Studio 向 Gemini 发送文本提示词。
