# Fireworks model quotas and rate limits - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/fireworks-quota

Fireworks model deployments in Microsoft Foundry use both Foundry quota and Fireworks adaptive rate limits. Quota controls how much capacity you can allocate, while the adaptive rate limit controls how much traffic a deployment can process at a given time.

Important

Allocated quota isn't immediately available throughput. A deployment can have enough allocated quota and still receive HTTP 429 responses while its active rate limit adapts to traffic.

## How quota and rate limits work together

Four concepts determine how much traffic a Fireworks deployment can process:

| Concept | Applies to | What it means |
| --- | --- | --- |
| Quota pool | Subscription | The total input TPM quota available to distribute across Fireworks deployments. |
| Deployment allocation | Deployment | The input TPM quota that you assign through the **Tokens per Minute Rate Limit** setting. |
| Active rate limit | Deployment | The input TPM that the deployment can process at the current time. This limit adapts to traffic. |
| Model ceiling | Model | The maximum input TPM that Fireworks supports for the model. |

In the Foundry portal, the **Tokens per Minute Rate Limit** setting is the deployment allocation. It isn't the deployment's current active rate limit.

The active rate limit can't exceed the deployment allocation or the model ceiling, whichever is lower. For a new deployment, the initial active rate limit varies by model. Increasing the allocation doesn't make the new amount immediately available. The active rate limit grows as usage increases.

## Start with the quota pool

For pay-per-token deployments, subscriptions in [quota tier 3 or higher](../../foundry-models/quotas-limits.md#quota-tiers) receive 216 million input tokens per minute (TPM) of default quota in each of these pools:

- **Global Standard**
- **Data Zone Standard**

Here, quota tier refers to the Foundry quota tier for your Azure subscription. Global Standard and Data Zone Standard are separate pools. Allocations in one pool don't consume quota from the other pool.

You can distribute a pool across multiple Fireworks deployments. The sum of the allocations can't exceed the available quota in that pool. To assign quota, set **Tokens per Minute Rate Limit** when you [deploy a Fireworks model](enable-fireworks-models.md#deploy-fireworks-models-from-the-foundry-portal).

## Model ceilings

The model ceiling depends on the size of the model. The ceiling is a maximum, not the initial active rate limit.

| Model size | Pay-per-token models | Maximum input TPM |
| --- | --- | --- |
| Small, under 800 billion parameters | `FW-DeepSeek-V4.1-Flash`, `FW-DeepSeek-V4.1-Flash-1017`, `FW-GLM-5.3`, `FW-GLM-5.3-Flash` | 216 million |
| Medium, 800 billion to 1.6 trillion parameters | - | 129.6 million |
| Large, 1.6 trillion or more parameters | `FW-Kimi-K3`, `FW-Kimi-K3.1-Pro` | 64.8 million |

Increasing subscription quota or deployment allocation doesn't increase a model ceiling.

For example, allocating 216 million input TPM to a large model doesn't raise its model ceiling above 64.8 million input TPM. Similarly, allocating 216 million input TPM to a small model doesn't make that throughput immediately available.

## How the active rate limit changes

Fireworks adjusts each deployment's active rate limit independently based on recent traffic. Traffic on one deployment doesn't ramp up the active rate limit on another deployment.

| Change | When it happens | Effect |
| --- | --- | --- |
| Ramp up | Usage during the previous minute is more than 50% of the active limit. The limit can change at most once every 15 minutes. | The limit increases by 25%, up to the deployment allocation or model ceiling. |
| Ramp down | For three days, the highest usage in any 15-minute period stays below one-third of the active limit, and the limit hasn't changed for 24 hours. | The limit decreases by 20%, at most once per day. |
| Reset | The deployment receives no traffic for more than 72 hours. | The limit returns to its default rate limit. |

Bursty traffic can reach the active rate limit before it has time to ramp up. Traffic below half of the active rate limit doesn't trigger a ramp-up.

The 15-minute interval is the earliest that another increase can occur. It doesn't guarantee an increase every 15 minutes. Increase production traffic gradually. Usage above half of the current limit allows the limit to ramp up, while usage above the limit receives 429 responses.

## Example: Ramp Total Input TPM from 5 million to 216 million

Suppose you previously configured an `FW-GLM-5.3-Flash` deployment for 5 million TPM. You then increase its allocation to the full 216 million TPM. The 5-million starting value in this example is the deployment's previously configured value. It isn't a default limit, and it isn't calculated from the new 216-million allocation.

After you change the allocation, the Total Input TPM limit starts at 5 million and adapts toward the new allocation:

1. Send more than 2.5 million but fewer than 5 million total input tokens per minute. This usage is above half of the limit without exceeding it.
2. At the earliest, after 15 minutes, the Total Input TPM limit increases by 25% to 6.25 million.
3. Increase total input traffic gradually, keeping usage between approximately 3.1 million and 6.25 million TPM.
4. Repeat the process. The active limit increases to approximately 7.8 million, 9.8 million, 12.2 million, and then continues to increase by 25%.

If the deployment qualifies for an increase at every 15-minute interval, after 17 increases the Total Input TPM limit reaches 216 million. The earliest this can occur is approximately 4 hours and 15 minutes. At that point, the deployment allocation and Total Input TPM model ceiling both prevent further increases.

If total input traffic later stabilizes at 20 million TPM, the limit remains unchanged for three days. It can then decrease by 20% each day until traffic is more than one-third of the limit. If the deployment receives no traffic for more than 72 hours, the Total Input TPM limit resets to 5 million, the starting value in this example.

## Respond to HTTP 429 errors

Use the cause of the limit to choose the next action:

| Situation | Action |
| --- | --- |
| Your subscription has enough Fireworks quota, but you assigned less TPM to the deployment than it needs. | Increase the deployment's **Tokens per Minute Rate Limit** setting. |
| Your subscription doesn't have enough Fireworks quota for your deployments. | Submit a [Fireworks quota increase request](https://aka.ms/fireworks-quota). |
| Your deployment has enough allocated quota, but its active rate limit is lower. | Ramp up traffic gradually. A quota increase doesn't bypass the adaptive rate limit. |
| The active rate limit reaches the model ceiling. | The limit can't ramp higher. Increasing quota or deployment allocation doesn't raise the model ceiling. |

A quota increase gives your subscription more Fireworks quota to assign to deployments. It doesn't change a model ceiling or bypass a deployment's adaptive rate limit.

When you retry a request:

- If a 429 response includes a `Retry-After` header, wait for the specified interval before retrying.
- If a 429 response doesn't include `Retry-After`, use exponential backoff.

For more information about retry behavior, see [Fireworks adaptive rate limits](https://docs.fireworks.ai/serverless/rate-limits).