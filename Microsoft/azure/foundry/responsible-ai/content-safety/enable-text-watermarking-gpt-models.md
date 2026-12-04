# Enable text watermarking for Microsoft Foundry GPT model deployments - Azure AI services | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/content-safety/enable-text-watermarking-gpt-models

Note

The following implementation guidance exclusively applies to Azure OpenAI GPT models once text watermarking is available.

This article explains how to enable imperceptible text watermarking for supported GPT model deployments that use the Chat Completions API or the Responses API in Microsoft Foundry. The watermarking capability runs in the model-serving stack. You don't implement the watermarking algorithm in your application.

Your application team selects the deployment mode, updates request handling when needed, and validates that watermarking works through the complete production path.

Important

Text watermarking availability varies by model, model version, region, and serving path. Confirm that each planned deployment supports watermarking before you configure or release it. For the current list of supported models, see [Content provenance for Foundry models](provenance-disclosure.md#text).

## Prerequisites

- An Azure subscription. If you don't have one, [create a free account](https://azure.microsoft.com/free/).
- A Foundry resource with a GPT model deployment that uses the Chat Completions API or the Responses API.
- A model and version that support text watermarking in your target region and serving path. See [Content provenance for Foundry models](provenance-disclosure.md#text).
- Permission to create or update model deployments on the resource.
- A decision on which outputs must be watermarked and whether the requirement applies globally or to specific product, user, or jurisdictional scenarios. Consult your legal or compliance advisors as appropriate.

## How text watermarking configuration works

You configure text watermarking on each applicable model deployment through the `properties.textWatermarking` deployment property. The property supports three values: `Disabled`, `RequestControlled`, and `AlwaysEnabled`.

Note

Configuration is deployment-specific. Enabling watermarking on one deployment doesn't automatically configure other deployments in the same resource, project, environment, region, or subscription.

| Value | Behavior | When to use it |
| --- | --- | --- |
| `Disabled` | Watermarking is off. This value is the default. | Use when watermarking isn't required or the deployment isn't ready. |
| `RequestControlled` | Watermarking is off unless the request includes the supported opt-in header. | Use when only selected requests should be watermarked. |
| `AlwaysEnabled` | Every eligible request to the deployment is watermarked. No request-header change is required. | Use when all eligible requests to the deployment should be watermarked. |

### Request and deployment behavior

The deployment setting determines whether the request header can enable watermarking. Use the exact header `x-ms-oai-enable-text-watermark: true` only with `RequestControlled`.

| Deployment value | Request header | Result |
| --- | --- | --- |
| `Disabled` | Absent or present | Watermarking isn't applied. |
| `RequestControlled` | Absent | Watermarking isn't applied. |
| `RequestControlled` | `x-ms-oai-enable-text-watermark: true` | Watermarking is applied. |
| `AlwaysEnabled` | Absent or present | Watermarking is applied and overrides the request header if applied. |

Important

Use `x-ms-oai-enable-text-watermark` as the request header. Don't depend on similarly named development or test headers.

## Plan the rollout

Complete the following planning steps before you change a production deployment:

1. Confirm the product requirement. Determine which outputs must be watermarked and whether the requirement applies globally or to defined product, user, or jurisdictional scenarios.
2. Select a supported model. Use a model and version that support text watermarking in the target region and serving path.
3. Inventory every serving deployment. Include production, staging, secondary, failover, rollback, and temporary deployments.
4. Choose an enablement mode. Decide whether watermarking is off, selected per request, or on for every eligible request.

### Choose the enablement mode

| If your requirement is... | Choose | Application change |
| --- | --- | --- |
| Don't apply text watermarking. | `Disabled` | No request-header change is needed. |
| Apply watermarking only to selected requests. | `RequestControlled` | Add `x-ms-oai-enable-text-watermark: true` to each request that must be watermarked. |
| Apply watermarking to every eligible request sent to the deployment. | `AlwaysEnabled` | No request-header change is needed. |

Tip

If every eligible request must be watermarked, `AlwaysEnabled` avoids relying on each calling application to add a request header.

## Configure a model deployment

Set `properties.textWatermarking` on each applicable model deployment through your standard deployment create or update process. Preserve all other required deployment properties, such as `sku` and `properties.model`.

Important

Use Azure Resource Manager API version 2026-09-15-preview or newer to access the text watermarking properties.

The following example sets the property with the REST API. Replace the placeholder values with your subscription ID, resource group, resource name, deployment name, and model details.

```bash
curl -X PUT https://management.azure.com/subscriptions/<your-subscription-id>/resourceGroups/<your-resource-group>/providers/Microsoft.CognitiveServices/accounts/<your-account-name>/deployments/<your-deployment-name>?api-version=2026-09-15-preview \
  -H "Content-Type: application/json" \
  -H 'Authorization: <your-ARM-token>' \
  -d '{"sku":{"name":"GlobalStandard","capacity":100},"properties":{"textWatermarking":"AlwaysEnabled","model":{"format":"OpenAI","name":"<model-name>","version":"<model-version>"}}}'
```

The following is an HTTP configuration example:

```http
PATCH https://management.azure.com/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account>/deployments/<deployment>?api-version=2026-09-15-preview
Authorization: Bearer <ARM-token>
Content-Type: application/json

{"properties": {"textWatermarking": "AlwaysEnabled"}}

```

A successful request returns HTTP status `200` or `201` with a JSON response containing the deployment details.

**Reference:**[Deployments - Create Or Update](https://learn.microsoft.com/en-us/rest/api/aiservices/accountmanagement/deployments/create-or-update)

### Option 1: Enable watermarking for every request

Set the deployment value to `AlwaysEnabled`. Requests to that deployment are watermarked without an application header change.

```json
{
  "properties": {
    "textWatermarking": "AlwaysEnabled"
  }
}
```

### Option 2: Control watermarking per request

Set the deployment value to `RequestControlled`.

```json
{
  "properties": {
    "textWatermarking": "RequestControlled"
  }
}
```

For every request that must be watermarked, send the following header:

```http
x-ms-oai-enable-text-watermark: true
```

Note

With `RequestControlled`, a request that doesn't include the opt-in header isn't watermarked. Verify that proxies, gateways, SDK wrappers, retry paths, and background jobs preserve the header.

### Option 3: Keep watermarking disabled

Set the deployment value to `Disabled`. This setting is the default state.

```json
{
  "properties": {
    "textWatermarking": "Disabled"
  }
}
```

## Apply the configuration to every serving path

Because the setting is deployment-specific, repeat the configuration and validation for each deployment that can serve in-scope traffic:

- Primary production deployments.
- Secondary, failover, and disaster-recovery deployments.
- Staging and preproduction deployments used for release validation.
- Deployments in each applicable region.
- Rollback or previous-version deployments that can be restored.
- Temporary or migration deployments that can receive live traffic.

Important

A supported model doesn't by itself mean that watermarking is enabled. The deployment must have an explicit configuration, and the full request path must be validated.

## Validate the integration

After configuration, validate the product experience. Imperceptible watermarking isn't visually apparent, so visual inspection isn't a valid test.

### Confirm the deployment state

- Read the deployed configuration and confirm the expected `properties.textWatermarking` value.
- Confirm that the application is calling the intended deployment, region, and model version.
- Repeat the check for every serving path in scope.

### Send controlled test requests

Use synthetic, noncustomer test prompts and verify the expected behavior for the configured mode.

| Test | Expected result |
| --- | --- |
| `Disabled` with no header | Output isn't watermarked. |
| `RequestControlled` with no header | Output isn't watermarked. |
| `RequestControlled` with the supported header | Output is watermarked. |
| `AlwaysEnabled` with no header | Output is watermarked. |

### Release acceptance criteria

| Area | Acceptance criterion |
| --- | --- |
| Model support | Every in-scope deployment uses a supported model, version, region, and serving path. |
| Configuration | `properties.textWatermarking` is explicitly set to the intended value on every in-scope deployment. |
| Request handling | `RequestControlled` paths send the supported header on every request that must be watermarked. |
| Product validation | The end-to-end experience, release pipeline, monitoring, and rollback path pass validation. |

## Troubleshoot common issues

| Symptom | Checks and corrective action |
| --- | --- |
| Some environments work and others don't. | Check each deployment independently. Compare model versions, regions, deployment properties, and request paths. |
| Only some callers produce watermarked output. | If you're using `RequestControlled`, trace header propagation through every caller, proxy, gateway, retry, and background workflow. If all callers must produce watermarked output, consider `AlwaysEnabled`. |
| `AlwaysEnabled` is set, but the application still adds a header. | No header is required. Confirm the application reaches the deployment where the setting was applied. |
| A sibling or failover deployment remains unwatermarked. | Configure that deployment explicitly. Deployment settings don't propagate automatically. |

## Responsibilities and limitations

- **Model and service support**: Watermarking is available only for supported model, version, region, and serving-path combinations.
- **Application decision**: You're responsible for choosing when to apply watermarking and for aligning that choice to your product and compliance requirements.
- **Deployment coverage**: You're responsible for configuring every in-scope deployment.
- **Validation and release**: You're responsible for product validation, rollout, monitoring, and rollback.
- **Imperceptible signal**: The watermark is machine-detectable and isn't a visible label in generated text.