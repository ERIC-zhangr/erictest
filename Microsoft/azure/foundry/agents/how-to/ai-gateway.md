# Bring Your Own Model to Foundry Agent Service - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway

Foundry Agent Service allows Agents v2 to use connected models hosted behind **Azure AI Gateway**, **Azure API Management**, or a supported **non-Azure AI model gateway**. This bring your own model (BYOM) scenario lets you maintain control over model endpoints while using Foundry agent capabilities.

Note

The Azure AI Gateway integration in the Foundry UI is rolling out gradually. If the integration isn't available in your Foundry experience, you can still create and manage the gateway by using the [Azure AI Gateway portal](https://ai.gateway.azure.com/) or [`az aigateway`](https://learn.microsoft.com/en-us/azure/ai-gateway/get-started-cli). However, you can't expose its aliases as connected models or use those connected models with Agent Service until the Foundry UI integration is available. The Azure API Management and supported-endpoint workflows in this article remain available. For details, see [Configure Azure AI Gateway in your Foundry resources](../../configuration/enable-ai-api-management-gateway-portal.md).

Note

Bring your own model (BYOM) isn't currently supported with the [Microsoft Copilot harness](use-tools-skills-copilot-harness.md).

Important

For purposes of this documentation, *BYOM models* refers to third-party models that you bring to Foundry and does not include Foundry Models sold by Azure. Foundry Agent Service supports the ability to bring your own model (BYOM). If you use Foundry Agent Service to interact with BYOM models, you do so at your own risk. BYOM models are deemed to be Non-Microsoft Products under the Microsoft Product Terms and are governed by their own license terms.

If you use Foundry Agent Service to interact with BYOM models, you are responsible for implementing your own responsible AI mitigations within Foundry Agent Service, such as metaprompt, content filters, or other safety systems.

If you use Foundry Agent Service to interact with BYOM models, you are responsible for ensuring that use of the BYOM model complies with your data handling requirements. You are responsible for reviewing all data being shared with BYOM models and understanding third-party practices for retention and location of data. It is your responsibility to manage whether your data will flow outside of your organization's Azure compliance and geographic boundaries and any related implications when using BYOM models.

This capability enables organizations to:

- Maintain control over model endpoints behind existing enterprise infrastructure.
- Integrate securely with enterprise gateways by using existing security policies.
- Build agents that use models without exposing them publicly.
- Apply compliance and governance requirements to AI model access.

[![Diagram that shows the AI gateway architecture with flows from Agent Service to your gateway and models behind it.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/gateway.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/gateway.png#lightbox)

In this article, you create a gateway connection to your AI model endpoint, deploy a prompt agent that routes requests through the gateway, and verify the end-to-end flow.

## Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A [Microsoft Foundry project](../../how-to/create-projects.md).
- Runtime credentials for your gateway:
    - For Azure AI Gateway, an Azure AI Gateway runtime API key or a Foundry project managed identity with applicable runtime access.
    - For API Management, an API Management subscription key or a Foundry project managed identity configured for API Management.
    - For a supported non-Azure gateway, an API key or credentials for an OAuth 2.0 provider that uses client credentials.
- To manage connections through the command line:
    - [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) version 2.67 or later for the existing Bicep flows. The `az aigateway` commands require version 2.75.0 or later.
    - [Python 3.10 or later](https://www.python.org/downloads/).
    - The `azure-ai-projects` SDK package (version 2.0.0 or later). For installation steps, see the [quickstart](../../quickstarts/get-started-code.md).

### Required permissions

You need the following role assignments:

| Resource | Required role |
| --- | --- |
| Foundry project | **Foundry User** or higher |
| Resource group (for connection deployment) | **Contributor** |

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

For a project-scope connection, you need permission to create connections in that project. For a resource-scope connection, you also need permission to create the connection at the parent resource and assign it to the intended projects. The signed-in administrator needs the applicable management permissions for the gateway. Management permissions don't grant runtime invocation. If you use managed identity, the project managed identity also needs applicable runtime access to the gateway.

## Configure the base URL correctly

When you enter **Base URL** in the connection wizard, provide the gateway base path only. Foundry appends the request route based on the model protocol. For Azure AI Gateway, use the runtime endpoint displayed by Azure AI Gateway. Don't construct the endpoint.

| Protocol style | Full endpoint example | Base URL to enter in Foundry |
| --- | --- | --- |
| Azure OpenAI (deployment-based) | `https://<your-ai-services-account>.services.ai.azure.com/openai/deployments/<deployment-name>/chat/completions?api-version=2024-10-21` | `https://<your-ai-services-account>.services.ai.azure.com/openai` |
| OpenAI-compatible v1 Chat Completions API | `https://<your-ai-services-account>.services.ai.azure.com/openai/v1/chat/completions` | `https://<your-ai-services-account>.services.ai.azure.com/openai/v1` |
| OpenAI v1 Responses API | `https://<your-ai-services-account>.services.ai.azure.com/openai/v1/responses` | `https://<your-ai-services-account>.services.ai.azure.com/openai/v1` |

Current behavior:

- Foundry appends `chat/completions` for OpenAI-compatible chat models when Responses routing isn't selected.
- When **Use the Responses API for upstream requests** is available and enabled, Foundry appends `responses` to an OpenAI v1 base URL. The model is sent in the request body, the deployment name isn't added to the URL, and the request doesn't use an `api-version` query parameter.
- Anthropic models use the Messages route instead of the Chat Completions route.
- For deployment-based routing, Foundry adds `deployments/{deployment-name}` when the connection is configured to use a deployment path.

Example:

If **Base URL** is `https://<your-ai-services-account>.services.ai.azure.com/openai/v1`, Foundry calls one of these request URLs:

- Chat Completions: `https://<your-ai-services-account>.services.ai.azure.com/openai/v1/chat/completions`
- Responses, when the option is enabled: `https://<your-ai-services-account>.services.ai.azure.com/openai/v1/responses`

Responses routing availability can depend on the model, endpoint contract, region, and preview configuration. Confirm the generated **Request URL** before you save the connection. For Responses routing, the base URL must end in `/openai/v1`. Don't assume that the option is available for every connection. Traditional Azure API Management tier support for Responses is available now.

## Choose the correct API key and header

If you select **API key** authentication, use the key source and header format that match your topology:

| Connection pattern | API key to provide | API key header name |
| --- | --- | --- |
| Direct model endpoint in a Foundry project (without API Management or another gateway) | Use the project API key for your Foundry project endpoint. | `api-key` |
| Azure AI Gateway | In the Azure AI Gateway portal, open **Access** &gt; **Keys**, create an API key, and copy it. | Use the header and value scheme required by the gateway connection. |
| Azure API Management gateway | In the Azure portal, open your API Management resource, then go to **APIs** &gt; **Subscriptions** &gt; your project subscription, and copy the subscription key. | Use the header expected by your API Management policy or API definition. |
| External gateway (non-Azure) | Use the API key issued by that gateway provider. | Use the header required by the gateway documentation. |

::: zone pivot="foundry-portal"

## Create a model connection

Use the Foundry portal to create a connection to your model.

You can choose models behind Azure AI Gateway, an existing Azure API Management resource, or a supported non-Azure AI model gateway. The route you configure must match the endpoint contract.

To add a model connection in the Foundry portal:

# [Azure AI Gateway](#tab/ai-gateway)
1. Sign in to [Microsoft Foundry](https://ai.azure.com).
2. Open the project or its parent resource, and then select **Connections**.
3. Select **Add connection** &gt; **Model**.
4. Select the gateway source and **Azure AI Gateway**. Select or configure the gateway runtime endpoint.

    For Responses API routing, use the displayed Azure AI Gateway base or runtime URL with a base path that ends in `/openai/v1`.
5. On the **Authentication** page, select one of these options:

    - **API key**: In the Azure AI Gateway portal, open **Access** &gt; **Keys**, select **Create API key**, and copy the key. In Foundry, enter the key and the header name and header-value scheme required by the gateway connection. Don't assume that one header scheme applies to every gateway connection.
    - **Managed identity**: In the Azure AI Gateway portal, open **Access** &gt; **Add role assignment**, select the Foundry project managed identity, and choose the applicable access. Enable and assign runtime access to invoke models as needed. Then select **Managed identity** in Foundry.

    This authentication controls caller-to-gateway access. Configure the gateway-to-backend provider identity separately.

    [![Screenshot of the Foundry model connection Authentication step with Azure AI Gateway tier selected and API key and managed identity options.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/ai-gateway-authentication.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/ai-gateway-authentication.png#lightbox)
6. On the **Model configuration** page, choose the Azure AI Gateway aliases to expose as connected models. Applications consume these stable callable names instead of backend model identities. Adding an alias doesn't move or redeploy the source model.

    If an expected alias is missing, create or verify the alias and its backend mapping in Azure AI Gateway. Synchronize the provider only if the intended backend registration is absent or stale. Then refresh the alias list in Foundry and confirm the project assignment.

    To use the Responses API, select an Azure AI Gateway alias that advertises Responses. When the wizard displays **Use the Responses API for upstream requests**, select it. Confirm that the generated request URL ends in `/openai/v1/responses`. Don't include a deployment name in the URL or an `api-version` query parameter. If the Responses option isn't available, use a supported Chat Completions or Messages route. For more information about route behavior, see Configure the base URL correctly.
7. Confirm the displayed runtime endpoint and generated request URL match the endpoint contract, and then select **Add**.

Note

Manage providers, policies, authentication, networking, and observability in the Azure AI Gateway portal or through code, not in the Foundry connection wizard. In the Azure AI Gateway portal, select **Policies** &gt; **Add policy**, choose what the policy protects, configure its values, review its scope, save it, and inspect the result under **Monitoring**. For code-based management, use the Azure AI Gateway CLI or management API.

# [API Management](#tab/api-management)
Azure API Management service tiers, including classic/v1 and v2 tiers, remain supported. Available gateway capabilities and protocols can depend on the tier.

1. Sign in to [Microsoft Foundry](https://ai.azure.com).
2. Open the project or its parent resource, and then select **Connections**.
3. Select **Add connection** &gt; **Model**.
4. Select **Azure API Management**, select the applicable gateway, and then enter the **Base URL** that exposes your models.

    For an OpenAI v1 endpoint, enter a base URL that ends in `/openai/v1`. Then choose the route that matches the endpoint contract:

    - For Chat Completions, don't select **Use the Responses API for upstream requests**. Foundry generates a request URL that ends in `/chat/completions`.
    - If **Use the Responses API for upstream requests** is available and the endpoint accepts Responses requests, select it. Foundry generates a request URL that ends in `/responses`. Confirm that URL before you continue.

        [![Screenshot of API Management connection details with Responses API enabled and the request URL ending in /responses.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/responses-api-connection-details.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/responses-api-connection-details.png)
    - For Anthropic models, use the Messages route instead of Chat Completions or Responses.

    ![Screenshot of selecting an API Management resource in the Foundry portal.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-api-management-model.png)
5. On the **Authentication** page, select an option to authenticate to API Management.

    Select either **API key** such as an API Management subscription key, or **Managed Identity** if one is configured in your Foundry project.

    - **API key**: Enter the key in the **API key** field. In **API key header name**, enter the header that carries the key, such as `Authorization`. In **API key header value**, enter the scheme for the header value, such as `{api_key}`.
    - **Managed Identity**: In **Audience**, enter the target service for the managed identity token, such as `https://cognitiveservices.azure.com/`. For required API Management setup, see Configure managed identity authentication for API Management.
6. On the **Model configuration** page, configure at least one model that appears in Foundry for use with agents.

    Use supported model discovery when it's available for the selected source. Otherwise, configure models statically:

    1. Select **+ Add model**.
    2. In **Name**, enter the model name used in API calls. For Microsoft Foundry models, use the deployment name.
    3. In **Display name**, enter the name to show in the Foundry portal.
    4. Optionally, in **Version**, enter a version to append to the model name in API calls.
    5. Select **Save**.

    Repeat the preceding steps to add more models to the connection if needed.

    ![Screenshot of the Model configuration page in the Add model connection wizard.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-model-configuration.png)
7. On the **Advanced** page, optionally do the following steps:

    1. Enter an **API version** if required by your model deployments.
    2. Enable the **Include deployment name in URL path** setting if your gateway exposes the chat completions API on an Azure OpenAI-style path that includes the deployment name (for example, `/deployments/{deploymentName}/chat/completions`). Leave the setting disabled if your gateway uses an OpenAI-style path without the deployment name (for example, `/chat/completions`) and relies on other routing mechanisms to direct requests to the correct model deployment. For an OpenAI v1 Responses route, don't add a deployment name to the URL path and don't specify an `api-version` query parameter.
    3. Select **+ Add header** to add a static header that should be included in requests to the gateway. Repeat to add multiple headers if needed.

    ![Screenshot of the Advanced page in the Add model connection wizard.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-model-advanced.png)
8. Choose project or resource scope. For a resource-scope connection, assign the connection to the projects where assignment is available.
9. Grant the project managed identity access to the gateway. Ensure the signed-in administrator has permission to configure the gateway and its authentication policies.
10. Confirm that the generated request URL matches the endpoint contract and that the endpoint is reachable, and then select **Add**.

### Configure managed identity authentication for API Management

To configure **Managed Identity** authentication to API Management, complete the following setup in Azure:

1. Enable managed identity on the Foundry project resource.

    1. In the [Azure portal](https://portal.azure.com/), go to your Foundry resource.
    2. Go to **Projects** &gt; select your project &gt; **Identity**.
    3. Enable either:

        - **System assigned** managed identity, or
        - **User assigned** managed identity.
    4. For token validation in API Management, get the application (client) ID of the managed identity.

        1. First, get the managed identity *object ID* from the managed identity configuration in your project.
        2. Search that object ID in Microsoft Entra ID enterprise applications to locate the corresponding application (client) ID.
2. Validate the managed identity token in API Management.

    In your API Management inbound policy, use the [validate-azure-ad-token](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) policy to enforce token validation for requests from Microsoft Foundry.

    - Set the `audience` element to the same value you configured in the Foundry connection **Audience** field.
    - Configure the managed identity app ID in `client-application-ids`.

    Example:

    ```xml
    <validate-azure-ad-token tenant-id="{{your-tenant-id}}" header-name="Authorization" failed-validation-httpcode="401" failed-validation-error-message="Unauthorized">
       <client-application-ids>
          <application-id>{{managed-identity-client-id}}</application-id>
       </client-application-ids>
       <audiences>
          <audience>{{audience-configured-in-foundry-connection}}</audience>
       </audiences>
    </validate-azure-ad-token>
    ```

# [Supported endpoint](#tab/other-sources)
1. Sign in to [Microsoft Foundry](https://ai.azure.com).
2. Open the project or its parent resource, and then select **Connections**.
3. Select **Add connection** &gt; **Model**.
4. Select the compatible or supported endpoint source shown in the chooser. The chooser source is distinct from the older resource flow that used **Other source**. This article doesn't cover that older flow.

    1. Enter a **Connection name** of your choice.
    2. In **Base URL**, enter a URL to the gateway for your model endpoints. The URL can include a specific path if needed.

    ![Screenshot of selecting another model source in the Foundry portal.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-other-model.png)
5. On the **Authentication** page, select either **API key** or **OAuth 2.0** to authenticate to the gateway.

    - **API key**: Enter the key in the **API key** field. In **API key header name**, enter the header that carries the key, such as `Authorization`. In **API key header value**, enter the scheme for the header value, such as `{api_key}`.
    - **OAuth 2.0**: Enter details from an app registered in the identity provider, such as client ID, client secret, token URL endpoint, and default scope.

    ![Screenshot of the Authentication page in the Add model connection wizard.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-model-authentication.png)
6. On the **Model configuration** page, configure at least one model that appears in Foundry for use with agents.

    Use supported model discovery when it's available for the selected source. Otherwise, configure models statically:

    1. Select **+ Add model**.
    2. In **Name**, enter the model name used in API calls. For Microsoft Foundry models, use the deployment name.
    3. In **Display name**, enter the name to show in the Foundry portal.
    4. Optionally, in **Version**, enter a version to append to the model name in API calls.
    5. Select **Save**.

    Repeat the preceding steps to add more models to the connection if needed.

    ![Screenshot of the Model configuration page in the Add model connection wizard.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-model-configuration.png)
7. On the **Advanced** page, optionally do the following steps:

    1. Enter an **API version** if required by your model deployments.
    2. Enable the **Include deployment name in URL path** setting if your gateway exposes the chat completions API on an Azure OpenAI-style path that includes the deployment name (for example, `/deployments/{deploymentName}/chat/completions`). Leave the setting disabled if your gateway uses an OpenAI-style path without the deployment name (for example, `/chat/completions`) and relies on other routing mechanisms to direct requests to the correct model deployment.
    3. Select **+ Add header** to add a static header that should be included in requests to the gateway. Repeat to add multiple headers if needed.

    ![Screenshot of the Advanced page in the Add model connection wizard.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/ai-gateway/add-model-advanced.png)
8. Choose project or resource scope. For a resource-scope connection, assign the connection to the intended projects where assignment is available.
9. Grant the project managed identity access to the gateway. Ensure the signed-in administrator has permission to configure the gateway and its authentication policies.
10. Confirm that the generated request URL matches the endpoint contract and that the endpoint is reachable, and then select **Add**.

---

The connection appears under **Connections**. You can also manage model-specific connections under **Models** &gt; **Connections**.

### Connected model deployments

When you add models, you create connected model deployments. Adding models doesn't move or redeploy the source model resource.

- Each model you add in the connection wizard corresponds to a *deployment* in Foundry.
- When you configure an agent's model, you can select a connected model deployment. Foundry routes requests from agents to these deployments through the connected gateway. Resource-scope connections can be available across projects in the resource, including projects to which you assign the connection. A project-scope connection is limited to that project. To understand how eligible older connections are upgraded without moving the source resource, see [Upgrade an older connection](connected-models.md#upgrade-an-older-connection).

::: zone-end

::: zone pivot="azure-cli"

## Create a model connection

Use Azure CLI and management tools to configure the gateway and its Foundry consumer connection.

For Azure AI Gateway, use [`az aigateway`](https://learn.microsoft.com/en-us/azure/ai-gateway/get-started-cli) with Azure CLI 2.75.0 or later, or use the Azure AI Gateway management API to provision and manage the gateway. The Foundry consumer-connection stage currently follows the portal steps. Follow the [Azure AI Gateway tab in the portal procedure](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway?tabs=ai-gateway&amp;pivots=foundry-portal#create-a-model-connection) to configure the Foundry connection, select aliases for the intended projects, and verify that the aliases appear as connected models.

The following connection categories apply to Azure API Management and supported other gateways, not to Azure AI Gateway management. The existing Bicep flow for these connections requires Azure CLI 2.67 or later.

Choose the connection type that matches your gateway:

| Connection type | Use when | Category value |
| --- | --- | --- |
| **API Management** | You already use Azure API Management for model routing and want intelligent API Management defaults. | `ApiManagement` |
| **Model Gateway** | You use OpenAI, MuleSoft, or a custom gateway and need static or dynamic model discovery. | `ModelGateway` |

For detailed connection specifications, see the [connection samples on GitHub](https://github.com/microsoft-foundry/foundry-samples/blob/main/infrastructure/infrastructure-setup-bicep/01-connections/apim-and-modelgateway-integration-guide.md).

### Deploy the connection

1. Clone or download the [Foundry samples repository](https://github.com/microsoft-foundry/foundry-samples) and locate the Bicep template for your connection type under `infrastructure/infrastructure-setup-bicep/01-connections/`. The directory contains separate Bicep files and parameter files for API Management and Model Gateway connections.
2. Deploy the connection by running `az deployment group create` with your resource group, the Bicep template file, and the corresponding parameters file. Replace the placeholder values in the parameters file with your gateway endpoint URL and credentials before deploying. For the full command reference, see [az deployment group create](https://learn.microsoft.com/en-us/cli/azure/deployment/group#az-deployment-group-create).

    Tip

    A successful deployment returns `provisioningState: Succeeded` in the command output.
3. Verify the connection in the [Foundry portal](https://ai.azure.com). Open the project or parent resource, and then select **Connections**. The new connection appears with the models you configured.

::: zone-end

## Create a prompt agent with the model connection

After creating the connection, create and run a prompt agent that uses models behind your gateway. The key difference from a standard agent is the model deployment name format: `<connection-name>/<model-name>`. For Azure AI Gateway, the alias supplies `<model-name>`. For example, a connection named `central-gateway` and an alias named `approved-chat` produce the reference `central-gateway/approved-chat`.

1. Set the following environment variables:

    | Variable | Value | Example |
    | --- | --- | --- |
    | `FOUNDRY_PROJECT_ENDPOINT` | Your project endpoint URL | `https://<your-ai-services-account>.services.ai.azure.com/api/projects/<project-name>` |
    | `FOUNDRY_MODEL_DEPLOYMENT_NAME` | `<connection-name>/<model-name>` | `my-apim-connection/gpt-4o` |
2. Initialize an `AIProjectClient` with your endpoint and `DefaultAzureCredential`, then call `agents.create_version()` with a `PromptAgentDefinition`. Set the `model` parameter to the `FOUNDRY_MODEL_DEPLOYMENT_NAME` value.

    A successful call returns an agent object with its `id`, `name`, and `version` fields populated.
3. Get the OpenAI client with `project.get_openai_client()`, create a conversation with `conversations.create()`, and send a request with `responses.create()`. Pass the agent reference in `extra_body` as `{"agent_reference": {"name": agent.name, "type": "agent_reference"}}`.

    A successful response returns the model's reply text, confirming the agent is routing through your gateway.

    Note

    If the response fails with a `model not found` error, verify the `FOUNDRY_MODEL_DEPLOYMENT_NAME` value uses the format `<connection-name>/<model-name>`. For Azure AI Gateway, verify that `<model-name>` is the selected alias and that the alias is assigned to the project.
4. Clean up by deleting the conversation and agent version when testing is complete.

For a complete working example, see the [agent SDK samples on GitHub](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples/agents). For API details, see [AIProjectClient](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.aiprojectclient) and [PromptAgentDefinition](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.promptagentdefinition).

## Verify the deployment

After deploying your agent, confirm that the full pipeline works correctly:

1. **Check connection status** — In the Foundry portal, open the project or parent resource, and then select **Connections**. Verify the connection appears in the list. If it's missing, check the gateway endpoint URL and credentials.
2. **Send a test prompt** — In the Agent Playground, select a connected model suitable for the configured protocol and tools. Send a basic prompt, and then test function or tool calling. If configured, test SharePoint or Fabric OBO access. You can also use the SDK as described in the previous section. A successful response confirms that the agent can reach the model through your gateway.
3. **Review gateway logs** — Confirm that traffic uses the gateway runtime endpoint and that requests are routed correctly:

    - For Azure AI Gateway, configure an observability destination, and then use **Monitoring** and the available logs, metrics, and traces to inspect requests, token use, policy decisions, errors, latency, and traces.
    - For API Management, use API Management analytics, Application Insights, or Azure Monitor.
    - For another supported gateway, use that gateway's request logs.

Tip

If any step fails, see the Troubleshoot common issues section for resolution steps.

For end-to-end visibility, configure the Foundry project and gateway to use the same Application Insights resource. Signals and correlation depend on the route and telemetry format, so not every gateway signal necessarily appears in Foundry. For setup and verification guidance, see [View gateway traces with Foundry](../../configuration/enable-ai-api-management-gateway-portal.md#view-gateway-traces-with-foundry).

::: zone pivot="azure-cli"

## Connection type details

This section provides reference details about each connection type and their configuration options.

### API Management connection

API Management connections provide intelligent defaults and follow API Management standard conventions:

| Setting | Default value |
| --- | --- |
| List Deployments endpoint | `/deployments` |
| Get Deployment endpoint | `/deployments/{deploymentName}` |
| Provider | `AzureOpenAI` |

Configuration priority:

1. Explicit metadata values (highest priority).
2. API Management standard defaults (fallback).

Authentication methods:

- **API Key** — Standard subscription key authentication.
- **Microsoft Entra ID** — Enterprise identity integration.

### Model Gateway connection

Model Gateway connections provide a unified interface for connecting to various AI model providers. These connections support both static and dynamic model discovery:

- **Static discovery** — Models are predefined in the connection metadata. Best for fixed deployments and enterprise-approved model lists.
- **Dynamic discovery** — Models are discovered at runtime using API endpoints. Best for frequently changing deployments and provider-managed catalogs.

Supported authentication types are API key and OAuth 2.0. API keys are stored securely and referenced through the credential system.

::: zone-end

## Troubleshoot common issues

| Issue | Resolution |
| --- | --- |
| Connection shows **Inactive** status | Verify the gateway endpoint URL is reachable and authentication credentials are valid. |
| Agent returns `model not found` error | Confirm the `FOUNDRY_MODEL_DEPLOYMENT_NAME` value uses the format `<connection-name>/<model-name>`. For Azure AI Gateway, use the selected alias as `<model-name>`, and confirm that the alias is assigned to the project. |
| Timeout errors from the gateway | Check that your gateway endpoints are accessible from the Agent Service network. For private networks, see the network isolation guidance in the Limitations section. |
| Authentication failures | For API Management, verify your subscription key. For Model Gateway, verify the API key or OAuth 2.0 configuration. |
| Azure AI Gateway returns an authorization failure | Confirm that the API key is valid or that the Foundry project managed identity has applicable runtime access. Management access alone doesn't grant runtime invocation. |
| An Azure AI Gateway alias is missing | Create or verify the alias and its backend mapping in Azure AI Gateway. Synchronize the provider only if the intended backend registration is absent or stale. Then refresh the alias list in Foundry and confirm the project assignment. |
| An Azure AI Gateway policy isn't applied | Confirm that traffic uses the Azure AI Gateway runtime endpoint rather than calling the backend model endpoint directly. |
| Azure AI Gateway telemetry is absent | Configure and verify the observability destination before relying on Azure AI Gateway logs and traces. |

### Enable Application Insights logging in API Management

1. In the Azure portal, go to your API Management resource.
2. Select **Monitoring** &gt; **Application Insights**.
3. Select **+ Add**.
4. Select your Application Insights resource, and then select **Create**.
5. Select **APIs** &gt; **All APIs** &gt; **Settings**.
6. Find **Diagnostic Logs** for Application Insights, and enable it.
7. Set sampling to `100%` for testing.
8. Set **Always log errors** to **Yes**.
9. Set verbosity to **Information**.
10. Select **Save**.
11. Send a few test calls to your API Management endpoint.

### See logs

In Application Insights, open **Logs** and run these queries.

Incoming requests:

```kusto
requests
| order by timestamp desc
| take 100
```

API Management backend calls:

```kusto
dependencies
| project timestamp, name, target, data, resultCode, duration
| order by timestamp desc
```

Exceptions:

```kusto
exceptions
| order by timestamp desc
```

Custom or API Management traces:

```kusto
traces
| order by timestamp desc
```

### For detailed API Management gateway logs

You can also send gateway diagnostics to Log Analytics for deeper gateway-level investigation.

1. In API Management, select **Monitoring** &gt; **Diagnostic settings**.
2. Select **Add diagnostic setting**.
3. Send logs to a **Log Analytics workspace**.

Then run:

```kusto
ApiManagementGatewayLogs
| order by TimeGenerated desc
| take 100
```

Application Insights is best for request and dependency tracing. `ApiManagementGatewayLogs` is best for detailed gateway-level diagnostics.

## Configure private AI gateway networking

Configure the applicable Foundry account and project capabilities, including a Capability Host where required for standard-agent dependencies. A Capability Host alone isn't sufficient for connected-model networking and doesn't, by itself, proxy connected-model inference through the delegated agent subnet.

For private connectivity, configure the parts that apply to your topology:

- Outbound VNet integration and the delegated agent subnet for account and project capabilities that use them.
- Gateway reachability from the managed Agent Service inference plane.
- Private DNS and routes or network peering when required.
- Network security group and firewall rules that allow HTTPS.
- The connection endpoint and authentication settings.
- Connectivity and authorization from the gateway to the model backend.

If account VNet integration already works, projects in the account share that integration. Each project still needs its applicable capability configuration, connection configuration, and gateway access.

The [private-network standard-agent and API Management sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/16-private-network-standard-agent-apim-setup) provides the standard-agent and private-API-Management foundation. It doesn't configure the end-to-end connected-model inference route.

For a validated end-to-end topology, see the [cross-region BYOM through API Management sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/16-private-network-standard-agent-apim-setup/extensions/byom-cross-region). In that sample, connected-model inference originates from the managed Agent Service inference plane, not the delegated agent subnet. The gateway must be reachable from that managed inference plane. The outbound path from API Management to the model backend uses VNet integration, a private endpoint, and private DNS.

If your topology requires custom routing, peering, firewall rules, or network security group rules, configure those controls separately. The cross-region sample doesn't automate them.

For a self-hosted gateway, don't assume that placement in the delegated agent subnet provides ingress for managed connected-model inference. Configure an ingress path that is reachable from the managed Agent Service inference plane, and secure it with the connection's authentication method.

## Use first-party OBO tools

[SharePoint (preview)](tools/sharepoint.md) and [Microsoft Fabric (preview)](tools/fabric.md) support connected models when the tool destination is an approved Microsoft-hosted endpoint. The user's OBO token goes to the approved tool destination, not to the connected model or model gateway. An arbitrary external destination isn't a first-party OBO endpoint.

Don't configure the model gateway to receive or forward the user's OBO token.

## Review supported configurations and limitations

- Connected models and BYOM work with Agents v2 prompt agents.
- Responses API routing is limited to configurations where the connection wizard displays **Use the Responses API for upstream requests** and the upstream endpoint supports the generated `/responses` request URL.
- Supported networking configurations:
    - Public networking is supported for both API Management and self-hosted gateways.
    - For private-backend configurations:
        - **API Management as your AI gateway**: Review Configure private AI gateway networking for the validated topology and its inbound networking boundary.
        - **Self-hosted gateway**: Ensure the gateway is reachable from the managed Agent Service inference plane.

Connected models and BYOM support these tools: function calling, code interpreter, file search, OpenAPI, Azure AI Search, MCP, web search, browser automation, Azure Functions, and agent-to-agent (A2A). SharePoint (preview) and Microsoft Fabric (preview) work as described in Use first-party OBO tools.

Other tools aren't supported with connected models or BYOM, including Grounding with Bing Search, Grounding with Bing Custom Search, image generation, computer use, and agent memory search. A request that includes one of these tools fails with HTTP 400 and the message `The following tools are not supported with BYO model`. To ground responses in web results with a connected model, use the [web search tool](tools/web-search.md) instead of Grounding with Bing Search.

The following features don't support connected models or BYOM:

- [Foundry IQ](../concepts/what-is-foundry-iq.md) knowledge bases. The Azure AI Search tool is supported.
- [Agent optimization](../concepts/agent-optimizer-overview.md)
- [Agent memory](memory-usage.md)
- Synthetic data generation
- [Guardrails](../../guardrails/guardrails-overview.md)
- Real-time audio
- Vision decision models