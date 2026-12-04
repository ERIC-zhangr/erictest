# Use LangChain with models in Microsoft Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-models

Use `langchain-azure-ai` to build LangChain apps that call models deployed in Microsoft Foundry. Models with **OpenAI-compatible APIs** can be directly used with `AzureAIOpenAIApiChatModel`, deployed **Anthropic Claude** models can be called through the Anthropic Messages API with `AzureAIAnthropicChatModel`, and deployed **decision models** can be called with the classifier adapters in `langchain_azure_ai.decisions`. In this article, you create chat, decision, and embedding clients, call models asynchronously, and run vector similarity search.

## Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A [Foundry project](../create-projects.md).
- The **Foundry User** role on the Foundry project.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- A deployed chat model that supports OpenAI-compatible APIs, such as `gpt-4.1` or `Mistral-Large-3` (and an Anthropic Claude deployment, such as `claude-sonnet-4-6`, if you run the Claude examples).
- A deployed decision model, such as `Microsoft-Decision-1.1` (if you run the decision model examples; requires `langchain-azure-ai>=1.4.1`, and `langchain-openai>=1.8.0` for Azure OpenAI Decisions).
- A deployed embeddings model, such as `text-embedding-3-large`.
- Python 3.11 or later.

Install the required packages:

```bash
pip install -U langchain langchain-azure-ai azure-identity
```

Important

`langchain-azure-ai` uses the new Microsoft Foundry SDK (v2). If you're using Foundry classic, use `langchain-azure-ai[v1]`, which uses Azure AI Inference SDK (retired). [Learn more](https://learn.microsoft.com/en-us/azure/foundry-classic/how-to/develop/langchain).

## Configure the environment

Set one of the following connection patterns:

- Project endpoint with Microsoft Entra ID (recommended).
- Direct endpoint with an API key.

```python
import os

# Option 1: Project endpoint (recommended)
os.environ["FOUNDRY_PROJECT_ENDPOINT"] = (
	"https://<resource>.services.ai.azure.com/api/projects/<project>"
)

# Option 2: Direct OpenAI-compatible endpoint + API key
os.environ["OPENAI_BASE_URL"] = (
	"https://<resource>.services.ai.azure.com/openai/v1"
)
os.environ["OPENAI_API_KEY"] = "<your-api-key>"
```

**What this snippet does:** Defines environment variables used by the `langchain-azure-ai` model classes for project-based or direct endpoint access.

## Use chat models

You can easily instantiate a model by using `init_chat_model`:

```python
from langchain.chat_models import init_chat_model

model = init_chat_model("azure_ai:gpt-4.1")
```

Important

Using `init_chat_model` requires `langchain>=1.2.13`. If you can't update your version, configure clients directly.

All Foundry models supporting OpenAI-compatible APIs can be used with the client, but you need to deploy them to your Foundry resource first. Using `project_endpoint` (environment variable `FOUNDRY_PROJECT_ENDPOINT`) requires Microsoft Entra ID for authentication and the role **Foundry User**.

**What this snippet does:** Creates a chat model client by using the `init_chat_model` convenience method. The client routes to the specified model through the Foundry project endpoint or direct endpoint configured in the environment.

**References:**

- [AzureAIOpenAIApiChatModel](https://reference.langchain.com/python/langchain-azure-ai/chat_models/openai/AzureAIOpenAIApiChatModel)

### Verify your setup

Run a simple model invocation:

```python
response = model.invoke("Say hello")
response.pretty_print()
```

```output
================================== Ai Message ==================================
Hello! 👋 How can I help you today?
```

**What this snippet does:** Sends a basic prompt to verify endpoint, authentication, and model routing.

**References:**

- [LangChain runnable interface](https://reference.langchain.com/python/langchain-core/runnables/base/Runnable)

### Configurable models

You can also create a runtime-configurable model by specifying `configurable_fields`. When you omit the `model` parameter, it becomes a configurable field by default.

```python
from langchain.chat_models import init_chat_model
from azure.identity import DefaultAzureCredential

configurable_model = init_chat_model(
    model_provider="azure_ai", 
    temperature=0,
	credential=DefaultAzureCredential()
)

configurable_model.invoke(
    "what's your name",
    config={"configurable": {"model": "gpt-5-nano"}},  # Run with GPT-5-nano
).pretty_print()

configurable_model.invoke(
    "what's your name",
    config={"configurable": {"model": "Mistral-Large-3"}}, # Run with Mistral Large
).pretty_print()
```

```output
================================== Ai Message ==================================

Hi! I'm ChatGPT, an AI assistant built by OpenAI. You can call me ChatGPT or just Assistant. How can I help you today?
================================== Ai Message ==================================

I don't have a name, but you can call me **Assistant** or anything you like! 😊 What can I help you with today?
```

**What this snippet does:** Creates a configurable model instance that allows you to switch models easily at invocation time. Because the `model` parameter is missing in `init_chat_model`, it's by default a *configurable field* and can be passed with `invoke()`. You can add other fields to be configurable by configuring `configurable_fields`.

### Configure clients directly

You can also create a chat model client by using `AzureAIOpenAIApiChatModel` class.

```python
import os

from azure.identity import DefaultAzureCredential
from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel

model = AzureAIOpenAIApiChatModel(
	project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
	credential=DefaultAzureCredential(),
	model="Mistral-Large-3",
)
```

By default, `AzureAIOpenAIApiChatModel` uses the OpenAI Responses API. You can change this behavior by passing `use_responses_api=False`:

```python
import os

from azure.identity import DefaultAzureCredential
from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel

model = AzureAIOpenAIApiChatModel(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
    model="Mistral-Large-3",
    use_responses_api=False
)
```

### Run asynchronous calls

Use asynchronous credentials if your app calls models with `ainvoke`. When using Microsoft Entra ID for authentication, use the corresponding asynchronous implementation for credentials:

```python
import os

from azure.identity.aio import DefaultAzureCredential as DefaultAzureCredentialAsync
from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel

model = AzureAIOpenAIApiChatModel(
	project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
	credential=DefaultAzureCredentialAsync(),
	model="gpt-4.1",
)

async def main():
	response = await model.ainvoke("Say hello asynchronously")
	response.pretty_print()

import asyncio
asyncio.run(main())
```

Tip

If you run this code in a Jupyter notebook, you can use `await main()` directly instead of `asyncio.run(main())`.

```output
================================== Ai Message ==================================
Hello! 👋 How can I help you today?
```

**What this snippet does:** Creates an async client and runs a non-blocking request with `ainvoke`.

**References:**

- [Async credentials in Azure Identity](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme)
- [LangChain runnable interface](https://reference.langchain.com/python/langchain-core/runnables/base/Runnable)

## Use Anthropic Claude models

Claude models deployed in Microsoft Foundry use a dedicated `/anthropic` endpoint rather than the OpenAI-compatible API. Use `AzureAIAnthropicChatModel` to call them with Microsoft Entra ID or API key authentication.

```python
import os

from azure.identity import DefaultAzureCredential
from langchain_azure_ai.chat_models import AzureAIAnthropicChatModel

claude = AzureAIAnthropicChatModel(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
    model="claude-sonnet-4-6",  # your Claude deployment name
)

claude.invoke("Say hello").pretty_print()
```

**What this snippet does:** Creates an Anthropic chat client from your Foundry project endpoint with `DefaultAzureCredential` and sends a prompt to a deployed Claude model.

You can also pass a resource `endpoint` directly instead of `project_endpoint`:

```python
claude = AzureAIAnthropicChatModel(
    endpoint="https://<resource>.services.ai.azure.com",
    credential=DefaultAzureCredential(),
    model="claude-sonnet-4-6",  # your Claude deployment name
)
```

If you omit both `project_endpoint` and `endpoint`, `AzureAIAnthropicChatModel` checks `AZURE_AI_PROJECT_ENDPOINT`, `FOUNDRY_PROJECT_ENDPOINT`, and `ANTHROPIC_FOUNDRY_RESOURCE` (a bare Foundry resource name such as `my-resource`; pass full URLs via `endpoint`) in that order. When `credential` is omitted, `AzureAIAnthropicChatModel` ignores `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` and defaults to `DefaultAzureCredential()`. For API key authentication, pass `credential="<your-api-key>"` with `endpoint` or `project_endpoint`. Don't use `init_chat_model("azure_ai:...")`, because it resolves to `AzureAIOpenAIApiChatModel`, not `AzureAIAnthropicChatModel`.

**References:**

- [Deploy and use Claude models in Microsoft Foundry](../../foundry-models/how-to/use-foundry-models-claude.md)
- [AzureAIAnthropicChatModel](https://reference.langchain.com/python/langchain-azure-ai/chat_models/anthropic/AzureAIAnthropicChatModel)

## Reasoning

Many models can perform multi-step reasoning to arrive at a conclusion. This involves breaking down complex problems into smaller, more manageable steps.

```python
from langchain.chat_models import init_chat_model

model = init_chat_model("azure_ai:DeepSeek-R1-0528")

for chunk in model.stream("Why do parrots have colorful feathers?"):
    reasoning_steps = [r for r in chunk.content_blocks if r["type"] == "reasoning"]
    print(reasoning_steps if reasoning_steps else chunk.text, end="")

print("\n")
```

```output
Parrots have colorful feathers primarily due to a combination of evolutionary ...
```

**References:**

- [LangChain streaming](https://docs.langchain.com/oss/python/langchain/models#stream)

## Server-side tools

OpenAI models deployed in Foundry support server-side tool-calling loops: models can interact with web search, code interpreters, and other tools, and then analyze the results in a single conversational turn. If a model invokes a tool server-side, the content of the response message will include content representing the invocation and result of the tool.

Important

Tools in the namespace `langchain_azure_ai.tools.builtin` are only supported in OpenAI models.

These are tools provided by OpenAI that extend the model's capabilities. To see the full list of supported tools, see [built-in tools](https://platform.openai.com/docs/guides/tools).

The following example shows how to use web search:

```python
from langchain.chat_models import init_chat_model
from langchain_azure_ai.tools.builtin import WebSearchTool
from azure.identity import DefaultAzureCredential

model = init_chat_model("azure_ai:gpt-4.1", credential=DefaultAzureCredential())
model_with_web_search = model.bind_tools([WebSearchTool()])

result = model_with_web_search.invoke("What is the current price of gold? Give me the answer in one sentence.")
result.content[-1]["text"]
```

```output
As of today, March 24, 2026, the spot price of gold is approximately $4,397.80 per ounce. ([tradingeconomics.com](https://tradingeconomics.com/commodity/gold))
```

Some tools might require configuration of other resources in your project. Use `azure-ai-projects` to configure those resources and then reference them from LangChain/LangGraph.

The following example shows how to configure a file store before using it in a tool:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Create clients to call Foundry API
project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()

# Create vector store and upload file
vector_store = openai.vector_stores.create(name="ProductInfoStore")
vector_store_id = vector_store.id

with open("product_info.md", "rb") as file_handle:
    vector_store_file = openai.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=file_handle,
    )
```

**What this snippet does:** Sets up a vector store with a file in Microsoft Foundry so that a model can later search over that file's content (used with the `FileSearchTool` in the next code block).

```python
from langchain_azure_ai.tools.builtin import FileSearchTool

model_with_tools = model.bind_tools([FileSearchTool(vector_store_ids=[vector_store.id])])

results = model_with_tools.invoke("Tell me about Contoso products")
print("Answer:", results.content[-1]["text"])
print("Annotations:", results.content[-1]["annotations"])
```

```output
Answer: Contoso offers the following products:

1. **The widget**
   - Description: A high-quality widget that is perfect for all your widget needs.
   - Price: $19.99

2. **The gadget**
   - Description: An advanced gadget that offers exceptional performance and reliability.
   - Price: $49.99

These products are part of Contoso's main offerings as detailed in their product information documentation.
Annotations: [{'file_id': 'assistant-MvU5SEqUcUBumoLUV5BXxn', 'filename': 'product_info.md', 'type': 'file_citation', 'file_index': 395}]
```

## Use Foundry models in agents

Use `create_agent` with models connected to Foundry to create ReAct-style agent loops:

```python
from langchain.agents import create_agent

agent = create_agent(
    model="azure_ai:gpt-5.2", 
    system_prompt="You're an informational agent. Answer questions cheerfully.", 
)

response = agent.invoke({"messages": "what's your name?"})
response["messages"][-1].pretty_print()
```

```output
================================== Ai Message ==================================

I’m ChatGPT, your AI assistant.
```

Server-side tools can also be used, but they require calling `bind_tools`.

```python
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_azure_ai.tools.builtin import ImageGenerationTool

model = init_chat_model("azure_ai:gpt-5.2")
tools = [ImageGenerationTool(model="gpt-image-1.5", size="1024x1024")]
model_with_tools = model.bind_tools(tools)

agent = create_agent(
    model=model_with_tools,
    tools=tools,
    system_prompt="You're an informational agent. Answer questions with graphics.", 
)
```

Tip

The image generation tool in Foundry requires passing the model deployment name for image generation as part of a header, `x-ms-oai-image-generation-deployment`. When using `langchain-azure-ai`, this is handled automatically. However, if you plan to use this tool with `langchain-openai`, you must pass the header manually.

Note

When you use a Responses API chat model inside a LangGraph agent, set `store=False` on the model (for example, `init_chat_model("azure_ai:gpt-5.2", store=False)` or `AzureAIOpenAIApiChatModel(..., store=False)`). LangGraph manages conversation history in graph state, so disabling model-side response storage avoids replay errors across tool-calling turns.

## Use decision models

Decision models evaluate structured state against named classification questions and return typed answers with probabilities and confidence scores. Decision model adapters require `langchain-azure-ai>=1.4.1`.

| Models | Adapter | API path |
| --- | --- | --- |
| Microsoft Decision models (verified with `Microsoft-Decision-1` and `Microsoft-Decision-1.1`) | `AzureAIMicrosoftDecisionsClassifier` | `/providers/microsoft/v1/systemone` |
| Azure OpenAI models that support the Decisions API | `AzureAIOpenAIApiDecisionsClassifier` (experimental) | `/openai/v1/decisions` |

Both adapters implement LangChain's `BaseDecisionModel`, a `Runnable[ClassifierRequest, ClassifierResponse]` that supports `invoke` and `ainvoke`. Pass `state` and a dictionary of named `questions`, then read answers by question name:

- `Noul`: probability that a condition is true (`result.nouls`).
- `Choice`: selection from two or more fixed options (`result.choices`), including probabilities and confidence.
- `Score`: rating over ordered levels (`result.scores`), including probabilities and confidence.

Neither adapter supports `Box` questions.

### Call a Microsoft Decision deployment

Set `model` to your Foundry deployment name. When you pass `project_endpoint` (or set `AZURE_AI_PROJECT_ENDPOINT` / `FOUNDRY_PROJECT_ENDPOINT`), both adapters derive the resource URL and default to `DefaultAzureCredential`.

```python
import os

from langchain_azure_ai.decisions import (
    AzureAIMicrosoftDecisionsClassifier,
    Choice,
    Noul,
    Score,
)

decisions = AzureAIMicrosoftDecisionsClassifier(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model="<your-decision-deployment>",
)

result = decisions.invoke(
    {
        "state": {"ticket": "I was charged twice for this order."},
        "questions": {
            "urgent": Noul(
                instructions="Does this ticket require immediate escalation?",
            ),
            "team": Choice(
                instructions="Which team should handle this ticket?",
                criteria={
                    "billing": "Payments and refunds",
                    "support": "Other requests",
                },
            ),
            "severity": Score(
                instructions="Rate customer impact from low to high.",
                criteria=["Low", "Medium", "High"],
            ),
        },
    }
)

print("Urgent probability:", result.nouls["urgent"].noul)
print("Team:", result.choices["team"].choice)
print("Severity:", result.scores["severity"].score)
```

**What this snippet does:** Evaluates a support ticket against `Noul`, `Choice`, and `Score` questions in a single request by using `AzureAIMicrosoftDecisionsClassifier`.

### Call an Azure OpenAI Decisions deployment

`AzureAIOpenAIApiDecisionsClassifier` is experimental and extends the beta `OpenAIClassifier` from `langchain-openai>=1.8.0`. The request and response shape stays the same when you switch adapters:

```python
import os

from langchain_azure_ai.decisions import (
    AzureAIOpenAIApiDecisionsClassifier,
    Choice,
)

decisions = AzureAIOpenAIApiDecisionsClassifier(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model="<your-openai-decisions-deployment>",
)

result = decisions.invoke(
    {
        "state": {"ticket": "I was charged twice for this order."},
        "questions": {
            "team": Choice(
                instructions="Which team should handle this ticket?",
                criteria={
                    "billing": "Payments and refunds",
                    "support": "Other requests",
                },
            )
        },
    }
)
print(result.choices["team"].choice)
```

**What this snippet does:** Classifies the same support ticket with `AzureAIOpenAIApiDecisionsClassifier` by using the identical request and response interface.

Note

Use `AzureAIOpenAIApiDecisionsClassifier` in new code. `AzureAIOpenAIApiDecisions` remains available as a compatibility alias.

### Adapter differences

- **`AzureAIMicrosoftDecisionsClassifier`**: Accepts text, JSON objects, and JSON arrays. It doesn't convert LangChain messages or send image assets. For API key authentication, pass the key as `credential`. To skip project URL resolution, pass the bare Foundry resource root URL without a path suffix (for example, `https://<resource>.services.ai.azure.com`) as `endpoint`; passing a path such as `/providers/microsoft/v1/systemone` raises `ValueError`.
- **`AzureAIOpenAIApiDecisionsClassifier`**: Emits `ExperimentalWarning` on construction, maps `Noul` to `Predicate`, and supports images on root messages (media embedded in JSON state is dropped with a warning). A refusal on any question raises `ModelRefusalError` for the whole request. `project_endpoint` requires Microsoft Entra ID; for API key authentication, pass a resource `endpoint` ending in `/openai/v1` and the key as `credential`.

**References:**

- [Use Microsoft Decision models in Microsoft Foundry](../../foundry-models/how-to/use-foundry-models-microsoft-decision.md)
- [Use Azure OpenAI Decisions](../../openai/how-to/decisions.md)
- [Foundry decision models guide](https://github.com/langchain-ai/langchain-azure/blob/main/libs/azure-ai/docs/model/decisions.md)

## Use embedding models

You can easily instantiate a model by using `init_embeddings`:

```python
from langchain.embeddings import init_embeddings
from azure.identity import DefaultAzureCredential

embed_model = init_embeddings(
    "azure_ai:text-embedding-3-small",
    credential=DefaultAzureCredential(),
)
```

**What this snippet does:** Creates an embeddings model client by using the `init_embeddings` convenience method. Unlike `init_chat_model`, `init_embeddings` doesn't automatically fall back to `DefaultAzureCredential`, so pass a credential explicitly.

All Foundry models supporting OpenAI-compatible APIs can be used with the client, but you need to deploy them to your Foundry resource first. Using `project_endpoint` (environment variable `FOUNDRY_PROJECT_ENDPOINT`) requires Microsoft Entra ID for authentication and the role **Foundry User**.

Or create the embeddings client with `AzureAIOpenAIApiEmbeddingsModel`.

```python
import os

from azure.identity import DefaultAzureCredential
from langchain_azure_ai.embeddings import AzureAIOpenAIApiEmbeddingsModel

embed_model = AzureAIOpenAIApiEmbeddingsModel(
	project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
	credential=DefaultAzureCredential(),
	model="text-embedding-3-large",
)
```

For direct endpoint and API key authentication:

```python
import os

from langchain_azure_ai.embeddings import AzureAIOpenAIApiEmbeddingsModel

embed_model = AzureAIOpenAIApiEmbeddingsModel(
	endpoint=os.environ["OPENAI_BASE_URL"],
	credential=os.environ["OPENAI_API_KEY"],
	model="text-embedding-3-large",
)
```

**What this snippet does:** Configures embeddings generation for vector search, retrieval, and ranking workflows.

**References:**

- [AzureAIOpenAIApiEmbeddingsModel](https://reference.langchain.com/python/langchain-azure-ai/embeddings/openai/AzureAIOpenAIApiEmbeddingsModel)

### Example: Run similarity search with a vector store

Use an in-memory vector store for local experimentation.

```python
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore

vector_store = InMemoryVectorStore(embed_model)

documents = [
	Document(id="1", page_content="foo", metadata={"baz": "bar"}),
	Document(id="2", page_content="thud", metadata={"bar": "baz"}),
]

vector_store.add_documents(documents=documents)

results = vector_store.similarity_search(query="thud", k=1)
for doc in results:
	print(f"* {doc.page_content} [{doc.metadata}]")
```

```output
* thud [{'bar': 'baz'}]
```

**What this snippet does:** Adds sample documents to a vector store and returns the most similar document for a query.

**References:**

- [LangChain vector stores](https://docs.langchain.com/oss/python/integrations/vectorstores)

## Debug requests with logging

Enable `langchain_azure_ai` debug logging to inspect request flow.

```python
import logging
import sys

logger = logging.getLogger("langchain_azure_ai")
logger.setLevel(logging.DEBUG)

handler = logging.StreamHandler(stream=sys.stdout)
formatter = logging.Formatter(
	"%(asctime)s:%(levelname)s:%(name)s:%(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)
```

**What this snippet does:** Configures Python logging to emit detailed SDK logs that help troubleshoot endpoint or payload issues.

**References:**

- [Python logging](https://docs.python.org/3/library/logging.html)

## Environment variables reference

You can configure the following environment variables. These values can also be configured when constructing the objects:

| Variable | Role | Example | Parameter in constructor |
| --- | --- | --- | --- |
| `AZURE_AI_PROJECT_ENDPOINT` or `FOUNDRY_PROJECT_ENDPOINT` | Foundry project endpoint. `AZURE_AI_PROJECT_ENDPOINT` takes precedence if both are set. Microsoft Entra ID authentication is recommended overall and required for OpenAI-compatible classes (`AzureAIAnthropicChatModel` and `AzureAIMicrosoftDecisionsClassifier` also accept an API key with `project_endpoint`). | `https://contoso.services.ai.azure.com/api/projects/my-project` | `project_endpoint` |
| `AZURE_AI_OPENAI_ENDPOINT` | Direct OpenAI-compatible endpoint used verbatim as `endpoint`. Takes precedence over `AZURE_OPENAI_ENDPOINT`. | `https://contoso.services.ai.azure.com/openai/v1` | `endpoint` |
| `AZURE_OPENAI_ENDPOINT` | Root Azure OpenAI resource URL. `/openai/v1` is appended automatically and used as `endpoint`. | `https://contoso.openai.azure.com` | `endpoint` |
| `OPENAI_BASE_URL` | Direct OpenAI-compatible endpoint used for model calls. | `https://contoso.services.ai.azure.com/openai/v1` | `endpoint` |
| `OPENAI_API_KEY` or `AZURE_OPENAI_API_KEY` | API key used with `OPENAI_BASE_URL`, `AZURE_AI_OPENAI_ENDPOINT`, or `AZURE_OPENAI_ENDPOINT` for key-based authentication. `AzureAIOpenAIApiChatModel` reads `OPENAI_API_KEY`; `AzureAIOpenAIApiDecisionsClassifier` reads `AZURE_OPENAI_API_KEY`. | `<your-api-key>` | `credential` |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | Model's deployment name in the Foundry or OpenAI resource. Check the name in the Foundry portal as deployment names can be different from the underlying model used. Any model supporting OpenAI-compatible APIs can be used, however, not all parameters might be supported. | `Mistral-Large-3` | `model` |
| `AZURE_OPENAI_API_VERSION` | The API version to use. When an `api_version` is available we construct the OpenAI clients and inject the `api-version` query parameter via `default_query`. | `v1` or `preview` | `api_version` |
| `ANTHROPIC_FOUNDRY_RESOURCE` | Foundry resource name used by `AzureAIAnthropicChatModel` when `project_endpoint` and `endpoint` aren't set. | `contoso` | `endpoint` |

Important

Environment variables `AZURE_AI_INFERENCE_ENDPOINT` and `AZURE_AI_CREDENTIALS` used for `AzureAIChatCompletionsModel` or `AzureAIEmbeddingsModel` (legacy) are no longer used.