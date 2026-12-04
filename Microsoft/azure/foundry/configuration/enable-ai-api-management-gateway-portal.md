# Configure Azure AI Gateway in your Foundry resources - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/configuration/enable-ai-api-management-gateway-portal

Microsoft Foundry can consume models through either [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview) or [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities). These options are distinct resource types with separate management experiences. Use this article to choose an option and make gateway-managed models and tools available to Foundry projects.

Note

The Azure AI Gateway integration in the Foundry UI is rolling out gradually and might not yet be available in your Foundry experience. If the integration isn't visible, you can continue to create and manage Azure AI Gateway by using the [Azure AI Gateway portal](https://ai.gateway.azure.com/) or [`az aigateway`](https://learn.microsoft.com/en-us/azure/ai-gateway/get-started-cli). The Foundry UI steps that expose gateway aliases to projects require the integration to be available.

**In this article:**

- When to use Azure AI Gateway with Foundry
- How the hub-and-spoke pattern works
- Hub-and-spoke pattern with Azure AI Gateway
- Hub-and-spoke pattern with API Management
- View gateway traces with Foundry
- Existing API Management customers: what is changing in Foundry

## Prerequisites

- Access to the [Azure AI Gateway portal and in-product documentation](https://ai.gateway.azure.com/docs) or code-based management tools for Azure AI Gateway, or access to the [Azure portal](https://portal.azure.com) or code-based management tools for API Management.
- Permissions to manage the selected gateway and its configuration, and the credentials or identity permissions required for runtime access.
- A Foundry resource and project that consume gateway-managed models through connected models.
- The model or tool endpoint details and authentication information required by the gateway and its backends.

## When to use Azure AI Gateway with Foundry

Foundry provides built-in controls for building and operating AI applications and agents, including access control, deployment policies, quotas, content filtering, tracing, evaluations, and cost visibility. These controls are sufficient for many single-project workloads.

### Customer motivation

- **Why use Azure AI Gateway?** Apply consistent governance, security, traffic management, and visibility across AI workloads.
- **Why use a hub-and-spoke pattern?** Centralize ownership and control while multiple teams independently consume approved AI resources.
- **Why integrate with Foundry?** Give developers access to centrally governed models and tools in their existing Foundry development experience.

Consider Azure AI Gateway when you need a centralized control point across applications, teams, models, tools, or model providers. Common scenarios include:

- Publishing approved models and tools across applications or teams while applying shared controls.
- Giving applications stable aliases instead of coupling them to backend model identities.
- Separating caller credentials from the credentials that the gateway uses for backends.
- Using models across providers or subscriptions through consistent endpoints, with centralized routing and failover.
- Governing tools and Model Context Protocol (MCP) servers centrally.
- Applying organization-wide policies for access, safety, data handling, or request processing.
- Centralizing usage controls, logging, and visibility across applications, teams, and providers.

A gateway isn't required for Foundry's own controls. If one team manages a workload and those controls meet its requirements, you might not need another gateway.

A gateway might add a runtime dependency and an operational surface. For a single team or workload, you might decide against it unless the shared governance benefits justify that additional responsibility.

## How the hub-and-spoke pattern works

In a hub-and-spoke pattern, central model and tool providers connect to a gateway hub. The hub publishes approved models through stable aliases and exposes gateway-routed tool endpoints to Foundry project spokes. This pattern lets multiple teams share governance without sharing backend credentials or coupling applications to backend model identities. Applications must use a gateway runtime endpoint for the gateway to enforce its policies.

[![Architecture diagram showing model and tool sources routed through Azure AI Gateway to connected models and Foundry project spokes.](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/hub-spoke-gateway-pattern.svg)](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/hub-spoke-gateway-pattern.svg#lightbox)

For example, an organization might divide responsibilities as follows:

- **Administrators** might curate approved models and tools and configure backend endpoints, authentication, networking, access, runtime policies, and observability at the gateway.
- **Developers** might consume approved connected models in their projects. For MCP servers or other tools, developers might use the gateway-routed endpoint that an administrator supplies instead of a direct backend endpoint.

Organizations can organize these responsibilities differently to fit their teams and governance requirements.

Foundry provides the project consumption and visibility experience. The gateway remains the runtime policy enforcement point. Management access to a gateway doesn't by itself grant runtime access.

As a separate, optional control, administrators can use [built-in policies for model deployment](../how-to/model-deployment-policy.md) to restrict model publishers or model asset IDs that developers can deploy. This policy must be configured separately. It complements gateway governance but doesn't force runtime traffic through a gateway.

## Hub-and-spoke pattern with Azure AI Gateway

Azure AI Gateway has its own resource type and management experience, separate from API Management.

To expose models from Azure AI Gateway to Foundry projects:

1. Create a gateway in the [Azure AI Gateway portal and in-product documentation](https://ai.gateway.azure.com/docs), or follow the [Azure AI Gateway CLI quickstart](https://learn.microsoft.com/en-us/azure/ai-gateway/get-started-cli) to use `az aigateway`.
2. Outside Foundry, configure providers, registered models, aliases, policies, authentication, networking, and monitoring or observability for the gateway.
3. In Foundry, open **Manage** &gt; **Gateways**, and then select **Azure AI Gateway**.
4. Select the gateway and inspect its providers, registered models, and aliases.
5. Choose the consuming projects and the authentication method for their connections.

    - **API key:** In the Azure AI Gateway portal, open the gateway and select **Access**. Copy the API key, and then use it when configuring the connections for the consuming projects.
    - **Managed identity:** In the Azure AI Gateway portal, open the gateway and select **Access** &gt; **Add role assignment**, and then select the managed identities that need access. Under **Choose access**, select the option that matches what those identities need to do. If they need to invoke models or tools through the gateway, under **Runtime access**, select **Allow these identities to invoke models and tools**. Review the resulting Azure role assignment, and then complete the assignment.

    [![Screenshot of Azure AI Gateway access choices, Azure roles, and the runtime access option for managed identities.](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/ai-gateway-add-role-assignments.png)](https://learn.microsoft.com/en-us/azure/foundry/media/enable-ai-api-management-gateway-portal/ai-gateway-add-role-assignments.png#lightbox)
6. In Foundry, select the aliases to expose. The selected Azure AI Gateway aliases appear in those projects as connected models.
7. In Agent Service, select the connected model. Agents use its connected model reference rather than a raw gateway endpoint.
8. For custom or direct application code that must route through the gateway, use the complete gateway runtime endpoint. Don't call the backend model endpoint directly.
9. Send a request through a connected model. Use the gateway's available logs and metrics to confirm that the request reached the gateway and the intended backend.

## Hub-and-spoke pattern with API Management

API Management service tiers, including v1 and v2 tiers, can act as the hub. Support for individual AI gateway features and protocols depends on the tier. For current differences, see [AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

To expose models routed through API Management as connected models:

1. Create or open an API Management instance in the [Azure portal](https://portal.azure.com), or use your organization's code-based deployment and management process.
2. In API Management, configure backend routes, authentication, policy XML, token limits, and networking.
3. In Foundry, open **Connections** from the parent resource or a project. A resource-scope connection can be available across projects in the resource. A project-scope connection is limited to one project.
4. Select **Add connection** &gt; **Model**, and then select the **Gateway** source.
5. Provide the gateway base URL, authentication details, and model configuration.
6. For a resource-scope connection, assign the connection to the intended projects where project assignment is available.
7. Confirm that the generated request URL uses the gateway endpoint and matches the endpoint contract.
8. Test the connected model in a supported playground or in application code. Code that requires gateway enforcement must call the endpoint routed through API Management.

The centralized Azure AI Gateway, model, and consuming-project view isn't available for API Management. In supported playground workflows, only requests that use the selected connected model are routed through the gateway.

## View gateway traces with Foundry

Before you configure tracing, identify one Application Insights resource to use for both the Foundry project and the selected gateway. You need access to the Foundry project and read permission on the connected Application Insights resource or its linked Log Analytics workspace at an applicable scope.

To view gateway activity with Foundry traces, [enable tracing for the Foundry project](../observability/how-to/trace-agent-setup.md) by connecting that Application Insights resource. Server-side tracing is enabled after you connect the resource. Foundry reads project traces exported to the resource and displays them in **Traces**. You can also view the traces in Azure Monitor.

Configure one of these gateway alternatives:

- **Azure AI Gateway:** Configure the Azure AI Gateway observability destination to export the traces signal to the same Application Insights resource used by the Foundry project. Logs, metrics, and traces are separate signals. For instructions, see [Observability in Azure AI Gateway](https://ai.gateway.azure.com/docs/observability).
- **API Management:** Configure an Application Insights logger connection that uses the project Application Insights resource. Enable diagnostics for the applicable API or for all APIs. For instructions, see [Integrate Azure API Management with Application Insights](https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-app-insights).

Configure the destination before you rely on the trace data. Azure AI Gateway calls through the runtime endpoint can emit OpenTelemetry trace spans for supported model requests, MCP tool calls, and policy processing. The span hierarchy depends on the route and policies. For API Management tiers, supported request and dependency telemetry is available in Azure Monitor and can appear in Foundry when it is correlated and represented in a supported trace format. Exception and trace telemetry might remain available only in Azure Monitor.

To verify the configuration:

1. Send a model request or MCP tool call through the gateway endpoint. Direct calls to the backend don't generate gateway telemetry.
2. Wait 2–5 minutes, and then refresh the Foundry **Traces** view.
3. Confirm that the gateway-routed operation and its correlated spans appear.
4. If they don't appear, query the same Application Insights resource in Azure Monitor.

API Management sampling can affect visibility. If sampling hides requests during validation, temporarily use 100% sampling.

## Existing API Management customers: what is changing in Foundry

API Management isn't deprecated. Existing API Management instances, APIs, endpoints, traffic, and policies continue to operate, and migration to Azure AI Gateway isn't required. Existing connected models remain active, and you can continue to create or update connected-model connections.

Only the legacy preview experience that linked and managed API Management resources from Foundry UI is changing. The rest of Foundry isn't becoming read-only.

| Capability | Before | Now |
| --- | --- | --- |
| Creating new links | Link an API Management resource to Foundry through the legacy preview experience. | You can no longer create new API Management links from Foundry. Configure API Management in the Azure portal or through code, and use connected models for project consumption. |
| Token management | Configure project-level token limits in Foundry. | Existing settings remain visible, but policy and token-limit changes are made in API Management through the Azure portal or code by using policy XML. |
| Playground routing | Route affected playground requests through the linked API Management resource. | Gateway routing applies when the selected connected model uses the gateway. |
| MCP integration | Register new custom MCP endpoints through API Management automatically. | Automatic registration is removed. Supply the gateway-routed MCP endpoint manually. |

### What stays the same

- Existing API Management configurations and traffic continue to work.
- Models behind API Management remain available through connected models.
- Connected models remain an active, writable workflow in Foundry.
- You can keep using API Management without migrating to Azure AI Gateway.

### What customers need to do

- Manage API Management policy XML, including token limits, in the Azure portal or through your normal code-based management process.
- For new MCP server or tool registrations, manually provide the gateway-routed endpoint. A direct tool endpoint bypasses gateway policy enforcement.
- Use connected models to expose models behind API Management to the intended Foundry projects.
- In application code, use the gateway-routed endpoint rather than the direct backend endpoint.

### Troubleshooting

| Issue | What to check |
| --- | --- |
| A gateway isn't visible in the Azure AI Gateway view. | Confirm that it's an Azure AI Gateway resource and that you have access to its subscription. Manage and inspect the resource in the Azure AI Gateway portal or through code. API Management resources don't appear in the centralized Azure AI Gateway view. |
| A connected model is missing from a project. | Check the model configuration and connection scope. For a resource-scope connection, confirm that it is assigned to the intended project. |
| Requests bypass the gateway. | Confirm that application code uses the complete gateway-routed endpoint. In a playground, select the connected model that is configured for the gateway instead of a direct model deployment. |
| API Management policy or token limits aren't applied. | Verify that the request reaches the API Management gateway and that the policy XML is applied at the intended scope. Review the policy configuration and API Management logs in the Azure portal. |
| MCP traffic bypasses the gateway. | Check the registered MCP server URL. Replace a direct backend URL with the gateway-routed MCP endpoint supplied by the gateway administrator. |
| Gateway traces are missing in Foundry. | Verify that the project and gateway use the same Application Insights resource. For Azure AI Gateway, verify the traces signal destination. For API Management, verify the Application Insights logger, diagnostics, and sampling. Confirm that the request used the gateway-routed endpoint, verify your permissions, wait 2–5 minutes, and refresh **Traces**. Check Azure Monitor for telemetry that Foundry might not render. |
| Authentication fails or a request returns a 500 error. | Verify the authentication between the caller and gateway and between the gateway and backend. Confirm the connected-model endpoint contract and model mapping, and review logs in Azure AI Gateway or API Management. |

### Delete an API Management instance

Delete an API Management instance only after you verify that no other projects, APIs, or workloads depend on it. In the [Azure portal](https://portal.azure.com), open the API Management resource and delete it. This action deletes the API Management service resource; it isn't a Foundry unlink or disable operation.

### Related content

- [Azure AI Gateway overview](https://learn.microsoft.com/en-us/azure/ai-gateway/overview) and [Azure AI Gateway portal documentation](https://ai.gateway.azure.com/docs)
- [Azure AI Gateway CLI quickstart](https://learn.microsoft.com/en-us/azure/ai-gateway/get-started-cli)
- [Compare Azure AI Gateway and Azure API Management service](https://learn.microsoft.com/en-us/azure/ai-gateway/compare-api-management-service)
- [AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)
- [Set or edit Azure API Management policies](https://learn.microsoft.com/en-us/azure/api-management/set-edit-policies) and [limit large language model API token usage](https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy)
- [Connect models to Microsoft Foundry Agent Service](../agents/how-to/connected-models.md)
- [Existing-APIM/private-network standard-agent foundation](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/16-private-network-standard-agent-apim-setup). This sample expects an existing API Management instance and provides private-network infrastructure. It doesn't provision Azure AI Gateway or every end-to-end route.