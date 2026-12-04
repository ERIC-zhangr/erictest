# Enforce Token Limits for Models - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-enforce-limits-models

This article explains how to view existing token-limit settings in Microsoft Foundry and update the underlying Azure API Management policy. This workflow applies when Azure API Management serves as the AI gateway for your model traffic. It doesn't apply to the distinct new AI Gateway resource, which has a separate management experience.

Important

Existing token-management settings remain visible in Foundry as read-only. You can no longer create, edit, or delete these settings in Foundry. Make future changes by editing API Management policy XML in the Azure portal or by using your organization's code-based API Management policy deployment process.

Existing API Management instances, routes, policies, and gateway traffic continue to operate, and you don't need to migrate to AI Gateway. Only the management of token-limit settings moved out of Foundry.

## Prerequisites

- An Azure account with an active subscription. If you don't have one, create a [free Azure account, which includes a free trial subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A model route that sends requests through an Azure API Management instance.
- Access to the API Management instance and permission to edit the policy at the scope where the token limit applies.

## Understand token-limit enforcement

Azure API Management can serve as an AI gateway between clients and model deployments. Its `llm-token-limit` inbound policy limits prompt and completion token consumption for each configured `counter-key`. You can configure a token rate, a quota, or both. The policy isn't intrinsically scoped to a Foundry project.

[![Diagram showing client requests routed through Azure API Management as an AI gateway before reaching model deployments in a Foundry project.](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/gateway-architecture-diagram.png)](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/gateway-architecture-diagram.png#lightbox)

API Management supports the policy at the global, workspace, product, API, and operation scopes. Locate and edit the existing policy at its applied scope. Don't move it to another scope without reviewing the effect. Policies that use the same `counter-key` share the same token counter across scopes.

## View existing settings in Foundry

Use the existing token-management view in Foundry to review previously configured settings. These settings are read-only. To create, edit, or delete a token limit, work with the API Management policy XML instead.

## Edit token limits in Azure API Management

1. In the [Azure portal](https://portal.azure.com), open the API Management instance that routes the model traffic.
2. Locate the existing policy at the scope where it applies.
3. Open the policy code editor.
4. In the `inbound` section, find the `llm-token-limit` policy element.
5. Review the `counter-key` and preserve its intended counter-sharing behavior.
6. Update `tokens-per-minute` for rate limiting, `token-quota` with `token-quota-period` for quota limiting, or both sets of attributes.
7. Review the required `estimate-prompt-tokens` setting.
8. Select **Save**.

For detailed policy syntax and attributes, see [Limit large language model API token usage](https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy). For more information about finding and editing a policy at its applied scope, see [Set or edit Azure API Management policies](https://learn.microsoft.com/en-us/azure/api-management/set-edit-policies).

You can alternatively make the same policy change through your organization's existing code-based API Management deployment process.

The `counter-key` and `estimate-prompt-tokens` attributes are required. Configure one of the following combinations:

- `tokens-per-minute`
- `token-quota` and `token-quota-period`
- Rate and quota attributes together

Supported quota periods are `Hourly`, `Daily`, `Weekly`, `Monthly`, and `Yearly`.

## Understand rate and quota behavior

- A token rate limits prompt and completion token consumption per minute for the configured `counter-key`. Requests that exceed the rate receive `429 Too Many Requests`.
- A token quota limits prompt and completion token consumption during a fixed quota window. Requests that exceed the quota receive `403 Forbidden`.
- Hourly, daily, weekly, monthly, and yearly quota windows start at times calculated in Coordinated Universal Time (UTC).

Concurrent requests can temporarily exceed a rate or quota because exact token usage might not be known until responses return. After the counters update, API Management blocks subsequent requests that exceed the configured limit.

When `estimate-prompt-tokens` is `false`, an over-limit prompt can reach the backend before response usage updates the counter. When the setting is `true`, API Management estimates prompt tokens before it forwards the request. For streaming requests, API Management estimates prompt tokens.

## Verify enforcement

Use controlled settings and nonproduction traffic for verification. Don't exhaust a production quota.

1. Send test requests through the API Management gateway endpoint, not directly to the model endpoint.
2. Use a controlled rate setting to verify that requests exceeding the configured token rate receive `429 Too Many Requests`.
3. If you also need to verify a quota, use a controlled nonproduction quota and confirm that requests exceeding it receive `403 Forbidden`.
4. Review API Management logs or tracing to confirm that requests reached the gateway and the intended policy ran.

## Troubleshoot

| Problem | What to check |
| --- | --- |
| The limit has no effect. | Confirm that the application uses the API Management gateway endpoint. Calls to the direct model endpoint bypass the API Management policy. |
| Unrelated traffic appears to consume the same limit. | Review `counter-key` values. The same key shares a counter across policy scopes. |
| Concurrent requests temporarily exceed the limit. | Exact usage might be available only after responses return. Check subsequent requests after the counters update. |
| A quota resets at an unexpected time. | Quota windows use fixed periods with start times calculated in UTC. |
| Token settings can't be changed in Foundry. | Existing settings are read-only in Foundry. Edit the API Management policy XML in the Azure portal or use your organization's code-based policy deployment process. |