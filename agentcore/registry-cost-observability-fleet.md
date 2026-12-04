

# Viewing fleet cost and usage

With the **Overview** on the **Observability** tab, you can see your fleet’s estimated cost, tokens, and sessions, and break them down by resource type, by agent, or by account.

To open the **Overview**, do the following:

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#), signed in to the account that owns your organization-scoped registry.

1. Choose **Registries**, and then choose your organization-scoped registry.

1. Choose the **Observability** tab. The **Overview** opens.

## Choose what to show
<a name="registry-cost-observability-fleet-filters"></a>

Use the filters at the top of the tab:
+  **Account** – Show the cost spent in one member account. The list marks an account whose spans haven’t reached the registry’s account as **Not reporting**.
+  **Agent** – Show one agent’s cost, wherever it was spent. The list marks an agent whose spans are present but that has no record in this registry as **Not in this registry**.
+  **Date range** – Choose a relative range, such as the last 24 hours, or a start and end date. A range can be at most 7 days long. Dates and times are in UTC.
+  **Reset** – Clear the **Account** and **Agent** filters.
+  **Refresh cost data** – Get the latest data, up to the current time. The tab reads its data when you open it. A relative range, such as the last 24 hours, ends at the time of that read until you refresh.

Each filter change and each refresh runs new queries. For what that costs, see [What it costs to use the Observability tab](registry-cost-observability-how-it-works.md#registry-cost-observability-how-it-works-costs).

## Fleet totals
<a name="registry-cost-observability-fleet-kpis"></a>

The top of the **Overview** shows the following figures for the date range and filters. Each figure also shows its change from the previous period of the same length.
+  **Sessions** – The number of distinct sessions with at least one priced span.
+  **Tokens** – The input and output tokens of the priced model calls. Evaluations add cost but no tokens.
+  **Total cost** – The estimated cost of every priced span: model inference, runtime compute, memory, gateways, tools, and evaluations.
+  **Avg cost / session** – The estimated total cost divided by the number of sessions.
+  **Accounts reporting** – The accounts whose spans reached the registry’s account in the last 24 hours, out of the accounts that have an auto-detected agent.

 **Accounts reporting** counts spans whether or not they’re priced, and covers the last 24 hours whatever date range you choose. Use it to find member accounts whose spans aren’t arriving.

Costs show with a tilde (\~), as estimates. Session counts above about 1,000 are also estimates. For more information, see [Limitations](registry-cost-observability-limitations.md).

## Trends and distribution
<a name="registry-cost-observability-fleet-trends"></a>

The **Trends and distribution** section shows a chart over time and a breakdown list. Under **Chart view**, choose what to show:
+  **Cost** – Estimated cost over time.
+  **Tokens** – Input and output tokens over time.
+  **Usage** – Sessions over time.

For a date range of a day or less, the chart shows hourly values. For a longer range, it shows daily values.

Next to the chart, choose a breakdown. The breakdowns offered depend on the view and the filters. The following table lists them.


| View | With no filter | With an **Account** or **Agent** filter | 
| --- | --- | --- | 
|  **Cost**  |  **By resource type**, **By agents**, or **By accounts**  | One account: **By resource type** or **By agents**. One agent: by resource type. | 
|  **Tokens**  |  **By agents** or **By accounts**  | One account: by agent. One agent: by model. | 
|  **Usage**  |  **By agents** or **By accounts**  | One account: by agent. | 

To download a breakdown as a comma-separated values (CSV) file, choose **Export**.

### Cost by resource type
<a name="registry-cost-observability-fleet-resource-type"></a>

 **By resource type** groups the fleet’s cost by what it was spent on. The following table lists the groups.


| Group | Includes | 
| --- | --- | 
|  **Inference**  | Model calls, by model. | 
|  **Runtime**  | AgentCore Runtime compute (vCPU and memory), by agent runtime. | 
|  **Resources**  | AgentCore Memory and AgentCore Gateway usage, by memory and gateway. | 
|  **Connections**  | The AgentCore Browser tool and Code Interpreter tool, by tool. | 
|  **Evaluations**  | AgentCore Evaluations results, from online evaluation configurations and batch evaluations. The tab charges an evaluation’s cost to the agent that it evaluated. | 
|  **Other**  | Priced spans of any other resource type. | 

Each group opens collapsed and shows its total. Expand a group to see its resources, such as each model, agent runtime, memory, gateway, tool, or evaluation configuration, with the cost of each.

### Cost by agent
<a name="registry-cost-observability-fleet-agents"></a>

 **By agents** shows each agent’s **direct cost**: the cost of the work that the agent did itself, in any account. An agent’s direct cost includes the following:
+ Its own model calls and its own AgentCore Runtime compute.
+ The calls that it made to AgentCore Memory, AgentCore Gateway, and the AgentCore Browser and Code Interpreter tools.

When one agent calls another agent, the called agent’s work counts toward the called agent. It doesn’t count toward the caller, so adding up every agent’s direct cost doesn’t count any span twice.

The tab lists cost that no agent can be charged with as **Not attributed to an agent**. This cost includes calls to a gateway from a client that isn’t an AgentCore Runtime agent. For more information about how the console decides which agent to charge, see [How cost is attributed to agents](registry-cost-observability-how-it-works.md#registry-cost-observability-how-it-works-attribution).

To see one agent’s cost by resource type, choose the agent in the list and then choose **Filter by agent**. To open the agent’s record, choose **View/manage registry record**.

### Cost by account
<a name="registry-cost-observability-fleet-accounts"></a>

 **By accounts** shows the cost spent in each member account: the cost of the resources that run in that account. To show one account’s agents and resource types, choose the account and then choose **Filter by account**.

### Sessions and tokens by agent or account
<a name="registry-cost-observability-fleet-sessions-by-agent"></a>

In the **Usage** and **Tokens** views, the breakdown shows the sessions or tokens of each agent or account. A session that several agents took part in counts once for each of those agents, so the agents' session counts can add up to more than the fleet’s total.

## Warnings on the Overview
<a name="registry-cost-observability-fleet-warnings"></a>

Use these warnings to find out when the figures might be low:
+  **Some spans have no cost** – AgentCore couldn’t price some spans in the date range, so the totals might be low.
+  **Some cost data might be missing** – The date range holds more cost data than one CloudWatch Logs Insights query can return. Choose a range of fewer days.
+  **Some checks failed to load** – A check behind **Accounts reporting** or the session count failed. Choose **Retry**.