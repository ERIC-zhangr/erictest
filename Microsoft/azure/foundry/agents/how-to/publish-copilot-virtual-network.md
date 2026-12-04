# Publish agents to Microsoft 365 and Teams by using the REST API - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot-virtual-network

This article shows how to publish a Microsoft Foundry agent to Microsoft Copilot and Teams by using the REST API without creating a separate Azure Bot Service resource. You can follow it for any project, whether or not public network access is disabled:

- **Steps 1 and 3** are the REST equivalent of the one-click **Publish to Teams and Microsoft Copilot** button in the Foundry portal.
- **Step 2** is required when your project disables public network access (PNA). It enables public access only to the agent's Activity Protocol endpoint, which Microsoft Copilot and Teams use to deliver messages.
- **Step 4** explains the inbound and outbound network paths and the security controls that protect the public Activity Protocol route.

When PNA is disabled, the Microsoft channel adapters can't use your project's private endpoint. The `enable_m365_public_endpoint` setting creates a scoped network exception for Microsoft 365 channel traffic, including Teams. Foundry limits the exception to the Activity Protocol route by using service-managed source IP filtering and the configured authorization requirements. You don't enable PNA on the Foundry account or configure public ingress in your virtual network. Agent management APIs and other protocols remain private.

Important

Microsoft 365 doesn't support private network connectivity for agents and requires the agent endpoints it invokes to be routable over the public internet. The `enable_m365_public_endpoint` setting meets this requirement only for the Activity Protocol route. Public network reachability doesn't mean anonymous access. Requests from other public source IP addresses are blocked, and requests from an allowed service range must still pass Bot Service or Microsoft Entra authentication and authorization.

For a private-network project, run the REST requests from a client that can reach the project's private endpoint. These management requests remain governed by your private-network settings.

Warning

When you publish agents to Microsoft 365 and Teams, those services process and store certain data associated with publishing and using the agent. This data is subject to the terms, compliance commitments, data residency commitments, and data handling practices applicable to Microsoft 365 and Teams.

This data can include data necessary to publish the agent, such as the agent's name, icon, and description. It also includes data contained in responses provided by the agent when users in your organization submit queries to the agent from Microsoft 365 and Teams.

Before you publish an agent to Microsoft 365 and Teams, evaluate whether the resulting data flows and processing are consistent with your organization's compliance, data residency, and governance requirements.

## Prerequisites

- Access to the [Microsoft Foundry portal](https://ai.azure.com/?cid=learnDocs).
- A [Foundry project](../../how-to/create-projects.md). If public network access is disabled, configure [private networking](virtual-networks.md) and complete the conditional network steps in Step 2.
- An agent in that project that you tested and want to publish. Test the agent thoroughly and select the active version that consumers interact with. For more information, see [Configure your agent endpoint and settings](configure-agent.md).
- **Foundry User** role on the Foundry project to create, manage, and publish agents.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- If your project disables PNA, a client that can resolve and reach the project's private endpoint, such as a virtual machine in a connected virtual network or a workstation connected through VPN or ExpressRoute. Steps 2 and 3 call project APIs that remain protected by the project's network rules.
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) installed and signed in with `az login` to the subscription that contains your Foundry resource.

## What happens when you publish?

When you publish an agent, Foundry performs the following steps:

- Validates the properties you submit, such as the display name, description, and version.
- Compiles a Teams app manifest as a `.zip` package. For more information, see [App manifest schema for Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/platform/teams-sdk/teams/manifest).
- Submits the manifest to the Microsoft Copilot and Teams agent catalogs on your behalf.
- Enables the `activity` protocol, which the agent needs to exchange messages with Microsoft 365 and Teams.
- Enables an authorization scheme, either `BotServiceRbac` or `BotServiceTenant`, that controls who can call the agent, based on the scope you select.

### Who can see and call the agent

The scope you select controls *visibility* — who can discover the agent in the Microsoft Copilot and Teams stores. Foundry sets the matching authorization scheme, which controls who can *call* the agent:

- **Just you** (Foundry portal) or `publishScope` set to `Shared` (REST API): Enables `BotServiceRbac` and requires no admin approval. The agent appears in the stores only for you. If you add it to a Teams chat, participants who have the required Foundry permissions on the project can use it.
- **People in your organization** (Foundry portal) or `publishScope` set to `Tenant` (REST API): Enables `BotServiceTenant` and requires admin approval in the [Microsoft 365 admin center](https://admin.cloud.microsoft/#/agents/all/requested). After approval, the agent appears for everyone in your tenant under **Built by your org**, and anyone in the tenant can discover and use it.

For hosted agents, this publishing configuration doesn't change the container protocol. If you choose native Activity handlers, add the Activity adapter and declare the container's Activity protocol separately. Responses-based agents keep their Responses handler and use Foundry's channel translation. See [Native Activity protocol](../concepts/native-activity-adapter.md).

## Steps

1. Get a bearer token.
2. Enable the source-IP-filtered Activity Protocol public endpoint and add `BotServiceRbac` or `BotServiceTenant` as an authorization scheme.
3. Call Foundry's Microsoft 365 publish API.
4. Review the network path and security controls.

For a Python example of the publishing API flow, see the [publish-agent notebook](https://github.com/mattfeltonma/azure-microsoft-foundry-hosted-agent-samples/blob/main/publish-agent.ipynb).

## Step 1: Get a bearer token

The steps authenticate with a bearer token for the `https://ai.azure.com` audience. Get a token once and reuse it:

```azurecli
az login
az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv
```

Use the returned value as `{{token}}` in the requests that follow.

Your `{{endpoint}}` is the project endpoint, in the form `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.

## Step 2: Enable source IP-filtered Activity Protocol access and Bot Service authorization

For a project that disables PNA, set `enable_m365_public_endpoint` to `true` in the Activity Protocol configuration. This setting enables a source IP-filtered public path only to the Activity Protocol route. It doesn't make the Responses, Invocations, A2A, MCP, or other project APIs public.

The setting changes network reachability, not authorization. Keep a Bot Service authorization scheme configured so Foundry can authenticate and authorize requests from Microsoft Copilot and Teams. Source IP filtering is a defense-in-depth network control and doesn't replace token validation, tenant checks, or RBAC.

These authorization schemes still apply when publishing without a separate Azure Bot Service resource.

For a project that allows public network access, the Microsoft 365 publish API in Step 3 can add the `activity` protocol and the authorization scheme automatically. The `enable_m365_public_endpoint` setting isn't required.

Interacting with an agent from Microsoft 365 and Teams requires two additions to the agent endpoint: the **`activity`** protocol, which lets the channel adapters deliver messages, and a **Bot Service authorization scheme**, which controls who can interact with the agent.

Choose one authorization scheme:

| Authorization scheme | Who can interact with the agent from Microsoft 365 and Teams |
| --- | --- |
| `BotServiceRbac` | Signed-in users who have the Azure permissions required to interact with the agent. |
| `BotServiceTenant` | Signed-in users in the configured tenant. |

The `publishScope` value in the publish request (step 3) determines both the agent's store visibility and its authorization scheme. `Tenant` maps to `BotServiceTenant`, and `Shared` or `Personal` maps to `BotServiceRbac`. Publishing sets the matching scheme and replaces a different Bot Service scheme, so choose the scheme that matches the scope you plan to use to avoid an unexpected change.

In the Foundry portal, the **Who can use this agent** option applies these pairings: **Just you** applies `BotServiceRbac` with `Shared` visibility, and **People in your organization** applies `BotServiceTenant` with `Tenant` visibility. For more information, see [Publish agents to Microsoft Copilot and Microsoft Teams](publish-copilot.md).

Important

This request replaces `protocol_configuration` and `authorization_schemes`. Include every protocol and authorization scheme the endpoint must keep, such as the `responses` protocol and `AzureRbac` or its `Entra` alias for direct-client access, or the endpoint loses them.

Call the **Agents - Update agent** API to set the Activity Protocol configuration and authorization schemes:

```http
PATCH {{endpoint}}/agents/{{agent_name}}?api-version=v1
Authorization: Bearer {{token}}
Content-Type: application/merge-patch+json

{
    "agent_endpoint": {
        "protocol_configuration": {
            "responses": {},
            "activity": {
                "enable_m365_public_endpoint": true
            }
        },
        "authorization_schemes": [
            {
                "type": "AzureRbac"
            },
            {
                "type": "BotServiceRbac"
            }
        ]
    }
}
```

## Step 3: Publish the agent to Microsoft 365

Publish the agent by calling the **Microsoft 365 publish** API with the `{{token}}` from the first step. Replace the placeholders with these values:

| Placeholder | Description | Where to get it |
| --- | --- | --- |
| `{{endpoint}}` | Your project endpoint, `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>` | From Step 1 |
| `<agent-name>` | Your agent's name | Foundry portal |

The agent name is part of the request URL. The service resolves the agent and its identity from that name, so you no longer pass the agent GUID or bot ID in the request body.

```http
POST {{endpoint}}/agents/<agent-name>/microsoft365/publish?api-version=v1
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "agentDisplayName": "Contoso Helpdesk",
  "performBotRegistration": true,
  "publishScope": "Shared",
  "publishAsAutopilot": false,
  "appVersion": "1.0.0",
  "shortDescription": "Foundry M365 Agent",
  "fullDescription": "A Foundry agent published to Microsoft 365.",
  "developerName": "Azure Developer",
  "developerWebsiteUrl": "https://azure.microsoft.com",
  "privacyUrl": "https://privacy.microsoft.com",
  "termsOfUseUrl": "https://www.microsoft.com/legal/terms-of-use"
}
```

Customize the body before you publish:

- `agentDisplayName`: the display name shown in Teams and Microsoft Copilot. Optional; when omitted, the agent name is used.
- `performBotRegistration`: set to `true` to request registration of the agent's identity and Activity Protocol endpoint directly with Teams Graph, without creating a separate Azure Bot Service resource. Defaults to `false` when omitted. Registration also requires the service's bot registration feature to be enabled for the project. The package download endpoint doesn't perform registration.
- `publishScope`: `Shared` (the portal's **Just you**) makes the agent available only to you. It appears under **Your agents** in the agent store, and you share it with a link. `Tenant` (the portal's **People in your organization**) submits the agent for Microsoft 365 admin approval and, once approved, makes it available to your whole organization under **Built by your org**. `Personal` is also accepted and treated as `Shared`.
- `appVersion`: a semantic version string such as `1.0.0`. Increment it to update the user-facing properties; republishing an existing version returns a `version already exists` error. To roll out a new agent version, update the agent version receiving traffic instead.
- `shortDescription` and `fullDescription`: descriptions shown in the agent store.
- `developerName`, `developerWebsiteUrl`, `privacyUrl`, and `termsOfUseUrl`: developer metadata shown to users.
- `publishAsAutopilot`: set to `false`. To publish as an autopilot agent, see [Foundry agents in Microsoft Agent 365](agent-365.md).
- `canRespondWithoutMention`, `colorIconBase64`, and `outlineIconBase64`: optional. Control whether an autopilot responds to all messages on its Teams surfaces or only when @mentioned, and set custom color (192×192 PNG) and outline (32×32 PNG) app icons.

Warning

Don't include secrets, API keys, or other sensitive information in any metadata field. These fields are visible to users.

A successful response returns the published title ID (`titleId`).

### Download and inspect the app package

Download the generated app package before you publish when you want to inspect the manifest or manually upload the package to Microsoft Teams. The download endpoint accepts the same request body as the publish endpoint.

1. Save the JSON request body from the publish example as `publish-request.json`.
2. Call the package download endpoint with the bearer token from Get a bearer token:

    ```bash
    curl --fail-with-body \
      --request POST \
      --url "{{endpoint}}/agents/<agent-name>/microsoft365/zip?api-version=v1" \
      --header "Authorization: Bearer {{token}}" \
      --header "Content-Type: application/json" \
      --data @publish-request.json \
      --output appPackage.zip
    ```

    **Expected result**: The request saves the validated package as `appPackage.zip`.
3. Extract the package and inspect `manifest.json` and its referenced assets. For the fields to check and the values that you shouldn't change, see [Inspect the downloaded package](publish-copilot.md#inspect-the-downloaded-package).

The download request performs the same request validation, agent resolution, package generation, and manifest validation as publishing. Package preparation can update the agent endpoint configuration required for publishing, so the request requires agent write permission. It doesn't submit the package to the Microsoft 365 catalog or create a publish record. If manifest validation fails, the endpoint returns the validation error and doesn't return a ZIP file.

Call this endpoint through the Foundry project endpoint with a token for the `https://ai.azure.com` audience. Your identity needs agent write permission on the project, such as the **Foundry User** role described in Prerequisites.

## Step 4: Review the network path and security controls

The public Activity Protocol route is a service-managed exception to the project's private-network restrictions. It gives Microsoft Copilot and Teams a way to deliver activities without making the project's other endpoints public.

### 4.1 Understand the inbound traffic flow

When a user sends a message in Microsoft Copilot or Teams, the message follows this path:

1. Microsoft 365 or Teams sends the activity through its channel infrastructure.
2. The channel infrastructure sends an HTTPS request over the public internet to the agent's Activity Protocol route.
3. Foundry checks the originating IP address against its Azure Bot Service and Microsoft 365 source ranges.
4. Foundry authenticates the request and applies the endpoint's authorization scheme, including tenant and RBAC checks where applicable.
5. Foundry routes the authorized activity to the active agent version and returns the response through the channel.

The channel connection doesn't use your project's private endpoint or Private Link. Only the Activity Protocol route follows this public path. Agent management operations and other agent protocols remain private when PNA is disabled.

### 4.2 Review the inbound network requirements

Foundry manages the public entry point and the following network controls:

- **Public routing**: Foundry exposes the Activity Protocol route over its public service endpoint. You don't need to deploy a public IP address, public DNS record, DNAT rule, load balancer, or reverse proxy.
- **TLS termination**: Foundry terminates TLS and presents the certificate for the service endpoint. You don't need to provision or rotate a certificate for this route.
- **Source IP filtering**: Foundry maintains the Azure Bot Service and Microsoft 365 source ranges. You don't configure these ranges in your virtual network.
- **Fail-closed handling**: Foundry denies requests with an absent or malformed source IP and requests from addresses outside the allowed service ranges.

Foundry determines the source IP at the service edge and replaces client-supplied source-IP metadata. A caller can't gain access by setting a forwarding header.

### 4.3 Authenticate and authorize inbound requests

Source IP filtering is necessary for this public route, but it isn't sufficient. Requests from an allowed service range must also satisfy the endpoint's authentication and authorization requirements.

Foundry validates the signed channel token against the agent's identity, then applies the configured Bot Service authorization scheme:

- `BotServiceRbac` requires the signed-in user to be in the project's tenant and to have the required Azure permissions.
- `BotServiceTenant` requires the signed-in user to be in the project's tenant.

You might also configure `AzureRbac` or its `Entra` alias for direct clients, but those schemes don't authorize channel traffic. Foundry rejects a channel request if its token, audience, tenant, or RBAC authorization doesn't satisfy the configured Bot Service scheme.

For more information, see [Bot Framework REST API authentication](https://learn.microsoft.com/en-us/azure/bot-service/rest-api/bot-framework-rest-connector-authentication) and [Configure agent endpoint authorization](configure-agent-endpoint-authorization.md).

### 4.4 Understand the limits of source IP filtering

The source IP check is a defense-in-depth control, not proof of the caller's identity. Azure Bot Service and Microsoft 365 source ranges can be shared by multiple tenants and resources. A request from an allowed range must still present a valid token for the agent and satisfy the configured tenant or RBAC authorization requirements.

For example, traffic relayed through another Azure Bot Service resource can originate from an allowed address. The source IP check identifies the service network, but token validation and authorization establish whether the request is intended for your agent.

### 4.5 Plan outbound traffic

The `enable_m365_public_endpoint` setting changes only inbound reachability for the Activity Protocol route. It doesn't change the outbound rules for your agent runtime.

Continue to allow the destinations your agent needs, such as model endpoints, tools, and data sources. Those calls follow the egress controls for your private-network configuration. For more information, see [Set up private networking for Foundry Agent Service](virtual-networks.md).

## Verify the published agent

1. In Microsoft Copilot or Microsoft Teams, open the agent store and find your agent. With `Shared` scope, it appears under **Your agents**. With `Tenant` scope, it appears under **Built by your org** after a Microsoft 365 admin approves it in the [Microsoft 365 admin center](https://admin.cloud.microsoft/#/agents/all/requested).
2. Start a conversation and send a message.
3. Confirm the agent replies. A reply confirms end-to-end channel delivery.

## Limitations

| Limitation | Description |
| --- | --- |
| File uploads and image generation in Microsoft 365 | These features don't work for agents published to Microsoft 365. They work in Microsoft Teams. |
| Private Link | Microsoft 365 and Teams channel traffic doesn't use Private Link. It uses the source-IP-filtered public Activity Protocol route enabled by `enable_m365_public_endpoint`. |
| Streaming | Native Activity agents support streaming replies. Agents that use Activity-to-Responses translation don't currently support streaming replies. |
| Citations | Published agents don't support citations. |

When adapting an Activity SDK sample, check that its features are supported by the channel and publishing method you use. The publishing limitations above still apply.

## Troubleshoot publishing

For REST API validation errors, package-download problems, private-network failures, agent store discovery issues, and runtime failures, see [Troubleshoot publishing agents to Microsoft Copilot and Microsoft Teams](troubleshoot-publish-copilot.md).