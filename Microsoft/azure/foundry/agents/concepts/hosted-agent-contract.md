# Hosted agent runtime contract - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agent-contract

A hosted agent is a container that fulfills a specific runtime contract with the Microsoft Foundry platform. This reference describes what the platform expects from your container and how the SDK adapter packages help you meet those requirements.

Use a framework hosting integration or the SDK adapter packages to meet the protocol requirements. If you use a Responses, Invocations, or Activity adapter directly, you implement its handler logic.

For coding agents, the [Microsoft Foundry Skill](https://aka.ms/foundry-skill) can help check the runtime contract, adapter usage, and deployment assumptions.

## Contract requirements

Your container must:

| Requirement | Detail |
| --- | --- |
| Listen on port 8088 | HTTP/1.1, plain HTTP. The platform terminates TLS. |
| Serve a health probe | Return `200 OK` from `GET /readiness`. |
| Implement a protocol endpoint | Serve at least one of `POST /responses`, `POST /invocations`, or `POST /activity/messages` for the HTTP protocols described here. |
| Consume platform environment variables | Read the variables the platform injects at startup. |
| Shut down gracefully | Flush writes and close connections on `SIGTERM`. |

## Protocol endpoints

A protocol defines the HTTP contract between Foundry and your agent container. Your container implements at least one protocol endpoint.

### Responses protocol

The responses protocol implements the OpenAI Responses API. The platform sends requests to `POST /responses` and expects either a JSON response or a Server-Sent Events (SSE) stream.

| Aspect | Detail |
| --- | --- |
| Endpoint | `POST /responses` |
| Input | OpenAI Responses API request (`input`, `model`, `stream`, and so on) |
| Output | JSON response object or SSE stream of response events |
| Conversation history | Hydrated automatically by the SDK adapter when `conversation.id` is present |
| Streaming | SSE with the `text/event-stream` content type |

Use the responses protocol as the standard choice. It's compatible with the OpenAI API ecosystem.

### Invocations protocol

The invocations protocol is a minimal pass-through protocol. You define the payload structure, and the platform passes it through without interpretation.

| Aspect | Detail |
| --- | --- |
| Endpoint | `POST /invocations` |
| Input | Any JSON payload your handler expects |
| Output | Any JSON response or SSE stream |
| Conversation history | Not managed. Your code handles state if needed. |
| Streaming | Optional, through SSE |

Use the invocations protocol when you need full control over the request and response payloads.

### Activity protocol

The native Activity adapter hosts Microsoft 365 Agents SDK handlers at `POST /activity/messages`. This container route isn't the public channel messaging URL. Configure the public endpoint through the publishing workflow.

| Aspect | Detail |
| --- | --- |
| Endpoint | `POST /activity/messages` |
| Input | An Activity Protocol activity, including its type and interaction data. |
| Output | Channel activities or an invoke response, according to activity type and delivery mode. Normal .NET message handling queues work and returns HTTP `202`; replies are delivered asynchronously to the channel's `serviceUrl`. |
| Conversation history | Your application manages model conversation history separately from the state saved by the Activity SDK. |
| Progressive replies | To show an answer as it's generated, use the Microsoft 365 Agents SDK streaming helpers. Check that the channel and publishing method support streaming. See [publishing limitations](../how-to/publish-copilot-virtual-network.md#limitations). |

Use native Activity when your application needs activity-specific handlers. Publishing a Responses-based agent to a channel uses translation instead; it doesn't change the container protocol. See [Native Activity protocol](native-activity-adapter.md).

The Activity host consumes session and conversation context, including `x-agent-session-id` and `x-agent-conversation-id`, plus tracing headers. Use SDK request-context helpers rather than treating channel payload fields as authorization. See the [Python header contract](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-agentserver-activity-readme) and [.NET session and correlation guidance](https://github.com/Azure/azure-sdk-for-net/blob/main/sdk/agentserver/Azure.AI.AgentServer.Activity/docs/hosting-guide.md).

## Framework hosting integrations

The following frameworks have dedicated hosting integrations that provide protocol handlers for Foundry:

- **Microsoft Agent Framework**: Use the Agent Framework hosting packages. See [Host Microsoft Agent Framework agents as Foundry hosted agents](../../how-to/develop/framework-hosted-agents.md).
- **LangChain, LangGraph, or Deep Agents (Python)**: Use `langchain-azure-ai[hosting]`. See [Host LangGraph agents as Foundry hosted agents](../../how-to/develop/langchain-hosted-agents.md).

Follow the linked guide to connect your agent to Foundry. The container requirements in this article also apply when you use a framework hosting integration.

## SDK adapter packages

The adapter packages are protocol-specific and framework-agnostic. They work with any agent framework, including Microsoft Agent Framework, LangGraph, and custom code.

| Protocol | Python package | .NET package |
| --- | --- | --- |
| Responses | `azure-ai-agentserver-responses` | `Azure.AI.AgentServer.Responses` |
| Invocations | `azure-ai-agentserver-invocations` | `Azure.AI.AgentServer.Invocations` |
| Activity | `azure-ai-agentserver-activity` | `Azure.AI.AgentServer.Activity` |

The adapter handles the following parts of the contract for you:

- HTTP server setup on port 8088.
- The health probe endpoint (`GET /readiness`).
- Protocol-specific request parsing and response formatting.
- Conversation history hydration (responses protocol).
- SSE streaming infrastructure for Responses and Invocations. Activity uses its channel-delivery mechanism instead.
- OpenTelemetry instrumentation.
- Graceful shutdown on `SIGTERM`.
- Platform environment variable consumption.

When you use these SDK packages directly, implement handlers for the selected protocol. Activity handlers send channel replies or return invoke responses rather than implement a Responses handler.

To retain application state across restarts, use persistent storage. Hosted Python agents use Foundry-backed storage by default. Local Python agents and .NET agents use in-memory storage unless you configure an alternative. Manage model conversation history separately. See [Conversation state and history](native-activity-adapter.md#conversation-state-and-history) for the defaults in the documented SDK versions.

## Long-running and resilient execution

The Responses and Invocations adapters compose with the resilient task and streaming primitives in their AgentServer Core dependency. Use these primitives when work must survive a process interruption or clients must reconnect to replayed output.

The Responses adapter can manage resilient execution for stored background responses. Your server opts in to resilient background processing, and your handler either safely reruns or resumes from a durable checkpoint. Foreground responses aren't re-invoked after the process stops.

The Invocations adapter doesn't prescribe a status or polling contract. Register resilient tasks for durable execution, then define the response, polling, or stream endpoints that expose progress to your clients.

For the execution model, checkpoint strategies, and client replay behavior, see [Resilience for long-running hosted agents](long-running-agent-resilience.md).

Saving Activity conversation state doesn't automatically resume interrupted handlers or prevent duplicate processing. If your application needs these behaviors, implement and test recovery and duplicate handling separately.

## Handler examples

The complete bring-your-own samples are in the [foundry-samples](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples) repository. The examples below cover Responses and Invocations. For native Activity examples in Python and C#, see [Implement an Activity handler](../how-to/add-protocol-adapter.md#activity-protocol).

### Responses protocol example

This minimal handler forwards user input to a model from the Foundry model catalog through the Responses API. The SDK adapter hydrates conversation history automatically through `context.get_history()` (Python) or `context.GetHistoryAsync()` (C#), so the agent maintains context across turns.

# [Python](#tab/python)
From [`bring-your-own/responses/hello-world/main.py`](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/bring-your-own/responses/hello-world/src/hello-world-python-responses/main.py):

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

# FOUNDRY_PROJECT_ENDPOINT is auto-injected in hosted Foundry containers and
# set by 'azd ai agent run' for local development.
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
    history = await context.get_history()

    # Build the model input from prior conversation turns + the current message.
    input_items = []
    for item in history:
        # Map history items to {"role": ..., "content": ...} dicts; see the
        # full sample for the unpacking helper.
        ...
    input_items.append({"role": "user", "content": user_input})

    response = await asyncio.get_running_loop().run_in_executor(
        None,
        lambda: _responses_client.create(
            model=_model,
            instructions="You are a helpful AI assistant.",
            input=input_items,
            store=False,  # platform manages history; don't store at model level
        ),
    )

    return TextResponse(context, request, text=response.output_text)

app.run()
```

Reference: [ResponsesAgentServerHost](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents), [AIProjectClient](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.aiprojectclient), [DefaultAzureCredential](https://learn.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential)

# [C#](#tab/csharp)
From [`bring-your-own/responses/HelloWorld/Program.cs`](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/csharp/hosted-agents/bring-your-own/responses/HelloWorld/src/hello-world-dotnet-responses/Program.cs):

```csharp
using Azure.AI.AgentServer.Responses;
using Azure.AI.AgentServer.Responses.Models;
using Azure.AI.Extensions.OpenAI;
using Azure.AI.Projects;
using Azure.Identity;
using OpenAI.Responses;

ResponsesServer.Run<HelloWorldHandler>(configure: builder =>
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

public sealed class HelloWorldHandler(ProjectResponsesClient responsesClient)
    : ResponseHandler
{
    private const string SystemPrompt = "You are a helpful AI assistant.";

    public override IAsyncEnumerable<ResponseStreamEvent> CreateAsync(
        CreateResponse request,
        ResponseContext context,
        CancellationToken cancellationToken)
    {
        return new TextResponse(context, request,
            createText: ct => GenerateTextAsync(context, ct));
    }

    private async Task<string> GenerateTextAsync(
        ResponseContext context,
        CancellationToken cancellationToken)
    {
        var userInput = await context.GetInputTextAsync(
            cancellationToken: cancellationToken) ?? "Hello!";
        var history = await context.GetHistoryAsync(cancellationToken);

        var options = new CreateResponseOptions { Instructions = SystemPrompt };
        // Map history items into options.InputItems via
        // ResponseItem.Create*MessageItem(...). See the full sample.
        options.InputItems.Add(ResponseItem.CreateUserMessageItem(userInput));

        var result = await responsesClient.CreateResponseAsync(options);
        return result.Value.GetOutputText() ?? string.Empty;
    }
}
```

Reference: [Azure.AI.Projects](https://learn.microsoft.com/en-us/dotnet/api/azure.ai.projects), [DefaultAzureCredential](https://learn.microsoft.com/en-us/dotnet/api/azure.identity.defaultazurecredential)

---

### Invocations protocol example

With the invocations protocol, your handler receives whatever JSON the caller posts and returns whatever JSON your code chooses. There's no built-in conversation history.

# [Python](#tab/python)
Pattern from [`bring-your-own/invocations/hello-world`](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/invocations/hello-world):

```python
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from azure.ai.agentserver.invocations import InvocationAgentServerHost

app = InvocationAgentServerHost()

@app.invoke_handler
async def handle_invoke(request: Request) -> Response:
    data = await request.json()
    message = data.get("message", "Hello!")
    return JSONResponse({"echo": message})

if __name__ == "__main__":
    app.run()
```

# [C#](#tab/csharp)
Pattern from [`bring-your-own/invocations/HelloWorld`](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/bring-your-own/invocations/HelloWorld):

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
    await httpContext.Response.WriteAsJsonAsync(new { echo = message });
});
```

---

The full samples also include conversation-history hydration, error handling, telemetry, toolbox integration, and Dockerfile and `azure.yaml` setup.

## Health probe

The platform sends `GET /readiness` to determine whether your container is ready to serve traffic. Return `200 OK` when the container is ready, or a non-200 status to signal that the platform should restart the instance. The SDK adapters register this endpoint automatically.

## Network and transport

| Property | Value |
| --- | --- |
| Protocol | HTTP/1.1 |
| Default port | 8088. `PORT` is reserved for the platform, so you can't override it. |
| Bind address | `0.0.0.0` (all interfaces) |
| TLS | Terminated by the platform. Your container serves plain HTTP. |

## Graceful shutdown

When the platform sends `SIGTERM`, your container stops accepting new requests, finishes in-flight requests, flushes pending writes to `$HOME` (the session filesystem), and exits cleanly. The SDK adapters handle this sequence automatically.

## Platform environment variables

`HOME` identifies persisted session data, including uploaded files; it isn't a trusted application directory. When upload callers aren't trusted to change agent code or configuration, keep runtime and framework loading paths separate from upload-writable files. See [Separate session uploads from trusted application files](../how-to/configure-hosted-agent-env-variables.md#separate-session-uploads-from-trusted-application-files) for Python and C# guidance.

For Python agents, configure `PYTHONNOUSERSITE: "1"` in the agent's runtime environment before the interpreter starts. This is a customer-configured setting, not a platform-injected variable or a handler option. See [Configure Python startup](../how-to/configure-hosted-agent-env-variables.md#configure-python-startup) for dependency compatibility.

The platform injects environment variables into your container at startup. Your code can read the following key variables:

| Variable | Purpose |
| --- | --- |
| `FOUNDRY_PROJECT_ENDPOINT` | Foundry project endpoint for API calls |
| `FOUNDRY_AGENT_ID` | The agent's stable identifier (GUID). Use it for per-agent routing, telemetry, or storage partitioning. |
| `FOUNDRY_AGENT_NAME` | The agent's name |
| `FOUNDRY_AGENT_VERSION` | The agent's version |
| `FOUNDRY_AGENT_SESSION_ID` | The current session ID |

## Platform request headers (container protocol 2.0.0)

These headers apply only to hosted agents on container protocol version 2.0.0. On protocol 2.0.0, the platform injects them on every request to your protocol endpoints, for both the Responses and Invocations protocols. They aren't sent to infrastructure endpoints such as the health probe. Treat their values as opaque, and read but don't override them.

| Header | Purpose |
| --- | --- |
| `x-agent-user-id` | Global, per-user identifier for the current caller. Use it as the primary partition key for per-user data your container stores; it's for your container's own use and isn't forwarded outbound. The same user yields the same value across agents. |
| `x-agent-foundry-call-id` | Per-request identifier. Forward it unchanged on outbound calls to Foundry services (Storage, Toolbox, and other agents); the platform resolves the caller's identity from it. The official SDK adapters forward it automatically when you call those services through their clients. |

Both headers are trustworthy - the platform generates them from verified identity - and neither is guaranteed when you run locally, so handle missing values gracefully.

The AgentServer SDK exposes these as constants on `PlatformHeaders` and reads them for you - through `FoundryAgentRequestContext.Current` in .NET or `get_request_context()` in Python. For the complete platform header list, including response headers the runtime adds such as `x-agent-session-id`, `x-platform-server`, and `x-platform-error-source`, see the [Azure AI Agent Server Core library reference](https://learn.microsoft.com/en-us/dotnet/api/overview/azure/ai.agentserver.core-readme).

For how protocol 2.0.0 changes identity propagation, see [Migrate hosted agents](../how-to/migrate-hosted-agent-preview.md#container-protocol-200).

### Example: partition stored data per session

When your container persists user-owned data, key it by the session (and, for shared sessions, the user) so one caller can't read another's data. The [note-taking agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/responses/notetaking-agent) does this by deriving a per-session file path under `$HOME`, where files are also reachable through the [Session Files API](../how-to/manage-hosted-sessions.md#session-file-operations):

# [Python](#tab/python)
```python
# note_store.py - one JSONL file per session, stored under $HOME.
def _get_file_path(session_id: str) -> str:
    safe_id = "".join(c if c.isalnum() or c in "-_" else "_" for c in session_id)
    base_dir = os.environ.get("HOME", os.getcwd())
    return os.path.join(base_dir, f"notes_{safe_id}.jsonl")
```

# [C#](#tab/csharp)
```csharp
// NoteStore.cs - one JSONL file per session, stored under $HOME.
private static string GetFilePath(string sessionId)
{
    var safeId = string.Join("_", sessionId.Split(Path.GetInvalidFileNameChars()));
    var baseDir = Environment.GetEnvironmentVariable("HOME")
        ?? Directory.GetCurrentDirectory();
    return Path.Combine(baseDir, $"notes_{safeId}.jsonl");
}
```

---

When more than one user can share a session, add `x-agent-user-id` to the key. See [Multiplex multiple users in one hosted agent session](../how-to/multiplex-session-users.md#partition-per-user-data-your-container-stores).

## Forward custom request headers to your container

The previous section covers headers the *platform* injects. Separately, the gateway forwards only a fixed set of *caller-supplied* request headers to your container. Any caller header outside that set is dropped at the gateway before the request reaches your container, which keeps credentials and internal headers out of your container by default.

To pass your own contextual data to your container, use the pass-through client header prefix, `x-client-`. The platform forwards every header that starts with `x-client-` unchanged, so you can send values like a tenant ID or a feature flag without changing the request body, then read them in your handler like any other request header. The AgentServer SDK defines this prefix as `PlatformHeaders.ClientHeaderPrefix`; for the full platform header list, see the [Azure AI Agent Server Core library reference](https://learn.microsoft.com/en-us/dotnet/api/overview/azure/ai.agentserver.core-readme).

The gateway forwards these caller headers to the Responses and Invocations protocol endpoints:

| Header or prefix | Purpose |
| --- | --- |
| `x-client-*` | Any custom header you prefix with `x-client-`. Use this prefix to pass your own contextual values - such as tenant, feature flags, or correlation tokens - through to your container. |
| `accept`, `accept-encoding`, `accept-language`, `content-type`, `content-length`, `content-encoding` | Standard content-negotiation and body headers needed to parse the request. |
| `traceparent`, `tracestate`, `baggage`, `x-ms-client-request-id`, `x-request-id`, `request-id`, `correlation-context`, `request-context`, `ms-cv` | Distributed-tracing and correlation IDs, so your container's logs link to the originating request. |
| `user-agent` | Identifies the calling SDK or client, for diagnostics. |

The gateway never forwards the caller's `Authorization`, `Host`, `Cookie`, or `x-forwarded-*` headers. Any header that doesn't match the allowlist is dropped, so don't rely on custom headers outside the `x-client-*` prefix reaching your container.

For application-managed delegated API access, see [Forward application-acquired user tokens to hosted-agent code](../how-to/use-on-behalf-of-flow.md). The middle tier acquires the downstream token and forwards it through an `x-client-*` header.