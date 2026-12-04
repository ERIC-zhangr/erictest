---
title: "从 Google AI Studio 迁移到 Gemini Enterprise Agent Platform"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai?hl=zh-cn
---

随着 [Gemini API](https://ai.google.dev/gemini-api/docs?hl=zh-cn) 应用的成熟，您可能会发现自己需要一个更广泛的平台来构建和部署端到端生成式 AI 应用和解决方案。Gemini Enterprise Agent Platform 提供了一个全面的工具生态系统，使开发者能够充分利用生成式 AI 的强大力量（从应用开发的初始阶段到应用部署、App Hosting 以及大规模管理复杂的数据）。

借助 Gemini Enterprise Agent Platform，您可以访问一套机器学习运维 (MLOps) 工具，以便简化 AI 模型的使用、部署和监控，从而提高效率和可靠性。此外，与数据库、开发运维 (DevOps) 工具、日志记录、监控和 IAM 的集成可提供一种全面的方法来管理整个生成式 AI 生命周期。

## 单独使用 Gemini API 与使用 Gemini Enterprise Agent Platform 的区别

下表总结了 Gemini API 与 Gemini Enterprise Agent Platform 之间的主要区别，可帮助您确定适合您的应用场景的选项：

| **功能** | **Gemini API** | **Gemini Enterprise Agent Platform** |
| --- | --- | --- |
| 端点名称 | `generativelanguage.googleapis.com` | `aiplatform.googleapis.com` |
| 注册 | Google 账号 | Google Cloud 账号（具有条款协议和结算） |
| 身份验证 | API 密钥或 [OAuth](https://ai.google.dev/gemini-api/docs/oauth?hl=zh-cn)（如果已连接到 Google Cloud 项目） | Google Cloud 服务账号 |
| 界面平台 | Google AI Studio | Gemini Enterprise Agent Platform 上的 Agent Studio |
| API 和 SDK | 服务器和移动/Web 客户端 SDK - 服务器：Python、JavaScript/TypeScript、Go、Java、C#、ABAP - 移动/Web 客户端（通过 [Firebase AI Logic](https://firebase.google.com/docs/ai-logic?hl=zh-cn)）：Android (Kotlin/Java)、Swift、Web、Flutter 和 Unity | 服务器和移动/Web 客户端 SDK - 服务器：Python、JavaScript/TypeScript、Go、Java、C#、ABAP - 移动/Web 客户端（通过 [Firebase AI Logic](https://firebase.google.com/docs/ai-logic?hl=zh-cn)）：Android (Kotlin/Java)、Swift、Web、Flutter 和 Unity |
| 配额（每分钟请求数） | 因模型和定价方案而异（请参阅[详细信息](https://ai.google.dev/pricing?hl=zh-cn)） | 因模型和区域而异（请参阅[详细信息](../quotas.md)） |
| 商业条款 | 标准服务条款。不计入 Google Cloud 承诺。所有客户支付的价格都相同。 | 企业级数据处理、安全和隐私条款。计入 Google Cloud 承诺。可为大容量工作负载提供自定义合同和折扣（请与销售团队联系）。 |
| 企业支持服务和服务等级协议 | 不提供企业级支持或服务等级协议 (SLA)。 | 全天候企业级支持和服务可用性服务等级协议 (SLA)。 |
| 合规性和治理 | 无合规认证（例如 HIPAA、SOC2）。受监管的客户应改用 Gemini Enterprise Agent Platform。 | 支持遵守 HIPAA 和 SOC2 等认证。提供数据驻留、客户管理的加密密钥和 Access Transparency。 |
| 安全 | API 密钥身份验证。 | 使用 IAM（服务账号、OAuth）进行身份验证，以提高安全性。通过虚拟私有云增强安全性。 |
| 基础设施 | 全球端点。 | 全球端点和区域端点。 |
| 专属算力 | 无权访问专用容量。 | 可使用预配吞吐量，获得专用容量。 |
| 模型访问权限 | Google 模型的使用权限。 | 在 Model Garden 中访问各种 Google 模型和第三方模型。 |
| Google 模型改进 | - **免费层级**：您的提示和回答可能会用于改进 Google 产品。 - **付费层级**：您的提示、回答和数据绝不会用于改进 Google 产品。 | 您的提示、回答和数据绝不会用于改进 Google 产品。 |
| 高级功能 | 标准功能集。 | 全面支持模型调优等功能，以及更多种类的嵌入模型。 |
| MLOps | 否 | Gemini Enterprise Agent Platform 上的完整 MLOps（示例：模型评估、Gemini Enterprise Agent Platform Model Monitoring、Model Registry） |

## 启用 API

如需使用 Gemini Enterprise Agent Platform，您必须在Google Cloud 项目中启用 Gemini Enterprise Agent Platform API：

[启用 Gemini Enterprise Agent Platform API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com?hl=zh-cn)

此外，如需使用 Gemini Enterprise Agent Platform 上的 Agent Runtime 或 Gemini Enterprise Agent Platform 上的 Agent Studio 等功能构建和部署智能体，您可能需要启用以下 API：

- [Cloud Storage API](https://console.cloud.google.com/apis/library/storage.googleapis.com?hl=zh-cn)
- [Cloud Logging API](https://console.cloud.google.com/apis/library/logging.googleapis.com?hl=zh-cn)
- [Cloud Monitoring API](https://console.cloud.google.com/apis/library/monitoring.googleapis.com?hl=zh-cn)
- [Cloud Trace API](https://console.cloud.google.com/apis/library/cloudtrace.googleapis.com?hl=zh-cn)
- [Cloud Resource Manager API](https://console.cloud.google.com/apis/library/cloudresourcemanager.googleapis.com?hl=zh-cn)
- [Artifact Registry API](https://console.cloud.google.com/apis/library/artifactregistry.googleapis.com?hl=zh-cn)

其他功能（例如 Agent Gateway 或与其他 Google 服务 [如 Google Workspace] 的集成）可能需要启用额外的 API。如需启用其他 API，请访问 Google Cloud 控制台中的 [API 库](https://console.cloud.google.com/apis/library?hl=zh-cn)。

## 迁移步骤

以下部分介绍了将 Gemini API 代码迁移到 Gemini Enterprise Agent Platform 所需的步骤。这些步骤假定您已将来自 Google AI Studio 的提示数据保存在 Google 云端硬盘中。

迁移到 Gemini Enterprise Agent Platform 时：

- 您可以使用现有的 Google Cloud 项目（即用于生成 Gemini API 密钥的项目），也可以创建新的[Google Cloud 项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn)。
- Gemini API 和 Gemini Enterprise Agent Platform 支持的区域可能会有所不同。请参阅[Google Cloud上的生成式 AI 支持的区域](../../resources/locations.md)列表。
- 您在 Google AI Studio 中创建的任何模型都需要在 Gemini Enterprise Agent Platform 中重新训练。

### 1. 将提示迁移到 Agent Studio

您的 Google AI Studio 提示数据保存在云端硬盘文件夹中。本部分介绍了如何将提示迁移到 Agent Studio。

1. 打开[云端硬盘](https://drive.google.com?hl=zh-cn)。
2. 转到存储提示的 **AI_Studio** 文件夹。

   ![云端硬盘中提示的位置](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/migrate/images/ai-studio-drive.png?hl=zh-cn)
3. 将提示从云端硬盘下载到一个本地目录中。

   > **注意**：从云端硬盘下载的提示采用文本 (`txt`) 格式。在将其上传到 Agent Studio 之前，请将文件扩展名从 `.txt` 更改为 `.json`，以将其转换为 JSON 文件。
4. 在 Google Cloud 控制台中打开 [Agent Studio](https://console.cloud.google.com/agent-platform/generative?hl=zh-cn)。
5. 在 **Gemini Enterprise Agent Platform** 菜单中，依次点击**最近 > 查看全部**，打开**提示管理**菜单。
6. 点击 download **导入提示**。
7. 点击**提示文件**字段旁边的**浏览**，然后从本地目录中选择提示。

   如需批量上传提示，您必须手动将这些提示组合到单个 JSON 文件中。
8. 点击**上传**。

### 2. 将训练数据上传到 Agent Studio

如需将训练数据迁移到 Gemini Enterprise Agent Platform，您需要将数据上传到 Cloud Storage 存储桶。如需了解详情，请参阅[调优简介](../tuning.md)

### 3. 删除未使用的 API 密钥

如果您不再需要使用 Gemini API 密钥，请遵循安全性最佳实践并将其删除。

如需删除 API 密钥，请执行以下操作：

1. 打开 [Google Cloud API 凭证](https://console.cloud.google.com/apis/credentials?hl=zh-cn)页面。
2. 找到您要删除的 API 密钥，然后点击**操作**图标。
3. 选择**删除 API 密钥**。
4. 在**删除凭据**模态框中，选择**删除**。

   删除 API 密钥的操作需要几分钟时间才能生效。生效后，任何使用已删除的 API 密钥的流量都将遭到拒绝。

> **重要提示：**如果您删除了仍在生产环境中使用的密钥并需要恢复该密钥，请参阅 [`gcloud beta services api-keys undelete`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/api-keys/undelete?hl=zh-cn)。

## 后续步骤

- 尝试学习使用 [Agent Studio](../../agent-studio/quickstart.md) 的快速入门教程
- [连接到知识 MCP 服务器](../connect-to-the-knowledge-mcp-server.md)。
