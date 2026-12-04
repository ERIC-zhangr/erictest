# Get started with LangChain and LangGraph with Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain

Use the `langchain-azure-ai` package as the entry point for building LangChain, LangGraph, and Deep Agents applications with Microsoft Foundry capabilities. This article gives you a high-level map of the package so you can start quickly, then move to the right deep-dive documentation for each capability.

## Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A [Foundry project](../create-projects.md).
- The **Foundry User** role on the Foundry project (least-privilege role for

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

    development). If you also create or manage resources, use **Contributor** or **Owner** as needed. For details, see [Role-based access control for Microsoft Foundry](../../concepts/rbac-foundry.md).
- Python 3.11 or later.
- Azure CLI signed in (`az login`) so `DefaultAzureCredential` can authenticate.

Tip

This article mentions support for **Microsoft Foundry (new)**, which uses version `azure-ai-projects>=2.0`. If you are using Foundry classic, use `langchain-azure-ai[v1]` instead.

## Install the package

Install the base package:

```bash
pip install -U langchain-azure-ai azure-identity
```

Install optional extras based on your scenario:

```bash
pip install -U "langchain-azure-ai[tools]"
pip install -U "langchain-azure-ai[opentelemetry]"
pip install -U "langchain-azure-ai[hosting]"
```

- Use `[tools]` if your app uses tools from the namespace `langchain_azure_ai.tools.*`, like Document Intelligence.
- Use `[opentelemetry]` if you want tracing integration via OpenTelemetry.
- Use `[hosting]` to host LangGraph agents on Foundry Agent Service.

## Choose integration building blocks

Use this map to pick the right namespace for your solution:

| Capability | Namespace | Typical use |
| --- | --- | --- |
| Foundry Agent Service | `langchain_azure_ai.agents` | Build managed agent nodes to build complex graph and flows for LangGraph and LangChain. [See detailed examples](langchain-agents.md). |
| LangGraph hosting | `langchain_azure_ai.agents.hosting` | Host compiled LangChain, LangGraph, and Deep Agents graphs on Foundry Agent Service with Responses or Invocations protocols. [See detailed examples](langchain-hosted-agents.md). |
| Middleware (Content Safety and Memory) | `langchain_azure_ai.agents.middleware` | Apply Foundry Content Safety guardrails ([middleware guide](langchain-middleware.md)) or extract and retrieve long-term memories with `AzureAIMemoryMiddleware` ([memory guide](langchain-memory.md)). |
| Chat models | `langchain_azure_ai.chat_models` | Call OpenAI-compatible models (`AzureAIOpenAIApiChatModel`) and Anthropic Claude models (`AzureAIAnthropicChatModel`) deployed in Foundry. [See detailed examples](langchain-models.md). |
| Decision models | `langchain_azure_ai.decisions` | Classify structured state with Microsoft Decision and Azure OpenAI Decisions models. [See detailed examples](langchain-models.md#use-decision-models). |
| Embeddings | `langchain_azure_ai.embeddings` | Call embedding models from the catalog and generate vectors for search, retrieval, and ranking workflows. [See detailed examples](langchain-models.md#use-embedding-models). |
| Vector stores | `langchain_azure_ai.vectorstores` | Use Foundry IQ (Azure AI Search) and Cosmos DB vector integrations. |
| Retrievers | `langchain_azure_ai.retrievers` | Run retrieval over Azure-backed indexes and stores. |
| Chat history stores | `langchain_azure_ai.chat_history` | Persist and replay chat history across sessions. Use memory-powered histories to retrieve consolidated past chat history. [See detailed examples](langchain-memory.md). |
| Tools | `langchain_azure_ai.tools` | Add Azure tools such as Document Intelligence, Vision, health text analytics, and Logic Apps. [See the `langchain_azure_ai.tools` API reference](https://reference.langchain.com/python/langchain-azure-ai/tools). |
| Foundry Toolbox | `langchain_azure_ai.tools` | Load managed tools and skills from a Foundry Toolbox through a single MCP endpoint. [See detailed examples](langchain-toolbox.md). |
| Callbacks and tracing | `langchain_azure_ai.callbacks` | Capture run events and emit OpenTelemetry traces. [See detailed examples](langchain-traces.md). |
| Query constructors | `langchain_azure_ai.query_constructors` | Build backend-specific query filters for retrieval scenarios. |
| Document loaders | `langchain_azure_ai.document_loaders` | Load documents and media with [Content Understanding examples](https://github.com/langchain-ai/langchain-azure/blob/main/libs/azure-ai/docs/content_understanding_loader_demo.ipynb). |

See the section Learn each capability in detail for specific walkthroughs.

## Connect with project endpoints and credentials

Many `langchain-azure-ai` classes support connecting through a Foundry project endpoint. Set `AZURE_AI_PROJECT_ENDPOINT` once, then reuse it across supported classes.

```bash
export AZURE_AI_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
```

When you use `project_endpoint`, authentication uses Microsoft Entra ID and Azure RBAC on the project.

API keys are for direct service endpoints, such as `/openai/v1`.

```bash
export OPENAI_BASE_URL="https://<resource>.services.ai.azure.com/openai/v1"
export OPENAI_API_KEY="<your-key>"
```

### Example: Use Foundry Models

Once the environment variables are configured, you can use a model by:

```python
from langchain.chat_models import init_chat_model

model = init_chat_model("azure_ai:gpt-5.2")
```

You can also configure clients specifically. As an example, let's see `AzureAIOpenAIApiChatModel` as a representative pattern:

```python
import os

from azure.identity import AzureCliCredential, DefaultAzureCredential
from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel

# Option A: Use a Foundry project endpoint (Microsoft Entra ID required).
model_from_project = AzureAIOpenAIApiChatModel(
  project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
  credential=DefaultAzureCredential(),
  model="gpt-5.2",
)

# Option B: Use a service endpoint directly with an API key.
model_from_endpoint = AzureAIOpenAIApiChatModel(
  endpoint=os.environ["OPENAI_BASE_URL"],
  credential=os.environ["OPENAI_API_KEY"],
  model="gpt-5.2",
)

# Option C: Use a different credential strategy.
model_with_cli_credential = AzureAIOpenAIApiChatModel(
  endpoint=os.environ["OPENAI_BASE_URL"],
  credential=AzureCliCredential(),
  model="gpt-5.2",
)
```

**What this snippet does:** Shows the same model initialized from a Foundry project endpoint or from a direct service endpoint, and shows how to swap credentials.

You can apply the same pattern to tools. For example, `AzureAIDocumentIntelligenceTool` can use the project endpoint and `DefaultAzureCredential` without extra configuration when `AZURE_AI_PROJECT_ENDPOINT` is set:

```python
from langchain_azure_ai.tools import AzureAIDocumentIntelligenceTool

document_tool = AzureAIDocumentIntelligenceTool()
```

### How `DefaultAzureCredential` works

`DefaultAzureCredential` tries several Microsoft Entra ID credential sources in order and uses the first one that works. Common sources are environment variables, managed identity, developer tools, and Azure CLI.

Use `DefaultAzureCredential` as the default for local development and deployed workloads. If you need stricter control, replace it with a specific credential such as `AzureCliCredential` for local-only development or `ManagedIdentityCredential` for production workloads in Azure.

The same project-endpoint pattern is also used by other classes.

## Learn each capability in detail

Start with these guides in this documentation set:

- [Use Foundry Models with LangChain and LangGraph](langchain-models.md)
- [Use Foundry Content Safety middleware](langchain-middleware.md)
- [Use Foundry Agent Service with LangGraph](langchain-agents.md)
- [Use Foundry Toolbox with LangChain](langchain-toolbox.md)
- [Host LangGraph agents as Foundry hosted agents](langchain-hosted-agents.md)
    - To learn why you should host LangGraph on Foundry, read the [hosting blog post](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/hosting-your-langgraph-application-on-microsoft-foundry-agents/4573342).
    - To migrate an existing graph, follow the [LangGraph-to-Foundry migration guide](https://github.com/langchain-ai/langchain-azure/blob/main/libs/azure-ai/docs/hosting/host-langgraph-on-foundry.md).
- [Use Foundry Memory with LangChain and LangGraph](langchain-memory.md)
- [Use Foundry Observability to trace apps](langchain-traces.md)

Use these package resources for module-level details and updates:

- [Package overview](https://github.com/langchain-ai/langchain-azure/tree/main/libs/azure-ai) and [README](https://github.com/langchain-ai/langchain-azure/blob/main/libs/azure-ai/README.md).
- [LangChain Foundry provider docs](https://docs.langchain.com/oss/python/integrations/providers/azure_ai) and [API reference for `langchain-azure-ai`](https://reference.langchain.com/python/langchain-azure-ai).

## Find samples

Use these repositories to find examples for your scenario:

- [LangChain Azure SDK samples](https://github.com/langchain-ai/langchain-azure/tree/main/samples) for SDK integrations and hosting.
- [SDK notebooks](https://github.com/langchain-ai/langchain-azure/tree/main/libs/azure-ai/docs) for models, Agent Service, Content Safety, and Content Understanding.
- [Foundry LangGraph samples](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/langgraph) for resource configuration and hosted-agent deployment.