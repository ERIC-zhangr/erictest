# Manage hosted agent sessions - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/manage-hosted-sessions

This article shows you how to manage sessions for hosted agents in Foundry Agent Service. A session is a stateful, isolated workload (for example, one user's chat) with backing sandbox compute. For ordinary volume-backed sessions, the platform persists the session's filesystem (`$HOME` and uploaded files) across turns and idle periods. [Memory-snapshot sessions have different persistence behavior](use-hosted-agent-memory-snapshots.md#check-session-state-requirements). The platform permanently deletes a session after 30 days of inactivity. The agent version's idle timeout can be 2 through 240 minutes (4 hours) and defaults to 15 minutes. When the timeout is reached, the platform deprovisions compute until the session is referenced again. For background, see [Hosted agents in Foundry Agent Service](../concepts/hosted-agents.md#how-sessions-and-conversations-work-with-each-protocol).

This guide covers session creation, invocation, stop, deletion, and files. The separate preview [session compute guide](manage-hosted-agent-compute.md) covers the runtime handle `computes/default`, explicit start, instance policy, and container logstream. For diagnostics and port management, see [Run commands in session compute](exec-hosted-agent-session.md) and [Expose session ports](expose-hosted-agent-session-ports.md).

For coding agents, the [Microsoft Foundry Skill](https://aka.ms/foundry-skill) can help reason about session state, files, and conversation IDs as you test or troubleshoot hosted agents.

## Session storage limits

Storage for files under `$HOME` is at most 100 GiB for a new session. The actual size depends on the image and CPU tier. Increasing CPU doesn't resize an existing session's saved-file storage. For an example, see [Session storage](../concepts/hosted-agents.md#session-storage).

## Sessions versus conversations

Sessions and conversations are distinct concepts in Foundry Agent Service:

| Aspect | Session | Conversation |
| --- | --- | --- |
| What it represents | Logical workload, isolation, backing compute, and configured persisted state | History of messages, tool calls, and responses |
| Identifier | `agent_session_id` | `previous_response_id` or `conversation` (Responses protocol only) |
| Used for | File uploads, working state across turns | Threading turns of a chat together |
| Managed by | The platform, through the `/sessions` API | The platform (Responses); your container code (Invocations) |

The `/sessions` API in this article works the same way for both Responses-protocol and Invocations-protocol agents. What differs is how a per-call invocation binds to a session and whether the platform stores conversation history:

- **Responses protocol.** Conversation continuity comes from `previous_response_id` or a `conversation` ID—not from the session ID. Reusing the same `agent_session_id` doesn't, on its own, replay prior messages to the model. You have two ways to thread Responses turns:

    - **`previous_response_id`.** Chain each new response to the previous response's ID. Stateless on the client. Each call without an explicit `agent_session_id` lands in a new sandbox, so include `agent_session_id` as well when you need to reuse uploaded files or `$HOME` state.
    - **`conversation`.** Create a conversation object once via `POST .../endpoint/protocols/openai/conversations`, then pass its `id` on every `responses.create` call. The platform stores the message history under that conversation ID, and a stable `agent_session_id` is automatically associated with the conversation. Subsequent calls reuse the same sandbox without you having to track the session ID.
- **Invocations protocol.** The platform doesn't store conversation history; your container manages any state your agent needs across turns. Sessions are still useful for `$HOME`/uploaded-file persistence and as a stable handle your code can use to look up its own per-session state.

Tip

Sending `agent_session_id` back on follow-up calls binds them to the same sandbox. The invoke endpoints don't infer the session from `previous_response_id` alone. You only need that binding when later turns must see files uploaded through the session's `/files` endpoint or state the agent wrote to `$HOME`. For pure stateless invocations, you can let each call get a fresh session.

### How each protocol binds an invocation to a session

The two invoke endpoints accept the session ID in different places. Use the mechanism shown for the protocol you're calling.

| Protocol | Endpoint | Where to put`agent_session_id` |
| --- | --- | --- |
| Responses | `POST .../endpoint/protocols/openai/responses` | Request body field `agent_session_id` (or use the `conversation` field, which autobinds a session) |
| Invocations | `POST .../endpoint/protocols/invocations` | Query string parameter `?agent_session_id=<id>` |

For Invocations, the platform reads the query parameter only. Fields named `agent_session_id` or `session_id` in the request body and headers like `x-agent-session-id` are passed through to your container untouched but don't influence which sandbox the platform routes to.

## Prerequisites

- A [deployed Hosted agent](deploy-hosted-agent.md) with an `active` version. See [Manage Hosted agents](manage-hosted-agent.md) for how to check version status.

::: zone pivot="rest"

- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) version 2.80 or later, authenticated with `az login`.

::: zone-end

::: zone pivot="python"

- Python SDK: `azure-ai-projects>=2.3.0` and `azure-identity`.

::: zone-end

::: zone pivot="csharp"

- [.NET 10 SDK or later](https://dotnet.microsoft.com/download/dotnet/10.0).
- The .NET packages used in this article:

    ```dotnetcli
    dotnet add package Azure.AI.Projects --prerelease
    dotnet add package Azure.AI.Extensions.OpenAI
    dotnet add package Azure.Identity
    ```

::: zone-end

::: zone pivot="javascript"

- JavaScript/TypeScript SDK: `@azure/ai-projects` and `@azure/identity` (`npm install @azure/ai-projects @azure/identity`).

::: zone-end

::: zone pivot="azd"

- [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd) version 1.23.0 or later.
- The Foundry agents extension:

    ```bash
    azd ext install azure.ai.agents
    ```

::: zone-end

::: zone pivot="rest"

## Set up variables

The REST API examples in this article use `az rest` to call the Foundry Agent Service endpoints directly. Set the following variables before running the commands:

```bash
ACCOUNT_NAME="<your-foundry-account-name>"
PROJECT_NAME="<your-project-name>"
BASE_URL="https://${ACCOUNT_NAME}.services.ai.azure.com/api/projects/${PROJECT_NAME}"
API_VERSION="v1"
RESOURCE="https://ai.azure.com"
```

Important

The `--resource` parameter is required for all `az rest` calls to Foundry Agent Service data-plane endpoints. Without it, `az rest` can't derive the correct Microsoft Entra audience from the URL and authentication fails.

::: zone-end

::: zone pivot="python"

## Set up the client

All Python examples in this article use the following client configuration:

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project = AIProjectClient(
    endpoint="<your-project-endpoint>",
    credential=DefaultAzureCredential(),
)
```

::: zone-end

::: zone pivot="csharp"

## Set up the client

All C# examples in this article use the following client configuration. Session management uses `AgentAdministrationClient`; invoking an agent uses `ProjectResponsesClient`:

```csharp
using Azure.AI.Extensions.OpenAI;
using Azure.AI.Projects;
using Azure.AI.Projects.Agents;
using Azure.Identity;

#pragma warning disable AAIP001, OPENAI001

var projectEndpoint = "<your-project-endpoint>";
var agentName = "my-agent";

AIProjectClient projectClient = new(new Uri(projectEndpoint), new DefaultAzureCredential());
AgentAdministrationClient agentsClient = projectClient.AgentAdministrationClient;
```

::: zone-end

::: zone pivot="javascript"

## Set up the client

All JavaScript/TypeScript examples in this article use the following client configuration:

```typescript
import { AIProjectClient } from "@azure/ai-projects";
import { DefaultAzureCredential } from "@azure/identity";

const project = new AIProjectClient(
  "<your-project-endpoint>",
  new DefaultAzureCredential(),
);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

## Manage session idleness

For Python images, include `PYTHONNOUSERSITE: "1"` in the runtime environment, as shown in the Python SDK and REST examples in the following sections. Omit this Python-specific setting for other runtimes. For dependency compatibility, see [Configure Python startup](configure-hosted-agent-env-variables.md#configure-python-startup).

Configure the idle timeout when you create an agent version. The setting applies to sessions created for that version. Set `idle_timeout_seconds` from 120 through 14,400 seconds (2 minutes through 4 hours). If you omit the setting, the server default is 900 seconds (15 minutes). The following examples configure a 4-hour idle timeout.

When a session reaches the idle timeout, the platform suspends its sandbox. State restoration depends on the session's storage and lifecycle mode. The platform provisions compute when the session is referenced again. To change the baseline timeout for an agent version, create another version with the new value.

In an enabled session-compute preview environment, you can also [override the running instance's idle timeout](manage-hosted-agent-compute.md#read-and-change-the-instance-idle-timeout). That override isn't persisted on the session and doesn't change the agent version's baseline.

Idle compute remains billable until the platform suspends the sandbox, normally after the configured idle timeout. A long timeout keeps sessions ready for follow-up requests, but it adds that idle time to the cost of every session. To end billing sooner, stop the session when its work is done. For details, see [Pricing](../concepts/hosted-agents.md#pricing).

::: zone pivot="azd"

Add `sessionConfiguration` to the `azure.ai.agent` service in `azure.yaml`:

```yaml
services:
  my-agent:
    host: azure.ai.agent
    kind: hosted
    sessionConfiguration:
      idleTimeoutSeconds: 14400
```

Deploy the agent:

```bash
azd deploy
```

The `azure.ai.agents` extension validates the value and maps `sessionConfiguration.idleTimeoutSeconds` to the hosted agent version's `session_configuration.idle_timeout_seconds` property. The setting applies to both code and container deployment modes. If you omit `sessionConfiguration`, the extension omits the property from the request, and the service uses the 900-second default.

Note

Values above 3,600 seconds require `azure.ai.agents` extension version **1.0.0-beta.19** or later. The 120-second minimum requires version **1.0.0-beta.14** or later. Install or update the extension with `azd ext install azure.ai.agents`.

::: zone-end

::: zone pivot="python"

Pass a `SessionConfiguration` in the hosted agent definition:

```python
from azure.ai.projects.models import (
    AgentEndpointProtocol,
    ContainerConfiguration,
    HostedAgentDefinition,
    ProtocolVersionRecord,
    SessionConfiguration,
)

agent = project.agents.create_version(
    agent_name="my-agent",
    definition=HostedAgentDefinition(
        protocol_versions=[
            ProtocolVersionRecord(
                protocol=AgentEndpointProtocol.RESPONSES,
                version="2.0.0",
            )
        ],
        cpu="1",
        memory="2Gi",
        container_configuration=ContainerConfiguration(
            image="your-registry.azurecr.io/your-image:tag"
        ),
        environment_variables={
            "MODEL_DEPLOYMENT_NAME": "gpt-5-mini",
            "PYTHONNOUSERSITE": "1",
        },
        session_configuration=SessionConfiguration(
            idle_timeout_seconds=14400
        ),
    ),
)

print(f"Created version {agent.version} with a 4-hour idle timeout.")
```

Reference: [HostedAgentDefinition](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.hostedagentdefinition)

::: zone-end

::: zone pivot="csharp"

The .NET SDK's `HostedAgentDefinition` doesn't expose a session configuration property yet, so set the idle timeout with the REST API or the Python SDK. Select the **REST API** tab for the request body.

::: zone-end

::: zone pivot="javascript"

Set the idle timeout with the REST API or the Python SDK. Select the **REST API** tab for the request body.

::: zone-end

::: zone pivot="rest"

Include `session_configuration` in the definition when you create an agent version:

```bash
AGENT_NAME="my-agent"

az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/versions?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --body '{
        "definition": {
            "kind": "hosted",
            "container_configuration": {
                "image": "your-registry.azurecr.io/your-image:tag"
            },
            "cpu": "1",
            "memory": "2Gi",
            "protocol_versions": [
                {
                    "protocol": "responses",
                    "version": "2.0.0"
                }
            ],
            "environment_variables": {
                "MODEL_DEPLOYMENT_NAME": "gpt-5-mini",
                "PYTHONNOUSERSITE": "1"
            },
            "session_configuration": {
                "idle_timeout_seconds": 14400
            }
        }
    }'
```

::: zone-end

## Invoke an agent and let the platform create the session

For most agents, you don't need to create a session in advance. When you invoke the agent without an `agent_session_id`, the service creates one and returns it on the response. Capture that ID and pass it on later calls when you want subsequent invocations to share the same sandbox state—for example, files you upload through the `/files` endpoint.

Note

Session continuity *isn't* the same as conversation continuity. For Responses, preserve message history across turns by passing `previous_response_id` or a `conversation` ID. For Invocations, the platform doesn't store history—your container code is responsible for tracking any per-session state. In both cases, `agent_session_id` only ties calls to the same sandbox.

### Responses protocol

The Responses endpoint returns either a single JSON payload or a Server-Sent Events (SSE) stream, depending on the `stream` field in the request body. The default is `false`. Set `"stream": true` to receive incremental events.

::: zone pivot="rest"

```bash
AGENT_NAME="my-agent"

az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/endpoint/protocols/openai/responses?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --body '{
        "input": "Find me hotels in Seattle under $200 per night",
        "stream": false
    }'
```

The response payload includes the `agent_session_id` the platform created. To continue using that session on a later call when threading with `previous_response_id`, include `agent_session_id` in the request body:

```bash
az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/endpoint/protocols/openai/responses?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --body '{
        "input": "Recommend one of those hotels",
        "stream": false,
        "agent_session_id": "<session-id-from-first-response>",
        "previous_response_id": "<id-from-first-response>"
    }'
```

If you thread turns with a `conversation` ID instead, the platform automatically routes every call for that conversation to the same `agent_session_id`. You don't need to pass `agent_session_id` yourself.

::: zone-end

::: zone pivot="python"

When you call `get_openai_client` with an `agent_name`, the returned OpenAI client is routed at the agent's endpoint. The first call creates the session; the response carries the new `agent_session_id` in `model_extra`.

```python
openai_client = project.get_openai_client(agent_name="my-agent")

response = openai_client.responses.create(
    input="Find me hotels in Seattle under $200 per night",
)
session_id = response.model_extra.get("agent_session_id")
print(f"Session: {session_id}")
print(f"Response: {response.output_text}")

# Reuse the session and thread the conversation on a later turn.
follow_up = openai_client.responses.create(
    input="Recommend one of those hotels",
    previous_response_id=response.id,
    extra_body={"agent_session_id": session_id},
)
print(follow_up.output_text)
```

If you thread turns with a `conversation` ID instead of `previous_response_id`, the platform automatically routes every call for that conversation to the same `agent_session_id`—you can omit `extra_body={"agent_session_id": ...}`:

```python
conversation = openai_client.conversations.create()

first = openai_client.responses.create(
    input="Find me hotels in Seattle under $200 per night",
    extra_body={"conversation": conversation.id},
)
follow_up = openai_client.responses.create(
    input="Recommend one of those hotels",
    extra_body={"conversation": conversation.id},
)
```

::: zone-end

::: zone pivot="csharp"

Invoke the agent, and then read `agent_session_id` from the raw response payload:

```csharp
ProjectResponsesClient responsesClient = projectClient.ProjectOpenAIClient
    .GetProjectResponsesClientForAgentEndpoint(agentName);

ClientResult<ResponseResult> first = responsesClient.CreateResponse(
    "Find me hotels in Seattle under $200 per night");

using JsonDocument payload = JsonDocument.Parse(first.GetRawResponse().Content.ToString());
string sessionId = payload.RootElement.GetProperty("agent_session_id").GetString()!;
Console.WriteLine($"Session: {sessionId}");
```

When you thread the next turn with `PreviousResponseId`, the platform routes the call to the same session:

```csharp
CreateResponseOptions options = new() { PreviousResponseId = first.Value.Id };
options.InputItems.Add(ResponseItem.CreateUserMessageItem("Recommend one of those hotels"));

ClientResult<ResponseResult> followUp = responsesClient.CreateResponse(options);
Console.WriteLine(followUp.Value.GetOutputText());
```

::: zone-end

::: zone pivot="javascript"

When you call `getOpenAIClient` with an `agentName`, the returned OpenAI client is routed at the agent's endpoint. The first call creates the session; the response carries the new `agent_session_id` field.

```typescript
const openAIClient = project.getOpenAIClient({
  azureConfig: { allowPreview: true, agentName: "my-agent" },
});

const response = await openAIClient.responses.create({
  input: "Find me hotels in Seattle under $200 per night",
});
const sessionId = (response as any).agent_session_id;
console.log(`Session: ${sessionId}`);
console.log(`Response: ${response.output_text}`);

// Reuse the session and thread the conversation on a later turn.
const followUp = await openAIClient.responses.create(
  {
    input: "Recommend one of those hotels",
    previous_response_id: response.id,
  },
  { body: { agent_session_id: sessionId } },
);
console.log(followUp.output_text);
```

If you thread turns with a `conversation` ID instead of `previous_response_id`, the platform automatically routes every call for that conversation to the same `agent_session_id`—you can omit `agent_session_id`:

```typescript
const conversation = await openAIClient.conversations.create();

const first = await openAIClient.responses.create({
  input: "Find me hotels in Seattle under $200 per night",
  conversation: conversation.id,
});
const followUp2 = await openAIClient.responses.create({
  input: "Recommend one of those hotels",
  conversation: conversation.id,
});
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent invoke 'Find me hotels in Seattle under $200 per night'
```

::: zone-end

### Invocations protocol

Invocations agents accept arbitrary JSON request bodies that match the schema your container defines. The platform routes the call to a session and forwards the body to your container; the response shape is whatever your container emits. Sample agents and containers built with the `azure-ai-agentserver-invocations` SDK return an SSE stream by default, with a terminal `done` event that carries the `session_id` (the same value as `agent_session_id`) and an `invocation_id`. Your own container can return JSON, NDJSON, SSE, or any other content type.

The first call without an `agent_session_id` query parameter creates a new session. To reuse the sandbox on a later call, pass the session ID as the `agent_session_id` query parameter.

::: zone pivot="rest"

```bash
AGENT_NAME="my-agent"

# First call — platform creates a new session.
az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/endpoint/protocols/invocations?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --body '{"input": "Hello"}'
```

For an SSE-emitting container like the Agent Service samples, the final `done` event carries `session_id` and an `invocation_id`. To reuse that sandbox on a later call, pass the session ID as the `agent_session_id` query parameter:

```bash
SESSION_ID="<session_id-from-first-response>"

az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/endpoint/protocols/invocations?api-version=${API_VERSION}&agent_session_id=${SESSION_ID}" \
    --resource "${RESOURCE}" \
    --body '{"input": "Continue our previous discussion"}'
```

Important

The Invocations endpoint reads the session ID from the **query string**. Fields named `agent_session_id` or `session_id` in the request body and headers like `x-agent-session-id` are forwarded to your container untouched but don't change which sandbox the platform routes to.

::: zone-end

::: zone pivot="python"

The Python SDK doesn't ship a typed Invocations client. Call the endpoint with `requests` (or any HTTP library) and authenticate with a bearer token from `azure-identity`:

```python
import json
import requests
from azure.identity import DefaultAzureCredential

credential = DefaultAzureCredential()
token = credential.get_token("https://ai.azure.com/.default").token
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
}

base = "<your-project-endpoint>/agents/my-agent/endpoint/protocols/invocations?api-version=v1"

# First call — platform creates a new session.
response = requests.post(base, headers=headers, data=json.dumps({"input": "Hello"}))
for line in response.iter_lines(decode_unicode=True):
    if line.startswith("data:"):
        event = json.loads(line[len("data:"):].strip())
        if event.get("type") == "done":
            session_id = event["session_id"]

# Reuse the session on a later call.
requests.post(
    f"{base}&agent_session_id={session_id}",
    headers=headers,
    data=json.dumps({"input": "Continue our previous discussion"}),
)
```

::: zone-end

::: zone pivot="csharp"

The .NET SDK doesn't ship a typed Invocations client. Call the endpoint with `HttpClient` and authenticate with a bearer token from `Azure.Identity`:

```csharp
using System.Net.Http.Json;
using Azure.Core;

var token = new DefaultAzureCredential()
    .GetToken(new TokenRequestContext(["https://ai.azure.com/.default"]))
    .Token;

using HttpClient http = new();
http.DefaultRequestHeaders.Authorization = new("Bearer", token);

var baseUrl = $"{projectEndpoint}/agents/{agentName}/endpoint/protocols/invocations?api-version=v1";

// First call - the platform creates a new session.
HttpResponseMessage first = await http.PostAsJsonAsync(baseUrl, new { input = "Hello" });
Console.WriteLine(await first.Content.ReadAsStringAsync());

// Reuse the session on a later call by passing it as a query parameter.
var sessionId = "<session_id-from-first-response>";
HttpResponseMessage next = await http.PostAsJsonAsync(
    $"{baseUrl}&agent_session_id={sessionId}",
    new { input = "Continue our previous discussion" });
Console.WriteLine(await next.Content.ReadAsStringAsync());
```

Containers built with the AgentServer SDK return a Server-Sent Events stream, so read the response as a string and parse the terminal `done` event for `session_id`.

::: zone-end

::: zone pivot="javascript"

The JavaScript/TypeScript SDK doesn't ship a typed Invocations client either. Call the endpoint with `fetch` (or any HTTP library) and authenticate with a bearer token from `@azure/identity`:

```typescript
import { DefaultAzureCredential } from "@azure/identity";

const credential = new DefaultAzureCredential();
const token = await credential.getToken("https://ai.azure.com/.default");
if (!token) {
  throw new Error("Failed to acquire an access token.");
}
const headers = {
  Authorization: "Bearer " + token.token,
  "Content-Type": "application/json",
};

const base =
  "<your-project-endpoint>/agents/my-agent/endpoint/protocols/invocations?api-version=v1";

// First call — platform creates a new session.
const firstResponse = await fetch(base, {
  method: "POST",
  headers,
  body: JSON.stringify({ input: "Hello" }),
});
let sessionId: string | undefined;
const text = await firstResponse.text();
for (const line of text.split("\n")) {
  if (line.startsWith("data:")) {
    const event = JSON.parse(line.slice(5).trim());
    if (event.type === "done") {
      sessionId = event.session_id;
    }
  }
}

// Reuse the session on a later call.
await fetch(`${base}&agent_session_id=${sessionId}`, {
  method: "POST",
  headers,
  body: JSON.stringify({ input: "Continue our previous discussion" }),
});
```

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent invoke --protocol invocations --input-file request.json
```

Create `request.json` with the JSON body your agent expects, for example `{"input": "Hello"}`. The CLI doesn't have an `--input` flag.

::: zone-end

## Isolation keys

By default, Foundry derives the caller's identity from the Microsoft Entra token.

For users authenticated by your application, send `x-ms-user-identity` on remote requests or use `--user-identity` on supported CLI commands. The calling identity needs the custom `UserIdentityImpersonation` data action. See [Delegate the end-user identity](../concepts/hosted-agent-permissions.md#delegate-the-end-user-identity).

The isolation key is a partitioning value, not an authentication or authorization mechanism. The Microsoft Entra token authenticates the caller, and the endpoint's authorization scheme determines whether the request is allowed. `AzureRbac` or its `Entra` alias applies Azure RBAC, while `AgentBlueprint` applies its token-validation rules. The isolation key only narrows which sessions that authorized caller acts on. Apply your application's own access controls at a layer above the agent endpoint when you need to decide which users can act on which keys.

How the key is set depends on the authorization scheme's `isolation_key_source.kind` configuration. This property is separate from the scheme type:

- **`Entra` source (default).** The platform derives the isolation key from the caller's Microsoft Entra token. The `x-ms-user-isolation-key` header is accepted but ignored. Each authenticated caller automatically gets their own scope.
- **`Header` source.** The platform reads the isolation key from the `x-ms-user-isolation-key` request header. Send a stable string per session owner (for example, an end-user or tenant identifier) on every session request, including invocations and file operations. Requests without the header fail. The platform doesn't validate the value, so your client is responsible for choosing the right key for each call.

For authorization requirements and configuration, see [Configure header-based isolation for hosted agents](configure-agent-endpoint-authorization.md#configure-header-based-isolation-for-hosted-agents). For information about how the platform automatically isolates each caller's sessions and how to extend that isolation to your own application's users, see [Isolate hosted agent sessions per user](isolate-sessions-per-user.md).

Keep a trusted mapping between each application user and their sessions. Reuse that user's identity and session ID for invocation, file, and log operations. The header doesn't prevent different delegated users from sharing the same explicit session ID.

See [Isolate hosted agent sessions per user](isolate-sessions-per-user.md) for the current model and [Migrate isolation keys](pass-isolation-keys.md) for the removed CLI flags.

## View and manage sessions across users

By default, each caller sees and manages only the sessions that belong to their own identity. List, get, and delete operations return or affect only that caller's sessions.

An administrator or automation that needs to work with every session on an agent - for debugging, cost analysis, or incident response - needs the **Foundry User** role on the Foundry project. This role carries the `sessions/read` and `sessions/write` data actions for cross-user access. By using that role, the same list, get, and delete operations return and act on all sessions on the agent, regardless of which identity created them.

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

Grant the Foundry User role only to identities that need cross-user session access. Regular callers keep the default, own-sessions-only scope.

## Create a session explicitly (advanced)

Create a session in advance only when you need to:

- Upload files to the sandbox (`/files`) before the agent's first turn.
- Preallocate a session you can reference from your client code before the first invocation.
- Start the session on a specific agent version with `version_indicator`. Each session starts on a single version. By default, the platform resolves the version using the agent endpoint's traffic-routing rules (`version_selector`)—for example, `@latest`. Pass `version_indicator` to override that and start the session on a concrete version (such as `"2"`). While the session's compute is running, later turns keep using that version even if you publish a newer one. After the session goes idle and its compute is deprovisioned, the next request resumes the session on the version that the endpoint resolves at that time, if that version is ready. To keep idle sessions on a version, [pin the endpoint to that concrete version](manage-hosted-agent.md#configure-agent-endpoint-routing). The value must be a concrete version identifier returned by the agent versions API; aliases like `@latest` aren't accepted here.

::: zone pivot="rest"

```bash
AGENT_NAME="my-agent"

az rest --method POST \
    --url "${BASE_URL}/agents/${AGENT_NAME}/endpoint/sessions?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --headers "x-ms-user-identity=contoso:user-123" \
    --body '{
        "version_indicator": {
            "type": "version_ref",
            "agent_version": "2"
        }
    }'
```

Omit the body (or send `{}`) to let the platform pick the version using the agent endpoint's traffic-routing rules.

::: zone-end

::: zone pivot="python"

```python
session = project.agents.create_session(
    agent_name="my-agent",
)
print(f"Session created (ID: {session.agent_session_id}, status: {session.status})")
```

To start the session on a specific agent version, pass `version_indicator`:

```python
from azure.ai.projects.models import VersionRefIndicator

session = project.agents.create_session(
    agent_name="my-agent",
    version_indicator=VersionRefIndicator(agent_version="2"),
)
print(f"Created session {session.agent_session_id} for agent version 2")
```

::: zone-end

::: zone pivot="csharp"

Pass a `VersionRefIndicator` to start the session on a specific agent version. Supply your own session ID, and then poll until the session reaches `Active`:

```csharp
var sessionId = Guid.NewGuid().ToString();

ProjectAgentSession session = agentsClient.CreateSession(
    agentName: agentName,
    versionIndicator: new VersionRefIndicator("2"),
    agentSessionId: sessionId);
Console.WriteLine($"Session created (ID: {session.AgentSessionId}, status: {session.Status})");

while (session.Status != AgentSessionStatus.Active && session.Status != AgentSessionStatus.Failed)
{
    Thread.Sleep(TimeSpan.FromSeconds(1));
    session = agentsClient.GetSession(agentName, sessionId);
}
Console.WriteLine($"Session status: {session.Status}");
```

::: zone-end

::: zone pivot="javascript"

```typescript
const session = await project.agents.createSession("my-agent");
console.log(
  `Session created (ID: ${session.agent_session_id}, status: ${session.status})`,
);
```

To start the session on a specific agent version, pass a version indicator:

```typescript
const pinnedSession = await project.agents.createSession("my-agent", {
  type: "version_ref",
  agent_version: "2",
});
console.log(
  `Created session ${pinnedSession.agent_session_id} for agent version 2`,
);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

Create a session before the first invocation:

```bash
azd ai agent sessions create --agent-name my-agent --version 2
```

The version defaults to the deployed version recorded in the azd environment. Use `--session-id` to supply a caller-chosen ID instead of an automatically generated one.

Pass the returned ID explicitly when uploading files and invoking the agent:

```bash
azd ai agent files upload my-agent ./data.csv --session-id <session-id>
azd ai agent invoke my-agent --version 2 \
  --session-id <session-id> "Analyze the uploaded data"
```

::: zone-end

## List sessions

::: zone pivot="rest"

```bash
az rest --method GET \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions?api-version=${API_VERSION}" \
    --resource "${RESOURCE}"
```

::: zone-end

::: zone pivot="python"

```python
sessions = project.agents.list_sessions(agent_name="my-agent")
for item in sessions:
    print(f"Session: {item.agent_session_id} (status: {item.status})")
```

::: zone-end

::: zone pivot="csharp"

```csharp
foreach (ProjectAgentSession item in agentsClient.GetSessions(agentName))
{
    Console.WriteLine($"Session: {item.AgentSessionId} (status: {item.Status})");
}
```

::: zone-end

::: zone pivot="javascript"

```typescript
for await (const item of project.agents.listSessions("my-agent")) {
  console.log(`Session: ${item.agent_session_id} (status: ${item.status})`);
}
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent sessions list --agent-name my-agent --limit 20
```

Use `--pagination-token <token>` with a continuation token from the previous response to retrieve the next page.

::: zone-end

## Get session details

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"

az rest --method GET \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}?api-version=${API_VERSION}" \
    --resource "${RESOURCE}"
```

::: zone-end

::: zone pivot="python"

```python
session = project.agents.get_session(
    agent_name="my-agent",
    session_id="<session-id>",
)
print(f"Session ID: {session.agent_session_id}, Status: {session.status}")
```

::: zone-end

::: zone pivot="csharp"

```csharp
ProjectAgentSession session = agentsClient.GetSession(agentName, "<session-id>");
Console.WriteLine($"Session ID: {session.AgentSessionId}, Status: {session.Status}");
Console.WriteLine($"Created: {session.CreatedAt}, Last accessed: {session.LastAccessedAt}, Expires: {session.ExpiresAt}");
```

::: zone-end

::: zone pivot="javascript"

```typescript
const session = await project.agents.getSession(
  "my-agent",
  "<session-id>",
);
console.log(`Session ID: ${session.agent_session_id}, Status: ${session.status}`);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent sessions show <session-id> --agent-name my-agent
```

::: zone-end

## Stop a session

Stopping a session terminates its running compute while preserving its persistent filesystem volume, when configured. Unlike deleting a session, the session is retained and can be resumed when its lifecycle and storage mode permit.

Stopping a session also ends its compute billing. Stop sessions when their work is done instead of waiting for the idle timeout.

Stopping a session that's already stopped succeeds without error.

In an enabled session-compute preview environment, [explicit compute `:start`](manage-hosted-agent-compute.md#start-stopped-compute) can start a customer-stopped, recoverable session runtime without submitting an invocation. Unlike session stop, start returns a conflict if compute is already running. [Exec's implicit wake-up](exec-hosted-agent-session.md#handle-inactive-compute) applies only to inactivity-stopped compute, not sessions you stop yourself.

When the agent endpoint uses the `Header` isolation source, the isolation key must match the value used when the session was created. When the endpoint uses the `Entra` isolation source, the platform scopes the stop to the calling identity.

For delegated identity, pass the same user identity used to create the session. Omit the header when operating as the signed-in caller.

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"
USER_IDENTITY="contoso:user-123"

az rest --method POST \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}:stop?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --headers "x-ms-user-identity=${USER_IDENTITY}"
```

::: zone-end

::: zone pivot="python"

```python
project.agents.stop_session(
    agent_name="my-agent",
    session_id="<session-id>",
)
```

::: zone-end

::: zone pivot="csharp"

Stop a session with the REST API. Select the **REST API** tab for the request. The `StopSession` method in `Azure.AI.Projects.Agents` 2.1.0-beta.4 fails at runtime, so avoid it until a later release fixes it.

::: zone-end

::: zone pivot="javascript"

Not yet available through the JavaScript/TypeScript SDK. Use the REST API.

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent sessions stop <session-id> --agent-name my-agent
```

The command waits until the session stops. Invoke again with `--session-id` to resume it with its files preserved.

::: zone-end

## How stopping a session affects an in-flight turn

Stopping a session is a session-management API (`:stop` on the session, not on any specific response or invocation). It isn't part of the [cancel API](cancel-hosted-agent-turn.md) contract, which is a route on the agent scoped to one turn. Stopping a session doesn't target a turn at all. It ends the container the session runs in. But because that container is what any in-flight long-running turn runs on, stopping the session still affects that turn. This section documents that side effect.

The resilient task subsystem underneath resolves an in-flight turn by using the same shutdown sequence it uses for any container teardown (a redeploy, a scale-in, and so on). There's no dedicated "session stopped" code path:

- If your handler checks for shutdown at a safe point and defers (see [Handle graceful shutdown](recover-long-running-work.md#handle-graceful-shutdown)) before the shutdown grace period elapses, the response or task stays in progress for a later lifetime to recover. It isn't marked canceled, failed, or suspended.
- If your handler doesn't reach a checkpoint in time, the framework forcibly ends the turn. From that point, the outcome matches an explicit cancel: for a multi-turn conversation, the chain moves to `suspended` and stays resumable; for a one-shot task, the record is deleted.

Resuming a stopped session's work depends on your hosting environment's session-resume behavior. A session you stop yourself isn't guaranteed to restart on its own even when its work was left in progress for recovery. Check your hosting platform's documentation for how to explicitly resume a stopped session before assuming recovery happens automatically.

## Delete a session

Deleting a session terminates the sandbox and releases its resources. If the session is running, you might incur extra compute usage while termination is in progress, and final billing records might arrive later. When the agent endpoint uses the `Header` isolation source, the isolation key must match the value used when the session was created. When the endpoint uses the `Entra` isolation source, the platform scopes the delete to the calling identity.

For delegated identity, pass the same user identity used to create the session. Omit the header when operating as the signed-in caller.

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"
USER_IDENTITY="contoso:user-123"

az rest --method DELETE \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}?api-version=${API_VERSION}" \
    --resource "${RESOURCE}" \
    --headers "x-ms-user-identity=${USER_IDENTITY}"
```

::: zone-end

::: zone pivot="python"

```python
project.agents.delete_session(
    agent_name="my-agent",
    session_id="<session-id>",
)
```

::: zone-end

::: zone pivot="csharp"

```csharp
agentsClient.DeleteSession(agentName, "<session-id>");
```

::: zone-end

::: zone pivot="javascript"

```typescript
await project.agents.deleteSession("my-agent", "<session-id>");
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent sessions delete <session-id> --agent-name my-agent
```

The command waits until cleanup completes and deletes the persistent filesystem volume.

::: zone-end

## Session file operations

Upload and download files to agent session sandboxes. Each file is scoped to a specific session. The maximum file size for upload is 50 MB.

Uploads write beneath `$HOME`. If you don't trust callers with upload access to change agent code or configuration, treat upload-writable files as untrusted data. Don't automatically load code, plugins, startup configuration, or trusted instructions from those locations. For Python and C# examples and limitations for skill and harness agents, see [Separate session uploads from trusted application files](configure-hosted-agent-env-variables.md#separate-session-uploads-from-trusted-application-files).

For Python agents, also [configure Python startup](configure-hosted-agent-env-variables.md#configure-python-startup) in the deployed agent's environment. File-transfer operations don't configure the Python interpreter.

::: zone pivot="azd"

File commands use the last invoke session unless you pass `--session-id`. Use `--agent-name` to select an agent service in a multi-agent project. For delegated customer sessions, repeat `--user-identity` on every session and file command. See [Isolate sessions for your own users](isolate-sessions-per-user.md#isolate-sessions-for-your-own-users).

::: zone-end

A container can also write files directly into the session sandbox (under `$HOME`) and have them appear through these APIs. For an example, see the [note-taking agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/responses/notetaking-agent), which persists one notes file per session.

### Upload a file

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"

az rest --method PUT \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}/files/content?api-version=${API_VERSION}&path=data.csv" \
    --resource "${RESOURCE}" \
    --body @data.csv \
    --headers "Content-Type=application/octet-stream"
```

::: zone-end

::: zone pivot="python"

```python
with open("./data.csv", "rb") as file:
    result = project.agents.upload_session_file(
        agent_name="my-agent",
        session_id="<session-id>",
        content=file.read(),
        path="data.csv",
    )
print(f"Uploaded {result.path} ({result.bytes_written} bytes)")
```

::: zone-end

::: zone pivot="csharp"

Get an `AgentSessionFiles` client for the session, and then upload a local file to a path in the sandbox:

```csharp
AgentSessionFiles files = agentsClient.GetAgentSessionFiles(agentName, "<session-id>");

SessionFileWriteResponse result = files.Upload(
    sessionStoragePath: "/mnt/agent/session/data.csv",
    localPath: "./data.csv");
Console.WriteLine("Uploaded data.csv");
```

::: zone-end

::: zone pivot="javascript"

```typescript
import { readFileSync } from "node:fs";

const result = await project.agents.uploadSessionFile(
  "my-agent",
  "<session-id>",
  "data.csv",
  readFileSync("./data.csv"),
);
console.log(`Uploaded ${result.path} (${result.bytes_written} bytes)`);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent files upload --file ./data.csv --target-path data.csv
```

::: zone-end

### List files in a session

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"

az rest --method GET \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}/files?api-version=${API_VERSION}&path=." \
    --resource "${RESOURCE}"
```

::: zone-end

::: zone pivot="python"

```python
files = project.agents.list_session_files(
    agent_name="my-agent",
    session_id="<session-id>",
    path=".",
)
for entry in files:
    print(f"{entry.name} (size: {entry.size}, directory: {entry.is_directory})")
```

::: zone-end

::: zone pivot="csharp"

```csharp
foreach (SessionDirectoryEntry entry in files.GetAll(sessionStoragePath: "/mnt/agent/session"))
{
    Console.WriteLine($"{entry.Name} (size: {entry.SizeInBytes}, directory: {entry.IsDirectory})");
}
```

::: zone-end

::: zone pivot="javascript"

```typescript
const files = project.agents.listSessionFiles(
  "my-agent",
  "<session-id>",
  { path: "." },
);
for await (const entry of files) {
  console.log(
    `${entry.name} (size: ${entry.size}, directory: ${entry.is_directory})`,
  );
}
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent files list .
```

::: zone-end

### Download a file

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"

az rest --method GET \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}/files/content?api-version=${API_VERSION}&path=data.csv" \
    --resource "${RESOURCE}" \
    --output-file output.csv
```

::: zone-end

::: zone pivot="python"

```python
content_bytes = b"".join(
    project.agents.download_session_file(
        agent_name="my-agent",
        session_id="<session-id>",
        path="data.csv",
    )
)
with open("./output.csv", "wb") as f:
    f.write(content_bytes)
```

::: zone-end

::: zone pivot="csharp"

The `Download` method writes the file to `localPath` and returns its contents:

```csharp
BinaryData content = files.Download(
    sessionStoragePath: "/mnt/agent/session/data.csv",
    localPath: "./output.csv");
Console.WriteLine($"Downloaded {content.ToArray().Length} bytes");
```

::: zone-end

::: zone pivot="javascript"

```typescript
import { writeFileSync } from "node:fs";
import { buffer } from "node:stream/consumers";

const downloadResult = await project.agents.downloadSessionFile(
  "my-agent",
  "<session-id>",
  "data.csv",
);
if (!downloadResult.readableStreamBody) {
  throw new Error("No stream body in the download response.");
}
const contentBytes = await buffer(downloadResult.readableStreamBody);
writeFileSync("./output.csv", contentBytes);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent files download --file data.csv --target-path ./output.csv
```

::: zone-end

### Delete a file

::: zone pivot="rest"

```bash
SESSION_ID="<session-id>"

az rest --method DELETE \
    --url "${BASE_URL}/agents/my-agent/endpoint/sessions/${SESSION_ID}/files?api-version=${API_VERSION}&path=data.csv" \
    --resource "${RESOURCE}"
```

::: zone-end

::: zone pivot="python"

```python
project.agents.delete_session_file(
    agent_name="my-agent",
    session_id="<session-id>",
    path="data.csv",
)
```

::: zone-end

::: zone pivot="csharp"

```csharp
files.Delete(localPath: "/mnt/agent/session/data.csv");
```

::: zone-end

::: zone pivot="javascript"

```typescript
await project.agents.deleteSessionFile(
  "my-agent",
  "<session-id>",
  "data.csv",
);
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/javascript/api/overview/azure/ai-projects-readme)

::: zone-end

::: zone pivot="azd"

```bash
azd ai agent files delete --file data.csv
```

::: zone-end

### Create directories and inspect metadata

::: zone pivot="azd"

Create a directory, including missing parents, or inspect a file or directory without downloading it:

```bash
azd ai agent files mkdir reports/monthly --session-id <session-id>
azd ai agent files stat reports/monthly --session-id <session-id>
```

To delete a directory and its contents, pass `--recursive`:

```bash
azd ai agent files delete reports/monthly \
  --recursive --session-id <session-id>
```

::: zone-end