# Debug a hosted agent - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/debug-hosted-agent

Diagnose and fix common issues when you build, run, and deploy agents with `azd ai agent` for Microsoft Foundry. Start with the diagnostic commands. Then use the symptom-based sections to troubleshoot authentication, local development, deployment, direct commands, logs, and routines.

## Prerequisites

- An initialized hosted agent project. To create one, see [Initialize an agent project](init-agent-project.md).
- The azd Foundry extensions installed. For installation steps, see [Install the azd Foundry extensions](install-cli-foundry-extensions.md).
- An authenticated Azure Developer CLI session. Run `azd auth login` if needed.
- For deployment and log issues, a deployed hosted agent. To deploy one, see [Deploy a hosted agent](deploy-hosted-agent.md).

## Gather diagnostic context

Before diving into specific errors, use these commands to gather context:

```bash
# Check extension version
azd ai agent version

# Verify Azure authentication
azd auth login

# Show current environment configuration
azd env get-values

# View agent details
azd ai agent show

# Show the resolved Foundry project endpoint and where it came from
azd ai project show

# Stream production logs
azd ai agent monitor --follow
```

For a structured health report, run `azd ai agent doctor`. For more information, see [Diagnose a project with agent doctor](agent-doctor.md).

To run a diagnostic command inside existing hosted session compute with the preview APIs, see [Run commands in hosted agent session compute](exec-hosted-agent-session.md). The HTTP and WebSocket compute APIs are separate from the `azd` diagnostic commands.

For runtime state, explicit start, and instance idle policy, see [Manage session compute](manage-hosted-agent-compute.md). To expose, inspect, or remove an application's port, see [Expose session ports](expose-hosted-agent-session-ports.md). Port management and command execution use separate preview permissions.

## Diagnose invocation latency

Use the latency debug headers to determine whether a slow hosted agent request spent time in the platform, provisioning infrastructure, waiting for the container, or processing the request in your agent. These headers are diagnostic signals, not SLA or billing metrics.

Tip

To reduce cold-start latency, see the **Optimize latency** articles: [Reduce startup latency for hosted agents](optimize-hosted-agent-latency.md) and [Enable memory snapshots for hosted agents](use-hosted-agent-memory-snapshots.md).

Enable the diagnostic on each request by setting `x-ms-debug-latency-enabled: true`. If the request doesn't include this header, the response won't include the `x-ms-debug-latency-*` headers.

1. Add the latency header to a hosted agent Responses or Invocations protocol request. This example uses the Responses protocol:

    ```bash
    ENDPOINT="https://{account}.services.ai.azure.com/api/projects/{project}"
    API_VERSION="v1"
    TOKEN=$(az account get-access-token \
      --resource https://ai.azure.com \
      --query accessToken -o tsv)
    AGENT="my-code-agent"
    
    curl --http2 -i -X POST \
      "$ENDPOINT/agents/$AGENT/endpoint/protocols/openai/responses?api-version=$API_VERSION" \
      -H "Authorization: Bearer $TOKEN" \
      -H "Content-Type: application/json" \
      -H "x-ms-debug-latency-enabled: true" \
      -d '{"model":"gpt-5.4-mini","input":"Hello, agent!","stream":false}'
    ```
2. Inspect the response headers. All latency values are integer milliseconds:

    | Header | Meaning |
    | --- | --- |
    | `x-ms-debug-latency-session-start-type` | Type of session start the request triggered: a cold start (`cold`), warm start (`warm`), or resume from idle (`resume`). |
    | `x-ms-debug-latency-platform-preprocessing-ms` | Platform time for admission, authentication, session lookup, and orchestration. It doesn't include micro-VM provisioning or container readiness delays. Available for cold, warm, and resumed session starts. |
    | `x-ms-debug-latency-infra-setup-ms` | Time to provision the micro-VM. Omitted for warm requests. |
    | `x-ms-debug-latency-container-readiness-ms` | Time from the micro-VM creation until the container reports ready. Omitted for warm requests. |
    | `x-ms-debug-latency-container-response-ms` | Time from proxy forwarding until response headers are committed. Includes request transfer, connection setup, agent handling, retries, and output-policy buffering. |
    | `x-ms-debug-latency-response-begin-ms` | Total time from service acceptance until response headers are committed. This value isn't time to the first response body byte or first server-sent event. |

    The four timing components add up to `x-ms-debug-latency-response-begin-ms`. On a cold or resumed request, if the platform can't capture every provisioning boundary, it omits the infrastructure and readiness headers and includes that time in platform preprocessing.
3. Use the session start type and largest timing component to identify the likely source of delay:

    | Result | Interpretation | What to do |
    | --- | --- | --- |
    | `x-ms-debug-latency-session-start-type` is `cold` or `resume`, and `x-ms-debug-latency-infra-setup-ms` is high | The platform spent time provisioning the micro-VM. | Compare several cold or resumed requests. If the delay persists, record the response ID, timestamp, and latency headers for a support request. |
    | `x-ms-debug-latency-session-start-type` is `cold` or `resume`, and `x-ms-debug-latency-container-readiness-ms` is high | The container took a long time to start and report ready. | Measure initialization steps in your startup logs. To reduce readiness time, see [Reduce startup latency for hosted agents](optimize-hosted-agent-latency.md) and [Enable memory snapshots for hosted agents](use-hosted-agent-memory-snapshots.md). |
    | `x-ms-debug-latency-platform-preprocessing-ms` is high for any session start type | The delay occurred in the platform before micro-VM provisioning or container readiness. | Create a support request. Include the response ID, timestamp, session start type, and latency headers. |
    | `x-ms-debug-latency-container-response-ms`, `x-ms-debug-latency-first-byte-ms`, or the trailer's `first_byte_ms` is high | The delay occurred after proxy forwarding began. | Instrument the request handler and inspect agent logs, model calls, tool calls, retries, and output buffering. |

### Reduce container readiness time

If container readiness is high, reduce startup work or reuse initialized state across sessions:

- [Reduce startup latency for hosted agents](optimize-hosted-agent-latency.md): install dependencies at build time, precompile code, and keep `/readiness` lean.
- [Enable memory snapshots for hosted agents](use-hosted-agent-memory-snapshots.md): restore initialized state for new sessions instead of repeating startup work.

### Investigate agent and model latency

If container readiness is fast but container response or first-byte time is high, focus your investigation on the request path after forwarding begins. Run `azd ai agent monitor --follow` while reproducing the request, and add tracing around model calls, tool calls, external services, retries, and response serialization. For more information, see [Monitor hosted agent logs](monitor-hosted-agent-logs.md).

For an agent that calls a large language model, measure model latency separately before changing the deployment. Compare time to first token, time between tokens, generated token count, prompt size, deployment utilization, and throttling. Then evaluate model choice, output-token limits, streaming, and workload separation. See [Improve Azure OpenAI performance](../../openai/how-to/latency.md#improve-performance).

If measurements show sustained capacity pressure for a predictable workload, evaluate a provisioned deployment and size it for the observed input tokens, output tokens, and request rate. See [Provisioned throughput](../../openai/concepts/provisioned-throughput.md).

### Inspect completion timings

On HTTP/2 or later, the service can return the best-effort `x-ms-debug-latency-final` response trailer. It repeats the response-header values and can add these fields:

| Field | Meaning |
| --- | --- |
| `first_byte_ms` | Time from service acceptance until the first response body byte or server-sent event. |
| `total_last_byte_ms` | Time from service acceptance until response forwarding completes. |

The trailer uses a versioned, semicolon-delimited format:

```http
x-ms-debug-latency-final: v=1;start=cold;platform_pre_ms=...;
  infra_ms=...;ready_ms=...;container_response_ms=...;
  response_begin_ms=...;first_byte_ms=...;total_last_byte_ms=...
```

HTTP/1.1 responses don't include this trailer. A trailer can also be absent after cancellation, client disconnection, a midstream error, or when a gateway or SDK doesn't preserve trailers. Treat the response headers as the guaranteed diagnostic contract.

### Retrieve stored latency results

The service stores captured timings with the response or invocation. A later GET request for the same response or invocation ID returns the original request's timings as response headers. The GET request doesn't require the latency header and doesn't measure the GET request itself.

The GET request can also return these completion values as ordinary headers:

| Header | Meaning |
| --- | --- |
| `x-ms-debug-latency-first-byte-ms` | Time to the first response body byte. |
| `x-ms-debug-latency-total-last-byte-ms` | Time until response forwarding completed. |

Storage is eventually consistent, so a GET request immediately after the original request might not include the headers yet. For an asynchronous response or invocation, only the platform-overhead values are available: session start type, platform preprocessing, infrastructure setup, and container readiness. Latency headers aren't emitted for failed proxy responses or WebSocket (`invocations_ws`) requests.

## Fix authentication errors

### Fix `AuthenticationError`

**Symptoms:** Agent fails to start locally or returns 401/403 when calling the AI model.

**Causes and fixes:**

- **Expired credentials** -- Run `azd auth login` to refresh your Azure session.
- **Wrong subscription** -- Verify with `azd env get-values | grep AZURE_SUBSCRIPTION_ID` and compare against the Foundry project's subscription.
- **Missing RBAC roles** -- Your identity needs Foundry User or equivalent access on the Foundry project.

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

Your identity also needs **Cognitive Services OpenAI User** to use model deployments.

### Fix `AuthorizationFailed` during provisioning

**Symptoms:**`azd up` or `azd provision` fails with a permissions error.

**Fix:** Request **Contributor** role on your Azure subscription. For CI/CD, the service principal also needs **Foundry Owner**.

### Fix `SubscriptionNotRegistered`

**Symptoms:** Provisioning fails because a required resource provider isn't registered.

**Fix:**

```bash
az provider register --namespace Microsoft.CognitiveServices
az provider register --namespace Microsoft.ContainerRegistry
```

## Fix local development issues

### Fix connection refused on port 8088

**Symptoms:**`azd ai agent invoke --local` fails to connect.

**Causes and fixes:**

- **Agent not running** -- Start it with `azd ai agent run` in a separate terminal.
- **Port conflict** -- Another process is using port 8088. Either stop it or use a custom port:

    ```bash
    azd ai agent run --port 9090
    azd ai agent invoke --local --port 9090 "Hello!"
    ```
- **Startup crash** -- Check the terminal where `azd ai agent run` is running for error output. Common causes include missing dependencies, import errors, or incorrect `startupCommand` in `azure.yaml`.

### Fix dependency installation failures

**Symptoms:**`azd ai agent run` fails during dependency installation.

**Causes and fixes:**

- **Wrong runtime version** -- Ensure Python 3.10+ or .NET 8+ is installed.
- **Missing `requirements.txt` or `.csproj`** -- The CLI auto-detects the project type from these files. Verify they exist in your agent directory.
- **Network issues** -- Package registries may be blocked by your corporate proxy. Check your `pip` or `dotnet` configuration.

### Fix `ResourceNotFound` or `DeploymentNotFound`

**Symptoms:** Agent starts but fails when trying to call the model.

**Causes and fixes:**

- **Endpoint mismatch** -- Run `azd env get-values` and verify that `FOUNDRY_PROJECT_ENDPOINT` matches the endpoint shown in the Foundry portal.
- **Model deployment name mismatch** -- The model deployment name configured in `azure.yaml` must match the deployment name in your Foundry project. Check in the portal under **Deployments**.
- **Resources not provisioned** -- If you haven't run `azd up` yet, the cloud resources won't exist. Run `azd up` first, then test locally. The local agent still calls cloud-hosted models.

## Fix deployment issues

### Fix container build failures

**Symptoms:**`azd up` fails during the Docker build phase.

**Causes and fixes:**

- **Missing Dockerfile** -- Ensure your agent directory has a `Dockerfile`. If you initialized from a template, this is auto-generated.
- **Build context errors** -- The `Dockerfile` must be in the directory specified by the service `project` path in `azure.yaml`.
- **Dependency installation in Docker** -- If pip/dotnet restore fails inside the container, check that your `requirements.txt` or `.csproj` has all dependencies pinned correctly.

### Fix `azd up` hangs or timeouts

**Symptoms:** Provisioning or deployment takes an unusually long time.

**Causes and fixes:**

- **First deployment** -- The first `azd up` provisions all Azure resources, including Foundry project, ACR, managed identity, and model deployment, and can take 5-10 minutes. Subsequent deployments are faster.
- **Remote build** -- By default, container images are built remotely on ACR. This can be slower but doesn't require Docker locally. To build locally instead, set `docker.remoteBuild: false` in your `azure.yaml` service config.
- **Region capacity** -- Some regions may have limited capacity for certain model SKUs. Try a different region if provisioning consistently fails.

### Fix an agent that deploys but doesn't respond

**Symptoms:**`azd ai agent invoke` times out or returns errors after a successful deployment.

**Causes and fixes:**

- **Health probe failing** -- Your container must respond to `GET /readiness` on port 8088 with a 200 status. Check logs with `azd ai agent monitor --follow`.
- **Protocol mismatch** -- Ensure the protocol defined in the `azure.ai.agent` service in `azure.yaml` matches what your code implements. If `azure.yaml` says `responses` but your code only handles `invocations`, or vice versa, requests fail.
- **Container crashes** -- Check system logs for restart events: `azd ai agent monitor --type system`. Common causes include unhandled exceptions and out-of-memory issues. Increase container resources in `azure.yaml` if needed.

### Fix `session_not_ready` (HTTP 424) on the first request

**Symptoms:** Invoking the agent returns HTTP 424 with the error code `session_not_ready`. If the container exits during startup, the error arrives after about a minute. The message says the session didn't become ready within the expected timeout. The agent version can still show `active`, because a version can become active even when its container exits right after it starts.

**Cause:** The platform waits for your container to return HTTP 200 from `GET /readiness` on port 8088. If the container exits during startup, listens on a different port, or doesn't return 200 from `/readiness`, the session never becomes ready and the request fails with `session_not_ready`. The error doesn't include your container's output, so the real error, such as a missing module, is only in the agent logs.

**Fixes:**

1. Read the container output for the failed session. The session ID is in the error message.

    ```bash
    azd ai agent monitor --session-id <session-id>
    azd ai agent monitor --session-id <session-id> --type system
    ```

    The first command shows stdout and stderr, where startup exceptions such as `ModuleNotFoundError` appear. The second shows container events such as starts and exits.
2. If the logs show a missing module or file, check that your `Dockerfile` copies all your code and installs all dependencies, and that the entry point imports the right module.
3. Confirm the server listens on `0.0.0.0:8088` and that `GET /readiness` returns 200. Run the container locally first. For details, see [Run a hosted agent locally](run-hosted-agent-locally.md).
4. Deploy a new version with the fix and send the request again.

## Fix direct-command failures

These errors come from the `azd ai` direct commands, such as `azd ai connection`, `azd ai toolbox`, and `azd ai routine`, when run against a Foundry project.

### Fix no resolved Foundry project endpoint

**Symptoms:** A direct command exits with `No Foundry project endpoint resolved. Run azd ai project set to set one, or pass --project-endpoint.`

**Cause:** The CLI couldn't find a Foundry project endpoint in any of the supported sources: the `--project-endpoint` flag, the active `azd` environment, the global config, or the `FOUNDRY_PROJECT_ENDPOINT` environment variable.

**Fixes:**

- Run `azd ai project set <endpoint>` to store the endpoint in your global `azd` config (`~/.azd/config.json`).
- Pass `--project-endpoint` (`-p`) on each command: `azd ai connection list -p https://my-proj.services.ai.azure.com/api/projects/my-project`.
- Set `FOUNDRY_PROJECT_ENDPOINT` in your shell environment.

For the full resolution order and when each source wins, see [Understand azd project context](cli-project-context.md).

### Fix create failures for existing resources

**Symptoms:**`azd ai connection create`, `azd ai toolbox create`, `azd ai routine create`, or `azd ai skill create` fails with an "already exists" error.

**Cause:** By design, `create` isn't upsert. The default failure mode prevents one developer from silently overwriting another's state on a shared Foundry project.

**Fixes:**

- Pick a different name and rerun.
- Pass `--force`, where the `create` command supports it, to replace the existing resource through an ARM PUT. Replacement is destructive: it overwrites the existing resource in place, and any drift from manual portal edits, metadata, or credentials is lost. The `azd ai toolbox create` command doesn't support `--force`. Delete the existing toolbox or use a new name instead.

### Fix `connection show` credential output

**Symptoms:**`azd ai connection show <name>` returns the connection's name, kind, target, and auth type, but no API key or credential value.

**Cause:** By design, credential values are never returned by default. They require the explicit `--show-credentials` flag.

**Fix:**

```bash
azd ai connection show tavily-conn --show-credentials
```

This invokes the data-plane API and requires data-plane permissions on the Foundry project, such as Foundry User or equivalent. If you have only management-plane `Reader` or `Contributor` access, the call fails with a 403. Ask your project owner for the data-plane role.

## Read agent logs

Use `azd ai agent monitor` to inspect agent behavior:

```bash
# Stream all recent logs
azd ai agent monitor --follow

# View system-level events (container starts, crashes, restarts)
azd ai agent monitor --type system

# Filter to a specific session
azd ai agent monitor --session-id <session-id>
```

Common log patterns include:

| Log message | Meaning |
| --- | --- |
| `Listening on 0.0.0.0:8088` | Agent started successfully. |
| `AuthenticationError` | Credential or RBAC issue. Check managed identity. |
| `ModelNotFound` | Model deployment name doesn't match `azure.yaml`. |
| Container restart in system events | Crash loop. Check code errors or increase resource limits. |

## Diagnose routine failures

Routines fail differently from interactive `agent invoke` calls because no caller is present to surface the error. A routine is a timer-triggered, recurring, GitHub issue-triggered, or custom-event-triggered run of an agent. Use `azd ai routine run list` to inspect what happened.

### Inspect past runs

```bash
# Recent runs of a routine: trigger time, agent input/output, status, trace link
azd ai routine run list daily-digest
```

### Filter to failures

```bash
# Failed runs only, with an OData filter
azd ai routine run list daily-digest --filter "status eq 'failed'"
```

Combine with `--top` to widen or narrow the window.

### Drill into a single run

```bash
# Full detail for the most recent runs as JSON, then look up the run you care about
azd ai routine run list daily-digest --top 5 --output json
```

The JSON output includes the input payload, the agent's response, and a deep link to the distributed trace, the same trace you would see for an interactive invocation.

### Manually retrigger a routine

If you need to reproduce a failure or test a fix, fire the routine on demand with `dispatch`:

```bash
azd ai routine dispatch daily-digest
azd ai routine dispatch triage-issues --input '{"issue":{"number":42}}'
```

`dispatch` runs asynchronously and prints a dispatch ID. Check the result with `azd ai routine run list <name>`.

### Fix a failed routine run

`azd ai routine run list` shows the run with `status: failed`. Follow the trace link to see the underlying agent error, such as model error, tool failure, or timeout. The agent-side fixes are the same as for interactive failures. See Fix authentication errors and Read agent logs.

### Fix a routine that never fires

If `azd ai routine run list` returns no runs at all, the trigger itself isn't firing:

1. Check the routine is enabled: `azd ai routine show <name>`. Look for `enabled: true`.
2. For `timer` triggers, verify `--at` is in the future and has not already fired.
3. For `recurring` triggers, verify the `--cron` expression is valid and that the `--time-zone` is what you expected.
4. For `github-issue` triggers, verify that the `--connection-id` resolves to a healthy connection and that the GitHub repository and `--issue-event` match the events the repository emits.
5. For `custom` triggers, verify the `--provider`, `--event-name`, and `--parameters` scope matches events the provider is publishing.

## Get more help

- **Debug mode** -- Add `--debug` to any `azd` command for verbose output.
- **Azure portal** -- Check the Foundry project in the Azure portal for resource health and diagnostics.
- **File a bug** -- Report issues at https://github.com/Azure/azure-dev/issues.