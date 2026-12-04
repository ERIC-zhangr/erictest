# Cost optimization overview for Microsoft Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/concepts/optimize-costs

To reduce Microsoft Foundry costs, find what drives your spend, apply the cost lever that fits each workload, and keep the savings in place. This overview compares the levers and their trade-offs for developers, platform admins, and FinOps practitioners.

Important

Features or capabilities marked (preview) in this article are in public preview and are subject to the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/). Previews are provided without a service-level agreement, and Microsoft doesn't recommend them for production workloads. Certain features might not be supported or might have constrained capabilities.

## Find what drives your costs

The Foundry portal shows cost by subscription, project, agent, and model, next to the usage that drives it. Usage appears within minutes, and cost appears 8 to 24 hours after usage. Azure Cost Management shows the same cost by meter and tag.

| View | Where to find it | What it shows |
| --- | --- | --- |
| [Subscription costs (preview)](../how-to/view-subscription-costs.md) | **Manage** &gt; **Cost** &gt; **Overview** | Cost, month-end forecast, agent and model spend, and highest-spend assets. **Manage** &gt; **Fleet** also lists **Top cost increases**. |
| [Operations (preview)](../control-plane/monitor-operations.md) | **Manage** &gt; **Operations** | Agent runs, model requests, tool calls, and tokens for each agent and model, with errors and latency. |
| [Project, agent, and model costs (preview)](../how-to/view-project-costs.md) | Your project's **Monitor** &gt; **Cost** tab | Cost and usage for a project, broken down by agent and model deployment. |
| [Insights in Foundry](../observability/how-to/agent-insights.md) | **Build** &gt; **Agents** &gt; your agent &gt; **Insights** | Recurring behavior in an agent's traces, grouped into categories that include Cost & tokens. |
| [Azure Cost Management](../how-to/analyze-costs-cost-management.md) | Azure portal &gt; **Cost Management** &gt; **Cost analysis** | Cost by resource, meter, and tag, including reserved costs such as provisioned throughput reservations. |

To see cost in the Foundry portal, you need Cost Management read access, such as Cost Management Reader, on the resource group or subscription. Foundry roles don't include it. For details, see [Permissions for cost data and cost controls](cost-management-permissions.md).

## Choose a cost lever

Each lever trades something for the savings, such as latency, quality, or a commitment. You can combine levers, such as prompt caching with Flex processing or provisioned throughput, or model router with provisioned throughput: model router serves OpenAI models from your provisioned deployments first (preview).

| Lever | Use it when | Trade-off | Where to set it |
| --- | --- | --- | --- |
| [Agent Optimizer (preview)](../agents/concepts/agent-optimizer-overview.md#optimization-targets) | You want the agent model with the best quality-to-cost trade-off. | Runs have their own model costs, and optimized instructions can raise token usage. | Prompt agents: the agent's **Optimize** tab. Hosted agents: [`model_search_space`](../agents/how-to/optimize-agent-targets.md#evaluate-multiple-models) in `eval.yaml`. |
| [Model router](../openai/concepts/model-router.md) | Your requests vary in difficulty, across tasks such as chat, coding, and reasoning. Model router sends each request to the best-suited model for your goal, and with auto-update it keeps its models current. | It can pick a different model for each request. If every request must use the same model, use a direct deployment. | Deploy model router. The default **Balanced**[routing mode](../openai/concepts/model-router.md#routing-mode) and the **Cost** mode both lower cost compared with always calling a frontier model. To change the mode, use **Custom settings** when you [deploy model router](../openai/how-to/model-router.md#optional-change-the-routing-mode). |
| [Reduce tokens per request](../openai/how-to/reasoning.md#control-costs) | Instructions, context, or answers are longer than the task needs. | Too low an output cap returns incomplete responses that you still pay for. | Output caps such as `max_output_tokens`, shorter instructions, and [tool search](../agents/how-to/tools/tool-search.md) for large toolboxes. |
| [Prompt caching](../openai/how-to/prompt-caching.md) | Requests share a long, identical prompt prefix. | Only exact prefix matches benefit, and cache writes can incur charges on GPT-5.6 and later models. | Your prompts: put stable content first. Caching is on by default for supported models. |
| [Batch](../openai/how-to/batch.md) | Large, asynchronous jobs don't need an immediate response. | Jobs target a 24-hour turnaround, and fine-tuned models aren't supported. | A `Global-Batch` or `Data Zone Batch` deployment. |
| [Flex processing (preview)](../openai/how-to/flex-processing.md) | Requests are delay-tolerant and noninteractive, on a supported model. | There's no latency or service SLA, and requests can return HTTP 429 with no automatic fallback. | Set `service_tier` to `flex` on each request to a supported Global Standard deployment. |
| [Provisioned throughput](../openai/concepts/provisioned-throughput.md) with [Azure reservations](../openai/concepts/provisioned-throughput-billing.md#azure-reservations-for-provisioned-throughput) | Production traffic is predictable, sustained, and high-volume. | Deployed provisioned throughput units (PTUs) bill hourly, even when idle. Reservations are one-month or one-year commitments. | Deploy with a provisioned **Deployment type** first, then buy a reservation on the **Reservations** page in the Azure portal. |
| [Spillover](../openai/how-to/spillover-traffic-management.md#spillover-cost) | You want to keep a provisioned deployment fully used and handle bursts. | Spilled-over requests add standard token charges and might see added latency. | **Traffic spillover** on the provisioned deployment, or a per-request header. |
| [Delete or scale down idle fine-tuned deployments](../fine-tuning/cost-management.md#estimate-hosting-and-inference-costs) | A fine-tuned deployment that you don't need still accrues hosting, PTU, or GPU charges. | You redeploy to use the model again, and released capacity might not be available later. | The deployment's detail page under **Build** &gt; **Models**. |
| [Right-size evaluation and optimization runs](../agents/concepts/agent-optimizer-costs.md) | You plan an Agent Optimizer run, whose cost grows with candidates, dataset rows, and evaluators. | Smaller runs cost less, but the dataset must still represent your tasks. | Prompt agents: the optimization wizard, with an estimate on its **Review** step. Hosted agents: `eval.yaml`. |

[Priority processing](../openai/concepts/priority-processing.md) is designed for consistent low latency, not for savings, and it has its own rates. Use it only for latency-sensitive traffic: turn on **Priority processing** for a deployment, or set `service_tier` to `priority` on individual requests.

For current rates, see [Azure OpenAI pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/), [Microsoft Foundry pricing](https://azure.microsoft.com/pricing/details/microsoft-foundry/), and [fine-tuning pricing](https://aka.ms/oai/pricing).

## Keep savings in place

Pair your levers with spending limits and regular reviews, because savings can erode as usage changes.

[Cost controls (preview)](cost-controls.md) track spending or token usage for the projects, agents, or model deployments that you choose, as requests run. They send alerts or block requests at thresholds that you set. [Create and manage cost controls (preview)](../how-to/create-cost-controls.md) in the Foundry portal. For alerts on cost across all your Azure services, also create an Azure Cost Management budget.

Review costs regularly:

- After each change, compare cost with the previous period, and confirm quality with an evaluation.
- Turn on scheduled Insights analysis to surface recurring cost and token issues.
- Check [reservation utilization](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/reservation-utilization). Reserved PTUs that no deployment uses still cost money.
- If your app retries failed Flex requests with Standard processing (`service_tier` set to `default`), track those retries, because they're billed at Standard rates.
- Watch `cached_tokens` for cache hits. On GPT-5.6 and later models, also compare `cache_write_tokens` with later cache reads.