# Monitor AI agent fleet health and performance - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/control-plane/monitoring-across-fleet

As your organization scales from isolated copilots to autonomous multi-agent fleets, maintaining visibility and control becomes critical. Microsoft Foundry Control Plane provides a unified command center where you can monitor all agents, models, and tools across your enterprise from build to production.

Fleet monitoring serves multiple roles:

- *Team managers* gain oversight of agent operations and team productivity.
- *Administrators* enforce governance policies and track compliance posture.
- *Cost managers* optimize spending and identify resource inefficiencies.
- *Security teams* monitor for prohibited behaviors and policy violations.

This article shows you how to use Foundry Control Plane capabilities to track agent health, performance, compliance, and cost efficiency at scale. By using centralized monitoring, you can identify problems early, optimize resource consumption, and help ensure that your AI systems operate safely and reliably.

## Prerequisites

- An Azure account with an active subscription. If you don't have one, create a [free Azure account, which includes a free trial subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../how-to/create-projects.md).

- The following permissions:
    - Read access to the project and subscription that you want to view data for
    - [Log Analytics Reader](https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles/monitor#log-analytics-reader) role or higher on the Application Insights resource that's associated with your agent
    - [Cost Management Reader](https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles/management-and-governance#cost-management-reader) role

Note

This capability is available only in the Foundry (new) portal. Look for ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png) in the portal banner to confirm you're using Foundry (new).

## How monitoring works

Foundry Control Plane discovers all the agents that you can access. It uses the Application Insights resources that host your agents to help you monitor and diagnose those agents.

Foundry Control Plane supports:

- Foundry agents, including [prompt-based agents](../agents/overview.md), [workflows](../agents/concepts/workflow.md), and [hosted agents](../agents/concepts/hosted-agents.md).
- [Azure SRE Agent](https://learn.microsoft.com/en-us/azure/sre-agent/).
- [Azure Logic Apps agent loops](https://learn.microsoft.com/en-us/azure/logic-apps/agent-workflows-concepts).
- [Custom agents](register-custom-agent.md) registered manually.

Because Foundry Control Plane aggregates information across resources within the subscription, different users might see different agents listed, depending on their access.

Foundry Control Plane aggregates logs and metrics available across each Application Insights resource that's connected to each agent.

[![Architecture diagram that shows how Foundry Control Plane uses Application Insights to collect logs and metrics across resources.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/observability-app-insights-architecture.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/observability-app-insights-architecture.png#lightbox)

Foundry Control Plane requires agents to log diagnostic information by following OpenTelemetry standards with [semantic conventions for Generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/) applications. You don't need to configure Application Insights on each resource, but doing so is strongly recommended. When Control Plane has this data, it can provide:

- **Fleet health metrics**: Track active agents, run completion rates, and error trends across your entire fleet.
- **Cost and performance tracking**: Monitor token usage, budget consumption, and resource efficiency across all agents.
- **Anomaly detection**: Identify cost spikes, performance degradation, and emerging issues through trend analysis.
- **Drill-down analysis**: Move from fleet-level metrics to individual agent traces and logs for detailed investigation.

Important

Agents running on resources without Application Insights don't have health metrics, cost tracking, or drill-down traces.

## Configure monitoring

Follow these steps for each project where you want to configure monitoring:

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. On the toolbar, select **Manage**.
3. On the left pane, select **Project details**.
4. Select the **Connected resources** tab.
5. Verify that there's an associated resource for the category **AppInsights**.

    [![Screenshot of the Project details pane that shows how to verify if a project has an associated Application Insights resource.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/register-custom-agent/verify-app-insights.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/register-custom-agent/verify-app-insights.png#lightbox)
6. If there's no associated resource, add one by selecting **Add connection** and then selecting **Application Insights**.

    Tip

    You can send traces to either different Application Insights resources or to the same resource, depending on your governance and security requirements.

Your project is now configured for observability and tracing. To verify that monitoring is active, go to **Manage** &gt; **Operations** in the Foundry portal, and select the **Monitor** tab. Select the relevant project and time range, and confirm that available agent metrics appear. Metrics might take a few minutes to populate after initial configuration.

## View metrics

Use **Manage** &gt; **Operations** &gt; **Monitor** to review operational activity, usage, errors, and latency within the selected scope and time range.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select **Manage** &gt; **Operations**.
3. Select the **Monitor** tab.
4. Select the relevant scope and project, where available.
5. Select the time range.
6. Review available metrics. Switch between **Invocations**, **Tokens**, **Errors**, and **Latency** to investigate trends.

Unavailable metrics don't mean zero activity. Available metrics depend on telemetry configuration and your permissions.

## View individual agent metrics

Use **Manage** &gt; **Operations** &gt; **Monitor** to find an agent and open its monitoring page for deeper investigation.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select **Manage** &gt; **Operations**.
3. Select the **Monitor** tab.
4. Select the agent that you want to investigate.
5. On the agent page, select **Monitor** &gt; **Overview**, and select the time range.
6. Review the displayed **Estimated cost**, **Total token usage**, **Agent runs**, and **Gen AI errors**.

    [![Screenshot of an agent's Monitor Overview page showing operational metrics, agent runs, and Gen AI errors.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/agent-monitor-overview.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/agent-monitor-overview.png#lightbox)
7. Select **View agent traces** or **View error traces** to investigate the corresponding activity.
8. In **Token usage**, select a point or bar to inspect agent traces for that period.

    The chart describes project input, output, and cached tokens attributed to models over the selected period, using Azure Monitor metrics. Don't assume every value is attributed only to the selected agent.

    [![Screenshot of the Token usage chart showing project model usage over time and controls for token or cost views.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/agent-monitor-token-usage.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/monitoring-across-fleet/agent-monitor-token-usage.png#lightbox)

To learn more about how to manage individual agents, see [Manage agents at scale](how-to-manage-agents.md).

## Troubleshoot monitoring

If you don't see expected metrics or agents in the dashboard, check the following common causes:

- **Agents don't appear in Operations &gt; Monitor**: Verify that you have read access to the subscription and project where the agents are deployed. Different users see different agents depending on their access level.
- **Metrics are empty or missing**: Confirm that the Application Insights resource is connected to the project (see Configure monitoring). Metrics can take several minutes to populate after the initial connection.
- **Health metrics or traces aren't available for a specific agent**: The agent might be running on a resource without Application Insights configured. Connect an Application Insights resource to the agent's project to enable health data and drill-down traces.
- **Cost data doesn't appear**: Verify that you have the [Cost Management Reader](https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles/management-and-governance#cost-management-reader) role on the subscription.