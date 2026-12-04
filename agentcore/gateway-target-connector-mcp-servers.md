

# Third-party MCP server connectors

**Preview release**  
Third-party MCP server connectors are in preview release for Amazon Bedrock AgentCore and are subject to change.

Third-party MCP server connectors for Amazon Bedrock AgentCore Gateway (AgentCore Gateway) let you add a hosted Model Context Protocol (MCP) server from a supported provider to your gateway by name. With a connector, you can:
+ Add a provider such as GitHub, Linear, or Stripe by its connector ID, without finding or entering the provider’s endpoint URL.
+ Authenticate with an API key that you get from the provider.
+ Give your agents the provider’s tools through your gateway.

**Third-party data handling**  
When your agent calls a tool on a third-party MCP server connector, the gateway sends the tool request, including its arguments, to the third-party provider. The provider processes that data under its own terms and privacy policy. Review the provider’s terms before you add the connector.

For instructions, see [Adding a third-party MCP server connector target to a gateway](gateway-target-connector-mcp-servers-add.md).

**Topics**
+ [How third-party MCP server connectors work](#gateway-target-connector-mcp-servers-how)
+ [Choosing a provider and its credential settings](#gateway-target-connector-mcp-servers-providers)
+ [Pinning a connector version](#gateway-target-connector-mcp-servers-versions)
+ [Keeping the tool list current](#gateway-target-connector-mcp-servers-tools)
+ [Considerations](#gateway-target-connector-mcp-servers-considerations)
+ [Related resources](#gateway-target-connector-mcp-servers-related)

## How third-party MCP server connectors work
<a name="gateway-target-connector-mcp-servers-how"></a>
+  **Endpoint.** The gateway resolves the connector ID to the provider’s MCP server endpoint.
+  **Credentials.** Each connector authenticates with an API key that you get from the provider and store in Amazon Bedrock AgentCore Identity (AgentCore Identity). The gateway fetches the key each time it calls the provider. It doesn’t store the key on the target.
+  **Credential type.** A connector accepts only the API key credential type. The gateway rejects other credential types, including the gateway service role, so it never sends AWS credentials to a third-party provider.
+  **Tools.** Your agents see the provider’s tools through the gateway’s standard `tools/list` and `tools/call` methods.

## Choosing a provider and its credential settings
<a name="gateway-target-connector-mcp-servers-providers"></a>

The following table lists the supported connectors. For each one, it shows how to configure the API key credential provider on the target. The **Credential parameter** and **Prefix** columns map to the `credentialParameterName` and `credentialPrefix` fields. Omit `credentialPrefix` where the table shows None.


| Provider | Connector ID | Credential location | Credential parameter | Prefix | Key to store in AgentCore Identity | 
| --- | --- | --- | --- | --- | --- | 
| GitHub |  `github`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A GitHub personal access token. | 
| Atlassian Rovo |  `atlassian`  |  `HEADER`  |  `Authorization`  |  `Basic` or `Bearer`  | With `Basic`, store the Base64 encoding of your Atlassian account email address and API token, joined by a colon. With `Bearer`, store a service account API key. Your Atlassian organization admin must allow API token access to Rovo MCP. | 
| Bright Data |  `bright-data`  |  `QUERY_PARAMETER`  |  `token`  | None | A Bright Data API token. | 
| Exa |  `exa`  |  `HEADER`  |  `x-api-key`  | None | An Exa API key. | 
| Firecrawl |  `firecrawl`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Firecrawl API key. | 
| Linear |  `linear`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Linear API key. | 
| Parallel |  `parallel`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Parallel API key. | 
| PagerDuty (US) |  `pagerduty`  |  `HEADER`  |  `Authorization`  | None | The complete header value: the text `Token token=` followed by your PagerDuty API key. | 
| Smartsheet (US) |  `smartsheet`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Smartsheet personal API access token. Requires a Smartsheet Business, Enterprise, or Advanced Work Management plan. | 
| Stripe |  `stripe`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Stripe restricted API key. | 
| Tavily |  `tavily`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Tavily API key. | 
| Zapier |  `zapier`  |  `HEADER`  |  `Authorization`  |  `Bearer`  | A Zapier MCP connection token. | 

Enter `credentialPrefix` without a trailing space. The gateway adds one space between the prefix and the key.

## Pinning a connector version
<a name="gateway-target-connector-mcp-servers-versions"></a>

Each connector has versioned configuration. If you omit `version` in `mcp.connector.source`, the gateway uses the connector’s latest version. Every connector is currently at version `1.0.0`. To pin a version, set `version`.

 **Example: Pin the GitHub connector to version 1.0.0** 

```json
"source": { "connectorId": "github", "version": "1.0.0" }
```

For how the gateway resolves versions on create and update, see [Connector versions](gateway-target-connector-versions.md).

## Keeping the tool list current
<a name="gateway-target-connector-mcp-servers-tools"></a>

When you create or update a connector target, the gateway connects to the provider’s MCP server and stores a copy of the provider’s tool list. Agents see these tools prefixed with the target name, for example `linear___get_workspace`. The gateway doesn’t refresh this stored list on its own.

**Synchronize the target after a provider changes its tools**  
Third-party providers can add, rename, or remove tools, or change a tool’s inputs, at any time. Some of these changes aren’t backward compatible. Until you synchronize the target, the gateway keeps serving the stored tool list:  
A tool that the provider removed or renamed still appears in `tools/list`, and calls to it fail with an error from the provider.
A tool whose inputs changed is still listed with its old input schema, so agents can send arguments that the provider rejects.
A tool that the provider added doesn’t appear.
To pick up a provider’s changes, you must call [SynchronizeGatewayTargets](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_SynchronizeGatewayTargets.html) on the connector target. Synchronize when a provider announces changes to its MCP server, and when tool calls start failing with errors about unknown tools or invalid arguments.

The number and names of tools depend on the provider and on the access that your API key grants.

## Considerations
<a name="gateway-target-connector-mcp-servers-considerations"></a>
+ The gateway uses the provider’s US endpoint for PagerDuty and Smartsheet. Accounts hosted in those providers' EU or AU regions aren’t supported in this preview.
+ With an Atlassian API token or service account key, some Rovo MCP tools aren’t available, because their scopes can’t be granted to API tokens. Tools that need a `cloudId` require you to pass it explicitly. For details, see the Atlassian Rovo MCP Server documentation on authentication via API token.
+ Calls to a provider count against that provider’s rate limits for your account, in addition to your gateway’s limits.
+ If a provider is unavailable or rejects your API key, tool calls to that connector target fail. `tools/list` still returns the stored tools, so agents can see tools they can’t call until the provider recovers. Tool calls to other targets on the gateway aren’t affected.
+ To rotate a key, update the value in the AgentCore Identity credential provider. You don’t need to update the target.

## Related resources
<a name="gateway-target-connector-mcp-servers-related"></a>
+  [Adding a third-party MCP server connector target to a gateway](gateway-target-connector-mcp-servers-add.md) 
+  [MCP servers targets](gateway-target-MCPservers.md) 
+  [Understand how AgentCore Gateway tools are named](gateway-tool-naming.md) 
+  [List available tools in an AgentCore gateway](gateway-using-mcp-list.md) 
+  [Call a tool in a AgentCore gateway](gateway-using-mcp-call.md) 
+  [Configure an API key](identity-api-key.md) 