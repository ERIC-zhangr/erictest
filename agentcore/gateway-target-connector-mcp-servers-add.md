

# Adding a third-party MCP server connector target to a gateway

**Preview release**  
Third-party MCP server connectors are in preview release for Amazon Bedrock AgentCore and are subject to change.

Use this procedure to add a hosted MCP server from a supported provider to your gateway as a connector target. For how connectors work and the credential settings for each provider, see [Third-party MCP server connectors](gateway-target-connector-mcp-servers.md).

## Prerequisites
<a name="gateway-target-connector-mcp-servers-add-prereqs"></a>
+ An existing gateway. For instructions, see [Create an Amazon Bedrock AgentCore gateway](gateway-create.md).
+ Permissions to create gateway targets and API key credential providers. For more information, see [Set up permissions for AgentCore Gateway](gateway-prerequisites-permissions.md).
+ An account with the provider, and permission to create an API key there.

## Adding the connector target
<a name="gateway-target-connector-mcp-servers-add-steps"></a>

1. Get an API key from the provider. Grant it only the access that your agent needs. For example, use a Stripe restricted key or a fine-grained GitHub token.

1. Store the key in an AgentCore Identity API key credential provider. For instructions, see [Set up outbound authorization with an API key](gateway-outbound-auth.md#gateway-outbound-auth-api-key). Note the credential provider ARN.

1. Send a [CreateGatewayTarget](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreateGatewayTarget.html) request. In `targetConfiguration`, specify the connector ID under `mcp.connector.source`. In `credentialProviderConfigurations`, specify the credential provider ARN and the values for your provider from the [provider table](gateway-target-connector-mcp-servers.md#gateway-target-connector-mcp-servers-providers).

   The following examples are request bodies for this operation. Replace `my-gateway-id` with your gateway ID and the `providerArn` value with your credential provider ARN.

    **Example: Linear connector target, with the key in a header** 

   ```json
   {
     "gatewayIdentifier": "my-gateway-id",
     "name": "linear",
     "targetConfiguration": {
       "mcp": {
         "connector": {
           "source": { "connectorId": "linear" },
           "configurations": []
         }
       }
     },
     "credentialProviderConfigurations": [
       {
         "credentialProviderType": "API_KEY",
         "credentialProvider": {
           "apiKeyCredentialProvider": {
             "providerArn": "arn:aws:bedrock-agentcore:us-west-2:111122223333:token-vault/default/apikeycredentialprovider/my-linear-key",
             "credentialLocation": "HEADER",
             "credentialParameterName": "Authorization",
             "credentialPrefix": "Bearer"
           }
         }
       }
     ]
   }
   ```

    **Example: Bright Data connector target, with the key in a query parameter** 

   ```json
   {
     "gatewayIdentifier": "my-gateway-id",
     "name": "bright-data",
     "targetConfiguration": {
       "mcp": {
         "connector": {
           "source": { "connectorId": "bright-data" },
           "configurations": []
         }
       }
     },
     "credentialProviderConfigurations": [
       {
         "credentialProviderType": "API_KEY",
         "credentialProvider": {
           "apiKeyCredentialProvider": {
             "providerArn": "arn:aws:bedrock-agentcore:us-west-2:111122223333:token-vault/default/apikeycredentialprovider/my-bright-data-key",
             "credentialLocation": "QUERY_PARAMETER",
             "credentialParameterName": "token"
           }
         }
       }
     ]
   }
   ```

   The response returns the new target with status `CREATING`. For the full response syntax, see [CreateGatewayTarget](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreateGatewayTarget.html) in the *Amazon Bedrock AgentCore Control Plane API Reference*.

1. Wait for the target status to change from `CREATING` to `READY`. If the status is `FAILED`, check the target’s `statusReasons`. The most common causes are a rejected API key and a credential configuration that doesn’t match the provider table.

1. Confirm that your agent can see the provider’s tools. For instructions, see [List available tools in an AgentCore gateway](gateway-using-mcp-list.md).

1. When the provider changes its tools, call [SynchronizeGatewayTargets](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_SynchronizeGatewayTargets.html) on the target. You must synchronize to pick up provider changes, including changes that aren’t backward compatible. For details, see [Keeping the tool list current](gateway-target-connector-mcp-servers.md#gateway-target-connector-mcp-servers-tools).