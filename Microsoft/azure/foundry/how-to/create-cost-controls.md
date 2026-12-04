# Create and manage cost controls (preview) - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/create-cost-controls

Cost controls let you set a spending or token budget for a Foundry resource or a project, and send alerts or block requests as usage approaches it. In this article, you create, monitor, edit, and delete cost controls in the Microsoft Foundry portal, and you create them programmatically with the REST API. To learn how cost controls count usage and enforce limits, see [Cost controls overview](../concepts/cost-controls.md).

Important

Foundry cost controls are in public preview and are subject to the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/). This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities.

## Prerequisites

- An Azure subscription with a Foundry resource and at least one project that has deployed models or agents.
- A role that can create cost controls at the scope that you manage:

    - For a Foundry resource's cost controls: Foundry Account Owner or Foundry Owner. Owner and Contributor also work.
    - For a project's cost controls: Foundry Account Owner, Foundry Owner, or Foundry Project Manager. Owner and Contributor also work.

    All Foundry roles, and Reader, can view cost controls. For the permissions behind these roles, see [Permissions for cost data and cost controls](../concepts/cost-management-permissions.md).
- To see usage against each budget, an Application Insights resource for the cost controls on the Foundry resource, and read access to it, for example through Monitoring Reader or Log Analytics Reader. You select the resource under **Usage data** when you create a cost control. Alerts and blocks work without it.
- To send alerts, an Azure Event Grid topic in the subscription that uses the CloudEvents v1.0 input schema and allows key-based authentication. To connect a cost control to the topic, you need the EventGrid Contributor role on the topic. To create a topic, see [Create a custom topic](https://learn.microsoft.com/en-us/azure/event-grid/custom-event-quickstart-portal).

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

## Create a cost control for a Foundry resource

Create a cost control on the Foundry resource when a budget spans several projects, model deployments, agents, or sessions.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select **Manage** in the upper-right navigation.
3. In the left pane, select **Cost**, and then select the **Cost Control** tab.
4. Select **Create**.
5. Under **What are you controlling?**, enter a **Cost control name**. The name identifies the cost control in its URL, and you can't change it later. In **Resource**, select the Foundry resource that owns the cost control.
6. Under **What does it apply to?**, the cost control covers all usage in the resource. To narrow it, select **Add filter**. Then select a filter type, **Deployment**, **Project**, or **Session**, and select its values. **Deployment** lists only the GPT and OpenAI o-series model deployments that cost controls support. You can use each filter type once. For **Session**, enter up to 20 hosted agent session IDs, separated by commas.

    To filter by agent, first add a **Project** filter with one project. Then add a filter and select **Agent**.
7. Under **How should the budget be shared?**, select **One budget for everything** so that all matching usage counts toward one total. Or select **Budget per**, and then choose **Agent**, **Session**, or **Project** so that each one gets the full amount.

    [![Screenshot of the Create cost control page with the name fraud-risk-monthly, a Project filter set to fraud-risk, and Budget per Agent selected.](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-applies-to.png)](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-applies-to.png#lightbox)
8. Under **Set the budget**, select a budget type:

    - **Spending**: enter an **Amount (USD)**, with up to two decimal places.
    - **Tokens**: under **Token types to count**, select **All token types**, or select **Only specific types** and then **Input**, **Output**, or both. Enter a **Token limit**, optionally with K, M, B, or T shorthand. For example, `10M` is 10,000,000 tokens.
9. In **Resets**, select **Daily**, **Weekly**, or **Monthly**. The text under the field shows when usage next resets.
10. Enter a **Start date** and an **End date** in your local time zone. The text under each date shows the UTC time that Foundry saves. The start date must be today or later. The cost control stops counting at the start of the end date, so to include a day, choose the day after it as the end date.

    [![Screenshot of the Set the budget section with Spending selected, an amount of 500 US dollars, a monthly reset, and start and end dates with their UTC equivalents.](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-budget.png)](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-budget.png#lightbox)
11. Under **Threshold actions**, select **Add threshold**, and then select an **Action**:

    - **Send alert** sends a notification through Azure Event Grid. Select an **Azure Event Grid topic**. When you save, Foundry creates a shared connection to the topic.
    - **Block usage** blocks new requests that the cost control covers when usage reaches the threshold.

    In **When usage reaches**, select 50%, 75%, 80%, 90%, or 100% of the budget. To enter an amount instead, change **Unit** from **% of budget** to the budget's unit. You can add each action once, and an alert must be at or below the block. For example, send an alert at 80% and block usage at 100%. If you don't add any threshold actions, the cost control tracks usage without affecting requests.

    Tip

    To get alerts at more than one threshold, such as 50% and 75% before a block at 100%, create another cost control with the same budget and filters and only a **Send alert** action.
12. Under **Usage data**, select the Application Insights resource that records usage for the cost controls on this Foundry resource. If one is already connected, the section shows it. It's shared by every cost control on the resource, so changing it affects all of them.

    [![Screenshot of the Threshold actions section with Send alert at 80 percent to an Event Grid topic and Block usage at 100 percent, and the Usage data section with an Application Insights resource selected.](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-thresholds.png)](https://learn.microsoft.com/en-us/azure/foundry/media/create-cost-controls/create-thresholds.png#lightbox)
13. Select **Create**.

The cost control appears on the **Cost Control** tab and takes effect within 15 minutes.

## Create a cost control for a project

Create a cost control in a project when the budget covers only that project's usage.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select **Build** in the upper-right navigation, and then select your project from the project selector at the top of the page.
3. In the left pane, select **Monitor**, and then select the **Cost Control** tab.
4. Select **Create** to open the form.
5. Enter a **Cost control name**. **Scope** shows the project. The cost control covers usage in this project and stays in the project.
6. Under **What does it apply to?**, the cost control covers all usage in the project. To narrow it, select **Add filter**. Then select a filter type, **Deployment**, **Agent**, or **Session**, and select its values. As for a resource, **Deployment** lists only the GPT and OpenAI o-series model deployments that cost controls support.
7. Under **How should the budget be shared?**, select **One budget for everything**, or select **Budget per** and then **Agent** or **Session**.
8. Complete **Set the budget** and **Threshold actions** as for a resource.
9. Check **Usage data**. It shows the Application Insights resource for the Foundry resource. For a Foundry Project Manager, it's read-only. If it isn't set up, ask an admin of the Foundry resource to set it up.
10. Select **Create**. The cost control appears on the project's **Cost Control** tab and takes effect within 15 minutes.

You can also start from the **Monitor** &gt; **Cost** tab. When the project has no budget, the **Project budget** card shows **Create a cost control**.

## Create cost controls programmatically

Cost controls are Azure Resource Manager resources, so you can create and manage them with the REST API, for example from a deployment pipeline. A Foundry resource's cost controls have the type `Microsoft.CognitiveServices/accounts/costControls`, and a project's cost controls have the type `Microsoft.CognitiveServices/accounts/projects/costControls`. You need the same roles as in the Foundry portal.

Send each request with API version `2026-11-15-preview`. The [REST API reference](https://learn.microsoft.com/en-us/rest/api/aiservices/accountmanagement/operation-groups) doesn't include cost controls for this API version yet, so this section shows the REST requests. Preview versions of the Azure SDK management libraries include cost controls for this API version. To use them, install these preview versions or later: [Python](https://pypi.org/project/azure-mgmt-cognitiveservices/15.1.0b1/) 15.1.0b1, [Java](https://learn.microsoft.com/en-us/java/api/overview/azure/resourcemanager-cognitiveservices-readme?view=azure-java-preview&amp;preserve-view=true) 1.6.0-beta.1, [JavaScript](https://learn.microsoft.com/en-us/javascript/api/overview/azure/arm-cognitiveservices-readme?view=azure-node-preview&amp;preserve-view=true) 9.1.0-beta.1, [Go](https://pkg.go.dev/github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/cognitiveservices/armcognitiveservices/v4@v4.1.0-beta.1) v4.1.0-beta.1, and [.NET](https://learn.microsoft.com/en-us/dotnet/api/overview/azure/resourcemanager.cognitiveservices-readme?view=azure-dotnet-preview&amp;preserve-view=true) 1.8.0-beta.1.

The following table maps the fields in the Foundry portal to the request body.

| Foundry portal | Request body | Values |
| --- | --- | --- |
| **Cost control name** | The resource name at the end of the URL | 1 to 63 letters, numbers, hyphens, or underscores. |
| Budget type | `category` | `Cost` for a **Spending** budget in US dollars, or `Tokens`. You can't change it after you create the cost control. |
| **Amount (USD)** or **Token limit** | `amount` | A positive number. Token limits are whole numbers. |
| **Resets** | `timeGrain` | `Daily`, `Weekly`, or `Monthly`. |
| **Start date** and **End date** | `timePeriod.startDate` and `timePeriod.endDate` | UTC times in ISO 8601 format that end in `Z`, such as `2026-12-01T00:00:00Z`. The cost control counts usage from the start time until just before the end time. Use an end time later than the current time. The API currently accepts an end time earlier on the same day, which saves a cost control that already ended. |
| Filters | `filter` | An `additionalInfo` condition with a `name`, the `operator``In`, and a list of `values`. The names are `project`, `deployment`, `agent`, `sessionId`, and, for a `Tokens` budget, `tokenType`, whose values are `input` or `output`. Values are names, such as a project or deployment name, not resource IDs. To filter by agent, also add a `project` filter with exactly one project. To combine conditions, list them in an `and` array, and use each name once. |
| **Budget per** | `grouping` | One entry with the `type``AdditionalInfoKey` and the `name``agent`, `sessionId`, or `project`. Omit it for **One budget for everything**. Only a Foundry resource's cost controls can use `project`. |
| **Send alert** | `notifications` | One named entry with `thresholdType` (`Percentage` or `Absolute`), `threshold`, the `operator``GreaterThanOrEqualTo`, `enabled` set to `true`, and `eventGridConnectionId`. A percentage threshold can be up to 100, and an absolute threshold up to the `amount`. |
| **Block usage** | `providerProperties.actions` | One named entry with the `type``Block`, `thresholdType`, `threshold`, and the `operator``GreaterThanOrEqualTo`. The threshold follows the same rules as an alert's. |

An alert needs the resource ID of a Foundry connection to your Event Grid topic, in the form `/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<foundry-resource>/connections/<connection-name>`. Foundry creates this connection on the Foundry resource when you save a cost control with a **Send alert** threshold in the Foundry portal. To reuse it, send a `GET` request for that cost control and copy the `eventGridConnectionId` from its notification.

The following example creates a cost control named `fraud-risk-monthly`: a monthly budget of 500 US dollars for each agent in the `fraud-risk` project, from December 1, 2026, through June 30, 2027, with an alert at 80% and a block at 100%. Save the request body as `fraud-risk-monthly.json`:

```json
{
  "properties": {
    "category": "Cost",
    "amount": 500,
    "timeGrain": "Monthly",
    "timePeriod": {
      "startDate": "2026-12-01T00:00:00Z",
      "endDate": "2027-07-01T00:00:00Z"
    },
    "filter": {
      "additionalInfo": {
        "name": "project",
        "operator": "In",
        "values": ["fraud-risk"]
      }
    },
    "grouping": [
      { "name": "agent", "type": "AdditionalInfoKey" }
    ],
    "notifications": {
      "Actual_GreaterThanOrEqualTo_80_Percent": {
        "enabled": true,
        "operator": "GreaterThanOrEqualTo",
        "threshold": 80,
        "thresholdType": "Percentage",
        "eventGridConnectionId": "<event-grid-connection-id>"
      }
    },
    "providerProperties": {
      "actions": {
        "Block_GreaterThanOrEqualTo_100_Percent": {
          "type": "Block",
          "operator": "GreaterThanOrEqualTo",
          "threshold": 100,
          "thresholdType": "Percentage"
        }
      }
    }
  }
}
```

Then send it with the Azure CLI:

```azurecli
az rest --method put \
  --url "https://management.azure.com/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<foundry-resource>/costControls/fraud-risk-monthly?api-version=2026-11-15-preview" \
  --body @fraud-risk-monthly.json
```

`PUT` replaces a cost control that has the same name. To create the cost control only if it doesn't exist yet, add `--headers "If-None-Match=*"`.

For a project's cost control, add `/projects/<project>` before `/costControls` in the URL. A project's cost control covers only that project, so leave out the `project` grouping. To filter it by agent, still add a `project` filter with that project.

Create cost controls one at a time. In this preview, when requests that create cost controls on the same Foundry resource overlap, some of them can fail with HTTP status code `409` and the error code `RequestConflict`. Retry the failed requests one at a time. ARM templates and Bicep files create resources in parallel, so deploy several cost controls in sequence. For example, in Bicep, add `@batchSize(1)` to a loop that creates cost controls.

To manage cost controls after you create them:

- **List** a Foundry resource's or project's cost controls: send a `GET` request to the `costControls` URL without a name.
- **Change** a cost control: send the complete definition again with `PUT`, or send only the properties that change with `PATCH`.
- **Delete** a cost control: send a `DELETE` request to its URL.

Cost controls that you create with the API appear in the Foundry portal and take effect within 15 minutes, the same as cost controls that you create in the portal.

## Monitor your cost controls

The **Cost Control** tab on **Manage** &gt; **Cost**, and the one on a project's **Monitor** page, list cost controls with the following columns. On **Manage** &gt; **Cost**, select the **Subscription** and **Resource** to see a Foundry resource's cost controls. A project's tab also lists the Foundry resource's cost controls that apply to the project, marked with a badge. You can view them there, but you edit them on **Manage** &gt; **Cost**.

| Column | What it shows |
| --- | --- |
| **Policy name** | The name of the cost control. |
| **Applies to** | The usage that the cost control covers, such as the resource, or the projects, agents, deployments, or sessions in its filters. |
| **Budget** | The amount and reset period, and how the budget is shared, such as **One total** or **Per agent**. |
| **Resource** | The Foundry resource that owns the cost control. Shown on **Manage** &gt; **Cost**. |
| **Start date** and **End date** | When the cost control starts and ends. |
| **Closest to limit (estimated)** | Estimated usage compared with the budget. For a budget per agent, session, or project, it shows the one closest to its limit. |
| **State** | For example, **On track** or **Limit reached**. For every state, see [Cost control states](../concepts/cost-controls.md#cost-control-states). |

To see a cost control's settings and its usage this period, select its name. The details pane shows the scope, the budget and period, when it resets, and each threshold action, such as **100% · Block**. Usage can take about 15 minutes to reflect the latest requests.

To see cost controls that need attention across a subscription, go to **Manage** &gt; **Cost** &gt; **Overview**. The **Cost controls** card shows how many need attention, checking each budget over its current reset period. Select **View cost controls** to open the list.

Developers can check the limit that applies to their project on its **Monitor** &gt; **Cost** tab. For details, see [Check the limits that apply to your project](view-project-costs.md#check-the-limits-that-apply-to-your-project).

## Receive alerts

A **Send alert** action publishes an event to the Azure Event Grid topic that you selected when usage reaches the threshold. To notify people or start automation, create an event subscription on the topic. For example, route events to an Azure Logic Apps workflow that sends email, to Azure Functions, or to a webhook. For steps, see [Subscribe to events through the Azure portal](https://learn.microsoft.com/en-us/azure/event-grid/subscribe-through-portal).

Foundry publishes alert events in the CloudEvents v1.0 schema, with the event type `costControl.alert`. To route only cost control alerts, filter your event subscription on that type. Here's an example event for the `fraud-risk-monthly` cost control in the earlier example, a spending budget for each agent:

```json
{
    "specversion": "1.0",
    "type": "costControl.alert",
    "source": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-contoso/providers/Microsoft.CognitiveServices/accounts/contoso-foundry",
    "id": "5d0c9a3e7b14f2a86c3e91d04b7a5f2e8c61d39a0b4e7f25c8d1a6e39b0f4c72",
    "time": "2026-12-20T17:42:10.1234567+00:00",
    "subject": "Cost control warning",
    "data": {
        "unit": "usd",
        "threshold": "80.0%",
        "action": "alert",
        "severity": "warning",
        "windowEnd": "2027-01-01T00:00:00.0000000+00:00",
        "costBasis": "estimate",
        "inputTokens": 1850,
        "outputTokens": 420,
        "cachedTokens": 0,
        "reasoningTokens": 0,
        "projectName": "fraud-risk",
        "model": "gpt-5.4-mini",
        "deploymentName": "gpt-5.4-mini",
        "deploymentType": "GlobalStandard",
        "region": "eastus2",
        "agentName": "fraud-case-review",
        "agentVersion": "3",
        "startDate": "2026-12-01T00:00:00.0000000+00:00",
        "endDate": "2027-07-01T00:00:00.0000000+00:00",
        "callCost": 0.0021,
        "totalConsumed": 400.12,
        "limit": 500,
        "remaining": 99.88
    }
}
```

| Field | What it contains |
| --- | --- |
| `source` | The resource ID of the Foundry resource that owns the cost control. |
| `data.projectName`, `data.agentName`, `data.model`, `data.deploymentName` | The project, agent, and deployment of the request that triggered the event. Fields that don't apply to the request are left out. |
| `data.unit` | `usd` for a spending budget, or `tokens` for a token budget. |
| `data.threshold` | The threshold that usage reached. |
| `data.costBasis` | `estimate` for a spending budget, which Foundry prices as described in [How cost controls price usage](../concepts/cost-controls.md#how-cost-controls-price-usage), or `usage` for a token budget. |
| `data.totalConsumed`, `data.limit`, `data.remaining` | The usage counted so far in the current period, the budget, and what's left. For a token budget, these values are strings, and `data.tokensConsumed` replaces `data.callCost`. |
| `data.callCost` and the token counts | The cost and tokens of the request that triggered the event. |
| `data.startDate`, `data.endDate` | The cost control's start and end dates, in UTC, when it has them. |
| `data.windowEnd` | When the current period ends and usage resets, in UTC. |

The event doesn't include the cost control's name. To tell cost controls on the same Foundry resource apart, compare `data.unit`, `data.limit`, and `data.startDate`, or send each cost control's alerts to its own topic.

While usage is at or above a threshold, Foundry sends an alert event for every request that counts toward the cost control, so one threshold can send many events. If your automation sends notifications, send one for each threshold and period. For example, keep the first event for each `source`, `data.limit`, `data.threshold`, and `data.windowEnd`, and also `data.agentName` or `data.projectName` for a budget per agent or project.

## Edit or delete a cost control

1. Go to the **Cost Control** tab where the cost control was created: **Manage** &gt; **Cost** for a resource, or **Monitor** in the project.
2. Select the name of the cost control. A details pane opens with its **Scope**, **Details**, such as the budget, period, and thresholds, and its usage this period.
3. Select **Edit** or **Delete**.
4. To edit, change the amount, reset period, dates, what it applies to, or the threshold actions, and then save your changes.

Changes take effect within 15 minutes. If you change how the budget is shared, or the reset period, usage starts counting again from zero. In the Foundry portal, you can't change the budget type or the token types after you create a cost control. To measure something different, create a new cost control and delete the old one. When you delete a cost control, its alerts and blocks stop.

Before you delete a project, delete the project's own cost controls. In this preview, you can't delete a project that has cost controls: the request fails with HTTP status code `409` and the error code `CostControlInUse`. Deleting the project's resource group doesn't finish until you delete them. The Foundry resource's cost controls don't prevent deleting a project.

## Respond when requests are blocked

When a cost control blocks usage, new requests that count toward it fail with HTTP status code `429` and the header `x-ms-budget-cause: budget_exceeded`. The error message starts with "Budget exceeded for cost control". For example, a blocked chat completions or responses request returns this error:

```json
{
    "error": {
        "message": "Budget exceeded for cost control.",
        "type": "too_many_requests",
        "param": null,
        "code": "budget_exceeded"
    }
}
```

The error code and other fields depend on the API that you call. Some APIs, such as agents, can return the same error code that a rate limit returns. The response also has these headers:

| Header | Value |
| --- | --- |
| `x-ms-budget-cause` | `budget_exceeded`. Only cost control blocks have this header. |
| `x-ms-applicable-policy-id` | The resource ID of the cost control that blocked the request. |
| `x-ms-budget-window-reset` | When the budget resets, or when the cost control ends if that comes first, in UTC. |
| `x-ms-cost-control-type` | `Cost` for a spending budget, or `Tokens` for a token budget. |

A blocked chat completions request currently also includes the header `Retry-After: 30`. It doesn't mean that the budget allows usage again by then. Client libraries that retry `429` responses automatically still retry a block. For example, with its default settings, the OpenAI Python library retries twice and waits for `Retry-After`, so a blocked chat completions request takes about a minute to fail. Don't rely on automatic retries for cost control blocks: turn them off for these calls, as the following example does, and retry in your own code only for other `429` responses.

Some responses might name the ID header `x-ms-applied-cost-control-id` instead of `x-ms-applicable-policy-id`. If your app reads the cost control's ID, check for both names.

Requests that the cost control doesn't cover keep running. When an agent streams its response, the HTTP status code is `200`, and the block arrives as an error event in the stream, with a message that starts with "Budget exceeded for cost control".

A `429` response can also come from quota or rate limits, and retrying with backoff helps for those. A cost control block doesn't clear until the budget allows usage again. So in your app, check for the `x-ms-budget-cause` header before you retry. For example, with the OpenAI Python library, where `client` is a client for your Foundry endpoint, turn off automatic retries with `max_retries=0`:

```python
import openai

try:
    response = client.with_options(max_retries=0).responses.create(
        model="gpt-5.4-mini", input="Summarize the case notes."
    )
except openai.RateLimitError as e:
    if e.response.headers.get("x-ms-budget-cause") == "budget_exceeded":
        # A cost control blocked the request. Don't retry until the budget resets.
        reset_time = e.response.headers.get("x-ms-budget-window-reset")
        print(f"Blocked by a cost control until {reset_time}: {e.message}")
    else:
        raise  # Quota or rate limit: retry with backoff.
```

For quota and rate limits, see [Manage quotas](quota.md).

To restore access, do one of the following:

- Raise the budget, or the threshold of the **Block usage** action.
- Wait for the next reset.
- Change what the cost control applies to.
- Delete the cost control.

## Troubleshoot cost controls

| Symptom | Cause | Resolution |
| --- | --- | --- |
| Usage against the budget shows **Usage unavailable** or **Application Insights isn't connected**. | No Application Insights resource is set up for the cost controls on the Foundry resource. | Select **Connect**, or ask an admin of the Foundry resource to select an Application Insights resource under **Usage data**. |
| Usage shows **Permission required**. | You can't read the usage data in the Application Insights resource. | Ask an admin for read access to that Application Insights resource, such as Monitoring Reader or Log Analytics Reader. |
| The **Azure Event Grid topic** field shows "Unsupported Azure Event Grid input schema". | The topic uses an input schema that cost controls don't support. | Select or create a topic that uses the CloudEvents v1.0 input schema. |
| You can't select **Agent** as a filter on a Foundry resource's cost control. | Agent filters need a **Project** filter with exactly one project. | Add a **Project** filter with one project first. To cover agents in several projects, create one cost control per project. |
| Requests still succeed after you save a **Block usage** action. | Changes take up to 15 minutes, and the request that crosses the threshold completes. When an agent streams its response, the block arrives as an error event in the stream, with HTTP status code `200`. | Wait 15 minutes, check streamed responses for a "Budget exceeded for cost control" error, and check that the cost control applies to the agents, models, or projects that send the requests. |
| Requests fail with `429`, but no cost control is near its limit. | The deployment reached its quota or rate limit. | Check for the `x-ms-budget-cause` header. Only cost control blocks have it. The error code alone can't tell a block from a rate limit. For quota, see [Manage quotas](quota.md). |
| A cost control's spending doesn't match the cost in the Foundry portal. | During public preview, cost controls price usage with a snapshot of your negotiated prices, and they aren't reconciled with your bill. The cost pages show Azure Cost Management data, 8 to 24 hours after usage. | No fix is needed. For details, see [How cost controls price usage](../concepts/cost-controls.md#how-cost-controls-price-usage). |
| Saving a **Send alert** action fails, or you can't select the topic. | You don't have the EventGrid Contributor role on the topic, or the topic doesn't allow key-based authentication. | Ask for EventGrid Contributor on the topic, and allow key-based authentication. |
| Alerts don't arrive, and the Event Grid topic shows no published events. | The cost control's alert uses an Event Grid connection that alerts can't use, such as an `AzureEventGrid` connection that you created yourself. Alerts skip it without an error. | Use the connection that Foundry creates when you select the topic under **Send alert** in the Foundry portal. With the REST API, use the `eventGridConnectionId` of a cost control that you created in the portal. |
| You can't see the **Cost Control** tab, or you can't create cost controls. | You don't have the required role. | See Prerequisites, and [Permissions for cost data and cost controls](../concepts/cost-management-permissions.md). |
| **Create** stays unavailable after you fill in the form. | A required field is empty or not valid, and its message might be scrolled out of view. Common causes are an empty **End date**, a filter without a value, and a **Send alert** threshold without a topic. | Scroll through each section for a message. Enter an end date, remove empty filters, and select a topic that uses the CloudEvents v1.0 input schema, or remove the **Send alert** threshold. |
| A model deployment isn't in the **Deployment** list. | The list shows only the GPT and OpenAI o-series model deployments that cost controls support. Models from other providers, such as Claude, and some newly released GPT models aren't listed. | To limit those deployments, use quota or AI gateway token limits. For what's supported, see [What's supported in this preview](../concepts/cost-controls.md#whats-supported-in-this-preview). |
| Requests to a deployment aren't counted or blocked. | The cost control isn't in effect for those requests yet. Changes take up to 15 minutes, and a model that doesn't have a price in that region yet, such as a newly released model, isn't counted. | Wait 15 minutes. Then check a successful response: requests that a cost control covers include headers such as `x-ms-budget-state` and `x-ms-applicable-policy-id`. If they're missing, or if `x-ms-available-pre-call-budget` doesn't go down for a **Spending** budget, the model might not have a price in that region yet. Use a **Tokens** budget, quota, or AI gateway token limits for it until it does. |
| Requests are still blocked after you raise the budget. | Changes take up to 15 minutes. Another cost control might also cover the requests, such as one on the Foundry resource that applies to your project. | Wait 15 minutes. Then check the project's **Cost Control** tab, which also lists the Foundry resource's cost controls that apply to the project, and the `x-ms-budget-cause` header of the blocked response. |
| A project's cost control doesn't block chat completions requests, or reaches its limit before the project uses that much. | Known issues in this preview: a project's cost controls count chat completions requests to the project but don't check them. Requests to the Foundry resource's endpoint, such as `https://<foundry-resource>.openai.azure.com`, also count toward the cost controls of the resource's default project, but those cost controls don't check them. | To block these requests, use a cost control on the Foundry resource, for example with a **Deployment** filter. Expect the default project's cost controls to include usage from requests to the resource's endpoint. |
| Creating several cost controls fails with `409` and the error code `RequestConflict`, for example in an ARM template or Bicep deployment. | Requests that create cost controls on the same Foundry resource overlapped. | Create cost controls one at a time. In Bicep, add `@batchSize(1)` to a loop that creates cost controls. Then deploy again, or retry the failed requests. |
| Deleting a project fails with `409` and the error code `CostControlInUse`, or deleting its resource group doesn't finish. | The project has its own cost controls. | Delete the project's cost controls on its **Cost Control** tab or with the REST API, and then delete the project. A resource group deletion that's in progress continues after you delete them. |