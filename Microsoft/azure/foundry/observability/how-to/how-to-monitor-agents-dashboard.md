# Monitor agents with the Agent Monitoring Dashboard - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard

Use the Agent Monitoring Dashboard in Microsoft Foundry to track operational metrics and evaluation results for your agents. This dashboard helps you understand token usage, latency, success rates, and evaluation outcomes for production traffic.

This article shows how to view and interpret the dashboard, and how to configure monitoring settings for your agent.

## Prerequisites

- A [Foundry project](../../how-to/create-projects.md) with at least one [agent](../../agents/overview.md).
- An [Application Insights resource](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview) connected to your project.
- Access to the [Foundry portal](https://ai.azure.com).
- Azure role-based access control (RBAC) access to the Application Insights resource. For log-based views, you also need access to the associated Log Analytics workspace. To verify access, open the Application Insights resource in the Azure portal, select **Access control (IAM)**, and confirm your account has an appropriate role. For log access, assign the [Log Analytics Reader role](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/manage-access?tabs=portal#log-analytics-reader). If those Log Analytics tables are [protected](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/protected-tables-configure) (protection level set to **Protected**), also assign the [Privileged Monitoring Data Reader role](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/manage-access?tabs=portal#privileged-monitoring-data-reader) to read that data.
- For all trace and monitoring role requirements, see [Set up permissions for evaluation workflows](evaluation-permissions.md#add-permissions-for-trace-based-workflows).

## Connect Application Insights

The Agent Monitoring Dashboard reads telemetry from the Application Insights resource connected to your Foundry project. If you haven't connected Application Insights yet, follow the tracing setup steps and then return to this article.

- [How to set up tracing in Microsoft Foundry](trace-agent-setup.md)

## View agent metrics

To view metrics for an agent in the Foundry portal:

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select **Build** &gt; **Agents**, then select the agent you want to view data for.
3. Select the **Monitor** tab to view operational, evaluation, and red-teaming data for your agent.

[![Screenshot of the Agent Monitoring Dashboard in Foundry showing summary cards at the top with high-level metrics and charts below displaying evaluation scores, agent run success rates, and token usage over time.](https://learn.microsoft.com/en-us/azure/foundry/media/observability/how-to-monitor-agents-dashboard/foundry-metrics-dashboard.png)](https://learn.microsoft.com/en-us/azure/foundry/media/observability/how-to-monitor-agents-dashboard/foundry-metrics-dashboard.png#lightbox)

The dashboard is designed for quick insights and deep analysis of your agent's performance. It consists of two main areas:

- Summary cards at the top for high-level metrics.
- Charts and graphs below for granular details. These visualizations reflect data for the selected time range.

## Understand the dashboard metrics

Use these definitions to interpret the dashboard:

- **Token usage**: Token counts for agent traffic in the selected time range. High token usage might indicate verbose prompts or responses that could benefit from optimization.
- **Latency**: Response time for agent runs. Latency above 10 seconds might indicate model throttling, complex tool calls, or network issues.
- **Run success rate**: The percentage of runs that complete successfully. A rate below 95% warrants investigation into failed runs.
- **Evaluation metrics**: Scores produced by evaluators that run on sampled agent outputs. Scores vary by evaluator; review individual evaluator documentation for interpretation guidance.
- **Red teaming results**: Outcomes from scheduled red team scans, if enabled. Failed scans indicate potential security risks that require remediation.

Note

Monitoring data is stored in the connected Application Insights resource. Retention and billing follow your Application Insights configuration.

## Configure settings

Use the Monitor settings panel to configure telemetry, evaluations, and security checks for your agents. These settings control which charts the dashboard shows and which evaluations run.

To access **Monitor settings**, select the gear icon on the **Monitor** tab. The panel includes the following evaluation and security settings:

| Setting | Purpose | Configuration options |
| --- | --- | --- |
| **Recurring evaluations** | Lists the agent's scheduled and continuous evaluations. | View the agent's recurring evaluations, and use the toggle to turn each one on or off. Select **Create recurring evaluation** to add one. |
| **Scheduled red teaming runs (preview)** | Runs adversarial tests to detect risks such as data leakage or prohibited actions. | Enable or disableSelect an evaluation template and runSet a schedule |
| **Evaluation Alerts (preview)** | Detects performance anomalies, evaluation failures, and security risks. | Configure alerts for latency, token usage, evaluation scores, or red team findings |

To run evaluations on your agent's production traffic, either on a schedule or continuously as responses complete, see [Set up continuous and scheduled evaluation](continuous-scheduled-evaluation.md). Results appear in the evaluation charts on the **Monitor** tab.

## Monitor agents that run outside Foundry

To monitor and evaluate an agent that runs outside Foundry, register it as an external agent and send its OpenTelemetry traces to the Application Insights resource connected to your Foundry project. Foundry then shows the agent's traces in the trace view, and you can run trace-based evaluations on them. For the steps, see [Register external agents for observability and evaluation](../../agents/how-to/register-external-agent.md).

## Troubleshooting

| Issue | Cause | Resolution |
| --- | --- | --- |
| Dashboard charts are empty | No recent traffic, time range excludes data, or ingestion delay | Generate new agent traffic, expand the time range, and refresh after a few minutes. |
| You see authorization errors | Missing RBAC permissions on Application Insights or Log Analytics | Confirm access in **Access control (IAM)** for the connected resources. For log access, assign the [Log Analytics Reader role](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/manage-access?tabs=portal#log-analytics-reader). If the tables are [protected](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/protected-tables-configure), also assign [Privileged Monitoring Data Reader](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/manage-access?tabs=portal#privileged-monitoring-data-reader). See [Set up permissions for evaluation workflows](evaluation-permissions.md#add-permissions-for-trace-based-workflows). |