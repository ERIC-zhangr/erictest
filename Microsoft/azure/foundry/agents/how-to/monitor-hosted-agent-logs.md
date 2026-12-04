# Monitor hosted agent logs with the Azure Developer CLI - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/monitor-hosted-agent-logs

Stream and inspect logs from your deployed Microsoft Foundry hosted agent for troubleshooting and observability. You learn how to view console logs, stream in real time, inspect system events, filter by session, and recognize common log patterns.

## Prerequisites

- A deployed hosted agent. To deploy one, see [Deploy a hosted agent](deploy-hosted-agent.md).
- The azd Foundry extensions installed. For installation steps, see [Install the azd Foundry extensions](install-cli-foundry-extensions.md).
- An authenticated Azure Developer CLI session. Run `azd auth login` if needed.
- A session ID from an `azd ai agent invoke` response, saved by the CLI or passed explicitly with `--session-id`. To invoke an agent, see [Invoke a hosted agent with the Azure Developer CLI](invoke-hosted-agent.md).

For the separate preview REST workflow, see [Stream container logs through session compute](manage-hosted-agent-compute.md#stream-container-logs). That compute-scoped API requires Compute Read permission and the preview feature header. It streams container logs, not the output of a particular [exec command](exec-hosted-agent-session.md).

## View recent console logs

- Fetch recent console logs:

    ```bash
    azd ai agent monitor
    ```

    This command fetches recent console logs, including stdout and stderr, from the agent's last invoke session. A session ID is required. If none is saved, pass `--session-id` explicitly. The command exits after fetching the available logs. Use `--follow` to stream continuously.

## Stream logs in real time

- Stream logs continuously:

    ```bash
    azd ai agent monitor --follow
    ```

    Press **Ctrl+C** to stop. This is the most useful mode for debugging. Run it in one terminal while sending requests in another.

## View system event logs

- Show container lifecycle events instead of console output:

    ```bash
    azd ai agent monitor --type system
    ```

    Use system event logs to diagnose container crashes, restart loops, and resource issues.

## View session-specific logs

- Filter logs to a specific agent session:

    ```bash
    azd ai agent monitor --session-id <session-id>
    ```
- Combine with `--follow` for real-time streaming:

    ```bash
    azd ai agent monitor --session-id <session-id> --follow
    ```

    To find session IDs, check the output of `azd ai agent invoke`. It prints the session ID for each request.

## Control log length

- Show the last 100 lines:

    ```bash
    azd ai agent monitor --tail 100
    ```

    The range is 1-300. The default is 50.

## Monitor a specific agent

- In multi-service projects, pass the agent name:

    ```bash
    azd ai agent monitor my-agent
    ```

## Inspect delegated user logs and raw events

For a session created with a delegated user identity, repeat `--user-identity` when reading its logs:

```bash
azd ai agent monitor \
  --session-id <session-id> \
  --user-identity "contoso:customer-123" \
  --follow
```

Use `--raw` for the unformatted SSE stream, or `--utc` to display formatted timestamps in UTC rather than local time.

To monitor outside an azd project, configure the project with `azd ai project set <project-endpoint>`, then pass the deployed agent name and session ID:

```bash
azd ai agent monitor my-agent --session-id <session-id>
```

## Recognize common log patterns

| Pattern | Meaning | Action |
| --- | --- | --- |
| `Listening on 0.0.0.0:8088` | Agent started successfully. | None needed. |
| `AuthenticationError` | The agent's Entra Agent Identity can't authenticate. | Check RBAC roles. |
| `ModelNotFound` | Model deployment name mismatch. | Verify the deployment name in `azure.yaml` matches the Foundry portal. |
| `ResourceNotFound` | Foundry endpoint mismatch. | Check `FOUNDRY_PROJECT_ENDPOINT` value. |
| Container restart events in system logs | Crash loop. | Check code for unhandled exceptions; consider increasing container resource limits in `azure.yaml`. |
| `TimeoutError` | Request took too long. | Check model responsiveness; increase timeout on invoke. |

## Follow a debugging workflow

A typical debugging session looks like this:

1. Invoke the deployed agent and record the returned session ID:

    ```bash
    azd ai agent invoke "Start a debugging session"
    ```
2. Stream that session's logs in one terminal:

    ```bash
    azd ai agent monitor --session-id <session-id> --follow
    ```
3. Send another request to the same session in another terminal:

    ```bash
    azd ai agent invoke --session-id <session-id> "Test message"
    ```
4. Watch the logs for error patterns or unexpected behavior.
5. Check system events if the agent seems unresponsive:

    ```bash
    azd ai agent monitor --session-id <session-id> --type system
    ```

For a comprehensive debugging workflow, see [Debug a hosted agent](debug-hosted-agent.md).