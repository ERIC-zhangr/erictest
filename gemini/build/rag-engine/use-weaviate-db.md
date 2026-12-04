---
title: "将 Weaviate 数据库与 RAG 引擎搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db?hl=zh-cn
---

> **预览**
>
>
>
>
> 某些 RAG 功能是预览版，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

> 如需查看将 Gemini Enterprise Agent Platform 上的 RAG 引擎与 Weaviate 搭配使用的示例，请在以下任一环境中运行“RAG 引擎搭配 Weaviate”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Frag_engine_weaviate.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Frag_engine_weaviate.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb)

本页面介绍了如何将 RAG 引擎语料库连接到 [Weaviate](https://weaviate.io/) 数据库。

您也可以使用此笔记本 [RAG 引擎搭配 Weaviate](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb) 进行操作。

您可以将 Weaviate 数据库实例（一种开源数据库）与 RAG 引擎搭配使用，以进行索引并执行基于向量的相似度搜索。相似度搜索是一种查找与您要寻找的文本相似的文本片段的方法，需要使用[嵌入模型](use-embedding-models.md)。嵌入模型会为要比较的每个文本片段生成向量数据。相似度搜索用于检索语义上下文以进行[接地](../../models/grounding/overview.md)，以便可从 LLM 返回最准确的内容。

借助 RAG Engine，您可以继续使用您负责预配的全托管式向量数据库实例。RAG 引擎使用向量数据库进行存储、索引管理和搜索。

## 注意事项

在使用 Weaviate 数据库之前，请考虑以下步骤：

1. 您必须创建、配置和部署 Weaviate 数据库实例和集合。按照[创建 Weaviate 集合](../../index.md#create-collection)中的说明，根据您的架构设置集合。
2. 您必须提供 Weaviate API 密钥，以便 RAG 引擎可以与 Weaviate 数据库进行交互。RAG 引擎支持基于 API 密钥的 `AuthN` 和 `AuthZ`，可连接到 Weaviate 数据库并支持 HTTPS 连接。
3. RAG 引擎不会存储和管理您的 Weaviate API 密钥。您必须执行以下操作：

  1. 将密钥存储在 Google Cloud Secret Manager 中。
  2. 向项目的服务账号授予访问 Secret 的权限。
  3. 向 RAG 引擎提供对 Secret 资源名称的访问权限。
  4. 当您与 Weaviate 数据库进行交互时，RAG 引擎会使用您的服务账号访问您的 Secret 资源。

4. RAG 引擎语料库与 Weaviate 集合之间存在一对一的映射关系。RAG 文件存储在 Weaviate 数据库集合中。当调用 `CreateRagCorpus` API 或 `UpdateRagCorpus` API 时，RAG 语料库会关联到数据库集合。
5. 除了基于密集嵌入的语义搜索之外，RAG 引擎还支持通过 Weaviate 数据库进行[混合搜索](../../index.md#hybrid-search)。您还可以在混合搜索中调整密集向量和稀疏向量相似度之间的权重。

## 预配 Weaviate 数据库

在将 Weaviate 数据库与 RAG 引擎搭配使用之前，您必须执行以下操作：

1. 配置和部署 Weaviate 数据库实例。
2. 准备 HTTPS 端点。
3. 创建 Weaviate 集合。
4. 使用您的 API 密钥通过 `AuthN` 和 `AuthZ` 预配 Weaviate。
5. 预配 RAG 引擎服务账号。

### 配置和部署 Weaviate 数据库实例

您必须按照 [Weaviate 官方指南快速入门](https://weaviate.io/developers/weaviate/quickstart)进行操作。不过，您可以使用 [Google Cloud Marketplace 指南](https://weaviate.io/developers/weaviate/installation/gc-marketplace)（可选）。

您可以在任何位置设置 Weaviate 实例，只要 Weaviate 端点可供您在项目中进行配置和部署即可。您随后可以完全管理 Weaviate 数据库实例。

由于 Weaviate 数据库实例生命周期的任何阶段都不会涉及到 RAG 引擎，因此您需要负责向 RAG 引擎授予权限，以便其可以在您的 Weaviate 数据库中存储和搜索数据。此外，您还应负责确保 RAG 引擎可以使用数据库中的数据。例如，如果您更改数据，RAG 引擎不会对由于这些更改而导致的任何意外行为负责。

### 准备 HTTPS 端点

在 Weaviate 预配期间，请确保创建 HTTPS 端点。虽然支持 HTTP 连接，但我们倾向于让 RAG 引擎和 Weaviate 数据库流量使用 HTTPS 连接。

### 创建 Weaviate 集合

由于 RAG 引擎语料库与 Weaviate 集合之间存在一对一的映射关系，因此您必须先在 Weaviate 数据库中创建一个集合，然后才能将该集合与 RAG 引擎语料库相关联。当您调用 `CreateRagCorpus` API 或 `UpdateRagCorpus` API 时，系统会建立这种一次性关联。

在 Weaviate 中创建集合时，您必须使用以下架构：

| 属性名称 | 数据类型 |
| --- | --- |
| `fileId` | `text` |
| `corpusId` | `text` |
| `chunkId` | `text` |
| `chunkDataType` | `text` |
| `chunkData` | `text` |
| `fileOriginalUri` | `text` |

### 使用您的 API 密钥以便使用 `AuthN` 和 `AuthZ` 预配 Weaviate

预配 Weaviate API 密钥涉及以下步骤：

1. 创建 Weaviate API 密钥。
2. 使用 Weaviate API 密钥配置 Weaviate。
3. 将 Weaviate API 密钥存储在 Secret Manager 中。

#### 创建 API 密钥

只有使用您的 API 密钥进行身份验证和授权，RAG 引擎才能连接到您的 Weaviate 数据库实例。您必须按照 [Weaviate 官方身份验证指南](https://weaviate.io/developers/weaviate/configuration/authentication#api-key)在 Weaviate 数据库实例中配置基于 API 密钥的身份验证。

如果创建 Weaviate API 密钥需要与来自 RAG 引擎的身份信息相关联，您必须创建第一个语料库，并使用 RAG 引擎服务账号作为身份。

#### 将 API 密钥存储在 Secret Manager 中

API 密钥包含受法律要求约束的敏感的个人身份信息 (SPII)。如果 SPII 数据遭到破解或滥用，个人可能会面临重大风险或伤害。为最大限度降低个人在使用 RAG 引擎时的风险，请勿存储和管理您的 API 密钥，并避免共享未加密的 API 密钥。

如需保护 SPII，请执行以下操作：

1. 将 API 密钥存储在 Secret Manager 中。
2. 向您的 RAG 引擎服务账号授予对您的 Secret 的相应权限，并在 Secret 资源级管理访问权限控制。

  1. 前往[项目的权限](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)。
  2. 启用**包括 Google 提供的角色授予**选项。
  3. 查找具有以下格式的服务账号

     `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`
  4. 修改服务账号的主账号。
  5. 向服务账号添加 **Secret Manager Secret Accessor** 角色。

3. 在创建或更新 RAG 语料库期间，将 Secret 资源名称传递给 RAG 引擎，并存储 Secret 资源名称。

当您向 Weaviate 数据库实例发出 API 请求时，RAG 引擎会使用每个服务账号从您的项目中读取与 Secret Manager 中的 Secret 资源对应的 API 密钥。

### 预配 RAG 引擎服务账号

当您在项目中创建第一个资源时，RAG 引擎会创建一个专用服务账号。您可以在项目的 [IAM 页面](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)中找到服务账号。服务账号采用以下格式：

`service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

例如 `service-123456789@gcp-sa-vertex-rag.iam.gserviceaccount.com`。

在与 Weaviate 数据库集成时，您的服务账号会在以下场景中使用：

- 您可以使用服务账号生成用于身份验证的 Weaviate API 密钥。在某些情况下，生成 API 密钥不需要任何用户信息，这意味着在生成 API 密钥时不需要服务账号。
- 您可以将服务账号与 Weaviate 数据库中的 API 密钥绑定，以配置身份验证 (`AuthN`) 和授权 (`AuthZ`)。不过，服务账号不是必需的。
- 您可以将 API 密钥存储在您项目的 Secret Manager 中，并且可以向服务账号授予对这些 Secret 资源的权限。
- RAG 引擎使用服务账号从项目中的 Secret Manager 访问 API 密钥。

## 设置 Google Cloud 控制台环境

#### 点击可了解如何设置环境

请选择以下任一标签页来了解如何设置环境：

### Python

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 通过运行以下命令来安装或更新 Agent Platform SDK for Python：

   ```
   pip3 install --upgrade "google-cloud-aiplatform>=1.38"

   ```

### Node.js

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 通过运行以下命令来安装或更新 Node.js 版 Agent Platform SDK：

   ```
   npm install @google-cloud/vertexai

   ```

### Java

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 如需添加 `google-cloud-vertexai` 作为依赖项，请添加适合您环境的代码：

   ### 带有 BOM 的 Maven

   将以下 HTML 添加到 `pom.xml` 中：

   ```
   <dependencyManagement>
     <dependencies>
       <dependency>
         <groupId>com.google.cloud</groupId>
         <artifactId>libraries-bom</artifactId>
         <version>26.32.0</version>
         <type>pom</type>
         <scope>import</scope>
       </dependency>
     </dependencies>
   </dependencyManagement>
   <dependencies>
     <dependency>
       <groupId>com.google.cloud</groupId>
       <artifactId>google-cloud-vertexai</artifactId>
     </dependency>
   </dependencies>

   ```

   ### 不带 BOM 的 Maven

   将以下 HTML 添加到 `pom.xml` 中：

   ```
   <dependency>
     <groupId>com.google.cloud</groupId>
     <artifactId>google-cloud-vertexai</artifactId>
     <version>0.4.0</version>
   </dependency>

   ```

   ### 不带 BOM 的 Gradle

   将以下内容添加到 `build.gradle`

   ```
   implementation 'com.google.cloud:google-cloud-vertexai:0.4.0'
   ```

### Go

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 查看可用的 Agent Platform API Go 软件包，以确定哪个软件包最符合您的项目需求：

  - 软件包 [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)（**推荐**）

    `vertexai` 是人工编写的软件包，可通过其访问常用功能和特征。

    对于大多数使用 Agent Platform API 进行构建的开发者，建议将此软件包作为起点。如需访问此软件包尚未涵盖的功能和特性，请改用自动生成的 `aiplatform`。
  - 软件包 [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

    `aiplatform` 是自动生成的软件包。

    此软件包适用于需要访问人工编写的 `vertexai` 软件包尚未提供的 Agent Platform API 功能和特性的项目。

4. 通过运行以下命令之一，根据项目需求安装所需的 Go 软件包：

   ```
   # Human authored package. Recommended for most developers.
   go get cloud.google.com/go/vertexai

   # Auto-generated package.
   go get cloud.google.com/go/aiplatform

   ```

### C#

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

### REST

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

   > **注意：**如果您熟悉 Google AI Studio 中的 Gemini API，请注意，Agent Platform 的 Gemini API 使用 Identity and Access Management（而不是 API 密钥）来管理访问权限。
2. 输入以下命令来配置环境变量。将 `PROJECT_ID` 替换为您的 Google Cloud 项目的 ID。

   ```
   MODEL_ID="gemini-3.5-flash"
   PROJECT_ID="PROJECT_ID"

   ```
3. 预配端点：

   ```
   gcloud beta services identity create --service=aiplatform.googleapis.com --project=${PROJECT_ID}

   ```
4. 可选：如果您使用的是 Cloud Shell，并且系统要求您为 Cloud Shell 授权，请点击**授权**。

## 准备 RAG 语料库

如需访问 Weaviate 数据库中的数据，RAG 引擎必须有权访问 RAG 语料库。本部分介绍了创建单个 RAG 语料库和其他 RAG 语料库的步骤。

### 使用 `CreateRagCorpus` 和 `UpdateRagCorpus` API

调用 `CreateRagCorpus` 和 `UpdateRagCorpus` API 时，您必须指定以下字段：

- **`rag_vector_db_config.weaviate`**：调用 `CreateRagCorpus` API 后，系统会选择向量数据库配置。向量数据库配置包含所有配置字段。如果未设置 `rag_vector_db_config.weaviate` 字段，则默认设置为 `rag_vector_db_config.rag_managed_db`。
- **`weaviate.http_endpoint`**：HTTPS 或 HTTP Weaviate 端点是在 Weaviate 数据库实例预配期间创建的。
- **`weaviate.collection_name`**：在 Weaviate 实例预配期间创建的集合的名称。该名称必须以大写字母开头。
- **`api_auth.api_key_config`**：配置指定使用 API 密钥授权您访问向量数据库。
- **`api_key_config.api_key_secret_version`**：存储在 Secret Manager 中的 Secret 的资源名称，该资源包含您的 Weaviate API 密钥。

您可以创建 RAG 语料库，并将其关联到数据库实例中的 Weaviate 集合。不过，您可能需要使用服务账号来生成 API 密钥并配置 Weaviate 数据库实例。当您创建第一个 RAG 语料库时，系统会生成服务账号。创建第一个 RAG 语料库后，Weaviate 数据库与 API 密钥之间的关联可能尚未准备好用于创建另一个 RAG 语料库。

如果您的数据库和密钥尚未准备好关联到 RAG 语料库，请对 RAG 语料库执行以下操作：

1. 设置 `rag_vector_db_config` 中的 `weaviate` 字段。

  - 您无法更改关联的向量数据库。
  - 将 `http_endpoint` 和 `collection_name` 字段均留空。这两个字段均可在以后进行更新。

2. 如果您没有将 API 密钥存储在 Secret Manager 中，则可以将 `api_auth` 字段留空。调用 `UpdateRagCorpus` API 时，您可以更新 `api_auth` 字段。Weaviate 要求执行以下操作：

  1. 设置 `api_auth` 字段中的 `api_key_config`。
  2. 在 Secret Manager 中设置 Weaviate API 密钥的 `api_key_secret_version`。`api_key_secret_version` 字段采用以下格式：

     `projects/{project}/secrets/{secret}/versions/{version}`

3. 如果您指定只能设置一次的字段（例如 `http_endpoint` 或 `collection_name`），除非您删除 RAG 语料库并重新创建 RAG 语料库，否则无法更改这些字段。其他字段（例如 API 密钥字段 `api_key_secret_version`）可以更新。
4. 调用 `UpdateRagCorpus` 时，您可以设置 `vector_db` 字段。`vector_db` 应通过 `CreateRagCorpus` API 调用设置为 `weaviate`。否则，系统会选择默认的 **RAG 托管式数据库**选项。调用 `UpdateRagCorpus` API 时，无法更改此选项。调用 `UpdateRagCorpus` 且 `vector_db` 字段部分设置时，您可以更新标记为“可更改”（也称为“可变”）的字段。

下表列出了代码中使用的 `WeaviateConfig` 可变和不可变字段。

| 字段名称 | 可变或不可变 |
| --- | --- |
| `http_endpoint` | 设置后不可变 |
| `collection_name` | 设置后不可变 |
| `api_key_authentication` | 可更改 |

### 创建第一个 RAG 语料库

如果 RAG 引擎服务账号不存在，请执行以下操作：

1. 在 RAG 引擎中创建具有空 Weaviate 配置的 RAG 语料库，这会启动 RAG 引擎预配以创建服务账号。
2. 为您的 RAG 引擎服务账号选择遵循以下格式的名称：

   `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

   例如 `service-123456789@gcp-sa-vertex-rag.iam.gserviceaccount.com`。
3. 使用您的服务账号，访问存储在项目 Secret Manager 中的 Secret，其中包含您的 Weaviate API 密钥。
4. 在 Weaviate 预配完成后，获取以下信息：

  - 您的 Weaviate HTTPS 或 HTTP 端点。
  - Weaviate 集合的名称。

5. 调用 `CreateRagCorpus` API 以创建具有空 Weaviate 配置的 RAG 语料库，并调用 `UpdateRagCorpus` API 以使用以下信息更新 RAG 语料库：

  - 您的 Weaviate HTTPS 或 HTTP 端点。
  - Weaviate 集合的名称。
  - API 密钥资源名称。

### 创建另一个 RAG 语料库

如果 RAG 引擎服务账号存在，请执行以下操作：

1. 从[项目的权限](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)中获取 RAG 引擎服务账号。
2. 启用“包括 Google 提供的角色授权”选项
3. 为您的 RAG 引擎服务账号选择遵循以下格式的名称：

   `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`
4. 使用您的服务账号，访问存储在项目 Secret Manager 中的 Secret，其中包含您的 Weaviate API 密钥。
5. 在 Weaviate 预配期间，获取以下信息：

  - Weaviate HTTPS 或 HTTP 端点。
  - Weaviate 集合的名称。

6. 在 RAG 引擎中创建一个 RAG 语料库，并通过以下方式之一与您的 Weaviate 集合建立连接：

  1. 发出 `CreateRagCorpus` API 调用以创建具有已填充 Weaviate 配置的 RAG 语料库，这是首选选项。
  2. 调用 `CreateRagCorpus` API 以创建具有空 Weaviate 配置的 RAG 语料库，并调用 `UpdateRagCorpus` API 以使用以下信息更新 RAG 语料库：

    - Weaviate 数据库 HTTP 端点
    - Weaviate 集合名称
    - API 密钥

## 示例

本部分提供了一些示例代码，演示了如何设置 Weaviate 数据库、Secret Manager、RAG 语料库和 RAG 文件。还提供了示例代码来演示如何导入文件、检索上下文、生成内容以及删除 RAG 语料库和 RAG 文件。

如需使用 Model Garden RAG API 笔记本，请参阅[将 Weaviate 与 Llama 3 搭配使用](../../index.md#use-weaviate-with-llama3)。

### 设置 Weaviate 数据库

此代码示例演示如何设置 Weaviate 数据和 Secret Manager。

### REST

```bash
# TODO(developer): Update the variables.
# The HTTPS/HTTP Weaviate endpoint you created during provisioning.
HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

# Your Weaviate API Key.
WEAVIATE_API_KEY="example-api-key"

# Select your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
# For example, "MyCollectionName"
# Note that the first letter needs to be capitalized.
# Otherwise, Weavaite will capitalize it for you.
WEAVIATE_COLLECTION_NAME="MyCollectionName"

# Create a collection in Weaviate which includes the required schema fields shown below.
echo '{
  "class": "'${WEAVIATE_COLLECTION_NAME}'",
  "properties": [
    { "name": "fileId", "dataType": [ "string" ] },
    { "name": "corpusId", "dataType": [ "string" ] },
    { "name": "chunkId", "dataType": [ "string" ] },
    { "name": "chunkDataType", "dataType": [ "string" ] },
    { "name": "chunkData", "dataType": [ "string" ] },
    { "name": "fileOriginalUri", "dataType": [ "string" ] }
  ]
}' | curl \
    -X POST \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer "${WEAVIATE_API_KEY} \
    -d @- \
    ${HTTP_ENDPOINT_NAME}/v1/schema
```

### 设置 Secret Manager

如需设置 Secret Manager，您必须启用 Secret Manager 并设置权限。

#### 创建 Secret

如需启用 Secret Manager，请执行以下操作：

### 控制台

1. 前往 **Secret Manager** 页面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager?hl=zh-cn)
2. 点击 **+ 创建 Secret**。
3. 输入 Secret 的**名称**。Secret 名称只能包含英文字母 (A-Z)、数字 (0-9)、短划线 (-) 和下划线 (_)。
4. 可以选择指定以下字段：

  1. 如需上传包含 Secret 的文件，请点击**浏览**。
  2. 阅读**复制政策**。
  3. 如果您想手动管理 Secret 的位置，请勾选**手动管理此 Secret 的位置**。必须至少选择一个区域。
  4. 选择加密选项。
  5. 如果您想手动设置轮替周期，请勾选**设置轮替周期**。
  6. 如果您想指定发布或订阅主题以接收事件通知，请点击**添加主题**。
  7. 默认情况下，密文永不过期。如果您想设置失效日期，请勾选**设置失效日期**。
  8. 默认情况下，系统在收到请求后会销毁密钥版本。如需推迟销毁 Secret 版本，请勾选**设置推迟销毁时长**。
  9. 如果您想使用标签对 Secret 进行整理和分类，请点击 **+ 添加标签**。
  10. 如果您想使用注解将非身份元数据附加到 Secret，请点击 **+ 添加注解**。

5. 点击**创建密钥**。

### REST

```bash
# Create a secret in SecretManager.
curl "https://secretmanager.googleapis.com/v1/projects/${PROJECT_ID}/secrets?secretId=${SECRET_NAME}" \
    --request "POST" \
    --header "authorization: Bearer $(gcloud auth print-access-token)" \
    --header "content-type: application/json" \
    --data "{\"replication\": {\"automatic\": {}}}"
```

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
# Import the Secret Manager client library.
from google.cloud import secretmanager

def create_secret(
    project_id: str, secret_id: str, ttl: Optional[str] = None
) -> secretmanager.Secret:
    """
    Create a new secret with the given name. A secret is a logical wrapper
    around a collection of secret versions. Secret versions hold the actual
    secret material.

     Args:
        project_id (str): The project ID where the secret is to be created.
        secret_id (str): The ID to assign to the new secret. This ID must be unique within the project.
        ttl (Optional[str]): An optional string that specifies the secret's time-to-live in seconds with
                             format (e.g., "900s" for 15 minutes). If specified, the secret
                             versions will be automatically deleted upon reaching the end of the TTL period.

    Returns:
        secretmanager.Secret: An object representing the newly created secret, containing details like the
                              secret's name, replication settings, and optionally its TTL.

    Example:
        # Create a secret with automatic replication and no TTL
        new_secret = create_secret("my-project", "my-new-secret")

        # Create a secret with a TTL of 30 days
        new_secret_with_ttl = create_secret("my-project", "my-timed-secret", "7776000s")
    """

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the parent project.
    parent = f"projects/{project_id}"

    # Create the secret.
    response = client.create_secret(
        request={
            "parent": parent,
            "secret_id": secret_id,
            "secret": {"replication": {"automatic": {}}, "ttl": ttl},
        }
    )

    # Print the new secret name.
    print(f"Created secret: {response.name}")
```

#### 设置权限

您必须向服务账号授予 Secret Manager 权限。

### 控制台

1. 在 Google Cloud 控制台的 **IAM 和管理**部分中，找到您的服务账号，然后点击铅笔图标进行修改。
2. 在**角色**字段中，选择 **Secret Manager Secret Accessor**。

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
def iam_grant_access(
    project_id: str, secret_id: str, member: str
) -> iam_policy_pb2.SetIamPolicyRequest:
    """
    Grant the given member access to a secret.
    """

    # Import the Secret Manager client library.
    from google.cloud import secretmanager

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the secret.
    name = client.secret_path(project_id, secret_id)

    # Get the current IAM policy.
    policy = client.get_iam_policy(request={"resource": name})

    # Add the given member with access permissions.
    policy.bindings.add(role="roles/secretmanager.secretAccessor", members=[member])

    # Update the IAM Policy.
    new_policy = client.set_iam_policy(request={"resource": name, "policy": policy})

    # Print data about the secret.
    print(f"Updated IAM policy on {secret_id}")
```

#### 添加密钥版本

### REST

```bash
# TODO(developer): Update the variables.
# Select a resource name for your Secret, which contains your API Key.
SECRET_NAME="MyWeaviateApiKeySecret"

# Your Weaviate API Key.
WEAVIATE_API_KEY="example-api-key"
# Encode your WEAVIATE_API_KEY using base 64.
SECRET_DATA=$(echo ${WEAVIATE_API_KEY} | base64)

# Create a new version of your secret which uses SECRET_DATA as payload
curl "https://secretmanager.googleapis.com/v1/projects/${PROJECT_ID}/secrets/${SECRET_NAME}:addVersion" \
    --request "POST" \
    --header "authorization: Bearer $(gcloud auth print-access-token)" \
    --header "content-type: application/json" \
    --data "{\"payload\": {\"data\": \"${SECRET_DATA}\"}}"
```

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
from google.cloud import secretmanager
import google_crc32c  # type: ignore

def add_secret_version(
    project_id: str, secret_id: str, payload: str
) -> secretmanager.SecretVersion:
    """
    Add a new secret version to the given secret with the provided payload.
    """

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the parent secret.
    parent = client.secret_path(project_id, secret_id)

    # Convert the string payload into a bytes. This step can be omitted if you
    # pass in bytes instead of a str for the payload argument.
    payload_bytes = payload.encode("UTF-8")

    # Calculate payload checksum. Passing a checksum in add-version request
    # is optional.
    crc32c = google_crc32c.Checksum()
    crc32c.update(payload_bytes)

    # Add the secret version.
    response = client.add_secret_version(
        request={
            "parent": parent,
            "payload": {
                "data": payload_bytes,
                "data_crc32c": int(crc32c.hexdigest(), 16),
            },
        }
    )

    # Print the new secret version name.
    print(f"Added secret version: {response.name}")
```

### 将 Weaviate 与 Llama 3 搭配使用

Model Garden RAG API 笔记本演示了如何将 Agent Platform SDK for Python 与 Weaviate 语料库和 Llama 3 模型搭配使用。如需使用此笔记本，您必须执行以下操作：

1. [设置 Weaviate 数据库](../../index.md#example-set-up-weaviate)。
2. [设置 Secret Manager](../../index.md#set-up-secret-manager)。
3. 使用 [Model Garden RAG API 笔记本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_rag.ipynb)。

如需查看更多示例，请参阅[示例](../../index.md#examples)。

### 创建 RAG 语料库

此代码示例演示了如何创建 RAG 语料库，并将 Weaviate 实例设置为其向量数据库。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
import agentplatform
from agentplatform import types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# weaviate_http_endpoint = "weaviate-http-endpoint"
# weaviate_collection_name = "weaviate-collection-name"
# weaviate_api_key_secret_manager_version = "projects/{PROJECT_ID}/secrets/{SECRET_NAME}/versions/latest"
# display_name = "test_corpus"
# description = "Corpus Description"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

# Configure embedding model (Optional)
embedding_model_config = types.RagEmbeddingModelConfig(
    vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
        endpoint="publishers/google/models/text-embedding-005"
    )
)

# Configure Vector DB
vector_db = types.RagVectorDbConfigWeaviate(
    http_endpoint=weaviate_http_endpoint,
    collection_name=weaviate_collection_name,
)

corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        description=description,
        rag_vector_db_config=types.RagVectorDbConfig(
            weaviate=vector_db,
            api_auth=types.ApiAuth(
                api_key_config=types.ApiAuthApiKeyConfig(
                    api_key_secret_version=weaviate_api_key_secret_manager_version
                )
            ),
            rag_embedding_model_config=embedding_model_config,
        ),
    )
)
print(corpus)
# Example response:
# RagCorpus(name='projects/1234567890/locations/us-central1/ragCorpora/1234567890',
# display_name='test_corpus', description='Corpus Description', embedding_model_config=...
# ...
```

### 使用 RAG 文件

[RAG API](../../reference/rest/v1beta1/media/upload.md) 负责处理文件上传、导入、列出和删除。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `RAG_CORPUS_ID`：`RagCorpus` 资源的 ID。
- `INPUT_FILE`：本地文件的路径。
- `FILE_DISPLAY_NAME`：`RagFile` 的显示名称。
- `RAG_FILE_DESCRIPTION`：`RagFile` 的说明。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload
```

请求 JSON 正文：

```
{
 "rag_file": {
  "display_name": "FILE_DISPLAY_NAME",
  "description": "RAG_FILE_DESCRIPTION"
 }
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `INPUT_FILE` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Content-Type: application/json; charset=utf-8" \     -d @INPUT_FILE \     "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload"
```

#### PowerShell

将请求正文保存在名为 `INPUT_FILE` 的文件中，然后执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile INPUT_FILE `    -Uri "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload" | Select-Object -Expand Content
```

成功的响应会返回 `RagFile` 资源。`RagFile.name` 字段的最后一个组成部分是服务器生成的 `rag_file_id`。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"
# path = "path/to/local/file.txt"
# display_name = "file_display_name"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

rag_file = client.rag.upload_file(
    corpus_name=corpus_name,
    path=path,
    display_name=display_name,
)
print(rag_file)
# RagFile(name='projects/[PROJECT_ID]/locations/us-east5/ragCorpora/1234567890/ragFiles/09876543',
#  display_name='file_display_name')
```

#### 导入 RAG 文件

您可以从云端硬盘或 Cloud Storage 导入文件和文件夹。

### REST

使用 `response.metadata` 可在 SDK 的 `response` 对象中查看部分失败、请求时间和响应时间。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `RAG_CORPUS_ID`：`RagCorpus` 资源的 ID。
- `GCS_URIS`：Cloud Storage 位置列表。示例：`gs://my-bucket1, gs://my-bucket2`。
- `DRIVE_RESOURCE_ID`：云端硬盘资源的 ID。示例：
- `DRIVE_RESOURCE_TYPE`：云端硬盘资源的类型。选项：
- `CHUNK_SIZE`（可选）：每个分块应具有的词元数。
- `CHUNK_OVERLAP`（可选）：分块之间的词元重叠数。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```

请求 JSON 正文：

```
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": GCS_URIS
    },
    "google_drive_source": {
      "resource_ids": {
        "resource_id": DRIVE_RESOURCE_ID,
        "resource_type": DRIVE_RESOURCE_TYPE
      },
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```

成功的响应会返回 `ImportRagFilesOperationMetadata` 资源。

以下示例演示了如何从 Cloud Storage 导入文件。使用 `max_embedding_requests_per_min` 控制字段限制 RAG 引擎在 `ImportRagFiles` 索引编制过程中调用嵌入模型的速率。该字段的默认值为每分钟 `1000` 次调用。

```bash
// Cloud Storage bucket/file location.
// Such as "gs://rag-e2e-test/"
GCS_URIS=YOUR_GCS_LOCATION

// Enter the QPM rate to limit RAG's access to your embedding model
// Example: 1000
EMBEDDING_MODEL_QPM_RATE=MAX_EMBEDDING_REQUESTS_PER_MIN_LIMIT

// ImportRagFiles
// Import a single Cloud Storage file or all files in a Cloud Storage bucket.
// Input: ENDPOINT, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": '\""${GCS_URIS}"\"'
    },
    "rag_file_chunking_config": {
      "chunk_size": 512
    },
    "max_embedding_requests_per_min": '"${EMBEDDING_MODEL_QPM_RATE}"'
  }
}'

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID=OPERATION_ID
poll_op_wait ${OPERATION_ID}
```

以下示例演示了如何从云端硬盘导入文件。使用 `max_embedding_requests_per_min` 控制字段限制 RAG 引擎在 `ImportRagFiles` 索引编制过程中调用嵌入模型的速率。该字段的默认值为每分钟 `1000` 次调用。

```bash
// Google Drive folder location.
FOLDER_RESOURCE_ID=YOUR_GOOGLE_DRIVE_FOLDER_RESOURCE_ID

// Enter the QPM rate to limit RAG's access to your embedding model
// Example: 1000
EMBEDDING_MODEL_QPM_RATE=MAX_EMBEDDING_REQUESTS_PER_MIN_LIMIT

// ImportRagFiles
// Import all files in a Google Drive folder.
// Input: ENDPOINT, PROJECT_ID, RAG_CORPUS_ID, FOLDER_RESOURCE_ID
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "google_drive_source": {
      "resource_ids": {
        "resource_id": '\""${FOLDER_RESOURCE_ID}"\"',
        "resource_type": "RESOURCE_TYPE_FOLDER"
      }
    },
    "max_embedding_requests_per_min": '"${EMBEDDING_MODEL_QPM_RATE}"'
  }
}'

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID=OPERATION_ID
poll_op_wait ${OPERATION_ID}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform
from agentplatform import types

from google.genai import types as genai_types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"
# paths = ["gs://my_bucket/my_files_dir/*"]

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

response = client.rag.import_files(
    name=corpus_name,
    import_config=types.ImportRagFilesConfig(
        gcs_source=genai_types.GcsSource(uris=paths),
        rag_file_transformation_config=types.RagFileTransformationConfig(
            rag_file_chunking_config=types.RagFileChunkingConfig(
                chunk_size=512,
                chunk_overlap=100,
            )
        ),  # optional
        max_embedding_requests_per_min=900,  # optional
    ),
)

print(f"Imported {response.imported_rag_files_count} files.")
# Example response:
# Imported 2 files.
```

#### 获取 RAG 文件

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `RAG_CORPUS_ID`：`RagCorpus` 资源的 ID。
- `RAG_FILE_ID`：`RagFile` 资源的 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X GET \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell

执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```

成功的响应会返回 `RagFile` 资源。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

rag_file = client.rag.get_file(name=file_name)
print(rag_file)
# Example response:
# RagFile(name='projects/1234567890/locations/us-east5/ragCorpora/11111111111/ragFiles/22222222222',
# display_name='file_display_name', description='file description')
```

#### 列出 RAG 文件

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `RAG_CORPUS_ID`：`RagCorpus` 资源的 ID。
- `PAGE_SIZE`：标准列表页面大小。您可以通过更新 `page_size` 参数来调整每页返回的 `RagFiles` 数量。
- `PAGE_TOKEN`：标准列表页面词元。通常使用前一个 `VertexRagDataService.ListRagFiles` 调用的 `ListRagFilesResponse.next_page_token` 获取。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X GET \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

#### PowerShell

执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```

您应该会收到一个成功状态代码 (2xx) 以及给定 `RAG_CORPUS_ID` 下的 `RagFiles` 列表。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

files_response = client.rag.list_files(name=corpus_name)
for file in files_response.rag_files:
    print(file.display_name)
    print(file.name)
# Example response:
# g-drive_file.txt
# projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/222222222222
# g_cloud_file.txt
# projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/333333333333
```

#### 删除 RAG 文件

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `RAG_CORPUS_ID`：`RagCorpus` 资源的 ID。
- `RAG_FILE_ID`：`RagFile` 资源的 ID。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file_id}`。

HTTP 方法和网址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

如需发送请求，请选择以下方式之一：

#### curl

执行以下命令：

```
curl -X DELETE \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell

执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```

成功的响应会返回 `DeleteOperationMetadata` 资源。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

client.rag.delete_file(name=file_name)
print(f"File {file_name} deleted.")
# Example response:
# Successfully deleted the RagFile.
# File projects/1234567890/locations/us-east5/ragCorpora/1111111111/ragFiles/2222222222 deleted.
```

### 检索上下文

当用户提问或提供问题时，RAG 中的检索组件会搜索其知识库，以查找与查询相关的信息。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：处理请求的区域。
- `PROJECT_ID`：。
- `RAG_CORPUS_RESOURCE`：`RagCorpus` 资源的名称。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- `VECTOR_DISTANCE_THRESHOLD`：仅返回向量距离小于阈值的上下文。
- `TEXT`：要获取相关上下文的查询文本。
- `SIMILARITY_TOP_K`：要检索的热门上下文数量。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts
```

请求 JSON 正文：

```
{
 "vertex_rag_store": {
    "rag_resources": {
      "rag_corpus": "RAG_CORPUS_RESOURCE",
    },
    "vector_distance_threshold": 0.8
  },
  "query": {
   "text": "TEXT",
   "similarity_top_k": SIMILARITY_TOP_K
  }
 }
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" | Select-Object -Expand Content
```

您应该会收到一个成功状态代码 (2xx) 以及相关`RagFiles` 的列表。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

from agentplatform import types
from google.genai import types as genai_types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/[PROJECT_ID]/locations/us-east5/ragCorpora/[rag_corpus_id]"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

response = client.rag.retrieve_contexts(
    vertex_rag_store=genai_types.VertexRagStore(
        rag_resources=[
            genai_types.VertexRagStoreRagResource(
                rag_corpus=corpus_name,
                # Optional: supply IDs from `rag.list_files()`.
                # rag_file_ids=["rag-file-1", "rag-file-2", ...],
            )
        ],
    ),
    query=types.RagQuery(
        text="Hello World!",
        rag_retrieval_config=genai_types.RagRetrievalConfig(
            top_k=10,
            filter=genai_types.RagRetrievalConfigFilter(
                vector_distance_threshold=0.5
            ),
        ),
    )
)
print(response)
# Example response:
# contexts {
#   contexts {
#     source_uri: "gs://your-bucket-name/file.txt"
#     text: "....
#   ....
```

### 生成内容

预测可控制用于生成内容的 LLM 方法。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：。
- `LOCATION`：处理请求的区域。
- `MODEL_ID`：用于内容生成的 LLM 模型。示例：`gemini-3.5-flash`
- `GENERATION_METHOD`：用于生成内容的 LLM 方法。选项：`generateContent`、`streamGenerateContent`
- `INPUT_PROMPT`：发送到 LLM 用于生成内容的文本。尝试使用与上传的 rag 文件相关的问题。
- `RAG_CORPUS_RESOURCE`：`RagCorpus` 资源的名称。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- `SIMILARITY_TOP_K`（可选）：要检索的热门上下文数量。
- `VECTOR_DISTANCE_THRESHOLD`（可选）：返回向量距离小于阈值的上下文。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD
```

请求 JSON 正文：

```
{
 "contents": {
  "role": "user",
  "parts": {
    "text": "INPUT_PROMPT"
  }
 },
 "tools": {
  "retrieval": {
   "disable_attribution": false,
   "vertex_rag_store": {
    "rag_resources": {
      "rag_corpus": "RAG_CORPUS_RESOURCE",
    },
    "similarity_top_k": SIMILARITY_TOP_K,
    "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
   }
  }
 }
}
```

如需发送请求，请选择以下方式之一：

#### curl

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
```

#### PowerShell

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$headers = @{  }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD" | Select-Object -Expand Content
```

成功的响应会返回生成的内容以及引用。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google import genai
from google.genai import types as genai_types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

rag_retrieval_tool = genai_types.Tool(
    retrieval=genai_types.Retrieval(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=corpus_name
                )
            ],
            rag_retrieval_config=genai_types.RagRetrievalConfig(
                top_k=10,
                filter=genai_types.RagRetrievalConfigFilter(
                    vector_distance_threshold=0.5
                ),
            ),
        ),
    )
)

# Create a GenAI SDK client to make a generate_content request
genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

response = genai_client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Why is the sky blue?",
    config=genai_types.GenerateContentConfig(
        tools=[rag_retrieval_tool]
    ),
)
print(response.text)
# Example response:
#   The sky appears blue due to a phenomenon called Rayleigh scattering.
#   Sunlight, which contains all colors of the rainbow, is scattered
#   by the tiny particles in the Earth's atmosphere....
#   ...
```

## 混合搜索

混合搜索由 Weaviate 数据库提供支持，将语义搜索和关键字相结合以提高搜索结果的相关性。在检索搜索结果期间，语义（密集向量）和关键字匹配（稀疏向量）的相似度得分的组合可生成最终的排名结果。

### 使用 RAG 引擎检索 API 进行混合搜索

以下示例展示了如何使用 RAG 引擎检索 API 实现混合搜索。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

from agentplatform import types
from google.genai import types as genai_types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/[PROJECT_ID]/locations/us-east5/ragCorpora/[rag_corpus_id]"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

response = client.rag.retrieve_contexts(
    vertex_rag_store=genai_types.VertexRagStore(
        rag_resources=[
            genai_types.VertexRagStoreRagResource(
                rag_corpus=corpus_name,
                # Optional: supply IDs from `rag.list_files()`.
                # rag_file_ids=["rag-file-1", "rag-file-2", ...],
            )
        ],
    ),
    query=types.RagQuery(
        text="Hello World!",
        rag_retrieval_config=genai_types.RagRetrievalConfig(
            top_k=10,
            filter=genai_types.RagRetrievalConfigFilter(
                vector_distance_threshold=0.5
            ),
        ),
    )
)
print(response)
# Example response:
# contexts {
#   contexts {
#     source_uri: "gs://your-bucket-name/file.txt"
#     text: "....
#   ....
```

### 使用混合搜索和 RAG 引擎生成接地输出

以下示例展示了如何使用混合搜索和 RAG 引擎生成接地输出。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google import genai
from google.genai import types as genai_types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

rag_retrieval_tool = genai_types.Tool(
    retrieval=genai_types.Retrieval(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=corpus_name
                )
            ],
            rag_retrieval_config=genai_types.RagRetrievalConfig(
                top_k=10,
                filter=genai_types.RagRetrievalConfigFilter(
                    vector_distance_threshold=0.5
                ),
            ),
        ),
    )
)

# Create a GenAI SDK client to make a generate_content request
genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

response = genai_client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Why is the sky blue?",
    config=genai_types.GenerateContentConfig(
        tools=[rag_retrieval_tool]
    ),
)
print(response.text)
# Example response:
#   The sky appears blue due to a phenomenon called Rayleigh scattering.
#   Sunlight, which contains all colors of the rainbow, is scattered
#   by the tiny particles in the Earth's atmosphere....
#   ...
```

## 后续步骤

- [将 Pinecone 与 Gemini Enterprise Agent Platform 上的 RAG 引擎搭配使用](use-pinecone.md)
