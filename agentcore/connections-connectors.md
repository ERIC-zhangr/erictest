

# Supported connectors for connections

**Preview release**  
Connections for AgentCore harness are in public preview release for Amazon Bedrock AgentCore and are subject to change.

You create a connection from a connector in the AWS-maintained catalog.

## Connector catalog
<a name="connections-connectors-catalog"></a>

Each catalog connector defines the service’s supported public MCP endpoint, its authentication method, and a recommended starting tool set. The catalog includes the following connectors:
+ Atlassian
+ Bright Data
+ Exa
+ Firecrawl
+ GitHub
+ Linear
+ PagerDuty
+ Parallel
+ Smartsheet
+ Stripe
+ Tavily
+ Zapier

## Supported authentication
<a name="connections-connectors-auth"></a>

The preview supports shared credentials, such as the following:
+ API keys
+ Provider tokens
+ Personal access tokens (PATs)

A shared credential belongs to one project, application, machine user, or token owner. Every agent that uses the connection acts as that identity. Per-user OAuth (three-legged OAuth) and on-behalf-of access aren’t supported in the preview. For more information, see [Preview considerations](connections.md#connections-preview-considerations).

**Tip**  
Use a credential with the smallest scope that your agents need, such as a machine-user token limited to specific repositories or projects. The external service enforces the credential’s permissions on every tool call.

## External service dependencies
<a name="connections-connectors-external"></a>

When you use a connector, your agents depend on the external service’s availability, rate limits, licenses, credential model, and data-handling terms. Review the provider’s terms before you create a connection.