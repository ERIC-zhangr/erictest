# Foundry Agent Service frequently asked questions - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/faq

Find answers to common questions about Foundry Agent Service.

If you can't find answers to your questions in this article and you still need help, see [Foundry Tools support and help options](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-support-options). Foundry Agent Service is part of Foundry Tools.

For getting started, see:

- [What is Foundry Agent Service?](overview.md)
- [Set up your environment](environment-setup.md)
- [Quotas and limits](concepts/limits-quotas-regions.md)

## Setup and access

### What's the difference between basic setup and standard setup?

**Basic setup** stores agent state in Microsoft-managed resources.

**Standard setup** stores agent data (threads, files, and vector stores) in your Azure resources that you declare through capability settings.

To compare setup options and choose the right one, see [Set up your environment](environment-setup.md#choose-your-setup) and [Configure agent capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings).

### What permissions (RBAC roles) do I need?

Role requirements depend on what you're doing. Common roles include:

- **Foundry Account Owner**: Create accounts and projects
- **Foundry User**: Create and edit agents
- **Role Based Access Control Administrator** (or **Owner**): Required for standard setup to assign roles to connected resources

For standard setup, you also need the `Microsoft.Authorization/roleAssignments/write` permission.

For complete role requirements, see [Required permissions](environment-setup.md#required-permissions) and [Role-based access control (RBAC) in Microsoft Foundry](../concepts/rbac-foundry.md).

### Where should I start if I'm new to Foundry Agent Service?

Start with [Set up your environment](environment-setup.md), then create your first agent.

- [Quickstart: Create a new agent](../quickstarts/get-started-code.md)
- New Foundry experience: [Quickstart: Get started with agents in code](../quickstarts/get-started-code.md)

### What are voice-first agents?

Voice-first agents are a type of prompt agent for real-time spoken conversations. Use them when users speak to the agent and hear spoken responses instead of primarily typing and reading text.

Voice-first agents use the same core Agent Service concepts as other prompt agents, including projects, saved agent versions, tools, identity, tracing, and monitoring. They can also have voice-specific model, audio, channel, and preview availability requirements.

For more information, see [How voice-based agents work](overview.md#how-voice-based-agents-work).

## General

### Do you store any data used in the Foundry Agent Service API?

Yes. Foundry Agent Service is a stateful API, which means that it retains data. Two types of data are stored in the Foundry Agent Service API:

- **Stateful entities**: Conversations and responses created during usage.
- **Files and vector stores**: Data uploaded during Foundry Agent Service setup or as part of a response generation.

To learn how conversations and responses work, see [Agent runtime components](concepts/runtime-components.md).

### Where is this data stored?

- **Basic setup**: Data is stored in a secure, Microsoft-managed storage account that's logically separated.
- **Standard setup**: Data is stored in your own Azure resources, so you have full ownership and control:
    - **Azure Storage**: Files and attachments
    - **Azure Cosmos DB**: Threads and conversation history
    - **Foundry IQ (Azure AI Search)**: Vector stores

To learn about setup options that control where data is stored, see [Set up your environment](environment-setup.md#choose-your-setup).

### How long is conversation data stored?

Conversation data retention depends on your setup:

- **Basic setup**: Foundry Agent Service stores conversations, conversation items, and stored responses in Microsoft-managed Azure Cosmos DB for 60 days, then automatically deletes them. Requests for expired conversations return `404`, as intended.
- **Standard setup**: Foundry Agent Service stores conversation data in the `run-state-v1` container in your Azure Cosmos DB account. The default TTL is 60 days. Because you own the Cosmos DB resource, you can change the TTL.

Deleted conversation data can't be recovered. To keep conversation history longer, keep a copy in your application or use standard setup and change the TTL for your `run-state-v1` container. This guidance covers conversation data, not files or vector stores.

For concepts and terminology (for example, conversation and response), see [Agent runtime components](concepts/runtime-components.md).

### Does Foundry Agent Service support CMK encryption?

- Basic setup supports Microsoft-managed keys only.
- Standard setup supports customer-managed keys (CMKs).

For coverage details across Foundry capabilities, see [Customer-managed key encryption in Microsoft Foundry](../concepts/customer-managed-keys.md).

### Does Microsoft use my data for training models?

No, Microsoft doesn't use your data for training models. For more information, see the [Responsible AI documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/responsible-ai/openai/data-privacy).

### Where is data stored geographically?

Foundry Agent Service endpoints are regional, and data is stored in the same region as the endpoint. For more information, see the [Azure data residency documentation](https://azure.microsoft.com/explore/global-infrastructure/data-residency/#overview).

### How am I charged for Foundry Agent Service?

- You're charged for inference cost (input and output) of the base model that you're using for each agent (for example, gpt-4-0125). If you created multiple agents, you're charged for the base model attached to each agent.
- If you enabled the Code Interpreter tool, you're charged for its use per session. For example, if your agent calls Code Interpreter simultaneously in two threads, this activity creates two Code Interpreter sessions. Each of those sessions is charged.

    By default, each session is active for one hour. If your user keeps giving instructions to Code Interpreter in the same thread for up to one hour, you pay this fee only once.
- File search is billed based on the vector storage that you use.

For more information, see the [pricing page](https://azure.microsoft.com/pricing/details/ai-foundry/).

### Is there any additional pricing or quota for using Foundry Agent Service?

Charges and limits depend on the models, tools, storage, and runtime capabilities that your agent uses. Review the [Microsoft Foundry pricing page](https://azure.microsoft.com/pricing/details/ai-foundry/) and [Agent Service limits, quotas, and regional support](concepts/limits-quotas-regions.md).

## Microsoft Copilot harness

### What is the Copilot harness for prompt agents?

The Copilot harness is an optional managed runtime for prompt agents. Your resource remains a prompt agent and uses the Responses API. Foundry operates the harness and execution environment, so you don't deploy or maintain harness code.

For supported tools, skills, limits, and setup guidance, see [Use the Copilot harness with prompt agents](how-to/use-tools-skills-copilot-harness.md).

### Which endpoint should I use to invoke a Copilot harness agent?

Use the **agent's endpoint**, not the project's Responses endpoint. A Foundry project contains agents and other resources. The project endpoint identifies the project; the agent endpoint identifies a specific saved agent within it.

**Use for invocation**

For a resource named `my-resource`, a project named `my-project`, and an agent named `my-agent`, use the URL format that your client requires:

| URL format | Agent URL |
| --- | --- |
| OpenAI client base URL | `https://my-resource.services.ai.azure.com/api/projects/my-project/agents/my-agent/endpoint/protocols/openai` |
| Full Responses request URL | `https://my-resource.services.ai.azure.com/api/projects/my-project/agents/my-agent/endpoint/protocols/openai/responses` |

The OpenAI client appends operation paths such as `/responses` to the base URL. Replace the example names with your own values.

Warning

**Don't use for invocation:** The project-level Responses URL isn't supported for Copilot harness agents:

`https://my-resource.services.ai.azure.com/api/projects/my-project/openai/responses`

Including an agent reference in the request body doesn't make that route supported.

**SDK setup**

Initialize the Foundry SDK with your project endpoint, such as `https://my-resource.services.ai.azure.com/api/projects/my-project`, then select an agent-scoped client by agent name. For example:

- **Python:** Use `project.get_openai_client(agent_name=FOUNDRY_AGENT_NAME)`.
- **.NET:** Use `GetProjectResponsesClientForAgentEndpoint(...)`. Passing an agent reference to `GetProjectResponsesClientForAgent(...)` alone doesn't select the agent endpoint.

If you receive HTTP 400 with the following message, change the invocation client or URL to use the agent endpoint:

```text
Managed harness agents can only be called through
the agent endpoint route:
/agents/<agentName>/endpoint/protocols/openai/responses.
```

For complete SDK examples, including the required conversation, see [Invoke and verify the agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness?pivots=sdk#invoke-and-verify-the-agent).

### Where does the Copilot harness run?

Foundry operates the harness and execution environment. Data can leave Foundry when you configure an external tool, connection, or endpoint, according to that service's terms and data-handling practices.

### Can I bring my own model to the Copilot harness?

[Bring your own model (BYOM)](how-to/ai-gateway.md) isn't currently supported with the Copilot harness.

### Can I change the harness on an existing prompt agent?

No. During the initial public preview, you select the Copilot harness when you create a new prompt agent. You can't switch an existing agent or change the harness by creating another version.

### What happens to existing conversations when I change the selected agent version?

Conversation history remains available when the selected agent version changes.

With the default prompt-agent behavior, the next response uses the selected version. With the Copilot harness, a new conversation uses the selected version immediately. An already-running execution environment isn't restarted, so capabilities initialized when it started can continue using the previous version. After the environment goes idle, the next interaction replaces it with the selected version and continues the same conversation. If the selected version can't be applied, the interaction fails instead of silently using another version.

Start a new conversation when you need a clean version boundary. For version-selection guidance, see [Configure and share your agent](how-to/configure-agent.md#traffic-routing).

### Can I use skills with the Copilot harness?

Yes. A prompt agent that uses the Copilot harness can reference a versioned skill in the same Foundry project or discover skills attached to a compatible toolbox. For setup and versioning guidance, see [Use skills in Foundry](how-to/tools/skills.md). For harness compatibility and limitations, see [Use the Copilot harness with prompt agents](how-to/use-tools-skills-copilot-harness.md).

### Where is the Copilot harness available?

Region, client, tool, networking, and quota support can be narrower than Agent Service generally. See [Copilot harness limits and availability](concepts/limits-quotas-regions.md#microsoft-copilot-harness-preview).

## Tools and integrations

### Where can I learn about tools like Code Interpreter and File Search?

Start with [Toolbox overview](concepts/toolbox-overview.md), then see the tool-specific guidance:

### How do I bring my own storage, Azure Cosmos DB, or Foundry IQ (Azure AI Search) for agent data?

Declare those resources in the capability settings on your Foundry account or project.

- How-to: [Configure agent capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings)
- How-to: [Use your own resources](how-to/use-your-own-resources.md)

## Monitoring and operations

### How do I monitor Foundry Agent Service?

To understand usage and monitoring options, see [Metrics](../observability/how-to/how-to-monitor-agents-dashboard.md) and [Monitor the service](../observability/how-to/how-to-monitor-agents-dashboard.md).

### What should I do for business continuity and disaster recovery (BCDR)?

Agent Service BCDR guidance depends on your setup and the resources you provision. For the current guidance, see [Foundry Agent Service disaster recovery](../how-to/agent-service-disaster-recovery.md).

## Virtual networking

### What is virtual network isolation?

Virtual networks help secure inbound and outbound access to your Azure resources. You achieve network isolation through virtual network integrations in Azure.

For Agent Service private networking requirements and limitations, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md).

### Why do I need subnet delegation?

Agent Service networking uses Azure Container Apps. When you deploy into your virtual network, you must use a dedicated subnet delegated to `Microsoft.App/environments`.

For details, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md) and [Virtual network configuration](https://learn.microsoft.com/en-us/azure/container-apps/custom-virtual-networks?tabs=workload-profiles-env#subnet).

### What regions support virtual network isolation?

Region availability for virtual network isolation can change. For the current supported regions and limitations, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md).

### What class range is supported for public or private Class A, B, and C subnets?

Only private IP ranges are supported:

- **Class A**: 10.0.0.0/8
- **Class B**: 172.16.0.0/12
- **Class C**: 192.168.0.0/16

Public IP ranges aren't supported for agent subnets.

### What is the minimum size for the agent subnet, and how many IPs should I use?

The minimum delegated agent subnet size is /27. For production workloads with substantial combined networking demand, use /24 or larger as a starting point.

Planned capacity for hosted agent sessions depends on the delegated subnet size. Use the [hosted-session capacity table](concepts/agents-networking-deep-dive.md#subnet-size-and-concurrent-sessions) and account for project-level networking and upgrade headroom. The estimates don't apply to prompt agents, and regional service quotas apply separately.

For sizing guidance and how IPs are consumed, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md) and [Virtual network configuration](https://learn.microsoft.com/en-us/azure/container-apps/custom-virtual-networks?tabs=workload-profiles-env#subnet).

### What is the minimum and recommended address range for virtual networks in Foundry Agent Service?

As long as the agent subnet and private endpoints have address space, the address range for virtual networks can be anything.

### Can I use peered virtual networks? Can I have resources in different virtual networks?

Yes. The virtual network is in your subscription, and you should be able to peer with any virtual network. But data transfer is costly, so we don't recommend it. The requirement is that all resources must be in the same region as the Microsoft Foundry resource.

### Do I need to add any FQDNs to an allow list if I'm using an Azure firewall?

Yes. Allow the required fully qualified domain names (FQDNs) for managed identity as described in [Use Azure Firewall with Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/use-azure-firewall), or allow the `AzureActiveDirectory` service tag.

For Agent Service private networking guidance, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md).

### Can multiple Microsoft Foundry resources reuse the virtual network?

Yes, multiple Microsoft Foundry resources can reuse the same virtual network. However, each Foundry resource requires its own dedicated agent runtime subnet—the agent subnet can't be shared across multiple Foundry resources.

### Does the virtual network need to be in the same resource group as Foundry?

They don't need to be in the same resource group, but they do need to be in the same region.

### What additional configuration do I need if I want to add tools to my agents?

If you're using a network-secured setup, some tools require additional configuration, such as private endpoints and resource connections.

For the current guidance and limitations, see [How to use a virtual network with Foundry Agent Service](how-to/virtual-networks.md).