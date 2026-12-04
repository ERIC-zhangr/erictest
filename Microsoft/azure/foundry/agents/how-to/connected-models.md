# Connect models to Microsoft Foundry Agent Service - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/connected-models

Foundry Agent Service lets you connect models that are already available through another Microsoft Foundry resource, an Azure OpenAI resource, an AI gateway, or an OpenAI-compatible endpoint. You can then use a connected model when you create an agent.

Connected models were previously called admin-connected models. Connected models, including bring your own model (BYOM) connections, work with Agents v2.

This article explains the unified **Connections** experience and how to connect a model. For detailed gateway configuration, see [Bring your own model with the AI Gateway](ai-gateway.md).

## Prerequisites

- A [Microsoft Foundry project](../../how-to/create-projects.md).
- Access to the resource, deployment, or endpoint that you want to connect.
- The authentication details required by the connection type.

Note

Older **Connected Resources** primarily exposed Azure OpenAI or Azure AI Services deployments to Agents v1 and the Chat Playground. Agents v2 uses the broader connected-model connection configuration. Foundry can create this configuration or upgrade an eligible older connection, so you don't need to manage the underlying connection-object distinction.

## Manage model connections

Manage connections from either a project or its parent resource:

- In project or parent-resource details, select **Connections**.
- For model-specific management, select **Models** &gt; **Connections**.
- In a supported playground, open **Connections**.

A resource-scope connection is available across projects in that resource. A project-scope connection is limited to that project. When you create a resource-scope connection, assign it to the intended projects where project assignment is available.

## Upgrade an older connection

An eligible older connection can show an upgrade banner in Foundry. The upgrade creates the broader connection configuration used by Agents v2.

The upgrade changes connection configuration; it doesn't migrate the Azure resource or its model deployments. It doesn't create new Azure resources or itself add costs. Stored API keys are preserved, and charges for ongoing use of the existing resource and models continue to apply.

## Choose a model source

The **Add a connection** dialog shows the available model sources. The connection details depend on the source you choose.

[![Screenshot of the Add a connection dialog listing Microsoft Foundry, Azure OpenAI, AI Gateway, OpenAI, and Serverless Model.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/connected-models/add-connection-options.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/connected-models/add-connection-options.png)

- **Microsoft Foundry** connects models already deployed in another Foundry resource without redeploying them.
- **Azure OpenAI** uses deployments from an existing Azure OpenAI resource in the current project.
- **AI Gateway** is the portal chooser label for Azure AI Gateway, Azure API Management, or another supported gateway. Use this option when you need gateway controls such as token limits, governance, or routing.
- **OpenAI** connects a supported OpenAI-compatible endpoint by using a URL and API key.
- **Serverless Model** connects a serverless model deployment.

Important

**Serverless Model** is a preview option. Preview features are provided without a service-level agreement and aren't recommended for production workloads.

The direct Microsoft Foundry and Azure OpenAI options aren't the same as routing through an AI gateway. Choose the source that hosts your deployment. Connection choices that don't match the procedures in this article require their source-specific endpoint and authentication configuration.

## Create a model connection

Create the connection at the scope where you want it to be available.

1. In Foundry, open the project or its parent resource, and then select **Connections**.
2. Select **Add connection** &gt; **Model**.
3. Choose a source, such as **Microsoft Foundry**, **Azure OpenAI**, **AI Gateway**, **OpenAI**, or **Serverless Model** when that preview option is available.
4. Enter the endpoint and authentication details required by the source.
5. For ordinary model sources, select models statically or use model discovery when the source supports it. For Azure AI Gateway, select aliases to expose as connected models instead of selecting backend registered models. Select at least one model or alias that supports your agent's protocol and tools.
6. Create the connection at project or resource scope. For a resource-scope connection, assign it to the intended projects where assignment is available.
7. Grant the project managed identity access to the destination. For a gateway connection, the signed-in administrator must also have the permissions required to configure the gateway and its authentication policies.
8. Add the connection.
9. Validate the connection in the Agent Playground or with code. Send a basic prompt, and then test function or tool calling. If configured, also test a first-party on-behalf-of (OBO) tool such as SharePoint or Fabric.

### Connect to another Foundry resource

Use **Microsoft Foundry** to connect a deployment in another Foundry resource without redeploying it.

Provide the Foundry resource endpoint and select the model deployment. If the connection uses OAuth 2.0, use `https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token` as the token URL and `https://ai.azure.com/.default` as the scope. API key authentication is also supported.

After you create the connection, its configured models can appear in the model picker for agents.

#### Use the Azure CLI

You can also create and manage connections from the Azure CLI for automation and CI/CD scenarios. Use the [model gateway connection Bicep template](https://github.com/microsoft-foundry/foundry-samples/blob/main/infrastructure/infrastructure-setup-bicep/01-connections/foundry-modelgateway-connection-apikey.bicep).

Provide the following parameters:

- **connectionName** — Name of the new model gateway connection to create on the local project. This name appears in the Foundry portal.
- **localAccountName** — Name of the local Foundry (AIServices) account where the connection is created.
- **localProjectName** — Name of the project under the local account that the connection is attached to.
- **remoteAccountName** — Name of the remote Foundry (AIServices) account whose model deployments are invoked through this connection. The connection target URL and API key are derived from this account.
- **remoteAccountResourceGroup** — Resource group of the remote Foundry account.

**Models to connect**

Specify the model deployments on the remote account that you want to expose through the connection. The Bicep template includes a `staticModels` array with sample entries that you can update for your scenario.

**Run the deployment**

Run `az deployment group create` as shown in the Bicep template.

### Connect to an Azure OpenAI resource

Use **Azure OpenAI** to connect deployments from an existing Azure OpenAI resource. Provide the resource endpoint and authentication details, and explicitly select the deployments to expose through the connection.

### Connect through an AI gateway

Select **AI Gateway** when the model endpoint is behind Azure AI Gateway, Azure API Management, or another supported model gateway. The exact bold text is the portal chooser label for these gateway types. Gateway connections require routing and authentication settings that aren't used by direct Foundry and Azure OpenAI connections.

For Azure AI Gateway, select aliases to expose as connected models. Don't select the backend registered models directly.

For the gateway procedure, see [Create a model connection](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway?tabs=ai-gateway&amp;pivots=foundry-portal#create-a-model-connection).

### Connect a supported compatible endpoint

Use the compatible-endpoint source shown in your connection chooser. Provide the endpoint URL and either API key or OAuth 2.0 credentials. Add models statically or use supported discovery. These choices are outside the direct Foundry and Azure OpenAI procedures.

## Use a connected model in an agent

After you create the connection, ordinary models appear in the model picker in the Agent Playground. For Azure AI Gateway, selected aliases appear instead. Availability depends on the selected model or alias, endpoint contract, and wizard options.

Connected endpoints can use Chat Completions, the Responses API, and Messages for supported Anthropic endpoints. Responses is available for Azure API Management service tiers when the model supports it. For Azure AI Gateway, select an alias that advertises Responses. For either gateway type, select **Use the Responses API for upstream requests** when the wizard displays it.

For Responses, use a base URL ending in `/openai/v1`. Foundry appends `/responses`. Omit the deployment name from the path and don't include `api-version`. Otherwise, Foundry uses the configured route.

In the Agent Playground, test a prompt and tool or function calling, including first-party OBO tools when configured. For detailed routing behavior, see [Configure the base URL correctly](ai-gateway.md#configure-the-base-url-correctly).

When you create agents in code, reference the connected model by using the format `<connection-name>/<model-name>`. For Azure AI Gateway, the selected alias supplies `<model-name>`. For example, a connection named `central-gateway` and an alias named `approved-chat` produce `central-gateway/approved-chat`.

Agent Service uses this connected model reference. Custom or direct application code that must route through the gateway uses the complete gateway runtime endpoint and doesn't call the backend directly. For an end-to-end example, see [Create a prompt agent with the model connection](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway?tabs=other-sources&amp;pivots=foundry-portal#create-a-prompt-agent-with-the-model-connection).

## Use first-party OBO tools

Connected models support first-party OBO tools such as [SharePoint (preview)](tools/sharepoint.md) and [Microsoft Fabric (preview)](tools/fabric.md) when the tool destination is an approved Microsoft-hosted endpoint. The user's OBO token goes to the approved tool destination, not to the connected model or model gateway.

An arbitrary external destination isn't a first-party OBO endpoint. Don't forward the user's OBO token to a connected model or model gateway.

## Review limitations

The following features don't support connected models or BYOM:

- [Foundry IQ (Azure AI Search)](../concepts/what-is-foundry-iq.md)
- [Agent optimization](../concepts/agent-optimizer-overview.md)
- [Agent memory](memory-usage.md)
- Synthetic data generation
- [Guardrails](../../guardrails/guardrails-overview.md)
- Real-time audio
- Vision decision models