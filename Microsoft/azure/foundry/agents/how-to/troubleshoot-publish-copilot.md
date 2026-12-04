# Troubleshoot publishing agents to Microsoft Copilot and Microsoft Teams - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/troubleshoot-publish-copilot

Use this guide to resolve issues when you publish a Microsoft Foundry agent to Microsoft Copilot and Microsoft Teams, find it in the agent store, or chat with the published agent. It also covers publishing from a project that disables public network access.

## Resolve publishing issues

Use the following table for errors that occur when you publish from the Foundry portal or through the Microsoft 365 publish API.

Current direct registration doesn't require a separate Azure Bot Service resource. Bot resource creation and `botServiceArmId` remedies below apply only to flows or deployment tools that provision a separate Bot resource. See the [current REST publishing request](publish-copilot-virtual-network.md#step-3-publish-the-agent-to-microsoft-365).

| Symptom | Cause | Resolution |
| --- | --- | --- |
| The publish request fails with a validation error. Example messages include `AppVersion can only contain digits and periods`, `AppVersion cannot start with 0`, `Developer name cannot exceed length of 32`, `Description cannot exceed length of 4000`, and `Developer Website URL must begin with 'https://'`. | The metadata or version is invalid. | Fix the field identified in the error, and retry. The version must contain only digits and periods and can't start with `0`. The developer name must be 32 characters or fewer, and the full description must be 4,000 characters or fewer. |
| The publish API reports that the app version already exists. | You republished an existing `appVersion`. | Increment `appVersion`. To roll out new agent behavior, update the agent version that receives traffic instead. |
| The publish API reports `App scope is required. Must be one of 'Personal', 'Shared', or 'Tenant'`. | The request doesn't include a valid scope. | Set `publishScope` to a supported value and use its matching authorization scheme. See the current REST publishing request. |
| The publishing flow reports `BotServiceArmId is required.` | That flow expects a separately provisioned Azure Bot resource. | Check the API version and tooling configuration against the current direct-registration workflow. Supply `botServiceArmId` only when the flow you're using requires that resource. |
| The publish API rejects a color or outline icon. Example messages include `ColorIconBase64 is not valid base64.`, `ColorIconBase64 must be a PNG image.`, and `ColorIconBase64 must be a 192x192 PNG image.` | The icon doesn't meet the format, dimensions, or encoding requirements. | Provide a 192×192 color PNG and a 32×32 outline PNG. Base64-encode each image, and keep it within the size limit. |
| **Download ZIP** doesn't return a package. | The request or generated manifest failed validation. | Correct the field identified in the error, and retry. Foundry doesn't return a package that fails manifest validation. |
| Teams rejects a package that downloaded successfully. | A required file, generated identifier, or manifest section changed after download. | Download the package again, and limit customizations to supported user-facing metadata and assets. |
| The package download API returns `400` and no ZIP file. | The request fields or generated manifest failed validation. The download endpoint doesn't return an unvalidated package. | Correct the validation error, and call the download endpoint again. The request body follows the same validation rules as the publish request. |
| The package download API returns `401` or `403`. | The token is missing or invalid, the caller lacks agent write permission, or the request wasn't sent through the Foundry project endpoint. | Get a token for the `https://ai.azure.com` audience, confirm that the caller has the **Foundry User** role or equivalent agent write permission, and use the project endpoint. |
| The package download API returns `429`. | The service is throttling the request. | Wait for the duration in the `Retry-After` response header, and then retry. |
| A flow that provisions a separate Azure Bot Service resource fails during resource creation. | Your account doesn't have the required permissions, or the `Microsoft.BotService` resource provider isn't registered. | Confirm that this flow requires the resource. If it does, verify resource-group permissions and provider registration. Direct registration doesn't require creating this resource. |
| A flow that provisions a separate Bot resource returns `403 AuthorizationFailed` for `Microsoft.BotService/botServices/write`. | Your identity can't create or update that resource. | For that flow, assign a role granting the required Bot Service write permissions at the target resource scope. Don't add Bot Service resource roles as a remedy for direct-registration or agent-invocation failures. |
| The publish request returns an identity error, or `agent.identity` is null. | The agent doesn't have a unique identity. | [Migrate the agent application to the new agent model](migrate-agent-applications.md), and then publish the migrated agent. |
| The publish API reports `The acting user does not have the required permission on the workspace.` | Your identity doesn't have agent write access on the Foundry project. | Assign a role that grants agent write access on the Foundry project, and retry. |
| The portal reports that the agent uses an older format that can no longer be published. | The generally available publishing flow doesn't support new publishing for the older agent application format. | [Migrate the agent application to the new agent model](migrate-agent-applications.md), and then publish. Existing agents in the older format keep working and can still be updated. |

## Find a published agent

If you can't find your agent in the Microsoft Copilot or Microsoft Teams agent store, check its publish scope, approval status, and the store cache.

| Symptom | Cause | Resolution |
| --- | --- | --- |
| The agent doesn't appear immediately after publishing. | The store cache refreshes when you open the store, on about a one-hour cycle. For organization scope, admin approval might still be pending. | For **Just you** in the portal or `Shared` through the API, clear the store cache or sign out and sign back in. For **People in your organization** in the portal or `Tenant` through the API, confirm that a Microsoft 365 admin approved the request in the [Microsoft 365 admin center](https://admin.cloud.microsoft/#/agents/all/requested). |
| The agent isn't in the expected section of the store. | The publish scope determines where the agent appears. | Look under **Your agents** for **Just you** or `Shared` agents. Look under **Built by your org** for approved **People in your organization** or `Tenant` agents. |

## Resolve runtime issues

Use the following table when an agent is available in Microsoft Copilot or Microsoft Teams but fails when a user chats with it.

Note

End users don't need a Microsoft 365 Copilot license to use a published agent in Microsoft Copilot Chat. Without a Copilot license, usage that accesses shared tenant data, such as SharePoint or Copilot connectors, might incur usage-based charges. For more information, see [Licensing and cost considerations for Copilot extensibility](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/cost-considerations).

| Symptom | Cause | Resolution |
| --- | --- | --- |
| The conversation is stuck, the agent stops responding, or the agent returns `no tool output found`. | The conversation entered a locked state after a tool error, so later messages keep failing. | Reset the conversation. |
| The user receives an insufficient permissions or authorization error. | The agent uses `BotServiceRbac`, and the user doesn't have permission to invoke the agent endpoint. | [Troubleshoot authorization errors for published agents](troubleshoot-publish-copilot-authorization.md). |
| A Microsoft 365 admin approved an agent published to **People in your organization** (`Tenant` scope), but the agent doesn't respond when users chat with it in Microsoft Copilot or Teams. | The tenant's app availability settings aren't unified between the Teams admin center and the Microsoft 365 admin center, so the agent's availability differs between the two admin centers. | Ask a Teams or Global admin to [unify agent and app availability across the admin centers](https://learn.microsoft.com/en-us/microsoftteams/uam-tac-mac#tenants-with-custom-app-changes-and-availability-differences-across-admin-centers). A Global admin must give the final consent. After unification, agents that you publish and that an admin approves work as expected. Agents approved before unification need separate approvals in the Teams admin center and the Microsoft 365 admin center. |
| The agent works in the Foundry playground but fails after publishing. | The agent's identity doesn't have permissions for one or more Azure resources that the agent uses. | Assign the required roles to the agent's identity for each Azure resource it accesses. |
| Authentication or agent identity errors occur during execution. | The agent identity application is disabled. | Verify that the agent identity is enabled, and reenable it if necessary. |
| A request fails because an MCP approval request wasn't approved. | A required MCP tool approval was missed or dismissed. | Approve the pending MCP request in the conversation. If the approval card is no longer available, start a new conversation and retry. |
| Tool calls fail because required services are unavailable. | The required licenses or service plans aren't assigned to the user. | Verify that all required licenses and service plans are assigned and enabled. |
| Sign-in or authentication fails or times out. | The authentication process wasn't completed before the timeout period expired. | Retry sign-in, and complete authentication before you submit the request again. |
| The sign-in card opens, but the redirect URL doesn't load or authentication doesn't complete. | A firewall or proxy on the user's network blocks the Foundry redirect domain. | Allow outbound HTTPS access on TCP port 443 to `*.azureml.ms`, and then retry signing in from the Teams card. |
| A request fails with a rate-limit error. | Request volume exceeded the available capacity for the model deployment. | Wait and retry later. Reduce the request frequency, or increase deployment capacity if the issue occurs frequently. |
| A request fails because the prompt or conversation is too large. | The combined prompt, conversation history, or attachments exceed the model's context window. | Start a new conversation, or reduce the amount of content in the request. |
| A file upload fails because the file type isn't supported. | The agent doesn't support the uploaded file type. | Upload a supported file type, or convert the file to a supported format. |
| A file upload fails with `invalid_file` and a message that the file is badly formatted or corrupted. | The file might be malformed or corrupted, or encryption, password protection, or rights-management controls (including sensitivity-label encryption) might prevent the service from reading it. | Verify that the file uses a supported format and opens correctly. Check whether protection controls allow the service to access it. If your organization's policy allows, retry with an unencrypted, unprotected copy. If the error persists, provide the `ConversationId`, `activityId`, and `ms-cv` values from the response when you contact support. |
| A request reports that another response is already in progress. | The service can't start a new response while an existing response is active. | Wait for the current request to complete, and then retry. If the session appears stuck, start a new conversation. |

### Reset a conversation

These reset instructions apply to service-managed conversations. For native Activity agents, check whether your application handles the `/foundry_new_preview` command. Implement and test reset behavior that clears both its conversation state and model history.

If a published agent stops responding or returns an error such as `no tool output found`, start a fresh conversation:

- In Microsoft Copilot, start a new chat with the agent.
- In Microsoft Teams, send the agent `/foundry_new_preview` to reset the conversation. Teams doesn't currently provide another way to start a new session.

You can't restore the previous conversation after you reset it. The agent responds normally in the new conversation.

## Resolve native Activity issues

Use these checks when the container uses an Activity adapter, rather than a Responses handler behind channel translation. For the distinction, see [Native Activity protocol](../concepts/native-activity-adapter.md).

| Symptom | What to check | Resolution |
| --- | --- | --- |
| Requests reach the wrong handler or return `404`. | Container protocol declaration, host implementation, and route. | Declare native `activity` and use the SDK's `/activity/messages` container route. The public channel URL is different. Don't restore an older `/api/messages` route through private SDK methods. |
| The request returns HTTP `202`, but no reply appears. | Handler logs, outbound connection/authentication, and the activity's `serviceUrl`. | The agent accepted the message but might still be processing it. Check that the handler completes and sends a reply, then look for connection or authentication errors when sending to the channel. |
| Local invocation doesn't show a channel reply. | The client protocol and reply path. | Use the Microsoft 365 Agents Playground or the sample's Activity-compatible client, not the generic Responses/Invocations invocation test. |
| State disappears after a local restart or a .NET process replacement. | Conversation state storage. | Local Python and default .NET storage are in-memory. Configure persistent storage to keep state across restarts. Manage model history separately. |
| A model streams, but the channel shows only final text. | The handler's streaming code and the publishing limitations. | Check that the channel and publishing method support streaming. If they do, use the Microsoft 365 Agents SDK streaming helpers to send text as it's generated and complete the reply. |
| A card action works in one language or channel but not another. | Support for the card action in the target SDK and channel. | Follow the card-handling examples for your SDK language and test the action in the target channel. Available helper APIs differ by language. |
| A reset doesn't clear model context. | Saved model conversation IDs and message history. | Make the application's reset logic clear both its saved conversation ID and the model's message history. Test that later replies no longer use earlier messages. |

When contacting support, include the agent version, SDK version, channel/scope, request time, and available `ConversationId`, `activityId`, `ms-cv`, and `x-agent-session-id` values. Include whether failure occurred during acceptance, handler execution, or outbound delivery. Don't include bearer tokens or sensitive message contents.

## Resolve virtual network issues

The following issues apply to projects that disable public network access. For the required publishing configuration and network flow, see [Publish agents from a virtual network by using the REST API](publish-copilot-virtual-network.md).

| Symptom | Cause | Resolution |
| --- | --- | --- |
| Publishing from the portal returns `403`. | Public network access is disabled, so the portal can't complete publishing. | Use the REST API flow from a client that can reach the project's private endpoint. You can also download the manifest `.zip` and create the agent from it in the [Microsoft 365 admin center](https://admin.cloud.microsoft). |
| The channel adapter receives `403 NetworkAccessDenied`. | `enable_m365_public_endpoint` is omitted or set to `false`, or the request source IP doesn't match an Azure Bot Service or Microsoft 365 range. | Set `agent_endpoint.protocol_configuration.activity.enable_m365_public_endpoint` to `true`. Confirm that the request is sent through Azure Bot Service, Microsoft Copilot, or Teams. Direct requests from other public networks are blocked. |
| A direct Activity Protocol request over the public internet receives `403 NetworkAccessDenied`. | The caller's source IP isn't in an allowed service range. | Test the published agent through Microsoft Copilot or Teams. Direct public requests from arbitrary networks aren't allowed. |
| Requests reach the Activity Protocol endpoint but are rejected. | A Bot Service authorization scheme isn't configured, the signed-in user isn't in the project's tenant, or `BotServiceRbac` is configured and the user lacks the required Azure permissions. | Configure `BotServiceRbac` or `BotServiceTenant`, verify that the user signs in from the same tenant as the project, and assign the required Azure permissions when you use `BotServiceRbac`. Guest users can't interact with these agents. |