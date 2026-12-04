---
title: "设置记忆库"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup?hl=zh-cn
---

如需使用 Agent Platform 记忆库，您必须先创建并配置记忆库实例。此实例可管理您的记忆，并可与各种运行时中的智能体集成。

本文档介绍了如何设置 Google Cloud 项目、安装所需的库，以及在 Google Cloud 控制台中或使用 Agent Platform SDK 创建或配置记忆库实例。

## 开始使用

在使用记忆库之前，您必须设置环境。

### 设置 Google Cloud 项目

每个项目都可以通过项目编号和项目 ID 这两种方式来识别。`PROJECT_NUMBER` 由系统在您创建项目时自动创建，`PROJECT_ID` 则是由您或项目创建者创建的。如需设置项目，请执行以下操作：

> **注意：**您需要拥有 `serviceusage.services.enable` 权限才能启用 API。如果您没有此权限，请让您的管理员为您授予 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

### 获取所需权限

如需获得使用 Memory Bank 所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- 创建或更新记忆库实例：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- 读取、写入或生成记忆：
                [Agent Platform Memory Bank User 角色](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.memoryUser) (`roles/aiplatform.memoryUser`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

如果您要从部署在 Google Kubernetes Engine (GKE) 或 Cloud Run 上的代理向记忆库发出请求，请确保您的服务账号具有读取、写入或生成记忆所需的权限。[Reasoning Engine Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.reasoningEngineServiceAgent) 已经拥有读取、写入和生成记忆所需的权限，因此来自 Agent Runtime 的出站请求应该已经拥有访问记忆库的权限。

### 安装库

本部分假定您已[设置 Python 开发环境](https://docs.cloud.google.com/python/docs/setup?hl=zh-cn)，或者正在使用具有 Python 开发环境的运行时（例如 Colaboratory）。

安装 Agent Platform SDK：

```bash
pip install google-cloud-agentplatform>=2.0.1
```

### 身份验证

按照[向 Gemini Enterprise Agent Platform 进行身份验证](../../machine-learning/authentication.md)中的说明操作。

## 设置 Agent Platform SDK 客户端

运行以下代码以设置 Agent Platform SDK 客户端：

### Agent Platform SDK

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION",
)
```

其中

- `PROJECT_ID` 是您在其中[开发](../../build/runtime/create-an-agent.md)和[部署](../runtime/deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)。
- `LOCATION` 是记忆库的[支持的区域](../../resources/agent-locations.md)之一。

### 多区域和全球端点

记忆库支持多区域和全球端点：

- 对于全球实例，请将位置设置为 `global`。
- 对于多区域实例，请将位置设置为 `us` 或 `eu`。

如需将多区域实例与区域级 ADK 运行时配对，请参阅[将多区域记忆库与区域级运行时搭配使用](use-with-adk.md#multi-regional-memory-bank)。

> **注意：**如果您的 Memory Bank 或 Sessions 实例配置为使用 `global` 端点 (`location="global"`)，则无法使用 CMEK，因为 Cloud Key Management Service (Cloud KMS) 要求加密密钥位于地理数据驻留边界内。未部署运行时的独立父级实例可以在区域级或多区域级位置使用 CMEK（`us` 使用 `us` 密钥，或 `eu` 使用 `europe` 密钥），而在 Agent Runtime 上部署了智能体的实例仅在单区域级位置支持 CMEK。如需了解详情，请参阅[适用于 Memory Bank 的 CMEK](../memory-bank.md#cmek) 和[适用于 Memory Bank 的 VPC Service Controls](../memory-bank.md#vpc-sc)。

## 创建或更新记忆库实例

如需开始使用记忆库，您首先需要一个记忆库实例。如果您还没有实例，可以在 Google Cloud 控制台中使用默认配置创建一个，也可以使用 Agent Platform SDK 创建一个。

> **提示：**请务必设置显示名称，以便区分项目中的资源实例。

### 控制台

独立 Memory Bank 实例会显示在 Google Cloud 控制台中的 **Memory Bank** 页面上（已部署的代理会显示在**部署**页面上）。

1. 在 Google Cloud 控制台中，前往 Agent Platform **Memory Bank** 页面。

   [前往记忆库](https://console.cloud.google.com/agent-platform/memory-bank?hl=zh-cn)
2. 点击**创建记忆库**。
3. 输入**显示名称**，选择**区域**，并视需要输入**说明**。
4. 选择加密选项（ Google-owned and Google-managed encryption key 或 Cloud Key Management Service 密钥）。实例创建后，您将无法更改区域或加密设置。
5. 点击**创建**。Agent Platform 会使用默认记忆设置创建记忆库实例，并打开**配置**标签页。
6. 可选：点击操作栏中的**关联到智能体**，即可在**与 ADK 搭配使用**（适用于智能体开发套件 [ADK]）和**检索**标签页中查看预填充了项目、区域和记忆库 ID 的安装命令和 Python 代码。

如需修改基本信息、修改标签或从**内存库**列表中删除现有独立实例，请点击该实例的**更多操作**菜单 (more_vert)，然后选择**修改基本信息**、**修改标签**或**删除**。

### Agent Platform SDK

```python
# Create the resource
memory_bank = client.memory_banks.create(
    config={
        "display_name": "My Memory Bank",
    }
)

# Optionally, print out the Memory Bank resource name. You need the
# resource name to interact with your Memory Bank instance later.
print(memory_bank.name)
```

如果您想自定义新的或现有记忆库实例的行为配置，请参阅[配置记忆库实例](../../index.md#memory-bank-config)。例如，您可以指定记忆库认为哪些信息有意义并应持久保存。

获得记忆库实例后，您可以使用该实例的名称来读取或写入记忆。例如：

```python
# Generate memories using your Memory Bank instance.
client.memory_banks.memories.generate(
  # `name` should have the format `projects/.../locations/.../reasoningEngines/...`.
  name=memory_bank.name,
  ...
)
```

### 与 Agent Runtime 搭配使用

虽然记忆库可以在任何运行时中使用，但您也可以将记忆库与 Agent Runtime 搭配使用，以从已部署的代理读取和写入记忆。

如需在 Agent Runtime 上部署具有内置记忆库的智能体，请先[为 Agent Runtime 设置环境](../../build/runtime/setup.md)。然后，[准备将代理部署](../../build/runtime/create-an-agent.md)到集成记忆的 Agent Runtime。部署的代理应根据需要调用读写记忆功能。

> **重要提示：**如果您使用的是内置记忆库，删除 Agent Runtime 实例也会删除您的记忆。

### AdkApp

如果您使用的是 [Agent Platform ADK 模板](../../build/adk.md)，则智能体在部署到 Agent Runtime 时默认使用 `VertexAiMemoryBankService`。这意味着 ADK 记忆工具会从记忆库读取记忆。

```python
from google.adk.agents import Agent
from agentplatform.frameworks import AdkApp

# Develop an agent using the ADK template.
agent = Agent(...)

adk_app = AdkApp(
      agent=adk_agent,
      ...
)

# Deploy the agent to Agent Runtime.
runtime = client.runtimes.create(
      agent=adk_app,
      config={
            "staging_bucket": "STAGING_BUCKET",
            "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
            # Optional.
            **context_spec
      }
)

# Update an existing Agent Runtime to add or modify the Runtime.
runtime = client.runtimes.update(
      name=runtime.api_resource.name,
      agent=adk_app,
      config={
            "staging_bucket": "STAGING_BUCKET",
            "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
            # Optional.
            **context_spec
      }
)
```

替换以下内容：

- `STAGING_BUCKET`：用于暂存 Agent Runtime 的 Cloud Storage 存储桶。

如需试用记忆库与 ADK 的集成，请参阅 [ADK 快速入门](adk-quickstart.md)。如需选择记忆工具、回调和运行时，请参阅[将记忆库与 ADK 结合使用](use-with-adk.md)。

### 自定义代理

您可以将记忆库与部署在 Agent Runtime 上的[自定义智能体](../../build/runtime/create-an-agent.md)搭配使用。在这种情况下，您的代理应编排对记忆库的调用，以触发[记忆生成](generate-memories.md)和[记忆检索](fetch-memories.md#scope-based)调用。

部署到 Agent Runtime 的应用可以读取环境变量 `GOOGLE_CLOUD_PROJECT`、`GOOGLE_CLOUD_LOCATION`、`GOOGLE_CLOUD_AGENT_ENGINE_ID`，以从环境中推断出 Agent Runtime 名称：

```python
project = os.environ.get("GOOGLE_CLOUD_PROJECT")
location = os.environ.get("GOOGLE_CLOUD_LOCATION")
agent_engine_id = os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID")

agent_engine_name = f"projects/{project}/locations/{location}/reasoningEngines/{agent_engine_id}"
```

如果您在 Agent Runtime 中使用代理的[默认服务代理](../../build/runtime/setup.md#default-service-agent)，则您的代理已拥有读写记忆的权限。如果您使用的是[客户服务账号](../../build/runtime/setup.md#custom-service-account)，则需要向您的服务账号授予读取和写入记忆的权限。所需权限取决于代理应能够执行哪些操作。如果您只希望代理检索和生成记忆，则只需使用 [`aiplatform.memories.generate`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.memories.generate) 和 [`aiplatform.memories.retrieve`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.memories.retrieve)。

在 Google Cloud 控制台中，您可以在**部署**页面上查看和修改已部署智能体的 Memory Bank 设置，方法是打开智能体，然后依次点击**服务配置** > **Memory Bank**。

### 在所有其他运行时中使用

> 如需查看将记忆库与 Cloud Run 搭配使用的示例，请在以下任一环境中运行“开始在 Cloud Run 中使用 ADK 代理的 Agent Platform 会话和记忆库”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fcloud_run%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_cloud_run.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fcloud_run%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_cloud_run.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)

> 如需查看将记忆库与 Google Kubernetes Engine 搭配使用的示例，请在以下任一环境中运行“开始在 GKE 中使用 ADK 智能体的会话和记忆库”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fgke%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_gke.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fgke%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_gke.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)

如果您想在 Cloud Run 或 Colab 等其他环境中使用记忆库，请创建记忆库。如果您未提供[配置](../../index.md#memory-bank-config)，系统会使用用于管理记忆生成和检索的默认设置来创建记忆库。

```python
memory_bank = client.memory_banks.create()
```

如果您之前使用过 Memory Bank，那么创建新的 Memory Bank 实例应该只需几秒钟。如果您是首次使用记忆库，则可能需要更长时间（1-2 分钟）。

如果您想配置行为，请提供[记忆库配置](../../index.md#memory-bank-config)：

### 创建

```python
memory_bank = client.memory_banks.create(
  managed_semantic_memory_config={
    "generation_config": ...,
    "unstructured_memory_configs": [...],
    "structured_memory_configs": [...],
    "similarity_search_config": ...,
    "ttl_config": ...,
    "disable_memory_revisions": False,
  }
)
```

### 更新

如果您想更改[记忆库配置](../../index.md#memory-bank-config)，可以更新记忆库实例。

```python
memory_bank = client.runtimes.update(
  # You can access the name using `memory_bank.name` for a MemoryBank object.
  name="MEMORY_BANK_NAME",
  config={
    "context_spec": {
      "memory_bank_config": {
        "generation_config": ...,
        "customization_configs": [...],
        "structured_memory_configs": [...],
        "similarity_search_config": ...,
        "ttl_config": ...,
        "disable_memory_revisions": False,
      }
    }
  }
)
```

替换以下内容：

- `MEMORY_BANK_NAME`：记忆库的名称。
  应采用 `projects/.../locations/.../reasoningEngines/...` 格式。请参阅记忆库的[支持的区域](../../resources/agent-locations.md)。

您可以在任何有权读取和写入记忆的环境中使用记忆库。例如，如需将记忆库与 Cloud Run 搭配使用，请向 [Cloud Run 服务身份](https://docs.cloud.google.com/run/docs/configuring/services/service-identity?hl=zh-cn)授予读取和写入记忆的权限。所需权限取决于代理应能够执行哪些操作。如果您只希望代理检索和生成记忆，则只需使用 [`aiplatform.memories.generate`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.memories.generate) 和 [`aiplatform.memories.retrieve`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.memories.retrieve)。

## 配置记忆库实例

您可以在Google Cloud 控制台中或使用 Agent Platform SDK 配置记忆库实例，以自定义记忆的生成和管理方式。如果您未提供配置，记忆库将针对每个配置选项使用默认设置。

### 在 Google Cloud 控制台中配置

如需在Google Cloud 控制台中查看或修改 Memory Bank 设置（需要 `aiplatform.reasoningEngines.update` 权限才能修改），请执行以下操作：

1. 打开实例的配置视图：

  - **独立 Memory Bank 实例**：前往 **Memory Bank** 页面，点击您的实例，然后打开**配置**标签页。
  - **在 Agent Runtime 上部署的智能体**：前往**部署**页面，点击您的智能体，然后依次点击**服务配置** > **记忆库**。

2. 点击以下任一部分中的**修改**以更新其设置，然后点击**保存**：

  - **详细信息**（独立实例）：修改显示名称和说明。在此面板中，区域、加密和标签均为只读。
  - **生成**：开启或关闭**记忆提取**，选择第一人称或第三人称视角，以及配置受管理或自定义记忆主题（控制台会将范围级替换项显示为只读）。
  - **检索**：选择用于相似度搜索的嵌入模型。只有在记忆库实例中存储第一条记忆之前，您才能更改嵌入模型。
  - **保留**：配置记忆有效期 (TTL) 和记忆修订历史记录保留。

3. 可选：如需在独立实例上添加或修改结构化内存分析器配置文件架构，请点击操作栏（或**生成**部分）中的**架构**。如需了解详情，请参阅[内存配置文件](profiles.md#schema)。

### 使用 Agent Platform SDK 进行配置

您可以使用 Agent Platform SDK 为实例配置以下记忆库设置：

- [自定义配置 (`unstructured_memory_configs`)](../../index.md#customization-config)：用于配置如何从源数据中提取记忆，以及如何将这些记忆与现有记忆进行整合。
- [相似度搜索配置](../../index.md#similarity-search-config)：指定记忆库在相似度搜索中使用的嵌入模型。默认值为 `text-embedding-005`。
- [生成配置](../../index.md#generation-config)：配置记忆库用于记忆生成的 LLM。默认值为 `gemini-3.5-flash`。
- [TTL 配置](../../index.md#ttl-config)：配置如何为创建或更新的记忆自动设置 TTL。默认值为无 TTL。

以下示例展示了默认记忆库：

### 字典

```python
managed_semantic_memory_config = {
  "generation_config": {
    # `gemini-3.5-flash` will be used to extract and consolidate memories.
    "model": "projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/gemini-3.5-flash"
  },
  "similarity_search_config": {
    # `text-embedding-005` will be used for similarity search, including
    # during consolidation. Consolidation uses similarity search to find
    # candidate memories that may be updated with new information.
    "embedding_model": "projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/text-embedding-005"
  },
  "ttl_config": {
    # Default TTL for memory revisions is 365 days.
    "memory_revision_default_ttl": f"{365 * 24 * 60 * 60}s"
  },
  "unstructured_memory_configs": [
    {
      # Extract user information, preferences, key conversation details,
      # and information that the user explicitly asked to be remembered.
      "memory_topics": [
        {"managed_memory_topic": {"managed_topic_enum": "USER_PERSONAL_INFO"}},
        {"managed_memory_topic": {"managed_topic_enum": "USER_PREFERENCES"}},
        {"managed_memory_topic": {"managed_topic_enum": "KEY_CONVERSATION_DETAILS"}},
        {"managed_memory_topic": {"managed_topic_enum": "EXPLICIT_INSTRUCTIONS"}}
      ],
      "consolidation_config": {
        # Only use the latest memory revision of each candidate memory during
        # consolidation.
        "revisions_per_candidate_count": 1
      },
      # Only use the pre-defined set of examples.
      "generate_memories_examples": [],
      # Generate memories in the first person.
      "enable_third_person_memories": False
    }
  ],
  # Memory revisions will be persisted. This can be overridden on a request-level.
  "disable_memory_revisions": False
}
```

### 基于类

```python
from agentplatform.types import ManagedSemanticMemoryConfig
from agentplatform.types import ManagedSemanticMemoryConfigGenerationConfig as GenerationConfig
from agentplatform.types import ManagedSemanticMemoryConfigSimilaritySearchConfig as SimilaritySearchConfig
from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigConsolidationConfig as ConsolidationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  generation_config=GenerationConfig(
    # `gemini-3.5-flash` will be used to extract and consolidate memories.
    # Note: The global endpoint will be used for regions that don't have a
    # regional endpoint available.
    model="projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/gemini-3.5-flash"
  ),
  similarity_search_config=SimilaritySearchConfig(
    # `text-embedding-005` will be used for similarity search, including
    # during consolidation. Consolidation uses similarity search to find
    # candidate memories that may be updated with new information.
    embedding_model="projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/text-embedding-005"
  ),
  ttl_config=TtlConfig(
    # Default TTL for memory revisions is 365 days.
    memory_revision_default_ttl=f"{365 * 24 * 60 * 60}s"
  ),
  unstructured_memory_configs=[
    CustomizationConfig(
      # Extract personal information, preferences, key conversation details,
      # and information that the user explicitly asked to be remembered.
      memory_topics=[
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.KEY_CONVERSATION_DETAILS)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.EXPLICIT_INSTRUCTIONS))
      ],
      # Only use the pre-defined set of examples.
      generate_memories_examples=[],
      consolidation_config=ConsolidationConfig(
        # Only use the latest memory revision of each candidate memory during
        # consolidation.
        revisions_per_candidate_count=1
      ),
      # Generate memories in the first person.
      enable_third_person_memories=False,
    )
  ],
  # Memory revisions will be persisted. This can be overridden on a request-level.
  disable_memory_revisions=False
)
```

您可以在创建或更新实例时调整记忆库配置。以下示例演示了如何创建具有特定内存组配置的实例。

```python
memory_bank = client.memory_banks.create(
    managed_semantic_memory_config=managed_semantic_memory_config
)
```

### 自然语言记忆自定义配置

如需自定义记忆库提取自然语言记忆的方式，请在设置实例时配置提取行为。使用以下选项可自定义行为：

- [配置记忆主题](../../index.md#configure-memory-topics)：定义记忆库应视为有意义并持久保存的信息类型。记忆库只会持久保存符合这些记忆主题之一的信息。
- [提供少样本示例](../../index.md#configure-few-shots)：演示将记忆提取到记忆库的预期行为。
- [配置记忆视角](../../index.md#memory-perspective)：配置记忆应以第一人称（默认）还是第三人称生成。
- [配置整合](../../index.md#consolidation-customization)：配置记忆库在整合每个记忆候选时考虑的记忆修订版本数量。
- [应用自定义配置](../../index.md#apply-customization-config)：使用 `unstructured_memory_configs` 将自定义配置应用于实例。

您可以分两步自定义记忆库的提取行为：告知和展示。记忆主题*告诉*记忆库要持久保存哪些信息。少样本*展示*记忆库应将哪些类型的信息转化为特定记忆，帮助其学习您希望它理解的模式、细微差别和措辞。

您可以选择为不同的范围级别配置不同的行为。例如，对于会话级记忆有意义的主题可能对于用户级记忆（跨多个会话）没有意义。如需为特定部分记忆配置行为，请设置自定义配置的范围键。只有包含这些范围键的 `GenerateMemories` 请求才会使用该配置。您还可以省略 `scope_key` 字段来配置默认行为（适用于所有范围键集）。如果请求的范围键未与其他任何自定义配置的范围键完全匹配，则此配置将应用于该请求。

例如，`user_level_config` 仅适用于完全使用范围键 `user_id`（即 `scope={"user_id": "123"}`，不含其他键）的 `GenerateMemories` 请求。`default_config` 将适用于其他请求：

### 字典

```python
user_level_config = {
  "scope_keys": ["user_id"],
  "memory_topics": [...],
  "generate_memories_examples": [...]
}

default_config = {
  "memory_topics": [...],
  "generate_memories_examples": [...]
}

managed_semantic_memory_config = {
  "unstructured_memory_configs": [
    user_level_config,
    default_config
  ]
}
```

### 基于类

```python
from agentplatform.types import ManagedSemanticMemoryConfig
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig

user_level_config = CustomizationConfig(
  scope_keys=["user_id"],
  memory_topics=[...],
  generate_memories_examples=[...]
)

default_config = CustomizationConfig(
  memory_topics=[...],
  generate_memories_examples=[...]
)

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  unstructured_memory_configs=[
    user_level_config,
    default_config,
  ]
)
```

#### 配置记忆主题

“记忆主题”用于标识记忆库认为有意义并应作为[生成的记忆](generate-memories.md)保留的信息。记忆库支持两种类型的记忆主题：

- **托管式主题**：标签和说明由记忆库定义。您只需提供托管式主题的名称。例如，

  ### 字典

  ```python
  memory_topic = {
    "managed_memory_topic": {
      "managed_topic_enum": "USER_PERSONAL_INFO"
    }
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import ManagedTopicEnum
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

  memory_topic = MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO
      )
  )
  ```

  记忆库支持以下托管式主题：

  - **用户信息** (`USER_PERSONAL_INFO`)：与用户相关的重要信息，例如姓名、关系、爱好和重要日期。例如，“我在 Google 工作”或“我的结婚纪念日是 12 月 31 日”。
  - **用户偏好** (`USER_PREFERENCES`)：明确或隐含的喜好、厌恶、偏好的风格或图案。例如，“我喜欢中间的座位。”
  - **关键对话事件和任务结果** (`KEY_CONVERSATION_DETAILS`)：对话中的重要里程碑或结论。例如，“我预订了从 JFK 机场往返 SFO 机场的机票。我将于 2025 年 6 月 1 日出发，并于 2025 年 6 月 7 日返回。”
  - **明确的记忆 / 忘记指令** (`EXPLICIT_INSTRUCTIONS`)：用户明确要求代理记住或忘记的信息。例如，如果用户说“记住，我主要使用 Python”，记忆库会生成一条记忆，例如“我主要使用 Python”。

- **自定义主题**：在设置记忆库实例时，您可以自行定义标签和说明。它们将用于记忆库提取步骤的提示中。例如，

  ### 字典

  ```python
  memory_topic = {
    "custom_memory_topic": {
      "label": "business_feedback",
      "description": """Specific user feedback about their experience at
      the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
      staff friendliness, service speed, cleanliness, and any suggestions for
      improvement."""
      }
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic

  memory_topic = MemoryTopic(
    custom_memory_topic=CustomMemoryTopic(
      label="business_feedback",
      description="""Specific user feedback about their experience at
      the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
      staff friendliness, service speed, cleanliness, and any suggestions for
      improvement."""
    )
  )
  ```

  使用自定义主题时，建议同时提供[少样本示例](../../index.md#configure-few-shots)，以展示应如何从对话中提取记忆。

通过自定义，您可以任意组合使用记忆主题。例如，您可以使用部分可用的托管式记忆主题：

### 字典

```python
customization_config = {
  "memory_topics": [
    { "managed_memory_topic": { "managed_topic_enum": "USER_PERSONAL_INFO" } },
    { "managed_memory_topic": { "managed_topic_enum": "USER_PREFERENCES" } }
  ]
}
```

### 基于类

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

customization_config = CustomizationConfig(
  memory_topics=[
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)
      ),
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)
      ),
  ]
)
```

您还可以组合使用托管式主题和自定义主题（或仅使用自定义主题）：

### 字典

```python
customization_config = {
  "memory_topics": [
    { "managed_memory_topic": { "managed_topic_enum": "USER_PERSONAL_INFO" } },
    {
      "custom_memory_topic": {
        "label": "business_feedback",
        "description": """Specific user feedback about their experience at
the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
staff friendliness, service speed, cleanliness, and any suggestions for
improvement."""
        }
    }
  ]
}
```

### 基于类

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

customization_config = CustomizationConfig(
  memory_topics=[
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)
      ),
      MemoryTopic(
          custom_memory_topic=CustomMemoryTopic(
              label="business_feedback",
              description="""Specific user feedback about their experience at
the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
staff friendliness, service speed, cleanliness, and any suggestions for
improvement."""
          )
    )
  ]
)
```

#### 少样本示例

通过少样本示例，您可以向记忆库展示预期的记忆提取行为。例如，您可以提供示例输入对话，以及预期从该对话中提取的记忆。

我们建议始终使用包含自定义主题的少样本，以便记忆库了解预期行为。使用托管式主题时，由于记忆库会为每个主题定义示例，因此您可以选择不提供少样本。通过提供空的 `generated_memories` 列表来演示不应生成记忆的对话。

例如，您可以提供少样本示例，演示如何从客户消息中提取有关您业务的反馈：

### 字典

```python
example = {
    "conversationSource": {
      "events": [
        {
          "content": {
            "role": "model",
            "parts": [{ "text": "Welcome back to The Daily Grind! We'd love to hear your feedback on your visit." }] }
        },
        {
          "content": {
            "role": "user",
            "parts": [{ "text": "Hey. The drip coffee was a bit lukewarm today, which was a bummer. Also, the music was way too loud, I could barely hear my friend." }] }
        }
      ]
    },
    "generatedMemories": [
      {
        "fact": "The user reported that the drip coffee was lukewarm."
      },
      {
        "fact": "The user felt the music in the shop was too loud."
      }
    ]
}
```

### 基于类

```python
from google.genai.types import Content, Part
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExample as GenerateMemoriesExample
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSource as ConversationSource
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSourceEvent as ConversationSourceEvent
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleGeneratedMemory as ExampleGeneratedMemory

example = GenerateMemoriesExample(
    conversation_source=ConversationSource(
        events=[
            ConversationSourceEvent(
                content=Content(
                    role="model",
                    parts=[Part(text="Welcome back to The Daily Grind! We'd love to hear your feedback on your visit.")]
                )
            ),
            ConversationSourceEvent(
                content=Content(
                    role="user",
                    parts=[Part(text= "Hey. The drip coffee was a bit lukewarm today, which was a bummer. Also, the music was way too loud, I could barely hear my friend.")]
                )
            )
        ]
    ),
    generated_memories=[
        ExampleGeneratedMemory(
            fact="The user reported that the drip coffee was lukewarm."
        ),
        ExampleGeneratedMemory(
            fact="The user felt the music in the shop was too loud."
        )
    ]
)
```

您还可以提供不应生成任何记忆的对话示例，方法是为预期输出提供一个空列表 (`generated_memories`)：

### 字典

```python
example = {
    "conversationSource": {
        "events": [
          {
              "content": {
                  "role": "model",
                  "parts": [{ "text": "Good morning! What can I get for you at The Daily Grind?" }] }
          },
          {
              "content": {
                  "role": "user",
                  "parts": [{ "text": "Thanks for the coffee." }] }
          }
        ]
    },
    "generatedMemories": []
}
```

### 基于类

```python
from google.genai.types import Content, Part
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExample as GenerateMemoriesExample
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSource as ConversationSource
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSourceEvent as ConversationSourceEvent

example = GenerateMemoriesExample(
    conversation_source=ConversationSource(
        events=[
            ConversationSourceEvent(
                content=Content(
                    role="model",
                    parts=[Part(text="Welcome back to The Daily Grind! We'd love to hear your feedback on your visit.")]
                )
            ),
            ConversationSourceEvent(
                content=Content(
                    role="user",
                    parts=[Part(text= "Thanks for the coffee!")]
                )
            )
        ]
    ),
    generated_memories=[]
)
```

#### 内存视角

默认情况下，记忆会以第一人称生成（例如“我使用记忆库进行记忆管理”）。您可以使用 `enable_third_person_memories` 参数将记忆库配置为以第三人称生成记忆（例如，“用户使用记忆库进行内存管理”）。

### 字典

```python
customization_config = {
  "enable_third_person_memories": True
}
```

### 基于类

```python
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig

customization_config = CustomizationConfig(
    enable_third_person_memories=True
)
```

> **注意：**如果您[提供少样本示例](../../index.md#configure-few-shots)，请确保其视角与实例的配置视角一致。

#### 整合自定义

在[整合](generate-memories.md)期间，记忆库会确定如何将新获取的信息整合到现有记忆集中。记忆库会评估是添加新记忆、使用额外上下文更新现有记忆，还是删除过时的记忆。

为确保记忆的高质量和可靠性，记忆库可以选择分析记忆的历史记录，以区分长期趋势和一次性异常值。

默认情况下，记忆库只会将新信息与候选记忆的最新快照（[“记忆修订版本”](revisions.md)）进行比较。如需增加此分析的深度，请配置 `revisions_per_candidate_count` 参数。此参数定义了记忆库在整合过程中会考虑每个“候选记忆”（正在评估是否需要更新的特定记录）的多少个先前修订版本。

### 字典

```python
customization_config = {
  "consolidation_config": {
    "revisions_per_candidate_count": 10
  }
}
```

### 基于类

```python
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigConsolidationConfig as ConsolidationConfig

customization_config = CustomizationConfig(
    consolidation_config=ConsolidationConfig(
      revisions_per_candidate_count=10
    )
)
```

增加 `revisions_per_candidate_count` 会考虑提取信息的重复性，从而产生更一致且更可靠的记忆。不过，数量越多，整合过程中的 token 消耗量就越大。

#### 应用自定义配置

如需将自定义配置应用于记忆库实例，请在 `managed_semantic_memory_config` 的 `unstructured_memory_configs` 列表中提供这些配置：

### 字典

```python
managed_semantic_memory_config = {
  "unstructured_memory_configs": [customization_config],
  # Include other configurations (similarity search, generation, TTL)...
}
```

### 基于类

```python
from agentplatform.types import ManagedSemanticMemoryConfig

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  unstructured_memory_configs=[customization_config],
  # Include other configurations (similarity search, generation, TTL)...
)
```

### 相似度搜索配置

相似度搜索配置用于控制您的实例在相似度搜索中使用的嵌入模型。相似度搜索用于确定哪些记忆应作为[整合](generate-memories.md)的候选对象，以及用于[基于相似度搜索的记忆检索](fetch-memories.md#similarity-search)。如果未提供此配置，记忆库将使用 `text-embedding-005` 作为默认模型。

如果您预计用户对话会使用非英语语言，请使用支持多种语言的[模型](../../models/embeddings/get-text-embeddings.md)（例如 `gemini-embedding-2`、`gemini-embedding-001` 或 `text-multilingual-embedding-002`）来提高检索质量。

> **注意：**如果您使用 `gemini-embedding-2` 作为嵌入模型，则必须在模型的资源名称中使用以下位置之一：`global`、`us` 或 `eu`。记忆库不支持将区域级位置（例如 `us-central1`）用于 `gemini-embedding-2`。

### 字典

```python
similarity_search_config = {
    "embedding_model": "EMBEDDING_MODEL",
}
```

### 基于类

```python
from agentplatform.types import ManagedSemanticMemoryConfigSimilaritySearchConfig as SimilaritySearchConfig

similarity_search_config = SimilaritySearchConfig(
    embedding_model="EMBEDDING_MODEL"
)
```

替换以下内容：

- `EMBEDDING_MODEL`：用于相似度搜索的 Google 文本嵌入模型，格式为 `projects/{project}/locations/{location}/publishers/google/models/{model}`。

### 生成配置

生成配置用于控制使用哪个 LLM 来[生成记忆](generate-memories.md)，包括提取记忆以及将新记忆与现有记忆整合。

自 2026 年 6 月 29 日起，记忆库将使用 `gemini-3.5-flash` 作为默认模型。在该日期之前创建的实例使用 `gemini-2.5-flash`。

对于使用默认模型的新记忆库实例：

- `us` 多区域或 `us-*` 单区域（例如 us-central1）中的记忆库实例使用多区域 `us` Gemini 3.5 端点。
- `eu` 多区域或 `eu-*` 单区域（例如 europe-west2）中的记忆库实例使用多区域 `eu` Gemini 3.5 端点。
- 所有其他记忆库区域均使用全球 Gemini 3.5 端点。

对于在 2026 年 6 月 29 日之前使用默认模型创建的记忆库实例，如果所在区域没有可用的区域级 Gemini 2.5 端点，记忆库将使用 `global` Gemini 端点。

### 字典

```python
generation_config = {
  "model": "LLM_MODEL",
}
```

### 基于类

```python
from agentplatform.types import ManagedSemanticMemoryConfigGenerationConfig as GenerationConfig

generation_config = GenerationConfig(
  model="LLM_MODEL"
)
```

替换以下内容：

- `LLM_MODEL`：用于提取和整合记忆的 Google LLM 模型，格式为 `projects/{project}/locations/{location}/publishers/google/models/{model}`。

### 存留时间 (TTL) 配置

TTL 配置用于控制记忆库应如何动态设置记忆的过期时间。过期后，记忆将无法检索，并会被删除。

如果未提供配置，系统不会为创建或更新的记忆动态设置到期时间，因此除非手动设置记忆的到期时间，否则记忆不会过期。

您可以通过以下两种方式配置 TTL：

- **默认 TTL**：TTL 将应用于创建或更新记忆的所有操作，包括 `UpdateMemory`、`CreateMemory` 和 `GenerateMemories`。

  ### 字典

  ```python
  ttl_config = {
      "default_ttl": f"TTLs"
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig

  ttl_config = TtlConfig(
      default_ttl=f"TTLs"
  )
  ```

  替换以下内容：

  - `TTL`：TTL 的时长（以秒为单位）。对于更新后的记忆，新计算的到期时间（当前时间 + TTL）将覆盖记忆之前的到期时间。

- **精细（按操作）TTL**：TTL 根据创建或更新记忆的操作来计算。如果未针对给定操作设置此参数，则相应操作不会更新记忆的到期时间。

  ### 字典

  ```python
  ttl_config = {
      "granular_ttl": {
          "create_ttl": f"CREATE_TTLs",
          "generate_created_ttl": f"GENERATE_CREATED_TTLs",
          "generate_updated_ttl": f"GENERATE_UPDATED_TTLs"
      }
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfigGranularTtlConfig as GranularTtlConfig

  ttl_config = TtlConfig(
      granular_ttl_config=GranularTtlConfig(
          create_ttl=f"CREATE_TTLs",
          generate_created_ttl=f"GENERATE_CREATED_TTLs",
          generate_updated_ttl=f"GENERATE_UPDATED_TTLs",
      )
  )
  ```

  替换以下内容：

  - `CREATE_TTL`：使用 `CreateMemory` 创建的记忆的 TTL 时长（以秒为单位）。
  - `GENERATE_CREATED_TTL`：使用 `GenerateMemories` 创建的记忆的 TTL 时长（以秒为单位）。
  - `GENERATE_UPDATED_TTL`：使用 `GenerateMemories` 更新的记忆的 TTL 时长（以秒为单位）。新计算出的到期时间（当前时间 + TTL）将覆盖记忆之前的到期时间。

## 后续步骤

        快速入门

### [Memory Bank API 快速入门](api-quickstart.md)

开始使用 Memory Bank API 管理长期记忆。

        快速入门

### [智能体开发套件快速入门](adk-quickstart.md)

构建一个可回忆用户偏好设置的 ADK 智能体。
