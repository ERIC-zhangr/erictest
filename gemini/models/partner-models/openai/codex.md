---
title: "将 OpenAI Codex 连接到 Google Cloud"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex?hl=zh-cn
---

> **非公开预览版**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

您可以配置 OpenAI Codex CLI 和 Codex 桌面应用，以通过 Agent Platform 上的 Google Cloud 项目路由模型请求。

Codex 在您的开发工作站上本地运行，同时通过Google Cloud Identity and Access Management (IAM) 进行身份验证，并使用您获批的 Marketplace 配额。

## 准备工作

如需将 OpenAI Codex 与 Gemini Enterprise Agent Platform 搭配使用，您必须完成以下步骤。必须在 Google Cloud 项目中启用 Gemini Enterprise Agent Platform API (`aiplatform.googleapis.com`)。

1. 完成 [OpenAI GPT 模型](../openai.md#preview-access)中的初始配置步骤，包括通过 Google Cloud Marketplace 购买产品并在 Model Garden 中启用模型。
2. 如果贵组织的政策限制了模型访问权限，请[在该政策中允许使用该模型](../../control-model-access.md)。
3. 安装 Google Cloud CLI 并配置应用默认凭证 (ADC)：

   ```bash
   gcloud auth application-default login
   ```
4. 在工作站上安装 OpenAI Codex CLI 或 Codex 桌面应用。

### 所需的角色

如需获得将 Codex 连接到 OpenAI 合作伙伴模型所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 交互式设置

您可以使用内置登录流程以交互方式配置 Codex。

### Codex CLI

1. 在终端中启动 `codex`：

   ```bash
   codex
   ```
2. 选择**以其他方式登录**，然后选择**使用 Google Cloud**（在 CLI 中显示为**使用 Google Cloud Vertex AI**）。
3. 输入您的 Google Cloud 项目 ID。
4. 输入位置，或按 Enter 键接受 `global`。
5. 按 Enter 键以使用计算机上的应用默认凭据，或输入服务账号凭证 JSON 文件的绝对路径。

### Codex 桌面应用

1. 打开 Codex 桌面应用。
2. 选择**以其他方式登录**，然后选择**使用 Google Cloud**。
3. 输入您的 Google Cloud 项目 ID。
4. 输入位置，或留空以接受 `global`。
5. 将凭证路径留空以使用应用默认凭据，或选择服务账号密钥 JSON 文件。
6. 选择**继续**，然后验证连接。

## 手动配置 Codex

如需在不使用交互式提示的情况下配置 Codex，请将提供方设置添加到 `~/.codex/config.toml`。将顶级 `model_provider` 设置放在任何表头之前：

```toml
model_provider = "gcp"

[model_providers.gcp]
project_id = "PROJECT_ID"
location = "global"
```

替换以下内容：

- `<var>PROJECT_ID</var>`：您的 Google Cloud 项目 ID（例如 `my-project-123`）。

如果您使用的是服务账号密钥文件，而不是应用默认凭证，请指定 `credential_file`：

```toml
credential_file = "CREDENTIAL_FILE_PATH"
```

替换以下内容：

- `<var>CREDENTIAL_FILE_PATH</var>`：下载的服务账号密钥 JSON 文件的绝对路径（例如 `/Users/myuser/.config/gcloud/sa-key.json`）。

> **注意：**如果服务账号密钥泄露，可能会带来安全风险。请尽可能使用应用默认凭据或短期令牌，而不是将服务账号密钥存储在本地工作站上。如需了解详情，请参阅[管理服务账号的最佳实践](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys?hl=zh-cn)。

### 环境变量

您还可以在 Codex 宿主机上使用环境变量来配置或替换设置：

- `GOOGLE_CLOUD_PROJECT`：设置您的 Google Cloud 项目 ID，以便您从 `config.toml` 中省略 `project_id`。
- `GOOGLE_CLOUD_LOCATION`：替换端点位置（默认为 `global`）。

## 选择模型并验证访问权限

设置完成后，验证您的连接和模型访问权限：

1. 使用 `codex` 启动新会话，或在 Codex Desktop 中创建新任务。
2. 在 CLI 中运行 `/model`，或在 Codex 桌面版中打开模型选择器。
3. 为工作负载选择已启用的模型：

  - `gpt-6.1-sol`：用于编码和智能体工作流的旗舰合作伙伴模型。
  - `gpt-6-luna`：低延迟合作伙伴模型，可提供快速互动辅助。
  - `gpt-6-astra`：功能最强大的合作伙伴模型，适用于复杂的多步推理。
  - `gpt-6.1-terra`：适用于高吞吐量自动化流程的平衡合作伙伴模式。

4. 发送测试提示（例如“列出当前目录中的文件”），以确认身份验证和请求处理成功。

## Codex 中的功能支持

连接到 Agent Platform 后，Codex 会使用 OpenAI Responses API。下表列出了支持和不支持的功能：

| 功能 | 支持情况 | 说明 |
| --- | --- | --- |
| 本地 shell 和 bash 执行 | 支持 | Codex 会在开发机器上，在获批的终端边界内，在本地运行 shell 命令。 |
| 文件编辑和修补 | 支持 | Codex 会在您的工作站上本地读取和修改文件。 |
| 本地模型上下文协议 (MCP) | 支持 | 在 `~/.codex/config.toml` 中配置的本地 MCP 服务器会在您的工作站上运行。 |
| 客户端函数调用 | 支持 | 模型工具请求由 Codex 客户端在本地进行评估和执行。 |
| 托管式网页搜索和文件搜索 | 不支持 | 在非公开预览版期间，Agent Platform 端点上不提供托管式 OpenAI 搜索工具。 |
| 托管式代码解释器 | 不支持 | 无法使用由 OpenAI 托管的远程云沙盒。代码执行功能使用本地工具在本地运行。 |

## 后续步骤

- 探索 [Responses API](responses.md) 中的程序化 SDK 集成。
- 在 [OpenAI GPT 模型](../openai.md)中查看模型功能和规范。
- 了解[滥用行为监控](../../abuse-monitoring.md)和[零数据保留](../../../resources/zero-data-retention.md)。
