# Manage agents at scale in Microsoft Foundry Control Plane - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-manage-agents

Microsoft Foundry Control Plane provides centralized management and observability for agents that run across supported platforms and infrastructures. By using Foundry Control Plane, you can manage agents that are distributed across multiple projects within a subscription.

This article explains how to view your agent inventory, monitor agent health, and investigate available observability data by using the Foundry portal.

## Prerequisites

- An Azure account with an active subscription. If you don't have one, create a [free Azure account, which includes a free trial subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../how-to/create-projects.md).

- [Application Insights configured](monitoring-across-fleet.md#configure-monitoring) for observability metrics (optional but recommended).

## Agent inventory

The **Fleet** page provides a searchable inventory of supported assets across projects within the selected scope. This inventory brings together critical metadata and health indicators, so you can assess and act on your AI estate efficiently.

Foundry Control Plane automatically discovers supported agents within resources in the selected scope and displays them on the **Agents** tab. To view them, select **Manage** &gt; **Fleet** &gt; **Agents**.

[![Screenshot of the Fleet Agents inventory showing status, policy impact, invocations, errors, token usage, and cost.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/fleet-agents-inventory.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/fleet-agents-inventory.png#lightbox)

The following information appears:

| Column | Description |
| --- | --- |
| **Asset** | The name of the agent or agentic resource. |
| **Status** | The reported agent status. |
| **Policy impact** | The reported policy result, such as **Meets policy** or **Doesn't meet policy**. |
| **Invocations** | The reported invocation count. |
| **Error incidents** | The reported error-incident count, not an error-rate percentage. |
| **Token usage** | The reported token consumption. |
| **Cost** | The displayed cost estimate, not a billing record. |
| **Cost trend** | The displayed cost-change indicator, when available. |
| **Project** | The associated Foundry project. |
| **Created by** | The creator shown in the inventory. |

Unavailable values don't mean zero activity or compliance. Available metrics depend on the selected scope, time range, telemetry, and permissions.

### Permissions model

Foundry Control Plane automatically discovers agents that you can access. Because Foundry Control Plane aggregates information across resources within the selected scope, different users might see different agents listed on the **Fleet** page, depending on their access level on each resource.

The agents you see depend on your role assignments across resources in the selected scope. For task-specific permissions, see [Role-based access control for Microsoft Foundry](../concepts/rbac-foundry.md).

## Supported agent platforms

Foundry Control Plane automatically discovers agents in the following platforms:

- Foundry agents, including [prompt-based agents](../agents/overview.md), [workflows](../agents/concepts/workflow.md), and [hosted agents](../agents/concepts/hosted-agents.md)
- [Azure SRE Agent](https://learn.microsoft.com/en-us/azure/sre-agent/)
- [Azure Logic Apps agent loops](https://learn.microsoft.com/en-us/azure/logic-apps/agent-workflows-concepts)
- [Custom agents](register-custom-agent.md)

### Foundry agents

Foundry Control Plane helps you manage agents across all your Foundry projects. When you create an agent or workflow in a Foundry project, the agent appears in the inventory. Foundry Control Plane lists all the agents across all the projects within a subscription.

For information about publishing agents, see [Agent applications](../agents/how-to/agent-applications.md).

Note

Classic agents and Azure OpenAI assistants aren't supported.

### Azure SRE Agent

Azure SRE Agent helps you maintain the health and performance of your Azure resources through AI-powered monitoring and assistance. Agents continuously watch your resources for problems, provide troubleshooting help, and suggest remediation steps in a natural-language chat interface. [Learn more about Azure SRE Agent](https://learn.microsoft.com/en-us/azure/sre-agent/).

Foundry Control Plane discovers Azure SRE Agent resources in your subscription and displays them in the inventory.

### Azure Logic Apps agent loop

Azure Logic Apps supports workflows that complete tasks by using agent loops with large language models (LLMs). An agent loop uses an iterative process to solve complex, multistep problems. [Learn more about workflows with AI agents and models in Logic Apps](https://learn.microsoft.com/en-us/azure/logic-apps/agent-workflows-concepts).

Foundry Control Plane discovers Logic Apps resources that contain agent loop workflows and lists them in the inventory.

Note

Observability features, including traces and metrics, aren't supported in Logic Apps agent loops.

### Custom agents

For agentic platforms that Foundry Control Plane doesn't support, you can manually register agents in a Foundry project to enable management.

Registering custom agents that run in Azure compute services or other cloud environments can help you gain visibility into their operations and control their behavior. You can register a custom agent in Foundry Control Plane and develop the agent in the technology of your choice, for both platform and infrastructure solutions.

[Learn how to register an agent in Foundry Control Plane](register-custom-agent.md) to enable management.

## Observability of agents

Foundry Control Plane uses the Application Insights resources that host your agents to help you monitor and diagnose those agents. When such data is available, Foundry Control Plane can:

- Compute runs and error rates.
- Compute usage metrics, including token usage and cost.
- Collect execution traces.

If you don't see such information for your agent, you need to [configure Application Insights](monitoring-across-fleet.md#configure-monitoring). Ensure that you also have [the appropriate permissions to view Application Insights data and cost metrics](monitoring-across-fleet.md#prerequisites).

Tip

Configure Application Insights for each of the resources that host agents. For Foundry agents, configure Application Insights per Foundry project. However, you can connect multiple Foundry projects to the same Application Insights resources to optimize those resources.

### View traces

You can view traces and logs sent to Foundry. Traces are stored in Application Insights, and you can query them by using the Foundry portal or any other compatible tool.

To view traces:

1. In the Foundry portal, select **Manage** &gt; **Fleet** &gt; **Agents**.
2. Select the agent.
3. Select the **Traces** tab. The tab shows one entry for each call made to the agent.

    Two columns contain IDs associated with the call: **Trace ID** and **Conversation ID**. Traces are stored in Application Insights and contain data to diagnose behavior. The **Conversation ID** column applies for Foundry agents. It contains the *conversation* associated with the trace. Conversations are stored in the Foundry service.

    [![Screenshot of the traces associated with one agent.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/inventory-traces-list.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/inventory-traces-list.png#lightbox)
4. To see the details, select a value in the **Trace ID** column.

    [![Screenshot of agent trace details showing nested agent, model, and tool calls, duration bars, and metadata.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/agent-trace-details.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-agents/agent-trace-details.png#lightbox)

    Tip

    Custom agents require extra configuration to show details, including tools and LLM spans. Learn more at [Instrument custom code agents](register-custom-agent.md#instrument-custom-code-agents).

## Troubleshooting

### Observability data isn't visible

If metrics like error rate, token usage, or cost don't appear for an agent:

1. Verify that [Application Insights is configured](monitoring-across-fleet.md#configure-monitoring) for the resource that hosts the agent.
2. Confirm you have the [required permissions](monitoring-across-fleet.md#prerequisites) to view Application Insights data and cost metrics.
3. Run the agent after you configure Application Insights. Metrics and traces are collected only for runs that occur after configuration. Past runs aren't retroactively captured.
4. Wait up to 15 minutes for data to propagate after the first post-configuration run.

### Agent doesn't appear in inventory

If an expected agent doesn't appear on the **Fleet** page:

1. Confirm the agent is in a supported platform.
2. Verify you have RBAC permissions on the resource that hosts the agent.
3. Check that the agent is within the selected scope.
4. For custom agents, verify the agent is [registered in a Foundry project](register-custom-agent.md).