# Add a protocol adapter to your hosted agent - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-protocol-adapter

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

A protocol adapter is a lightweight SDK wrapper that lets your agent code speak one of the Microsoft Foundry hosted agent protocols. In this article, you install the SDK adapter package, wire up a handler, declare the protocol in `azure.yaml`, and redeploy. Follow these steps to implement a custom adapter for the [hosted agent runtime contract](../concepts/hosted-agent-contract.md).

For agents built with the following frameworks, use the dedicated hosting integration, which provides the protocol handlers:

- **Microsoft Agent Framework**: Use the Agent Framework hosting packages. See [Host Microsoft Agent Framework agents as Foundry hosted agents](../../how-to/develop/framework-hosted-agents.md).
- **LangChain, LangGraph, or Deep Agents (Python)**: Use `langchain-azure-ai[hosting]`. See [Host LangGraph agents as Foundry hosted agents](../../how-to/develop/langchain-hosted-agents.md).

Follow the linked guide for setup and deployment steps.

To handle channel messages and events directly with the Microsoft 365 Agents SDK, follow the Activity steps in this article, even if your agent already uses a Responses framework integration.

## Prerequisites

- A hosted agent project. To create one, see [Initialize a hosted agent project with the Azure Developer CLI](init-agent-project.md).
- Python 3.10 or later, or .NET 8 or later.
- Your agent logic in a function you can call from a handler.
- For native Activity local testing, the Microsoft 365 Agents Playground prerequisites in your chosen sample. The C# echo sample requires .NET 10.

## Choose a protocol

| Protocol | When to use |
| --- | --- |
| `responses` | Conversational agents. You get automatic conversation history, streaming, and OpenAI Responses API compatibility. |
| `invocations` | Non-conversational or custom-payload workloads. You define the request and response shape. |
| `activity` | Native Microsoft 365 Agents SDK handlers for channel messages, events, and invoke interactions. See [Native Activity protocol](../concepts/native-activity-adapter.md). |

For the full contract details, see [Hosted agent runtime contract](../concepts/hosted-agent-contract.md).

## Prepare a native Activity project

For native Activity, complete these steps before installing packages. For Responses or Invocations, continue to Install the SDK package.

1. For a new project, start from the complete [Python echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/activity/echo) or [C# echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/bring-your-own/activity/echo). Adopt its `azure.yaml` with the [template workflow](init-agent-project.md#initialize-from-an-azureyaml-url), retaining its runtime and entry point settings. If your project is already initialized, update its existing service rather than create another one.
2. Check the Python echo sample's [requirements.txt](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/bring-your-own/activity/echo/src/echo-activity/requirements.txt). If it specifies a prerelease Activity adapter, update it to `azure-ai-agentserver-activity==1.0.0` and keep the other dependencies. The following package examples use Python `1.0.0` and .NET `1.0.0-beta.1`. If the sample uses newer versions, follow its README and verify compatibility before changing them.
3. If your project uses a dependency lock file, regenerate it with the project's package manager after updating the dependency manifest.

The Python Activity adapter is generally available. The .NET Activity adapter remains in preview. Match the sample's runtime requirements and test the updated dependency combination before deploying.

Before deploying an Activity sample, review the [Python sample's required permissions](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/activity/echo#required-permissions) or the [C# sample's prerequisites](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/bring-your-own/activity/echo#prerequisites). These sample deployment flows provision a separate Azure Bot Service resource. Follow their requirements for globally unique bot and agent names and permissions to create resources and role assignments. These requirements are specific to the sample deployment flows. Direct [portal publishing](publish-copilot.md) doesn't require a separate Bot resource.

## Install the SDK package

For an adopted Activity sample, install or restore its full dependency set. For a custom project, add the adapter for your chosen protocol.

# [Python](#tab/python)
For the Python Activity echo sample, run this command from the sample root after updating its dependencies:

```bash
pip install -r src/echo-activity/requirements.txt
```

For a custom project, choose the adapter package:

```bash
# For the Responses protocol
pip install azure-ai-agentserver-responses

# For the Invocations protocol
pip install azure-ai-agentserver-invocations

# For native Activity, using the generally available version
pip install azure-ai-agentserver-activity==1.0.0
```

# [C#](#tab/csharp)
For the C# Activity echo sample, restore the project from the sample root:

```bash
dotnet restore src/echo-dotnet-activity/echo.csproj
```

For a custom project, choose the adapter package:

```bash
# For the Responses protocol
dotnet add package Azure.AI.AgentServer.Responses

# For the Invocations protocol
dotnet add package Azure.AI.AgentServer.Invocations

# For native Activity, using the prerelease version described in this article
dotnet add package Azure.AI.AgentServer.Activity --version 1.0.0-beta.1
```

---

## Implement a handler

The following patterns come from the bring-your-own samples in the [foundry-samples](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples) repository. Start from the complete sample, and then review its permissions, state, and error handling for your application.

### Responses protocol

# [Python](#tab/python)
```python
import asyncio
import os

from azure.ai.agentserver.responses import (
    CreateResponse,
    ResponseContext,
    ResponsesAgentServerHost,
    ResponsesServerOptions,
    TextResponse,
)
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
_model = os.environ["FOUNDRY_MODEL_NAME"]

_project_client = AIProjectClient(
    endpoint=_endpoint, credential=DefaultAzureCredential()
)
_responses_client = _project_client.get_openai_client().responses

app = ResponsesAgentServerHost(
    options=ResponsesServerOptions(default_fetch_history_count=20),
)

@app.response_handler
async def handler(
    request: CreateResponse,
    context: ResponseContext,
    _cancellation_signal: asyncio.Event,
):
    user_input = await context.get_input_text() or "Hello!"

    # --- Your agent logic goes here ---
    response = await asyncio.get_running_loop().run_in_executor(
        None,
        lambda: _responses_client.create(
            model=_model,
            instructions="You are a helpful AI assistant.",
            input=[{"role": "user", "content": user_input}],
            store=False,
        ),
    )
    # -----------------------------------

    return TextResponse(context, request, text=response.output_text)

app.run()
```

# [C#](#tab/csharp)
```csharp
using Azure.AI.AgentServer.Responses;
using Azure.AI.AgentServer.Responses.Models;
using Azure.AI.Extensions.OpenAI;
using Azure.AI.Projects;
using Azure.Identity;
using OpenAI.Responses;

ResponsesServer.Run<MyHandler>(configure: builder =>
{
    var endpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT")
        ?? throw new InvalidOperationException("FOUNDRY_PROJECT_ENDPOINT is not set.");
    var model = Environment.GetEnvironmentVariable("FOUNDRY_MODEL_NAME")
        ?? throw new InvalidOperationException("FOUNDRY_MODEL_NAME is not set.");

    var projectClient = new AIProjectClient(
        new Uri(endpoint), new DefaultAzureCredential());
    var responsesClient = projectClient.ProjectOpenAIClient
        .GetProjectResponsesClientForModel(model);

    builder.Services.AddSingleton(responsesClient);
});

public sealed class MyHandler(ProjectResponsesClient responsesClient)
    : ResponseHandler
{
    public override IAsyncEnumerable<ResponseStreamEvent> CreateAsync(
        CreateResponse request,
        ResponseContext context,
        CancellationToken cancellationToken)
    {
        return new TextResponse(context, request,
            createText: async ct =>
            {
                var input = await context.GetInputTextAsync(
                    cancellationToken: ct) ?? "Hello!";

                // --- Your agent logic goes here ---
                var options = new CreateResponseOptions
                {
                    Instructions = "You are a helpful AI assistant."
                };
                options.InputItems.Add(
                    ResponseItem.CreateUserMessageItem(input));
                var result = await responsesClient.CreateResponseAsync(options);
                return result.Value.GetOutputText() ?? string.Empty;
                // -----------------------------------
            });
    }
}
```

---

### Invocations protocol

# [Python](#tab/python)
```python
from starlette.requests import Request
from starlette.responses import Response, JSONResponse
from azure.ai.agentserver.invocations import InvocationAgentServerHost

app = InvocationAgentServerHost()

@app.invoke_handler
async def handle_invoke(request: Request) -> Response:
    data = await request.json()
    # --- Your agent logic goes here ---
    # The payload shape is entirely up to you
    message = data.get("message", "Hello!")
    return JSONResponse({"reply": message})

if __name__ == "__main__":
    app.run()
```

# [C#](#tab/csharp)
```csharp
using Azure.AI.AgentServer.Invocations;
using Microsoft.AspNetCore.Http;

InvocationsServer.Run(handler: async (HttpContext httpContext) =>
{
    var data = await httpContext.Request
        .ReadFromJsonAsync<Dictionary<string, object>>();
    var message = data is { } d && d.TryGetValue("message", out var m)
        ? m?.ToString() ?? "Hello!"
        : "Hello!";

    // --- Your agent logic goes here ---
    await httpContext.Response.WriteAsJsonAsync(new { reply = message });
    // -----------------------------------
});
```

---

### Activity protocol

Use the complete native echo sample rather than copying only its host initialization. The sample includes the handler, dependencies, and deployment configuration.

# [Python](#tab/python)
Use the [Python Activity echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/activity/echo). Its entry point creates the host and obtains the Microsoft 365 Agents SDK application:

```python
from azure.ai.agentserver.activity import ActivityAgentServerHost

# Simple Teams agent auth model is the default.
host = ActivityAgentServerHost()
app = host.agent_app
```

Register message handlers with `app.activity("message")`, send replies through the turn context, and call `host.run()` to start the server. The complete sample also registers conversation-update and error handlers. Return a generic error to the channel rather than exception details.

Reference: [ActivityAgentServerHost](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-agentserver-activity-readme), [TurnContext](https://learn.microsoft.com/en-us/python/api/microsoft-agents-hosting-core/microsoft_agents.hosting.core.turncontext).

# [C#](#tab/csharp)
Use the [C# Activity echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/bring-your-own/activity/echo). Its entry point hosts the sample's `EchoAgent` class:

```csharp
// Copyright (c) Microsoft. All rights reserved.

using Azure.AI.AgentServer.Activity;
using EchoSample;

ActivityServer.Run<EchoAgent>(args);
```

Keep the sample's [EchoAgent.cs](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/csharp/hosted-agents/bring-your-own/activity/echo/src/echo-dotnet-activity/EchoAgent.cs). That class derives from `AgentApplication`, registers message and conversation-update handlers, and sends replies through `ITurnContext`.

Reference: [ActivityServer hosting guide](https://github.com/Azure/azure-sdk-for-net/blob/main/sdk/agentserver/Azure.AI.AgentServer.Activity/docs/hosting-guide.md), [TurnContext](https://learn.microsoft.com/en-us/dotnet/api/microsoft.agents.builder.turncontext).

---

The echo samples don't require a model. After the agent replies successfully, add model calls and conversation state. Python's hosted default is `FoundryStorage`; .NET defaults to `MemoryStorage`. To keep .NET state across restarts, configure persistent storage. See [Conversation state and history](../concepts/native-activity-adapter.md#conversation-state-and-history).

## Declare the protocol in azure.yaml

Add or update the `protocols` field in the `azure.ai.agent` service in your `azure.yaml`:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    project: src/my-agent
    kind: hosted
    protocols:
      - protocol: responses
        version: 2.0.0
```

For invocations, use the following protocol:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    project: src/my-agent
    kind: hosted
    protocols:
      - protocol: invocations
        version: 2.0.0
```

For native Activity, declare the container protocol and configure the public Activity endpoint separately. This example uses RBAC-based channel authorization:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    project: src/my-agent
    kind: hosted
    protocols:
      - protocol: activity
        version: 2.0.0
    agentEndpoint:
      protocols:
        - activity
      authorizationSchemes:
        - type: BotServiceRbac
```

Reference: [Activity endpoint configuration](../concepts/azure-yaml-reference.md#additional-runtime-protocols-and-activity-endpoints).

Adding `activity` only to `agentEndpoint` doesn't make a Responses-based container native. The container declaration and handler implementation must also use Activity. Publishing scope and channel authorization must agree; follow the [publishing workflow](publish-copilot.md) before changing to tenant-wide access.

Container protocol `2.0.0` isn't the SDK package version or the Microsoft 365 app manifest version.

## Update your startup command

Make sure the `startupCommand` in the `azure.ai.agent` service points to the entry point that starts the server:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    startupCommand: python main.py
    env:
      PYTHONNOUSERSITE: "1"
```

For Python agents, set `PYTHONNOUSERSITE` in the runtime environment before the interpreter starts, not inside your handler. See [Configure Python startup](configure-hosted-agent-env-variables.md#configure-python-startup) for dependency compatibility.

For a complete Activity template, retain its runtime and entry point settings. Don't replace a C# entry point with the Python startup command earlier in this article. See [code deployment configuration](deploy-hosted-agent-code.md).

## Test locally and redeploy

Choose the client for the container protocol you're testing.

### Test Responses and Invocations

Use the CLI invocation client for these protocols:

```bash
# Test locally
azd ai agent run

# In another terminal
azd ai agent invoke --local "Hello!"
```

For the `invocations` protocol, use `--input-file` to send your custom payload:

```bash
azd ai agent invoke --local -f request.json
```

### Test native Activity

To set up the Microsoft 365 Agents Playground, get the full endpoint URL, and verify the reply, see [Test native Activity locally](run-hosted-agent-locally.md#test-native-activity). Use that procedure instead of the `invoke --local` examples in the Responses and Invocations sections.

### Redeploy and publish

After local validation, run the commands for your deployment scenario from the directory containing `azure.yaml`:

- **First deployment:** Run `azd provision`, then `azd deploy`.
- **Existing provisioned project:** Run `azd deploy`. If you change infrastructure, run `azd provision` first to apply those changes.

Publishing is a separate step. Follow [Publish agents to Microsoft Copilot and Microsoft Teams](publish-copilot.md), then send a message from the target channel and confirm the reply.

If delivery fails, use [native Activity troubleshooting](troubleshoot-publish-copilot.md#resolve-native-activity-issues).

## Add a second protocol

An agent can support multiple protocols. To add a second one, install the additional SDK package, register both handlers in your entry point, and add both protocols to the `azure.ai.agent` service in `azure.yaml`:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    protocols:
      - protocol: responses
        version: 2.0.0
      - protocol: invocations
        version: 2.0.0
```

Note

When an agent supports multiple invocable protocols, pass `--protocol responses` or `--protocol invocations`. The CLI requires an explicit choice when deployment data or the agent definition doesn't identify exactly one invocable protocol.