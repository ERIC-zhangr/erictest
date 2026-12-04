---
title: "在 Agent Studio 中设计智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents?hl=zh-cn
---

> **预览**
>
>
>
>
> Agent Studio 中的设计代理功能受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>  正式发布前功能“按原样”提供，可能只能获得有限的支持。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 与其他条款的关系。Agent Studio 中的设计智能体功能可帮助客户设计《服务专用条款》中定义的“AI 智能体”，因此适用“智能体 AI 服务”《服务专用条款》。在 Agent Studio 中将 Google 搜索用作工具时，服务专用条款中标题为“依托 Google 搜索进行接地”的部分也适用，但“智能体 AI 服务”部分第 (iv) 款中首次提及的“Gemini Enterprise 或 Agentspace”替换为“Gemini Enterprise Agent Platform”。在使用 Agent Studio 中的任何其他工具之前，请务必查看其条款，并验证您的智能体是否适合在 Agent Runtime 中部署。

本页面简要介绍了如何在Google Cloud 控制台中使用 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/agent-designer/?hl=zh-cn)。

Agent Studio 是 Google Cloud 控制台中的一款低代码视觉设计器，可简化智能体开发。您可以直观地规划 Agentic Workflows、实时测试回答，并在部署或转换为代码之前尝试不同的配置。

本文档简要介绍了 Agent Studio，并说明了如何设置环境、创建和测试智能体，以及如何将智能体直接部署到生产运行时。

## 设置环境

在使用 Agent Studio 之前，请先[设置Google Cloud](../build/runtime/setup.md#project)。

### 获取所需的角色

如需获得使用 Agent Studio 所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建代理

> **注意：**所创建智能体的所有配置文件都存储在 `us-west1` 区域中。
>   如果贵组织的政策禁止您使用此区域，您可能无法创建智能体。
>   如需了解详情，请参阅[限制资源位置](https://docs.cloud.google.com/organization-policy/restrict-locations?hl=zh-cn)。

您可以在 Agent Studio 中使用提示或流程构建器创建代理。

> **注意：**在测试智能体的功能时，系统会按照所选模型的费率向您收取 token 使用费。如需了解详情，请参阅[模型价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)页面。费用估算使用相同的定价。

### 使用提示创建智能体

如需使用提示创建代理，请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往**代理**页面。

   [前往“代理”](https://console.cloud.google.com/agent-platform/studio/agent-designer?hl=zh-cn)
2. 点击**创建代理**，打开 Agent Studio 画布，创建新代理。
3. 在对话框中，输入描述代理用途和预期行为的提示。
4. 点击 send。
5. 根据您的提示，系统会执行以下操作之一：

  - **成功**：流程构建器会立即更新，显示智能体的实时预览，并且对话会提供所做修改的摘要。系统会自动保存所有更改。
  - **需要澄清**：如果您的提示不明确，助理会在对话中提出澄清问题，以便更好地了解您要构建的内容。
  - **错误：**如果助理无法应用您的提示，系统会显示一条出错提示，提示您重新表述请求。

6. 您可以继续使用提示或[流程构建器](../index.md#create-agent-flow-builder)来更新代理。
7. 如需保存代理，请点击画布标题中的**保存**，然后按照提示操作。如需了解详情，请参阅[保存代理](../index.md#save-agent)。
8. 如需在构建智能体时测试其功能和回答，请点击**预览**标签页，然后与智能体对话。

#### 限制

使用提示创建代理时，存在以下限制：

| 能力 | 限制 |
| --- | --- |
| 知识 | 无法向智能体添加知识。您可以使用 flow builder 界面向代理添加知识。 |

### 使用流程构建器创建代理

请按照以下步骤使用流程构建器设计和测试代理：

1. 在 Google Cloud 控制台中，前往**代理**页面。

   [前往“代理”](https://console.cloud.google.com/agent-platform/studio/agent-designer?hl=zh-cn)
2. 点击**创建代理**，打开 Agent Studio 画布，以创建新代理。
3. 在 Agent Studio 画布中设计并保存智能体。您可以创建一个主智能体并添加子智能体。主智能体始终是*本地智能体*。子智能体可以是*本地智能体*，也可以是 *Agent Registry 智能体*：

   在设计时，您可以在以下**流程**和**预览**标签页之间切换：

   ### 流量

   通过直观地呈现智能体的工作流和控制逻辑，创建主智能体和子智能体。

   1. 点击某个代理，打开该代理的**详细信息**面板。您也可以点击**添加子智能体** (+) 来添加子智能体。
   2. 在**详细信息**面板中配置主智能体和子智能体：

      **对于主智能体和本地子智能体：**

      **对于子智能体（本地或来自 Agent Registry）：**

     1. **名称：**添加一个名称，以便识别代理。
     2. **说明：**对智能体用途的简要总结。
     3. **指令：**添加指令来引导智能体。
     4. **模型：**选择要为代理提供支持的模型。
     5. **工具**：点击**添加工具** (+)，添加可让智能体完成任务的工具。如需了解详情，请参阅[设置和添加工具](../index.md#set-up-tools)。

     1. **子智能体来源：**选择子智能体的来源：

        选择已注册的代理后，其名称和说明会从注册表中导入，并在画布上变为只读。父智能体会根据此子智能体的智能体卡片将任务路由给它。

        如需运行或部署父智能体，父智能体的身份必须拥有发现和调用 A2A 子智能体的权限。权限对话框会自动处理此操作。如果您需要手动管理权限，请参阅[为智能体到智能体 (A2A) 委托授予访问权限](../scale/runtime/agent-identity.md#a2a-delegation)。

       - **本地：**直接在画布上编写子智能体的指令、模型和工具。
       - **Agent Registry：**从 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中选择一个已注册的智能体作为远程子智能体。此选项仅在您保存代理后可用。如需了解详情，请参阅[保存代理](../index.md#save-agent)。

   3. 如需保存代理，请点击画布标题中的**保存**，然后按照提示操作。如需了解详情，请参阅[保存代理](../index.md#save-agent)。

   ### 预览

   在预览窗格中与您的代理 Chat，以测试其功能和回答。

   - 如需预览已保存的代理，Agent Studio 会验证代理的身份权限。如果缺少所需角色，系统会显示通知。点击**管理**以打开[权限对话框](../index.md#permissions-dialog-behavior)并[管理智能体身份权限](../index.md#grant-permissions)。
   - 您可以检查每次智能体运行中的事件，以调试智能体的行为。如需了解详情，请参阅[检查代理事件](../index.md#inspect-agent-events)。

  - **本地智能体：**其指令、模型和工具直接在 Agent Studio 画布中编写和配置的智能体。
  - **Agent Registry 智能体：**在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中注册并发布的智能体。您可以在主智能体的流程中将这些智能体用作远程子智能体。

4. 点击**获取代码**，查看您的代理代码。如果您想在其他地方继续开发智能体，可以复制该代码并将其粘贴到您选择的代码编辑器中。

   如果您的智能体使用 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中的远程子智能体，则生成的 Python 代码会包含对 `AgentRegistry.get_remote_a2a_agent` 的调用，以便在运行时动态解析子智能体。

智能体构建完成后，您可以直接从 Agent Studio 进行部署。
如需了解详情，请参阅[从 Agent Studio 部署代理](../index.md#deploy-agent)。

### 在 Studio 提示中使用“智能体模式”切换开关创建智能体

您可以直接从 Agent Studio 欢迎提示开始构建智能体，只需切换到**智能体**模式即可。启用后，直接提交提示会在代理设计工具画布中启动代理构建器。

请按照以下步骤，通过 Studio 提示构建代理：

1. 在 Google Cloud 控制台中，前往 **Agent Studio**。
2. 在欢迎工作区的主提示输入区域中，找到模式切换开关。
3. 将切换开关切换到**智能体**模式。
4. 输入提示，描述您要设计的代理的用途、工作流和行为。
5. 点击 send。

Agent Studio 会直接在智能体设计器画布中启动智能体构建器工作，并根据您的提示预先填充智能体流程和配置。然后，您可以继续修改指令、选择模型以及添加工具或子智能体。

## 检查代理事件

检查事件有助于您调试智能体的行为，以及排查和跟踪智能体的推理过程和模型请求。

您可以通过在 Agent Studio 的**预览**标签页中检查智能体事件来调试智能体执行。此操作可让您诊断智能体在运行期间生成的各个事件中的问题。

如需检查代理事件，请按以下步骤操作：

1. 在 Agent Studio 画布中打开代理，然后打开**预览**标签页。
2. 在预览窗格中与智能体开始对话，即可启动运行。
3. 选择对话中的活动即可打开其详细信息。可用的详细信息取决于事件，可能包括以下内容：

  - **作者：**生成事件的智能体或子智能体。使用作者来识别哪个子智能体在多智能体工作流中执行了某个步骤。
  - **请求和响应：**发送到模型的载荷和返回的响应。
  - **工具调用：**在智能体执行期间传递给工具的参数。
  - **元数据：**其他诊断信息，例如模型名称、词元用量和时间戳。

如果代理在预览期间返回错误，该错误会显示在**预览**标签页中，以便您诊断问题。

## 保存智能体

您必须先保存智能体，然后才能预览、部署或上传知识文件，因为未保存的智能体还没有身份。此要求也适用于[智能体注册库](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn)子智能体。

此外，您还必须先保存智能体，然后才能添加在 Agent Registry 中发布为节点级工具的 MCP 服务器。

如需首次保存代理，请执行以下操作：

1. 在 Agent Studio 画布中，点击**保存**。
2. 在**保存代理**对话框中，输入**代理名称**。
3. 点击**保存**。

首次保存后，Agent Studio 会自动保存您所做的任何进一步更改。如果您在保存新智能体之前尝试离开画布，Agent Studio 会提示您先保存。

## 更新智能体

请按照以下步骤更新代理：

1. 在 Google Cloud 控制台中，前往**代理**页面。

   [前往“代理”](https://console.cloud.google.com/agent-platform/studio/agent-designer?hl=zh-cn)
2. 在要更新的代理上，点击 more_vert，然后点击**修改**。
3. 使用提示或流程构建器更新智能体。

Agent Studio 会自动保存您所做的更改。

## 在 Agent Studio 中设置和添加工具

您可以为智能体配置以下工具：

- **Google 搜索：**让智能体能够使用 Google 搜索执行网页搜索。
  默认处于开启状态。
- **网址上下文：**让模型能够分析发送给智能体的提示中的网址。
  默认处于开启状态。
- **来自 Agent Registry 的 MCP 服务器：**将 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中发布的 MCP 服务器作为节点级工具附加。只有在保存代理后，此选项才可用。如需了解详情，请参阅[保存代理](../index.md#save-agent)。

  > **注意：**我们已弃用直接连接到 MCP 服务器的方式，改为使用 Agent Registry MCP 服务器。如需了解详情，请参阅[迁移旧版工具](../index.md#migrate-legacy-tools)。

  您的智能体可以使用已连接的 MCP 服务器中的所有工具。

  1. 点击 **Agent Registry 中的 MCP 服务器**旁边的**添加** (+)。
  2. **位置：**选择要过滤已注册工具的区域。
  3. **MCP 服务器：**从列表中选择已注册的 Google MCP 服务器。
  4. **Auth 配置**：选择**无**，以使用通过 IAM 绑定解析的标准服务访问权限。
  5. 点击 **Add**（添加）。
  6. 如果您是首次保存代理，请点击画布标题中的**保存**。后续更改会自动保存。

## 迁移旧版工具

为了通过 Agent Registry 强制执行安全措施并标准化工具管理，Agent Studio 弃用了与 Vertex AI Search 数据存储区的直接集成以及直接 Model Context Protocol (MCP) 服务器。

对于现有代理，这些已弃用的工具处于只读状态。为保持完整功能，请迁移到 Agent Registry 中的 MCP 服务器。

### 从旧版 Vertex AI Search 数据存储区迁移

如果您的智能体使用的是已弃用的 Agent Platform Search 数据存储区工具，请迁移到 Agent Registry 中提供的 Agent Search MCP 服务器。此工具在 Agent Registry 中显示为 `discoveryengine.googleapis.com`。

连接 Agent Search MCP 服务器时，您必须在智能体的指令中定义目标服务配置。此外，代理身份需要访问权限。

如需迁移，请按以下步骤操作：

1. 在 Agent Studio 画布中打开代理。
2. 在**工具**面板中找到 Vertex AI Search 数据存储区工具。
3. 记下该工具的设置，例如项目 ID、位置和数据存储区 ID。
4. [创建新代理](../index.md#use-agent-studio)并[保存](../index.md#save-agent)。
5. 向代理身份授予 Discovery Engine Viewer (`roles/discoveryengine.viewer`) 角色。我们建议直接在目标数据存储区或搜索应用上授予此角色。不过，出于问题排查目的，您可以在项目上授予该角色。如需查找代理的身份主账号并授予角色，请参阅[手动管理角色](../index.md#manual-permissions)。智能体还需要 MCP Tool User 角色 (`roles/mcp.toolUser`)，该角色由[权限对话框](../index.md#permissions-dialog-behavior)自动授予。
6. 在**工具**面板中，点击**来自 Agent Registry 的 MCP 服务器**旁边的**添加** (+)。
7. 指定下列内容：

  1. **位置：**选择工具注册所在的区域。
  2. **MCP 服务器：**从已注册的 MCP 服务器列表中选择 **Agent Search** 或 `discoveryengine.googleapis.com`。
  3. **身份验证配置：**选择**无**。访问权限通过标准 IAM 绑定进行解析。
  4. 点击 **Add**（添加）。

8. 在新智能体的指令中，使用您在第 3 步中记下的值指定目标服务配置。例如：

   ```
   Use the search tool to answer questions about YOUR_TOPIC.
   When using the search tool, use this servingConfig:
   projects/PROJECT_ID/locations/LOCATION/collections/default_collection/dataStores/DATA_STORE_ID/servingConfigs/default_search
   ```

   对于搜索应用，请将 `dataStores/DATA_STORE_ID` 替换为 `engines/APP_ID`。如需了解支持的格式和参数，请参阅 [MCP 工具参考文档：discoveryengine.googleapis.com](https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/mcp/search?hl=zh-cn)。

### 从旧版直接 MCP 服务器迁移

如果您的智能体使用端点网址直接连接到 MCP 服务器，则必须先在 Agent Registry 中注册 MCP 服务器目录。

如需迁移工具，请按以下步骤操作：

1. 确保您的 MCP 服务器已在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中注册。
2. 在 Agent Studio 中更新智能体：

  1. 在 Agent Studio 画布中打开代理。
  2. 找到并移除旧版直接 MCP 服务器连接。
  3. 点击 **Agent Registry 中的 MCP 服务器**旁边的**添加** (+)。
  4. 从列表中选择已注册的 MCP 服务器。
  5. 点击 **Add**（添加）。
  6. 如果您是首次保存代理，请点击画布标题中的**保存**。后续更改会自动保存。

## 让智能体以知识文件为依据

上传静态参考文档，以便在 Agent Studio 中为智能体的回答提供依据：

1. 在画布上选择要附加参考文件的父智能体节点。请注意，您无法将知识文件附加到子智能体。
2. 在节点的**详细信息**面板中，找到**知识**部分。**知识**部分仅在您首次保存智能体后才会显示。如需了解详情，请参阅[保存代理](../index.md#save-agent)。
3. 点击文件上传组件，然后浏览并选择参考文件。
   每个智能体最多可附加 10 个文件。文件大小不得超过 2 兆字节 (2 MB)。上传画布支持以下文件类型：

  - PDF
  - 纯文本

4. 如果您是首次保存智能体，请点击画布标题中的**保存**，将文件存储在专用 Cloud Storage 存储桶中，路径前缀与父智能体的 `AGENT_ID` 匹配。后续更改会自动保存。

   > **注意：**上传的知识文件存储在 Google Cloud 项目的 Cloud Storage 存储桶中。任何有权访问该项目或该存储桶的人都可以查看这些文件。请勿上传包含您不想与有权访问项目的所有主账号共享的信息的文件。

   权限对话框会向存储桶上的代理身份授予 Storage Object Viewer 角色 (`roles/storage.objectViewer`)。
5. 前往**预览**标签页，提交测试查询，验证智能体是否使用文件内容作为回答依据，而不会产生幻觉。
6. 可选：您可以点击**获取代码**，复制生成的 Python 代码 (`agent.py`) 并检查接地文件配置。您可以跳过此步骤。

## 管理代理身份权限

Agent Studio 中的每个智能体都有一个唯一身份，该身份充当 IAM 主账号，用于访问其他 Google Cloud 资源。

主账号格式为：

```
principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID
```

替换以下内容：

- `ORGANIZATION_ID`：贵组织的数字 ID。
- `PROJECT_NUMBER`：您的Google Cloud 项目的项目编号。
- `LOCATION`：智能体的部署区域。
- `REASONING_ENGINE_ID`：推理引擎的资源 ID。

如需详细了解智能体身份，请参阅[创建具有智能体身份的智能体](../scale/runtime/agent-identity.md)和[智能体身份概览](../govern/agent-identity-overview.md)。

### 权限对话框行为

当您点击**部署**或打开已保存智能体的**预览**标签页时，Agent Studio 会自动检查智能体的身份是否具有成功运行所需的一组 IAM 角色。如果权限设置错误，某些缺失的权限可能会导致您的智能体运行失败。为智能体身份授予这些权限，有助于确保其按预期正常运行。

如果系统检测到任何权限问题，权限对话框会显示出错提示。

- **缺少角色：**如果缺少所需角色，系统会显示一个对话框，其中列出了详细的角色。在对话框中点击**全部授予**，即可通过单次操作自动向代理的身份授予所有必要的角色。如需在不授予角色的情况下预览或部署代理，请点击**仍然继续**。
- **已授予所有角色：**如果已授予所有必需的角色，则不会显示权限对话框。
- **未保存的智能体：**未保存的智能体还没有身份。在您保存代理之前，系统不会显示权限对话框，并且**预览**标签页和**部署**选项处于停用状态。

#### 所需的角色

权限对话框会自动授予以下角色：

- `roles/storage.objectViewer`：如果代理使用上传的文件，则此选项为必填。必须针对代理文件所在的特定 Cloud Storage 存储桶（例如 `{projectNumber}_{location}_agent_studio_files`）授予此角色。
- `roles/mcp.toolUser`：如果智能体使用 Agent Registry MCP 工具，则此字段为必填。
- `roles/agentregistry.viewer`：如果智能体使用 Agent Registry MCP 工具或子智能体，则此字段为必填项。
- `roles/iamconnectors.user`：如果 Agent Registry MCP 工具指定了 `authProviderName`，则此字段为必填字段。
- `roles/aiplatform.viewer`：如果智能体通过 Agent-to-Agent (A2A) 委托调用远程子智能体，则此字段为必填字段。

### 在 Google Cloud 控制台中手动管理角色

权限对话框会自动授予所需角色。不过，如果您希望手动管理角色或需要排查权限问题，请按以下步骤操作：

1. 复制智能体的唯一身份主账号。在 Agent Studio 画布标题中，点击代理名称旁边的下拉菜单，然后复制主账号字符串。

   主账号格式如以下示例所示：

   `principal://agents.global.org-ORG_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID`
2. 在 Google Cloud 控制台中，前往 **IAM**：

   [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
3. 在主账号列表中搜索代理身份主账号。您可以使用主体字符串末尾的特定 `REASONING_ENGINE_ID` 进行搜索。如需获取代理身份主账号，您可以选择以下任一选项：

  - 如果代理身份主账号已列出，请点击代理身份旁边的 edit **修改主账号**。
  - 如果未列出代理身份主账号，请点击**授予访问权限**，将其添加为新主账号。

4. 为您的配置添加或修改所需角色，例如 `roles/storage.objectViewer` 或 `roles/mcp.toolUser`。
5. 点击**保存**。

根据您的配置，您可能需要手动授予权限对话框不会自动处理的其他角色。例如，如果注册的 MCP 工具访问其他 Google Cloud 资源（例如从 BigQuery 查询数据），则必须手动向智能体的身份授予必要的角色，例如 BigQuery Data Viewer (`roles/bigquery.dataViewer`) 角色。

## 从 Agent Studio 部署智能体

创建并预览代理后，您可以将其部署到生产环境。请按照以下步骤从 Agent Studio 部署智能体：

1. 在**代理**列表页面中，点击要部署的代理。
     系统会显示所选代理的“代理详情”页面。
2. 点击**部署**，打开**部署到 Agent Runtime 实例**对话框。

   如果代理的身份缺少所需权限，系统会显示[权限对话框](../index.md#permissions-dialog-behavior)并自动处理此操作。如果您需要手动管理权限，请参阅[管理智能体身份权限](../index.md#grant-permissions)和[为智能体到智能体 (A2A) 委托授予访问权限](../scale/runtime/agent-identity.md#a2a-delegation)。
3. 在部署配置窗口中，配置以下选项：

  - **显示名称**和**说明**：修改显示名称，并根据需要为代理添加说明。
  - **作为 A2A 部署**：选中此复选框，将智能体部署为其他智能体可以重复使用的 Agent-to-Agent (A2A) 资产。对于独立应用，请勿选中该复选框，以便将智能体打包为标准 ADK 应用。

4. 从可用区域列表中选择一个部署区域，然后点击**确定**。
5. 点击**部署**。

部署会创建一个新的运行时实例，最多可能需要 5 分钟才能完成。成功后，Agent Studio 画布的**流程**标签页中会显示一条消息。您的代理现已在生产环境中可用，并且可以与外部应用安全集成。

## 查看已部署的智能体

如需查看已部署的智能体，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)
2. 使用**区域**列表按部署区域进行过滤。
3. 属于所选项目的已部署智能体会显示在列表中。
4. 点击指定代理的名称。系统会打开该代理的**指标**页面。
5. 选择**试用区**标签页，测试您的智能体。
6. 在对话窗格中输入测试查询，以验证代理是否成功运行。

如需详细了解代理的可用指标，请参阅[查看已部署代理的指标](../scale/runtime/monitoring.md#view-metrics)。
