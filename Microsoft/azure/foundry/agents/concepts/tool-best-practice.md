# Tool best practices for Microsoft Foundry Agent Service - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/tool-best-practice

When you build agents in Microsoft Foundry Agent Service, tools extend what your agent can do—retrieving information, calling APIs, and connecting to external services. This article helps you configure tools effectively, control when the agent calls them, and keep your data secure.

Tip

In your agent instructions, describe what each tool is for and when to use it. For example:

`When you need information from my indexed documents, use File Search. When you need to call an API, use the OpenAPI tool. When a tool call fails or returns no results, explain what happened and ask a follow-up question.`

## Prerequisites

- Access to a Foundry project in the Foundry portal with the **Azure AI Developer** role or equivalent permissions.
- A model deployed in the same project.
- Any required connections configured for the tools you plan to use (for example, Foundry IQ (Azure AI Search), SharePoint, or Bing grounding).
- A model and project region that both support the tool. See [Tool support by region and model](limits-quotas-regions.md#tool-support-by-region-and-model).

## Configure and validate tool usage

- Organize tools and connections in a toolbox. See [Create and manage a toolbox in Foundry](../how-to/tools/toolbox.md).
- Review traces to confirm when your agent calls tools and to inspect tool inputs and outputs. For setup guidance, see [Set up tracing for Foundry agents](../../observability/how-to/trace-agent-setup.md).

## Improve tool-calling reliability

### Design tools for voice-based prompt agents

Voice-based prompt agents use tools during a live audio conversation, so tool latency and response length affect the caller's experience. Keep tool descriptions concise, return only the information the agent needs to answer the current request, and provide a short spoken progress response when a tool call takes time.

- Use native function tools when the connected client must perform the action.
- Use MCP or toolbox tools when the agent service or Voice Live integration performs the tool call.
- Set `tool_choice` deliberately for opening or other time-sensitive turns. Use `none` when the agent should speak without calling a tool, `auto` when the model decides, or `required` when a tool call is necessary.
- Test interruptions and tool failures in a live voice session. The agent should remain usable when a caller speaks while a tool is running or when a tool returns no result.

For setup, see [Quickstart: Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).

### Control tool calling with `tool_choice`

Use `tool_choice` for the most deterministic control over tool calling.

- `auto`: The model decides whether to call tools.
- `required`: The model must call one or more tools.
- `none`: The model doesn't call tools.

For details, see `tool_choice` in the [Foundry project REST reference](https://ai.azure.com/api-reference/responses).

### Write effective tool instructions

- Keep instructions specific and consistent with your tool setup.
- Tell the model what each tool is for.
- If you have multiple tools that overlap, add a decision rule (for example, "Use File Search before Web Search for internal content.").

## Secure tool usage

Tools send and receive data outside the model. Reduce security and privacy risks with these practices:

- Treat tool outputs as untrusted input and validate critical values before acting on them.
- Validate structured outputs against an expected schema, allow only known fields and operations, and require user approval before consequential actions.
- Send only the information required to complete the task.
- Don't include keys, tokens, or other credentials in prompts.
- Avoid logging secrets in traces or application logs.
- If you connect to non-Microsoft services (for example, third-party MCP servers), review the data handling considerations in [Create and manage a toolbox in Foundry](../how-to/tools/toolbox.md).
- If you need centralized routing and policy enforcement for MCP tools, see [Tools governance with AI Gateway (preview)](../how-to/tools/governance.md).

## Troubleshooting

Use these checks to resolve common issues:

- **Your agent doesn't call a tool**:
    - Confirm the tool is attached to the agent.
    - Confirm the model supports the tool.
    - If you need deterministic behavior, set `tool_choice` to `required`.
    - Review traces to confirm whether the model produced a tool call.
- **Tool calls return empty or irrelevant results**:
    - Improve tool descriptions and agent instructions.
    - For retrieval tools, ensure your data is ingested and searchable.
- **Tool calls fail**:
    - Verify tool configuration and authentication.
    - For MCP and OpenAPI tools, validate the endpoint is reachable and returns expected responses.
- **Foundry returns a "tool not supported" error even though the tables show support**:
    - Tool availability requires support from **both** the model and the region. Check the [region availability table](limits-quotas-regions.md#tool-support-by-region-and-model) for your region and the [model support table](limits-quotas-regions.md#tool-support-by-region-and-model) for your model. If either table shows `No`, the tool can't run, even if the other table shows `Yes`.
    - Confirm the model is actually deployed in the project and region you're targeting. A model that supports a tool in general might not be deployed in every region.
    - Try a different region or a different model deployment that supports the tool. For example, code interpreter doesn't run in regions that show `no` for Code Interpreter (such as `southcentralus` and `spaincentral`), regardless of which model you use.

## FAQ

**How do I validate whether a tool was called?**

Review traces to confirm whether your agent called a tool and to inspect tool inputs and outputs. For setup guidance, see [Set up tracing for Foundry agents](../../observability/how-to/trace-agent-setup.md).

**How do I make tool usage more reliable?**

Start with clear tool instructions. If you need deterministic tool calling, use `tool_choice`. For details, see Control tool calling with `tool_choice`.