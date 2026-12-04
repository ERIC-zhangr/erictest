

# Viewing session cost

A *session* is a complete interaction between a user and an agent, such as a conversation. In a multi-agent application, one session can include several agents, in several accounts, that call each other. In the **Sessions** view, you can find the costliest sessions in the date range. For each session, you can see its cost by agent and by resource type, and the agents that called each other.

To open the **Sessions** view, do the following:

1. On the registry’s **Observability** tab, choose **Sessions**.

1. To narrow the list, use the **Account**, **Agent**, and **Date range** filters at the top of the tab. To find a session by its ID, enter the ID in **Find sessions by ID**.

## The sessions list
<a name="registry-cost-observability-sessions-list"></a>

The list shows sessions costliest first:
+ With no filter, it ranks sessions by their total cost.
+ With an **Account** filter, it ranks them by the cost spent in that account.
+ With an **Agent** filter, it lists the sessions that the agent took part in, ranked by the agent’s direct cost in each session.

The list shows the following columns:
+  **Session ID** – The session’s ID. Choose it to open the session.
+  **Total cost** – The session’s estimated cost, including every agent that it called, in any account, and the cost of the evaluation results for the session. With an **Agent** filter, this column is **Direct cost**, the agent’s own cost in the session.
+  **Total tokens** – The input and output tokens of every model call in the session, including calls that AgentCore doesn’t price, such as calls to Amazon Nova models. The **Overview** counts the tokens of priced model calls only, so the two can differ.
+  **Account** – The account of the starting agent.
+  **Starting agent** – The agent that started the session.
+  **Traces** – The number of traces in the session. Each request to an agent is a trace.
+  **Agents** – The number of agents that took part in the session.
+  **Started (UTC)** – When the session’s first span was recorded.

The list shows the sessions whose spans in the date range have a cost. A session whose spans have no cost, for example because its only model calls are to models that AgentCore doesn’t price, isn’t listed. Neither is a session whose only results in the range are evaluation results, for example because its spans were recorded before the range started. Its evaluation cost still appears on the **Overview**.

The list shows at most the 1,000 costliest sessions in the date range. When a date range holds more than about 100,000 sessions, the list ranks only the sessions in the latest part of the range, and the tab tells you which part. To see other sessions, choose a shorter date range.

## Session details
<a name="registry-cost-observability-sessions-detail"></a>

When you choose a session, its details open in a panel:
+  **Session summary** – The agent that started the session, the session’s tokens, and its total cost.
+  **Agent calls** – The agents in the session as a tree. Each agent appears under the agent that called it. The starting agent’s row is expanded when the panel opens.
+  **Estimated cost** – The session’s cost, broken down **By agent** or **By resource type**:
  +  **By agent** shows each agent’s direct cost in the session: its own model calls and runtime, and its calls to memory, gateways, and tools.
  +  **By resource type** shows every priced call in the session by what it was spent on, grouped as on the **Overview**.

### Reading the agent calls tree
<a name="registry-cost-observability-sessions-tree"></a>

A collapsed row shows the cost of the agent together with every agent below it. Expand a row to split it into the agent’s own direct cost, on its row, and the agents that it called, each on its own row below it.

An agent can appear more than once in the tree, for example when two agents call it. Some of an agent’s usage, such as its runtime compute, isn’t tied to one call. The tree shows that usage at the agent’s first appearance and says so. The **By agent** breakdown always shows the agent’s full direct cost once.

The tree shows cost that can’t be charged to an agent in the session, such as a call from a client that isn’t an AgentCore Runtime agent, as **Not attributed to an agent**.

## How the agents in a session are identified
<a name="registry-cost-observability-sessions-agents"></a>

The console finds every span that belongs to a session, in every account, from the span’s `session.id` attribute:

1. When an agent on AgentCore Runtime receives a request with a session ID, AgentCore records that ID on the agent’s spans. AgentCore also passes the ID in OpenTelemetry baggage to the resources that the agent calls.

1. When the agent calls another agent on AgentCore Runtime, or calls AgentCore Gateway or another AgentCore resource, the called resource records the same session ID on its spans, even in another account.

1. The console reads all spans with the session’s ID. It charges each span to an agent as described in [How cost is attributed to agents](registry-cost-observability-how-it-works.md#registry-cost-observability-how-it-works-attribution).

1. It builds the **Agent calls** tree from each span’s parent span, so an agent appears under the agent whose call created it.

1. The **starting agent** is the agent that the session’s earliest priced span is charged to.

Your agent code might start a new session ID when it calls another agent. In that case, the called agent’s work appears as a separate session.

## Session limits
<a name="registry-cost-observability-sessions-limits"></a>
+ A session’s details read at most 10,000 of its spans. When a session has more, the panel says that some of its cost isn’t shown.
+ The panel can show a session only if its ID uses letters, numbers, periods (.), underscores (\_), colons (:), and hyphens (-), and is at most 256 characters long.
+ Runtime compute is recorded when AgentCore measures the session’s compute. It can appear some minutes after the session’s other spans, so a session that just ended can show a lower cost at first.