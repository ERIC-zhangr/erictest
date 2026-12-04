# Quotas and limits for model router - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-router-quotas

Model router in Microsoft Foundry has its own quota, separate from the quota for the models it routes to. You size one limit for each deployment, no matter which models answer. This article explains how much quota you get, how it's scoped, how routed requests count against it, and how to check, change, and increase it. It also covers the limit for Auto (model router without a deployment) and the other limits that apply.

- Each model router deployment has a tokens-per-minute (TPM) limit and a requests-per-minute (RPM) limit. They apply to every request the deployment routes, whichever model answers.
- You assign quota to deployments in units. One unit is 1,000 TPM and 1 RPM, and a new deployment gets 10 units by default.
- Global Standard model router quota is one pool per subscription, shared across all regions. Data Zone Standard quota is one pool per subscription in each data zone.
- Auto (preview) has its own limit, which depends on your resource's region and on how much of your subscription's Global Standard model router quota isn't assigned to deployments.
- You don't need quota for the underlying models, except for your own deployments that serve routed requests (preview) and your Claude deployments.

Important

Features or capabilities marked (preview) in this article are in public preview and are subject to the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/). Previews are provided without a service-level agreement, and Microsoft doesn't recommend them for production workloads. Certain features might not be supported or might have constrained capabilities.

## How model router quota works

Model router quota has its own names, one for each deployment type. You assign it to model router deployments in units of capacity.

| Deployment type | Quota name | One unit of capacity | Scope |
| --- | --- | --- | --- |
| Global Standard | `OpenAI.GlobalStandard.ModelRouter` | 1,000 TPM and 1 RPM | One pool per subscription, shared across all regions. |
| Data Zone Standard | `OpenAI.DataZoneStandard.ModelRouter` | 1,000 TPM and 1 RPM | One pool per subscription in each data zone, for example US or EU. |

- When you create a model router deployment, you set its capacity in units (`sku.capacity`). The default is 10 units (10,000 TPM and 10 RPM). That capacity comes out of the matching pool: your subscription's Global Standard pool, or the Data Zone Standard pool for the deployment's data zone.
- Because the Global Standard pool is shared across regions, Global Standard model router deployments in every region draw from the same quota.
- The deployment's limits apply to every request it routes, whichever model answers. You don't need quota for the underlying models, except for your own deployments that serve requests and your Claude deployments.
- Auto doesn't use a deployment, so its limit works differently. See Quota for Auto.

## Quota by usage tier

Your subscription's model router quota depends on its usage tier. For how tiers work, see [Quota tiers](../quotas-limits.md#quota-tiers). As of November 4, 2026, the model router limits are:

| Tier | Global Standard RPM | Global Standard TPM | Data Zone Standard RPM | Data Zone Standard TPM |
| --- | --- | --- | --- | --- |
| Tier 1 | 1,000 | 1,000,000 | 300 | 300,000 |
| Tier 2 | 2,000 | 2,000,000 | 670 | 670,000 |
| Tier 3 | 4,000 | 4,000,000 | 1,000 | 1,000,000 |
| Tier 4 | 7,000 | 7,000,000 | 2,000 | 2,000,000 |
| Tier 5 | 10,000 | 10,000,000 | 3,000 | 3,000,000 |
| Tier 6 | 15,000 | 15,000,000 | 4,000 | 4,000,000 |

Subscriptions in the Free tier (Tier 0) have no model router quota.

## Check your quota

# [Foundry portal](#tab/portal)
1. In the [Foundry portal](https://ai.azure.com/?cid=learnDocs), select **Manage** in the upper-right navigation.
2. Select **Quota**, and then select the **Token per minute** tab.
3. Find the model router entries. They show how much quota is assigned to deployments and how much is still available.

For the full walkthrough, see [View and request quotas in Foundry portal](../../how-to/quota.md#view-and-request-quotas-in-foundry-portal).

# [Azure CLI](#tab/cli)
Replace `eastus2` with your resource's region:

```azurecli
az cognitiveservices usage list --location eastus2 \
  --query "[?ends_with(name.value, '.ModelRouter')].{quota:name.value, used:currentValue, limit:limit}" \
  --output table
```

The output shows each model router quota, how much is assigned to deployments, and the limit. Values are in units of capacity, so `1000.0` means 1,000 units, or 1,000,000 TPM. The following illustrative output is for a Tier 1 subscription with two Global Standard deployments and one Data Zone Standard deployment, each with 10 units:

```output
Quota                                Used    Limit
-----------------------------------  ------  -------
OpenAI.GlobalStandard.ModelRouter    20.0    1000.0
OpenAI.DataZoneStandard.ModelRouter  10.0    300.0
```

---

## Change a deployment's limit

To give a model router deployment more or less capacity, change its quota allocation on the **Quota** page. Select the deployment, and then edit its allocation under **Affiliated deployments using shared quota**. For the steps, see [View and request quotas in Foundry portal](../../how-to/quota.md#view-and-request-quotas-in-foundry-portal).

To set capacity with the REST API or Azure CLI, set `sku.capacity` in the deployment request, in units of 1,000 TPM. To change an existing deployment, send its `PUT` request again with the new value. For examples, see [Set capacity](../how-to/model-router-configure.md#set-capacity).

## Increase your quota

To get more model router quota than your tier allows, submit a quota request. Requests are reviewed manually.

1. Open the [quota request form](https://aka.ms/oai/stuquotarequest).
2. For the quota type, select **Model Deployment**.
3. For the model type, select **Azure OpenAI**.
4. Choose your deployment type: **Global Standard** or **Data Zone Standard**.
5. For the model, select **ModelRouter**.
6. Complete the rest of the form, and then submit it.

After the increase is approved, assign the new quota to your deployments. Quota that you leave unassigned also raises Auto's limit. See Quota for Auto.

## Quota for Auto

Auto (preview) is a model router without a deployment: you set `model` to `auto` in the request. It has no `sku.capacity` to set. Its limit comes from your subscription's Global Standard model router quota that isn't assigned to deployments, and your resource's region sets how much of that quota Auto gets:

| Your resource's region | Auto's limit | How to get more |
| --- | --- | --- |
| West US 3 | All of your subscription's Global Standard model router quota that isn't assigned to deployments. | Reduce or delete unused model router deployments to free quota, or request a quota increase. |
| Every other model router region | 1% of your subscription's Global Standard model router quota that isn't assigned to deployments, rounded up to a whole unit (1,000 TPM and 1 RPM). For example, a Tier 1 subscription (1,000,000 TPM) with no model router deployments gets 10,000 TPM and 10 RPM. It isn't shown in the portal. | Request a quota increase, or deploy model router for dedicated capacity. |

In every region, Global Standard model router deployments reduce Auto's limit, because they draw from the same subscription-wide pool. For example, a subscription with 3,000 units of Global Standard model router quota and 2,980 units assigned to deployments has 20 units left. Auto then gets 20,000 TPM and 20 RPM in West US 3, and 1,000 TPM and 1 RPM in every other region.

To see Auto's current limit, check the `x-ratelimit-limit-tokens` and `x-ratelimit-limit-requests` headers on any Auto response. The `x-ratelimit-remaining-tokens` and `x-ratelimit-remaining-requests` headers show what's left in the current window.

If Auto requests fail with the error `Insufficient quota available for instant inference`, all of your subscription's Global Standard model router quota is assigned to deployments. To fix it, reduce or delete unused model router deployments, or request more quota.

Auto always processes data as Global Standard. For production traffic, higher limits, a custom content filter, or Data Zone Standard, [deploy your own model router](../how-to/model-router.md#deploy-your-own-model-router). To compare the two, see [Choose Auto or your own deployment](../how-to/model-router-configure.md#choose-auto-or-your-own-deployment).

## Quota when your deployments serve requests

Your own deployments serve routed requests first (preview). After model router picks a model, it serves the request from your own deployment of that model when one exists in the same Foundry resource with the exact model name and version: first a provisioned throughput (PTU) deployment (Global Provisioned, Data Zone Provisioned, or Regional Provisioned) for OpenAI models, and then a pay-as-you-go deployment (Standard, Global Standard, or Data Zone Standard). When your deployment serves a request:

- On a provisioned deployment, the request uses that deployment's PTUs. You pay only the model router routing fee, because you already pay for the PTUs.
- On a pay-as-you-go deployment, the request counts against that deployment's quota and rate limits. You pay that deployment's usage, plus the routing fee.
- The request also counts against your model router deployment's limits, which apply to every request it routes.
- If your deployment returns a retryable error, such as HTTP 429, model router moves down the capacity order for the same model: from your provisioned deployment to your pay-as-you-go deployment, and then to router-managed capacity. If those also fail, it fails over to the next-ranked model.

Responses don't show which capacity served a request. To make a deployment eligible, see [Use your own deployments for routed requests](../how-to/model-router-configure.md#use-your-own-deployments-for-routed-requests).

## When you reach the limit

Requests that exceed a deployment's limits fail with HTTP status code `429`. Every response includes headers that show the deployment's limits and what remains in the current window:

| Header | Meaning |
| --- | --- |
| `x-ratelimit-limit-tokens` | The deployment's TPM limit. |
| `x-ratelimit-remaining-tokens` | Tokens left in the current window. |
| `x-ratelimit-limit-requests` | The deployment's RPM limit. |
| `x-ratelimit-remaining-requests` | Requests left in the current window. |
| `x-ratelimit-renewalperiod-tokens`, `x-ratelimit-renewalperiod-requests` | The window length, in seconds. |

To reduce `429` errors:

- Retry with exponential backoff. For guidance and samples, see [Rate limit best practices](../how-to/quota.md#rate-limit-best-practices).
- Increase the deployment's capacity, if your subscription has quota available. See Change a deployment's limit.
- Request more quota.

## Other limits

| Limit | Details | What to do |
| --- | --- | --- |
| Context window | The smallest context window among the models in your pool. A request with a larger context succeeds only if it's routed to a model that supports it. | Use a [model subset](../how-to/model-router-configure.md#route-to-a-subset-of-models) of models that support the context length you need. |
| Maximum output tokens | Depends on the model that serves the request. | Set an output limit that every model in your pool supports. |
| Input types | Text and images. Model router bases its routing decision on the text only. Audio input isn't supported. | Use a direct model deployment for audio. |
| Model parameters | When the selected model doesn't support a parameter, such as `temperature` on a reasoning model, model router drops it. | For details, see [How model router handles parameters](../how-to/model-router-apis.md#how-model-router-handles-parameters). |
| Claude models | Claude deployments have their own quotas and rate limits. | See [Claude models quotas and rate limits](../../foundry-models/concepts/claude-models-quotas-limits.md). |