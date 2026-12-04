# Run a hosted agent locally with the Azure Developer CLI - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/run-hosted-agent-locally

Use `azd ai agent run` to start your Microsoft Foundry hosted agent locally without deploying to Azure. Test Responses and Invocations with `azd ai agent invoke --local`, or use the Microsoft 365 Agents Playground for native Activity. You also learn how to set ports, choose an agent, override startup commands, and pass local runtime secrets.

For coding agents, the [Microsoft Foundry Skill](https://aka.ms/foundry-skill) can help configure local startup, ports, secrets, and test commands before you deploy.

## Prerequisites

- An initialized hosted agent project. To create one, see [Initialize an agent project](init-agent-project.md).
- The azd Foundry extensions installed. For installation steps, see [Install the azd Foundry extensions](install-cli-foundry-extensions.md).
- An authenticated Azure Developer CLI session. Run `azd auth login` if needed.
- Required language runtimes for your agent, such as Python 3.10+, .NET 8+, or Node.js.
- For native Activity testing, Node.js and [Microsoft 365 Agents Playground setup](https://learn.microsoft.com/en-us/microsoftteams/platform/toolkit/debug-your-agents-playground). The C# echo sample requires .NET 10.

## Start the agent

For Python agents, add `PYTHONNOUSERSITE: "1"` to the agent service's `env` map in `azure.yaml` before starting a local run. Use the same setting when you deploy. See [Configure Python startup](configure-hosted-agent-env-variables.md#configure-python-startup) for deployment environment guidance and dependency compatibility.

- Start the agent from your project directory:

    ```bash
    azd ai agent run
    ```

    This command auto-detects the project type (Python, .NET, Node.js), installs dependencies, and starts the agent server on `localhost:8088`. The startup command is read from the `startupCommand` property in `azure.yaml`.

Tip

`azd ai agent run` automatically injects environment variables from your default [azd environment](../concepts/azure-yaml-reference.md), the one you set with `azd env select` or created during `azd ai agent init`. This means variables like `FOUNDRY_PROJECT_ENDPOINT`, `AZURE_SUBSCRIPTION_ID`, and any values you set with `azd env set` are available to your agent without manual configuration.

See [Configure environment variables for a hosted agent](configure-hosted-agent-env-variables.md) for the full list.

## Start on a custom port

- Pass `--port` when the default port is unavailable:

    ```bash
    azd ai agent run --port 9090
    ```

## Choose a local client

By default, `run` opens Agent Inspector for Responses and Invocations agents. To run without opening a client, pass `--no-client`. For multiple local agents, assign a separate UI port with `--inspector-port`:

```bash
azd ai agent run --port 9090 --inspector-port 9091
```

Activity-protocol agents open the Microsoft 365 Agents Playground instead. Use `--channel` to select its channel, or `--no-client` to skip it.

### Test native Activity

Review the sample-specific local setup in the [Python echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/activity/echo#local-debug-in-vs-code) or [C# echo sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/bring-your-own/activity/echo#option-2-local-development--vs-code).

Choose one launch method: the sample's VS Code F5 workflow or `azd ai agent run`. Don't run both at the same time. If you already started the agent with F5, skip the first step below and use the running agent. To switch to `azd`, stop the debug session first.

1. From the directory containing `azure.yaml`, start the agent:

    ```bash
    azd ai agent run
    ```

    The agent starts on port 8088 by default, and the runner opens the Microsoft 365 Agents Playground.
2. Check that `GET http://localhost:8088/readiness` returns HTTP `200`.
3. In the Playground, use `http://localhost:8088/activity/messages` as the agent endpoint and send `hello`. If you selected a custom port, replace `8088` with that port.
4. For an echo sample, confirm that the reply echoes `hello` back to you.
5. Test any additional interactions your agent handles, such as card actions or conversation events, and check the corresponding replies.

To launch the Playground manually, use `--no-client` in the first step, then run this command in another terminal:

```bash
npx @microsoft/m365agentsplayground --app-endpoint http://localhost:8088/activity/messages --channel-id emulator
```

Before release, also test the deployed agent in each channel and chat type you plan to support, such as personal or group chats. Local Playground testing doesn't replace that check.

## Start a specific agent

- If your project defines multiple agents, specify which one to run:

    ```bash
    azd ai agent run my-agent
    ```

## Override the startup command

- Pass `--start-command` to override the command in `azure.yaml`:

    ```bash
    azd ai agent run --start-command "python app.py"
    ```

    This command overrides the `startupCommand` defined in your `azure.yaml` service configuration. The `startupCommand` is the default command used both for local development (`azd ai agent run`) and for container startup when deployed. For more information, see [azure.yaml service configuration](../concepts/azure-yaml-reference.md).

## Pass environment variables and secrets

A local run reads the `env` map declared in the `azure.ai.agent` service in `azure.yaml` and resolves any `${VAR}` placeholders from the active `azd` environment. To provide a value, such as an API key, set it as an `azd` environment variable and reference it in `azure.yaml`.

1. Set the value in the active `azd` environment:

    ```bash
    azd env set OPENAI_KEY <value>
    ```

    `azd` stores environment values in `.azure/<env>/.env`. The `.azure` directory is gitignored by default, so these values stay out of source control.
2. Reference the variable in the `azure.ai.agent` service in `azure.yaml` so the local run injects it:

    ```yaml
    services:
      my-agent:
        host: azure.ai.agent
        env:
          OPENAI_KEY: ${OPENAI_KEY}
    ```

For secrets that shouldn't live in a local `.env` file at all, store them in a Foundry project connection and reference them with a `${{connections.<name>.credentials.<field>}}` placeholder in the `env` map. The platform resolves the placeholder at runtime. For more information, see [Configure environment variables for a hosted agent](configure-hosted-agent-env-variables.md).

## Test with invoke

The examples in this section test Responses and Invocations, not Activity channel delivery. Use the Activity-compatible client for native Activity.

- Open a separate terminal and send a message to your running agent:

    ```bash
    azd ai agent invoke --local "Hello, what can you do?"
    ```

    The `--local` flag routes the request to `localhost:8088` instead of the deployed endpoint.

### Test protocols with invoke

The protocol your agent uses is defined in the `protocols` field of the `azure.ai.agent` service in `azure.yaml`. If your agent implements the `responses` protocol, `invoke` sends a standard Responses API request. If your agent uses the `invocations` protocol, the payload is whatever your agent code expects. Use `--input-file` (`-f`) to send a custom JSON body:

```bash
azd ai agent invoke --local -f request.json
```

For `invocations` agents, refer to the sample's README or inspect the handler or entry point to understand the expected payload structure.

If the agent definition doesn't identify exactly one invocable protocol, pass `-p` (`--protocol`) with `responses` or `invocations`. Local A2A invocation isn't supported:

```bash
azd ai agent invoke --local --protocol invocations -f request.json
```

## Test with curl

- Test directly with `curl`:

    ```bash
    curl -X POST http://localhost:8088/responses \
       -H "Content-Type: application/json" \
       -d '{"input": "Hello, what can you do?"}'
    ```

## Troubleshoot local development

| Issue | Solution |
| --- | --- |
| `AuthenticationError` | Run `azd auth login` to refresh credentials. |
| `ResourceNotFound` | Verify endpoint URLs match Foundry portal values. |
| `DeploymentNotFound` | Check the deployment name in your `azure.yaml`. |
| Connection refused on port 8088 | Ensure no other process is using the port. |
| Dependencies fail to install | Ensure Python 3.10+ or .NET 8+ is installed. |