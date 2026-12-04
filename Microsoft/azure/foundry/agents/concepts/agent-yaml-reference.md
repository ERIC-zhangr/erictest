# agent.yaml schema reference - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-yaml-reference

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Note

This article describes the legacy parameterized `AgentManifest` schema, not the current CLI initialization format. `azd ai agent init --template` accepts a full `azure.yaml`, not an `AgentManifest` wrapper. Direct agent definitions remain supported through `azd ai agent add <service> --file <path>` and an explicit root `$ref`. See [Initialize an agent project](../how-to/init-agent-project.md) and [azure.yaml reference](azure-yaml-reference.md).

The [AgentSchema specification](https://microsoft.github.io/AgentSchema/) is an open standard for defining AI agents. When you build hosted agents, you primarily work with three top-level schema types: **AgentDefinition**, **AgentManifest**, and **ContainerAgent**. This legacy schema model for `AgentManifest`, `AgentDefinition`, `agent.manifest.yaml`, and `agent.yaml` is retained for reference and is superseded by `azure.yaml`. The schema isn't specific to one tool. The Azure Developer CLI (`azd`) and the Microsoft Foundry Toolkit for Visual Studio Code both use it.

The schema appears in two file contexts with distinct naming conventions:

- `agent.manifest.yaml` is an **AgentManifest**, a legacy parameterized template. The current `azd ai agent init` command rejects this wrapper, including through the deprecated `-m` alias.
- `agent.yaml` is a conventional filename for an **AgentDefinition**. Current CLI projects reference a direct definition explicitly or define the agent inline; initialization doesn't require this filename.

Both files describe *what* an agent is: its model, tools, protocols, environment, and resources. This is distinct from `azure.yaml`, which describes *how* to provision and deploy Azure resources. For the `azure.yaml` reference, see [azure.yaml reference for hosted agents](azure-yaml-reference.md).

## Schema types

### AgentDefinition

An AgentDefinition is a concrete specification of an agent that's ready to run. It describes a single agent instance with a specific configuration and no `{{ parameter }}` template placeholders.

Every AgentDefinition has a `kind` field that determines the agent type.

| Kind | Description |
| --- | --- |
| `prompt` | A prompt-based agent configured through instructions only. |
| `hosted` | A containerized agent deployed as a container image. |
| `workflow` | An orchestration agent that coordinates other agents. |

A generated AgentDefinition can still contain `${VAR_NAME}` references. These are `azd` environment variable placeholders, not part of the AgentSchema specification. They let a single definition file work across multiple `azd` environments by resolving values from each environment's `.azure/<env>/.env` file at deploy time.

### AgentManifest

An AgentManifest is a parameterized template for creating agents dynamically. It wraps an AgentDefinition as its `template` field and adds:

- `parameters`: values that are prompted or injected at creation time, using `{{ parameter }}` substitution syntax.
- `resources`: external dependencies such as model deployments, toolboxes, or connections.

Legacy template tooling uses an AgentManifest to instantiate similar agents with different parameter values. For current CLI templates, publish a full `azure.yaml` instead.

### ContainerAgent

A ContainerAgent is an AgentDefinition with `kind: hosted`. It extends the base definition with container-specific fields and is the `template` inside an AgentManifest when you build a hosted agent.

### When to use a manifest or a definition

| Use a manifest when | Use a definition when |
| --- | --- |
| You publish a reusable agent template for others to instantiate. | You deploy a specific, single-purpose agent. |
| You want users to configure the model, tools, or connections at init time. | All configuration values are known and fixed. |
| You maintain a legacy sample or starter template. | You maintain a direct definition referenced by an azd agent service. |

Use this comparison to understand existing legacy files, not to choose an input format for current `azd ai agent init`.

## Top-level fields

The reference below documents the manifest fields, which are a superset of the definition fields.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | Yes | Name of the agent manifest. |
| `description` | string | No | Description of the agent. |
| `metadata` | object | No | Additional metadata, such as `tags`. |
| `template` | ContainerAgent | Yes | The agent definition template. |
| `parameters` | object | No | Configurable parameters prompted during init. |
| `resources` | array | Yes | Resources required by the agent. |

## template (ContainerAgent)

The `template` field defines the hosted container agent.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | Yes | Agent name. |
| `kind` | string | Yes | Must be `hosted` for hosted agents. |
| `protocols` | array | Yes | Protocol support. |
| `environment_variables` | array | No | Environment variables for the container. |
| `resources` | object | No | Container CPU and memory resources. |
| `image` | string | No | Prebuilt container image path. |
| `dockerfilePath` | string | No | Path to the Dockerfile. |

### protocols

```yaml
protocols:
  - protocol: responses    # OpenAI Responses API
    version: 2.0.0
```

| Protocol | Description |
| --- | --- |
| `responses` | OpenAI Responses API. Includes conversation history management. |
| `invocations` | Custom payload protocol. No built-in conversation management. |

For the full protocol specification, see [Hosted agent runtime contract](hosted-agent-contract.md).

### environment\_variables

For Python agents, configure `PYTHONNOUSERSITE` as `"1"` before interpreter startup. For new deployments, use the current `azure.yaml` configuration described in [Configure Python startup](../how-to/configure-hosted-agent-env-variables.md#configure-python-startup). The legacy examples below show the equivalent setting.

```yaml
environment_variables:
  - name: FOUNDRY_MODEL_NAME
    value: ${FOUNDRY_MODEL_NAME}
  - name: PYTHONNOUSERSITE
    value: "1"
```

The `${ }` syntax references `azd` environment variables from `.azure/<env>/.env`.

Note

Don't declare `FOUNDRY_PROJECT_ENDPOINT` in `environment_variables`. The platform injects it automatically into hosted containers, and `azd ai agent run` sets it for local development. Declaring it here is redundant and risks shadowing the platform value.

## parameters

Legacy manifest tooling prompts for parameters. This parameter block isn't accepted by current `azd ai agent init`. In legacy files, `secret: true` identifies sensitive values.

```yaml
parameters:
  github_pat:
    secret: true
    description: GitHub Personal Access Token
```

## resources

The shapes below describe legacy manifest resource declarations. Current CLI projects use separate services in `azure.yaml`. Manage remote project resources with `azd ai connection`, `azd ai toolbox`, `azd ai skill`, and `azd ai routine`.

Note

The schema doesn't include a skills field. The `azd ai agent init`, `azd ai agent run`, and `azd up` commands don't auto-download skills. Manage skills as project-level resources with `azd ai skill` and wire them into your agent runtime yourself.

### Model resource

```yaml
resources:
  - kind: model
    name: chat
    id: gpt-4.1-mini
```

### Connection resource

```yaml
resources:
  - kind: connection
    name: MyConnection
    target: https://api.example.com
    category: remoteTool
    credentials:
        type: CustomKeys
        keys:
            Authorization: "Bearer {{ my_api_key }}"
```

### Toolbox resource

```yaml
resources:
  - kind: toolbox
    name: agent-tools
    description: Agent toolbox
    tools:
      - name: webSearch
        type: builtin
        capability: web-search
      - name: codeInterpreter
        type: builtin
        capability: code-interpreter
      - name: myMcp
        type: connection
        connection: "{{ MyConnection }}"
```

A toolbox version carries three kinds of entries: raw `tools` entries (built-in capabilities like `web-search` or `code-interpreter`), `connections` (project connections such as a remote-tool MCP server or a search index), and `skills` (references to existing project skills). The `tools` slot is declared up front in the manifest. Add connections and skill references incrementally with `azd ai toolbox connection add` and `azd ai toolbox skill add`.

## Complete example

```yaml
name: my-web-search-agent
description: An agent with web search and MCP tools

metadata:
  tags:
    - AI Agent Hosting

template:
  name: my-web-search-agent
  kind: hosted
  protocols:
    - protocol: responses
      version: 2.0.0
  environment_variables:
    - name: FOUNDRY_MODEL_NAME
      value: ${FOUNDRY_MODEL_NAME}
    - name: PYTHONNOUSERSITE
      value: "1"
    - name: TOOLBOX_ENDPOINT
      value: ${TOOLBOX_ENDPOINT}

parameters:
  github_pat:
    secret: true
    description: GitHub PAT for MCP connection

resources:
  - kind: model
    name: chat
    id: gpt-4.1-mini

  - kind: connection
    name: GithubMcpConnection
    target: https://api.githubcopilot.com/mcp
    category: remoteTool
    credentials:
        type: CustomKeys
        keys:
            Authorization: "Bearer {{ github_pat }}"

  - kind: toolbox
    name: agent-tools
    description: Web search and GitHub MCP tools
    tools:
      - name: webSearch
        type: builtin
        capability: web-search
      - name: github
        type: connection
        connection: "{{ GithubMcpConnection }}"
```

## Variable substitution

Legacy tooling resolves manifest parameters during template instantiation. Current CLI projects use environment-variable references for environment-specific values.

| Syntax | Resolved when | By what |
| --- | --- | --- |
| `{{ param_name }}` | Legacy manifest template instantiation | Manifest parameter values. Not a current `azd ai agent init` feature. |
| `${VAR_NAME}` | `azd deploy` or `azd ai agent run` | `azd` environment variables from `.azure/<env>/.env`. |