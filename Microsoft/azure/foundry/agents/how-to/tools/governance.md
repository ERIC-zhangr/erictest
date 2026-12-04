# Govern MCP Tools by Using a Gateway - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance

Control how your agents access external tools by routing Model Context Protocol (MCP) traffic through either the new [AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/concepts) or the [Azure API Management service](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview). Azure API Management supports MCP routes in supported classic (v1) and v2 service tiers.

You configure or register the MCP route in your chosen gateway first. Then, you add or update the Foundry tool with the gateway-routed endpoint. Foundry doesn't automatically register an MCP server with a gateway, create its route, route or rewrite a direct endpoint, or update the endpoint for an existing tool.

Important

**MCP gateway registration has changed.** Previously, when you added an MCP tool through the Foundry portal to a project behind a gateway, Foundry could automatically register the MCP server with the gateway and route the tool through it. Foundry no longer performs this registration or updates the endpoint automatically. First configure the MCP route in AI Gateway or Azure API Management, and then enter the complete gateway-routed MCP endpoint when you add or update the tool in Foundry. Update each existing tool that you want to route through the gateway.

## Prerequisites

### Common requirements

- An MCP route that you configured in either AI Gateway or Azure API Management.
- The complete gateway-routed MCP endpoint that you enter in Foundry instead of the direct backend MCP server URL.
- An MCP server that supports the authentication method you plan to use:

    - Managed identity (Microsoft Entra)
    - Key-based (API key or token)
    - Custom OAuth identity passthrough
    - Unauthenticated, if applicable

### Gateway-specific requirements

- **AI Gateway:** Access to configure the MCP route and any policies in AI Gateway.
- **Azure API Management:** Permissions to manage policies on the API Management instance that hosts the gateway-routed MCP endpoint. The API Management Service Contributor or Owner role provides these permissions. For more information, see [Use role-based access control for API Management](https://learn.microsoft.com/en-us/azure/api-management/api-management-role-based-access-control).

## Key benefits

- Secure routing for MCP tools that are configured with a gateway-routed endpoint
- Consistent access control and authentication enforcement
- Centralized observability for gateway traffic (such as logs and metrics)
- Unified policies for throttling, IP restrictions, and routing
- Support for public and private catalog tools whose configured MCP endpoints route through the gateway

## Govern a tool

The following sections explain how to use your chosen gateway as a governed entry point.

### Add a tool

Before you work in Foundry, configure or register the MCP route in your chosen gateway:

- For AI Gateway, copy the governed MCP endpoint from the AI Gateway portal, or obtain the runtime endpoint from your code configuration.
- For Azure API Management, obtain the MCP Server URL from its Azure portal configuration or your code or infrastructure configuration.

Then, use either of these methods in the Foundry portal:

- Use the tool catalog by selecting **Tools** &gt; **Catalog**. Then choose an MCP server whose configured endpoint already routes through your gateway.
- Add a custom tool by selecting **Build** &gt; **Tools** &gt; **Custom** &gt; **Model Context Protocol**. Then provide an MCP endpoint that already routes through your gateway and select an authentication type.

For either method, enter or select the complete gateway-routed MCP endpoint, such as `https://<gateway-host>/<mcp-route>`, not the direct backend MCP server URL. Foundry doesn't automatically register or configure the route, rewrite the endpoint, or replace a direct endpoint after you add the tool.

For more information about MCP tools, see [Connect to Model Context Protocol servers](model-context-protocol.md).

### Confirm routing

Before you apply policies, confirm these settings in the Foundry portal:

- **Remote MCP server endpoint**: Verify that the configured endpoint is already the gateway-routed endpoint, not the direct backend MCP server URL.
- **Redirect URL**: If you use custom OAuth identity passthrough, confirm that the redirect URL matches your OAuth app registration.
- **Authentication method**: Confirm that the method aligns with your MCP server requirements: managed identity, key-based, custom OAuth, or unauthenticated, as applicable.
- **Agent usage**: Note which agents reference this tool so you can test after applying policies.

### Apply policies

Where you apply policies depends on the gateway that routes the MCP endpoint:

- **AI Gateway:** In the [AI Gateway portal](https://ai.gateway.azure.com/), open the gateway and select **Policies**. Configure the policies that apply to the gateway-routed MCP endpoint.
- **Azure API Management:** In the [Azure portal](https://portal.azure.com/), open the API Management resource and apply [policies](https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-policies) for governance.

For Azure API Management, common policy XML examples include:

- **Rate limiting**: Limit how many calls a project or user can make in one minute.

    ```xml
    <inbound>
      <base />
      <rate-limit-by-key calls="60" renewal-period="60" counter-key="@(context.Request.IpAddress)" />
    </inbound>
    ```
- **IP filtering**: Allow requests from only trusted networks.

    ```xml
    <inbound>
      <base />
      <ip-filter action="allow">
        <address>10.0.0.0/24</address> <!-- internal network -->
        <address>20.50.123.45</address> <!-- trusted app -->
      </ip-filter>
    </inbound> 
    ```
- **Correlation ID**: Add a unique request ID so that you can trace requests later in logs.

    ```xml
    <inbound>
      <base />
        <set-header name="X-Correlation-Id" exists-action="override"> 
        <value>@(context.RequestId)</value>
      </set-header>
    </inbound>
    ```
- **Removal of sensitive headers**: Clean up incoming requests to help protect credentials or session data.

    ```xml
    <inbound>
      <base />
      <set-header name="Cookie" exists-action="delete" />
      <set-header name="Referer" exists-action="delete" />
    </inbound>
    ```

    Important

    Avoid deleting authentication headers (such as `Authorization`) unless you're sure that the MCP server doesn't require them.
- **Simple routing control**: If you have different backends (like ones for different geographies), you can route requests based on a header.

    ```xml
    <inbound>
      <base />
      <choose>
        <when condition="@(context.Request.Headers.GetValueOrDefault('X-Region','us') == 'eu')">
          <set-backend-service base-url="https://europe-api.contoso-mcp.net" />
        </when>
        <otherwise>
          <set-backend-service base-url="https://us-api.contoso-mcp.net" />
        </otherwise>
      </choose>
    </inbound>
    ```

For more policy XML examples, see the [API Management policy snippets](https://github.com/Azure/api-management-policy-snippets) repository on GitHub.

### Test with an agent

After you configure the gateway route and the Foundry tool, test the route in the Foundry portal:

1. Open the [Foundry portal](https://ai.azure.com/) and go to your project.
2. Create a new agent or open an existing one, and configure an MCP tool. For details, see [Connect to Model Context Protocol servers](model-context-protocol.md).
3. In the agent's chat interface, send a message that triggers the tool (for example, "List my repositories" for the GitHub MCP server). Verify that the response returns successfully.

## Verify that governance is working

Use these steps to confirm that traffic routes through your chosen gateway and policies are applied:

1. In the Foundry portal, open your MCP tool configuration. Confirm that the tool endpoint points to your gateway, not directly to your MCP server.
2. Send a request that invokes the tool, and verify it in the management and observability tools for your gateway:

    - **AI Gateway:** Inspect the logs and traces that AI Gateway emits for traffic to governed MCP tools. You must configure an observability destination before you can inspect this telemetry.
    - **Azure API Management:** In the Azure portal, inspect metrics and Application Insights or Azure Monitor diagnostic telemetry for the API Management instance that hosts the gateway-routed MCP endpoint.

Confirm that the gateway telemetry shows the tool request and the expected policy result.

## Security considerations

- Treat API keys, tokens, and OAuth client secrets as secrets. Store shared credentials in a project connection and limit project access to authorized users.
- Apply the least-privilege principle for managed identity and Microsoft Entra access.
- Review which headers you forward to backends. Remove only headers that you don't need, and avoid stripping required authentication headers.

For MCP authentication options, see [Set up authentication for Model Context Protocol (MCP) tools (preview)](../mcp-authentication.md).

## Troubleshooting

| Problem | Cause | Resolution |
| --- | --- | --- |
| The tool still calls the MCP server directly. | The tool is configured with the direct MCP server endpoint. Foundry doesn't automatically replace that endpoint when you configure a gateway or add the tool. When a project connection endpoint differs from `server_url`, Foundry uses the project connection endpoint. | Update the tool to use an MCP endpoint that already routes through the gateway. If a project connection provides the endpoint, update that endpoint too. Apply this update manually to every existing tool that should be governed. |
| Tool calls fail after you add API Management policies. | A policy blocks traffic (rate limits, IP filtering) or modifies headers that the MCP server requires. | Temporarily disable policies to isolate the cause, and then refine the policy conditions. Avoid deleting required authentication headers. |
| OAuth sign-in fails for custom OAuth identity passthrough. | Redirect URL or OAuth app configuration is incorrect. | Re-check the redirect URL in your OAuth app registration and confirm required OAuth settings. For options and terminology, see [Set up authentication for Model Context Protocol (MCP) tools (preview)](../mcp-authentication.md). |
| You don't see AI Gateway telemetry for the tool request. | An observability destination isn't configured, or the tool request didn't use the governed endpoint. | Verify that you configured an observability destination in AI Gateway. Confirm that the Foundry tool uses the governed MCP endpoint, and then invoke the tool again. |

## Limitations

- Existing tools aren't automatically mediated by a gateway. Manually update every existing MCP tool that should be governed so that it uses an endpoint that already routes through the gateway.
- Policy management occurs in the relevant gateway management surface: the AI Gateway portal for AI Gateway, and the Azure portal or code for API Management. You don't edit policies in Foundry.

For a broader list of Foundry Agent Service tool support when you're working with gateways, see [Bring your own AI gateway to Azure AI Agent Service (preview)](../ai-gateway.md).