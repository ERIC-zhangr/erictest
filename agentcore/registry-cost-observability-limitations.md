

# Limitations and troubleshooting for fleet cost and usage

This topic describes the limits of the fleet cost and usage figures, and how to fix common problems with the **Observability** tab.

## Limitations
<a name="registry-cost-observability-limitations-list"></a>

 **Costs** 
+ The costs are estimates, calculated from the usage that AgentCore records on spans. They aren’t your bill and can differ from it. Use AWS Cost Explorer or the AWS Cost and Usage Report for billed amounts.
+ The tab includes only the spans that AgentCore priced. Some models aren’t priced, including Amazon Nova models and models that you call outside Amazon Bedrock. AgentCore leaves a span that it can’t price without a cost, so the totals might be low.
+ AgentCore prices prompt caching only when a model-call span records the cache read and write tokens. If your instrumentation doesn’t record them, the cost of cached prompts appears low.
+ Evaluation cost appears only for results that AgentCore Evaluations writes and that the centralization rule copies into the registry’s account. Results that your own code writes or copies aren’t included. Code-based evaluators have no published price, so their results add no cost. On-demand evaluations return their results only in the API response, so their cost doesn’t appear.
+ Model inference cost appears only for agents whose code records model-call spans with token usage, for example with the AWS Distro for OpenTelemetry (ADOT).
+ The tab adds up costs only in the currency of the registry’s Region.

 **Agents and accounts** 
+ Cost is attributed to agents only for agents that run on AgentCore Runtime. Spans from agents hosted elsewhere, and calls from clients that aren’t AgentCore Runtime agents, are shown as **Not attributed to an agent**.
+ The tab shows the cost of the member accounts whose spans the centralization rule copies into the registry’s account. An account whose spans don’t arrive isn’t included. Check **Accounts reporting** to find such accounts.
+ The tab shows cost only for the registry’s Region. To see cost in another Region, set up an organization-scoped registry and a centralization rule in that Region.

 **Data freshness** 
+ The centralization rule copies only spans that arrive after you create it. Spans recorded before then don’t appear.
+ AgentCore adds cost to spans as it records them. Spans recorded before cost was added for your account don’t have a cost, and they don’t get one later.
+ Runtime compute cost can appear some minutes after a session’s other spans.

 **Date ranges and counts** 
+ A date range can be at most 7 days long. Dates and times are in UTC.
+ Session counts come from the CloudWatch Logs Insights `count_distinct` function. This function is approximate when a count has many distinct values. Counts above about 1,000 sessions are estimates. For more information, see [stats](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax-Stats.html) in the *Amazon CloudWatch Logs User Guide*. Once the **Sessions** list holds every session in the date range, the **Sessions** label shows the list’s exact count instead.
+ In the chart, a session that spans two hours or days is counted in each.
+ A session that several agents took part in counts once for each agent, so the agents' session counts can add up to more than the total.
+ The **Sessions** list shows at most the 1,000 costliest sessions in the date range. When a range holds more than about 100,000 sessions, the list covers only its latest part.
+ A session’s details read at most 10,000 of its spans.
+ When a date range holds more data than a query can return, the tab warns that some cost data might be missing. Choose a shorter date range.
+ A CloudWatch Logs Insights query can read at most 10,000 log groups. If the registry’s account holds more span log groups than that, the tab can’t show cost.

## Troubleshooting
<a name="registry-cost-observability-troubleshooting"></a>


| What you see | What to do | 
| --- | --- | 
| The **Observability** tab doesn’t appear. | The tab appears only on an organization-scoped registry with active auto-detection, when you’re signed in to the account that owns the registry. Check the registry’s auto-detection status. For more information, see [Using AWS Agent Registry with AWS Organizations](registry-organizations.md). | 
|  **Set up CloudWatch organization integration**, and CloudWatch trusted access is off. | Turn on CloudWatch trusted access from the management account. For more information, see [Step 1: Turn on CloudWatch trusted access](registry-cost-observability-setup.md#registry-cost-observability-setup-trusted-access). | 
|  **Set up CloudWatch organization integration**, and no healthy centralization rule copies agent spans into the registry’s account. | Create a rule, or fix the one that you have, so that its source is your entire organization and its destination is the registry’s account in the registry’s Region. For more information, see [Step 2: Create a centralization rule](registry-cost-observability-setup.md#registry-cost-observability-setup-rule). Then choose **Check again**. A new rule shows **Provisioning** until CloudWatch finishes setting it up. | 
|  **Couldn’t check CloudWatch organization integration**, because access was denied. | Your IAM identity, or a service control policy, denies an action that the check needs. For the actions, see [Permissions to view fleet cost and usage](registry-cost-observability-permissions.md#registry-cost-observability-permissions-view). | 
|  **Couldn’t check CloudWatch organization integration**, because only the management account or CloudWatch’s delegated administrator can read centralization rules. | The tab can’t confirm your rule from this account, but it still shows the data that has reached the account. To check the rule, sign in to the management account. | 
| A rule shows **Unhealthy**. | Open the rule in the CloudWatch console and check its failure reason, such as trusted access not turned on or a destination account outside your organization. | 
| The tab shows no cost, or **Accounts reporting** is lower than expected. | Make sure that CloudWatch Transaction Search and tracing are turned on in the member accounts, that your rule covers those accounts and the log groups that hold their spans, and that the rule was created before the spans that you expect. | 
|  **Some spans have no cost**. | AgentCore couldn’t price some spans, for example spans of models that aren’t priced. The totals don’t include them. | 
|  **Some cost data might be missing**, or **This query ran out of time**. | Choose a shorter date range, and then try again. | 
|  **Evaluation cost failed to load, so the costs might be low**, on the **Sessions** view or a session’s details, or **Evaluation cost** under **Some checks failed to load** on the **Overview**. | A query for evaluation results failed, so the costs shown include spans only. On the **Overview**, every figure then shows span cost only, so the panels still add up. Choose **Retry**. | 
| A query fails with an authentication error, such as **The security token included in the request is invalid**. | Choose **Retry**. If the error continues, reload the page to refresh your console session. | 