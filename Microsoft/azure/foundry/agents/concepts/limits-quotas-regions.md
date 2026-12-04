# Quotas and limits for Microsoft Foundry Agent Service - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/limits-quotas-regions

Foundry Agent Service enforces quotas and limits on agent artifacts, file uploads, messages, and tool registrations. Understanding these limits helps you design applications that scale without hitting service boundaries. This article lists default limits, supported regions, compatible models, and guidance for handling limit errors.

Note

Foundry Agent Service is generally available (GA). Some sub-features are in public preview and might have different constraints.

Voice-based agents support real-time spoken conversations. For model configuration, see [Configure a voice agent](../how-to/configure-voice-agent.md). For publishing options, see [Publish and connect voice agent channels](../how-to/voice-agent-channels-publish.md).

## Prerequisites

- An Azure subscription.
- A [Microsoft Foundry project](../../how-to/create-projects.md).
- A deployed model compatible with Agent Service. Model and region availability can vary.

## Microsoft Copilot harness (preview)

The [Copilot harness](../how-to/use-tools-skills-copilot-harness.md) is available in a subset of the regions that support prompt agents. Networking, tool, and service support can be narrower than for prompt agents generally.

| Area | Support | Guidance |
| --- | --- | --- |
| Supported regions | Australia East, Brazil South, Canada Central, Canada East, Central US, East US, France Central, Germany West Central, Italy North, Japan East, Korea Central, North Central US, Norway East, Poland Central, Southeast Asia, South India, Spain Central, Sweden Central, UK South, West Europe, West US, and West US 3 | Use a supported region. |
| Models | Models that support reasoning and tool calling | Choose one available to prompt agents in your project region. |
| Bring your own model (BYOM) | Not supported | For an explanation of this capability, see [Bring your own model](../how-to/ai-gateway.md). |
| Harness built-in capabilities | File read, file write, shell, web, and subagents | Built-ins are enabled by default, subject to service and organizational policy. |
| Skills | Up to 50 top-level skill references | Skill names must be unique, use lowercase letters, digits, and hyphens, and be at most 64 characters. Each reference resolves to a positive immutable version. |
| Function tools | Non-strict function schemas with nonreserved names | Function names must be unique, can't contain the reserved separator `___`, and can't conflict with harness-managed tool names. `strict: true` isn't supported. |
| Workspace scope | Conversation-scoped | The harness uses a separate workspace for each conversation. Workspace state survives normal sandbox idle, resume, and replacement. Store important outputs in Foundry Files or another durable service. |
| Execution sandbox | Service-managed | Foundry manages sandbox allocation, idling, resumption, and replacement without changing the conversation. CPU, memory, and lifecycle settings aren't customer-configurable. |
| Network egress controls (preview) | Direct traffic from the harness execution environment | Attach an RAI policy with **Network** rules. Other prompt agents and model deployments aren't affected. Declared Foundry tools retain their own service network boundaries. |
| Foundry Memory | Not supported | Foundry Memory stores and memory tools aren't available. This limitation doesn't affect conversation history or files in the conversation's harness workspace. |
| Agent definition | Harness-managed settings | Don't specify `temperature`, `top_p`, `tool_choice`, `text.format`, or `text.verbosity`. |
| Invocation endpoint | Agent endpoint only | Project-level Responses requests aren't supported, even with an agent reference. See [endpoint examples and troubleshooting](../faq.md#which-endpoint-should-i-use-to-invoke-a-copilot-harness-agent-). |
| Response request | Harness-managed settings | Don't specify `max_output_tokens`, `max_tool_calls`, `parallel_tool_calls`, `truncation`, `context_management`, `top_logprobs`, `safety_identifier`, `prompt_cache_key`, `prompt_cache_retention`, `service_tier`, or `user`. |
| Session continuity | Conversation with stored responses | Every request requires a `conversation`. Omit `store` or set it to `true`; `store: false` and `previous_response_id` aren't supported. |
| Response deletion | Conversation-level cleanup | Individual `responses.delete` operations aren't supported. Delete the conversation instead; Foundry also cleans up its backing harness session. |
| Input and transport | Text, image, and file input over HTTP | `input_audio` and WebSocket `response.create` aren't supported. |

Unsupported fields and operations return an error instead of being ignored. For setup and troubleshooting, see [Use the Copilot harness with prompt agents](../how-to/use-tools-skills-copilot-harness.md).

## Supported regions

The following table shows regional support for the [Responses API](../../openai/how-to/responses.md), agents, and voice-based agents. It also shows support for private Class A IP address ranges.

For voice-based agents, the region must support Agent Service and the required Voice Live capabilities for the selected model and channel.

| Region | Responses API | Agents | Voice-based agents | Private VNet |
| --- | --- | --- | --- | --- |
| Australia East | Yes | Yes | Yes | Yes |
| Brazil South | Yes | Yes | Yes | Yes |
| Canada Central | Yes | Yes | Yes | Yes |
| Canada East | Yes | Yes | Yes | Yes |
| Central US | Yes | Yes | Yes | Yes |
| East US | Yes | Yes | Yes | Yes |
| East US 2 | Yes | Yes | Yes | Yes |
| France Central | Yes | Yes | Yes | Yes |
| Germany West Central | Yes | Yes | Yes | Yes |
| Italy North | Yes | Yes | Yes | Yes |
| Japan East | Yes | Yes | Yes | Yes |
| Japan West | Yes | Yes | Yes | Yes |
| Korea Central | Yes | Yes | Yes | Yes |
| North Central US | Yes | Yes | Yes | Yes |
| Norway East | Yes | Yes | Yes | Yes |
| Poland Central | Yes | Yes | No | Yes |
| South Africa North | Yes | Yes | Yes | Yes |
| South Central US | Yes | Yes | Yes | Yes |
| Southeast Asia | Yes | Yes | Yes | Yes |
| South India | Yes | Yes | Yes | Yes |
| Spain Central | Yes | Yes | No | Yes |
| Sweden Central | Yes | Yes | Yes | Yes |
| Switzerland North | Yes | Yes | Yes | Yes |
| Switzerland West | Yes | Yes | Yes | Yes |
| UAE North | Yes | Yes | Yes | Yes |
| UK South | Yes | Yes | Yes | Yes |
| West Central US | Yes | Yes | Yes | Yes |
| West Europe | Yes | Yes | Yes | Yes |
| West US | Yes | Yes | Yes | Yes |
| West US 3 | Yes | Yes | Yes | Yes |

Some Azure OpenAI models aren't available in every region. For details, see [Region availability for Foundry Models sold by Azure](../../foundry-models/concepts/models-sold-directly-by-azure-region-availability.md).

Important

Not all tools are available in every region. For example, file search isn't available in Italy North and Brazil South. For the full tool-by-region matrix, see Tool support by region and model.

### Regional support for private networking

When you use a private network configuration, such as a network-secured standard agent, the following regional requirements apply:

- **Foundry resource and virtual network region.** You must deploy the Foundry resource in the same region as its virtual network. You can deploy other Azure resources, such as Azure Cosmos DB, Foundry IQ (Azure AI Search), and Azure Storage, in different regions. Consider the cost implications of cross-region deployments.
- **Grounding with Bing Search.** Only the following regions are supported: West Europe, Canada East, Switzerland North, Spain Central, UAE North, Korea Central, Poland Central, Southeast Asia, West US, West US 2, West US 3, East US, East US 2, Central US, South India, Japan East, UK South, France Central, Norway East, Australia East, Canada Central, Sweden Central, South Africa North, Italy North, Brazil South.

For more information, see [Use a virtual network with Foundry Agent Service](../how-to/virtual-networks.md).

## Supported models

Agent Service supports Azure OpenAI models and several Foundry models sold by Azure. Model availability can change over time and varies by region. To see the full list of models you can deploy for your project and region, use the [Foundry portal](https://ai.azure.com/catalog/models?capabilities=agentsv2&amp;cid=learnDocs) model experience.

### Sovereign clouds

Foundry Agent Service is also available in Azure Government (US Gov Virginia and US Gov Arizona) with a subset of agent types and tools. For the full list of supported features, see [Foundry Agent Service feature availability in Azure Government](azure-government.md).

## Tool support by region and model

Region and model determine which tools are available to your agent. In the following tables, **Yes** means fully supported, **No** means not supported, and **Limited** means partial support that varies by tool configuration. Check individual tool documentation for details.

The following table shows which tools are available in each supported region. This table only accounts for service availability, so make sure the model you want to use is also available in the same region.

Click to expand

| Region | Agent2Agent | Foundry IQ | Browser Automation | Code Interpreter | Computer Use | Fabric Data Agent | File Search | Function | Grounding with Bing Custom Search | Grounding with Bing Search | Image Generation | MCP | OpenAPI | SharePoint | Web Search |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Australia East | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Brazil South | yes | yes | yes | yes | no | yes | no | no | yes | yes | yes | yes | yes | yes | yes |
| Canada Central | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Canada East | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Central US | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| East US | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| East US 2 | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| France Central | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Germany West Central | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Italy North | yes | yes | yes | yes | no | yes | no | yes | yes | yes | yes | yes | yes | yes | yes |
| Japan East | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Japan West | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Korea Central | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| North Central US | yes | yes | yes | yes | no | yes | yes | no | yes | yes | yes | yes | yes | yes | yes |
| Norway East | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Poland Central | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| South Africa North | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| South Central US | yes | yes | yes | yes | no | yes | yes | no | yes | yes | yes | yes | yes | yes | yes |
| Southeast Asia | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| South India | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Spain Central | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Sweden Central | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Switzerland North | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Switzerland West | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| UAE North | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| UK South | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| West Central US | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| West Europe | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| West US | yes | yes | yes | yes | no | yes | yes | no | yes | yes | yes | yes | yes | yes | yes |
| West US 3 | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |

The following table shows which tools each model supports. For the image generation tool, you need both the `gpt-image-1` model and a large language model (LLM) as the orchestrator in the same Microsoft Foundry project.

Click to expand

| Model | Agent2Agent | Foundry IQ | Azure Functions | Grounding Bing Custom | Grounding Bing Search | Browser Automation | Code Interpreter | Computer Use | Fabric Data Agent | File Search | Functions | Image Generation | MCP | OpenAPI | SharePoint | Web Search | Work IQ (preview) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cohere-command-r | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| Cohere-command-r-plus | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| DeepSeek-R1-0528 | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| DeepSeek-V3-0324 | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| DeepSeek-V3.1 | No | No | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| FW-DeepSeek-V3.1 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-DeepSeek-V3.2 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-GLM-4.7 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-GLM-5 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-GLM-5.1 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-GPT-OSS-120B | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Kimi-K2-Instruct-0905 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Kimi-K2-Thinking | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Kimi-K2.5 | No | No | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Kimi-K2.6 | No | No | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-MiniMax-M2.5 | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Qwen3.5-122B-A10B | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| FW-Qwen3.5-397B-A17B | No | Yes | No | No | No | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes |
| GROK-4-20-REASONING | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| Llama-3.3-70B-Instruct | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| Llama-4-Maverick-17B-128E-Instruct-FP8 | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| Llama-4-Scout-17B-16E-Instruct | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| MAI-DS-R1 | Yes | No | No | No | No | Yes | Yes | No | No | Yes | Yes | No | Yes | No | No | No | No |
| Meta-Llama-3.1-405B-Instruct | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| Mistral-large-2407 | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| codex-mini | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| computer-use-preview | No | No | No | No | No | No | No | Yes | No | No | No | No | No | No | No | No | No |
| gpt-35-turbo | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-4 | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | Yes |
| gpt-4.1 | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-4.1-mini | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-4.1-nano | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-4.5-preview | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-4o | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-4o-mini | Yes | No | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5 | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| gpt-5-chat | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | Yes |
| gpt-5-codex | No | No | No | No | No | No | Yes | No | No | Yes | No | No | Yes | No | No | No | Yes |
| gpt-5-mini | No | No | No | No | No | No | Yes | No | No | Yes | No | No | Yes | No | No | Yes | Yes |
| gpt-5-nano | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | Yes |
| gpt-5-pro | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-5.1 | No | Yes | Yes | No | Yes | No | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.1-chat | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-5.1-codex | No | No | No | No | No | No | Yes | No | No | Yes | No | No | Yes | No | No | No | Yes |
| gpt-5.1-codex-max | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-5.1-codex-mini | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| gpt-5.2 | No | Yes | Yes | No | Yes | No | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.2-chat | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | No | Yes | Yes |
| gpt-5.2-codex | No | No | No | No | No | No | Yes | No | No | Yes | No | No | Yes | No | No | No | Yes |
| gpt-5.3-chat | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.3-codex | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.4 | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.4-mini | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.4-nano | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.4-pro | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-5.5 | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-chat-latest | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | Yes | Yes | Yes | Yes | Yes |
| gpt-oss-120b | No | No | No | No | No | No | Yes | No | No | Yes | Yes | No | Yes | No | No | No | Yes |
| grok-3 | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-3-mini | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4 | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| grok-4-1-fast-non-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4-1-fast-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4-20-non-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4-20-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4-fast-non-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| grok-4-fast-reasoning | No | Yes | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| mistral-small-2503 | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| model-router | No | No | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes |
| o1 | No | Yes | No | Yes | No | Yes | Yes | No | No | Yes | Yes | No | Yes | No | Yes | Yes | Yes |
| o1-mini | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| o1-preview | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| o3 | Yes | Yes | No | Yes | No | Yes | Yes | No | Yes | Yes | Yes | No | Yes | Yes | No | Yes | Yes |
| o3-deep-research | No | No | No | No | No | No | No | No | No | No | No | No | Yes | No | No | Yes | Yes |
| o3-mini | Yes | No | No | Yes | Yes | Yes | Yes | No | Yes | Yes | No | No | No | No | No | No | Yes |
| o3-pro | No | No | No | No | No | No | Yes | No | No | Yes | No | No | No | No | No | No | No |
| o4-mini | Yes | No | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes | No | Yes | No | Yes | Yes | Yes |

## Troubleshooting

### A model or version isn't available in your region

- Confirm you selected the right tab for your deployment type (global standard vs. provisioned).
- Try a different region that supports the model and Responses API.
- If you're using gpt-5 models, [registration](https://aka.ms/openai/gpt-5/2025-08-07) is required. Access is granted according to Microsoft's eligibility criteria.

### A tool isn't available in your region

- Not all tools are supported in every region. For example, file search isn't available in Italy North and Brazil South.
- Check the tool support by region and model table to confirm availability before you deploy.
- If a tool isn't available, choose a supported region or use a different tool.

### Provisioned throughput deployment fails

- Confirm you have enough PTUs available in the region.
- Review [Provisioned throughput](../../openai/concepts/provisioned-throughput.md) and [Spillover traffic management](../../openai/how-to/spillover-traffic-management.md).

### Agent receives rate-limit (429) errors

- If the error code is `session_quota_exceeded`, stop sessions that don't need active compute, delete sessions whose state is no longer needed, or request a limit increase.
- If the error code is `regional_session_quota_exceeded`, retry with exponential backoff or use another region. If the error persists create an Azure support request.
- Implement exponential backoff with jitter in your application retry logic.
- For sustained high-throughput workloads, consider provisioned throughput deployments.
- Review [Azure OpenAI quotas and limits](../../openai/quotas-limits.md) for your deployment's tokens-per-minute and requests-per-minute caps.

## How Agent Service enforces limits

Foundry Agent Service enforces limits in two places:

- **Agent Service limits.** Limits for agent and thread artifacts, such as file uploads, vector store attachments, message counts, and tool registration.
- **Model limits.** Quotas and rate limits for the model deployments your agents call.

The artifacts these limits govern are stored in either Microsoft-managed storage or your own Azure resources, depending on your setup.

## Where Agent Service stores your data

Where your agent data lives depends on which setup option you choose. The setup option also determines which resources the quotas and limits in this article apply to.

- **Basic setup** stores agent state in secure, Microsoft-managed storage that's logically separated. This is the default when you don't configure your own resources.
- **Standard setup** stores agent state in customer-managed, single-tenant Azure resources in your own subscription, which gives you full control over data residency and access.

| Data type | Basic setup | Standard setup |
| --- | --- | --- |
| Files, uploads, and attachments | Microsoft-managed storage | Azure Storage (Blob Storage) |
| Vector stores, embeddings, and retrieval indexes | Microsoft-managed vector search | Foundry IQ |
| Threads, conversation history, messages, and agent definitions | Microsoft-managed storage | Azure Cosmos DB |

[Capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings) tell Agent Service where to store and process file uploads, vector stores, and conversation history. To store agent data in your own resources, see [Standard agent setup](standard-agent-setup.md).

Conversation data retention depends on your setup:

- **Basic setup** stores conversations, conversation items, and responses in Microsoft-managed Azure Cosmos DB for 60 days, then automatically deletes them. Requests for expired conversations return `404`, as intended.
- **Standard setup** stores conversation data in the `run-state-v1` container in your Azure Cosmos DB account. The default TTL is 60 days. Because you own the Cosmos DB resource, you can change the TTL.

Deleted conversation data can't be recovered. To keep conversation history longer, keep a copy in your application or use standard setup and change the TTL for your `run-state-v1` container. This guidance covers conversation data, not files or vector stores.

Foundry Agent Service endpoints are regional, and data is stored in the same region as the endpoint. For more information, see the [Azure data residency documentation](https://azure.microsoft.com/explore/global-infrastructure/data-residency/#overview).

## Project connection limit

Each Foundry project supports a maximum of 120 connections. For more information, see [Add a new connection to your project](../../how-to/connections-add.md#connection-limit).

## Hosted-agent image and storage limits

The service measures image size after converting the container image to a disk image. This size can differ from the compressed size shown in Azure Container Registry. Memory and saved-file storage have separate limits.

| CPU | Memory | Maximum image size after conversion |
| --- | --- | --- |
| 0.25 vCPU | 0.5 GiB | 2 GiB |
| 0.5 vCPU | 1 GiB | 3 GiB |
| 1 vCPU | 2 GiB | 5 GiB |
| 2 vCPU | 4 GiB | 20 GiB |
| 4 vCPU | 8 GiB | 40 GiB |
| 8 vCPU | 16 GiB | 40 GiB |
| 16 vCPU | 32 GiB | 40 GiB |

The maximum image size is 40 GiB at 4, 8, and 16 vCPU. Keep images small when possible to reduce deployment time.

| Storage limit | Value | Scope |
| --- | --- | --- |
| New persistent session data volume | At most 100 GiB | The platform determines the allocation. The image and CPU tier can leave a smaller volume. |

The container image and `$HOME` come from the same per-session storage budget, so a larger image leaves less space for `$HOME`. The image itself isn't stored in `$HOME`. For an example of how this space is divided, see [Session storage](hosted-agents.md#session-storage).

## Default service limits

Agent Service applies a per-subscription limit to concurrent hosted agent sessions in each region. This limit includes sessions across all Foundry accounts and projects in the subscription and region. A session counts toward the quota while its compute is being provisioned or is running. An idle or stopped session retains its persisted state but doesn't count toward the quota. Resuming it requires available quota.

| Concurrent hosted agent sessions | Regions |
| --- | --- |
| 5,000 | East US 2 |
| 2,000 | Canada Central, Japan East, North Central US, South Africa North, Southeast Asia, Sweden Central, and West US 3 |
| 1,000 | All other regions where hosted agents are available |

These values are the default limits. To request a higher concurrent session limit, [create an Azure support request](https://learn.microsoft.com/en-us/azure/azure-portal/supportability/how-to-create-azure-support-request). In the request, specify the subscription, region, and expected number of concurrent sessions. Limit increases depend on the available regional capacity.

The following table lists default limits enforced by the Agent Service. These limits apply to all Foundry projects regardless of subscription type or region.

| Limit name | Limit value |
| --- | --- |
| Maximum number of files per agent/thread | 10,000 |
| Maximum file size that can be uploaded for prompt agents | 512 MB |
| Maximum size for all uploaded files for agents | 300 GB |
| Maximum file size in tokens for attaching to a vector store | 2,000,000 tokens |
| Maximum number of messages per thread | 100,000 |
| Maximum size of `text` content per message | 1,500,000 characters |
| Maximum number of tools registered per agent | 128 |
| Maximum number of versions per agent | 1,000 |

The Agent Service limits in this table are fixed and apply uniformly across all subscription types. Rate limiting for model calls is applied at the model deployment level; see [Azure OpenAI quotas and limits](../../openai/quotas-limits.md) for model-specific rate limits.

Voice-based agents can also incur voice-session, audio, channel, or Voice Live limits.

| Voice-based agent limit or setting | Value |
| --- | --- |
| Maximum voice session duration | 60 minutes |
| Stored voice conversations and Microsoft-managed audio retention | 60 days |

## Limit error reference

When you exceed a limit, the Agent Service returns an error. Handle these errors gracefully in your application.

| Error scenario | HTTP status | Error code | Recommended action |
| --- | --- | --- | --- |
| File too large | 400 | `file_size_exceeded` | Split content into smaller files |
| Vector store token limit | 400 | `token_limit_exceeded` | Reduce file content or split files |
| Thread message cap | 400 | `message_limit_exceeded` | Create a new thread |
| Message content too large | 400 | `content_size_exceeded` | Use file search for large content |
| Too many tools | 400 | `tool_limit_exceeded` | Remove unused tools |
| Rate limit exceeded | 429 | `rate_limit_exceeded` | Implement exponential backoff |
| Concurrent session quota exceeded | 429 | `session_quota_exceeded` | Stop sessions that don't need active compute, delete sessions whose state is no longer needed, or request a limit increase |
| Regional session capacity exceeded | 429 | `regional_session_quota_exceeded` | Retry with exponential backoff or use another region |
| Delegated subnet has no available IP addresses | 429 | `subnet_exhausted` | Stop sessions that don't need active compute, or configure a larger subnet |
| Too many agent versions | 400 | `UserError` | Delete older versions, then create a new version. This error is terminal—retrying the same create call without deleting versions keeps failing. |

For example:

- **File exceeds the maximum size.** Uploading the file fails. Split the content into smaller files or reduce file size before you upload.
- **Vector store token limit.** Attaching a file to a vector store fails if the file exceeds the token limit. Reduce the file content or split it into multiple files.
- **Thread message cap.** Adding messages can fail after a thread reaches the message limit. Create a new thread for a new conversation, or archive and rotate threads as part of your application design.
- **Message content size.** Creating a message can fail if the `text` content is too large. Send smaller messages, or move large content into files and use file search.
- **Tool registration cap.** Creating or updating an agent can fail if you register too many tools. Register only the tools you need, and prefer fewer, reusable tools.
- **Rate limit exceeded.** API calls to the model deployment are throttled. Implement exponential backoff with jitter.
- **Concurrent session quota exceeded.** Creating or resuming a hosted agent session fails when the subscription reaches its concurrent session limit in the region. Stop sessions that don't need active compute, delete sessions whose persisted state is no longer needed, or request a limit increase.
- **Regional session capacity exceeded.** Creating or resuming a hosted agent session fails when the region has insufficient capacity. Retry with exponential backoff or use another region.
- **Delegated subnet has no available IP addresses.** Creating or resuming a hosted agent session fails when the delegated subnet is out of addresses. Stop sessions that don't need active compute, or configure a larger subnet before retrying.
- **Agent version cap.** Creating a version fails once an agent reaches 1,000 versions. The service returns HTTP 400 with the message `Maximum number of agent versions (1000) exceeded. Please delete older versions before creating new ones.` This error is terminal, not a transient one, so don't retry the same call. Delete versions you no longer need to free capacity immediately, then create the new version.

For file search scenarios, see [Vector stores for file search](vector-stores.md) for guidance on managing vector store growth.

## Best practices to stay within limits

Use the following practices to reduce limit-related failures:

- **Keep files small and focused.** Prefer multiple smaller documents over a single large document.
- **Avoid very large messages.** Put long content in uploaded files and query it by using file search.
- **Plan for long conversations.** Treat threads as conversation history and rotate to new threads when conversations become very long.
- **Register only required tools.** Remove unused tools from agent definitions.
- **Manage agent versions.** Each agent allows up to 1,000 versions. Delete or rotate versions you no longer need as part of your deployment pipeline to stay well under the cap, and don't retry create calls that fail with the version-cap error until you free capacity.
- **Monitor usage trends.** Track agent activity by using [Foundry Agent Service metrics](../../observability/how-to/how-to-monitor-agents-dashboard.md) to identify growth before you hit limits.

## Model quotas and rate limits

Agents follow the quotas and rate limits for the model deployments they use.

For current model quotas and limits, see:

- [Azure OpenAI quotas and limits](../../openai/quotas-limits.md).
- [Microsoft Foundry Models quotas and limits](../../foundry-models/quotas-limits.md).

To view or request more model quota, see [Manage and increase quotas for resources with Microsoft Foundry (Foundry projects)](../../how-to/quota.md).

## Request a limit increase

The limits in this article are default values for Foundry Agent Service. If your workload requires higher limits:

- **Model quotas.** You can request increases for model deployment quotas. See [Manage and increase quotas for resources with Microsoft Foundry](../../how-to/quota.md).
- **Hosted agent session quotas.** To request a higher concurrent session limit, [create an Azure support request](https://learn.microsoft.com/en-us/azure/azure-portal/supportability/how-to-create-azure-support-request). Specify the subscription, region, and expected number of concurrent sessions.
- **Agent Service limits.** The file, message, and tool limits listed in this article are fixed service limits and can't be increased. Design your application to work within these constraints by using the best practices described earlier.