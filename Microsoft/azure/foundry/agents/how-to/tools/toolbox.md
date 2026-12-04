# Create and manage a toolbox in Microsoft Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox

Warning

When you connect to non-Foundry tools, you might incur costs and data might be sent outside Foundry's compliance boundary and processed according to the applicable terms and data handling policies. See the tool's documentation to learn how to manage access to the tool.

This article shows you how to create a toolbox, add and configure tools, verify that they load, integrate the toolbox into a hosted agent, and manage toolbox versions. For a conceptual introduction to toolboxes, see [What is Toolbox in Foundry?](../../concepts/toolbox-overview.md). For tool configuration syntax and authentication options for each tool type, see Configure tools.

## Prerequisites

- An active [Microsoft Foundry project](../../../how-to/create-projects.md).
- **RBAC**: Grant the **Foundry User** role on the Foundry project to each identity that applies to your scenario:

    - **Developer** (always required) — the identity that creates, updates, and manages toolbox versions.
    - **Agent identity** (required if using a prompt agent) — the agent's managed identity that calls tools at runtime.
    - **End user** (required only for OAuth flows) — any user whose identity is proxied through OAuth or UserEntraToken connections (for example, OAuth-based MCP or user Entra token (managed user identity passthrough) flows).

    If an agent in another project or Foundry resource calls this toolbox through a `UserEntraToken` connection, the calling user's identity reaches the toolbox. Assign each end user the role on the project that hosts the toolbox, or on its parent Foundry resource. Without it, the agent's response fails with `tool_user_error`.

    For assignment procedures, see [Assign Azure roles using the Azure CLI](https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-cli), and use the agent identity's object ID as the assignee. For the identity and authorization model, see [Assign permissions to the agent identity](../../concepts/agent-identity.md#assign-permissions-to-the-agent-identity).

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- Your Foundry project needs to be at one of the supported [regions](../../concepts/limits-quotas-regions.md#supported-regions). Individual tool types within a toolbox are further limited by region and model – not all tool types are available in every region or with every model. See Region and model compatibility.
- [Visual Studio Code (VS Code)](https://code.visualstudio.com/).
- Install the [Microsoft Foundry Toolkit for Visual Studio Code extension](https://aka.ms/foundrytk) from the Visual Studio Code Marketplace.
- **Python SDK**: `pip install azure-ai-projects`
- **.NET SDK**: Install the coherent preview package set and Azure Identity:

    ```bash
    dotnet add package Azure.AI.Projects --version 2.1.0-beta.4
    dotnet add package Azure.AI.Projects.Agents --version 2.1.0-beta.4
    dotnet add package Azure.AI.Extensions.OpenAI --version 2.1.0-beta.4
    dotnet add package Azure.Identity
    ```
- **JavaScript SDK**: `npm install @azure/ai-projects @azure/identity`
- **Azure Developer CLI**: [Install the Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd) (`azd` 1.27.1 or later) and the unified Foundry CLI extension bundle:

    ```bash
    # Install the unified bundle (provides azd ai agent, connection, inspector,
    # project, routine, skill, and toolbox).
    azd ext install microsoft.foundry
    ```

Important

- A toolbox supports at most **one tool without a `name` field** (Web Search, Foundry IQ (Azure AI Search), Code Interpreter, File Search). To include more than one instance of the same tool type, set a unique `name` on each instance to differentiate them. Including two instances of the same type without a `name` returns an `invalid_payload` error. For details, see Multiple tool types.
- Add a `description` to every tool in your toolbox to help the model select the right tool for each request.
- Carefully review each tool's documentation to learn more about individual tool setup, limitations, and warnings.

If you're using GitHub Copilot for Azure to scaffold a hosted agent that consumes the toolbox, the following skill references describe the same endpoint contract (env var, headers, MCP protocol, citation patterns, and troubleshooting) that the agent must implement:

- [Toolbox reference](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/microsoft-foundry/foundry-agent/toolbox/toolbox.md) for guidance on endpoint format, MCP protocol, OAuth consent handling, citation patterns, and troubleshooting.
- [Use toolbox in a hosted agent](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/microsoft-foundry/foundry-agent/create/references/use-toolbox-in-hosted-agent.md) to find guidance on endpoint resolution, env-var contract, payload shape, code integration patterns, and tracing.

**Quick path**

1. **Create:**Create a toolbox version with one or more tools. Keep each snippet focused on one task and within 30 lines; use the linked maintained samples for complete applications.
2. **Publish or select a version:** The first version becomes the default automatically. For later versions, test and promote a version when you're ready to make it the default.
3. **Attach and consume:** Copy the toolbox consumer endpoint, and then integrate it into your agent.
4. **Verify:** Use the version-specific endpoint to list the available tools, and then run one agent request that calls an expected tool.

## Feature support

SDKs and tooling support toolbox management operations, as shown in the following table.

| Operation | Python SDK | REST API | .NET SDK | JavaScript SDK | Azure Developer CLI | Foundry Toolkit |
| --- | --- | --- | --- | --- | --- | --- |
| Toolbox update, list, get, and delete | ✔️ | ✔️ | ✔️ | ✔️ | N/A | ✔️ |
| Toolbox version create | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Toolbox version list, get, and delete | ✔️ | ✔️ | ✔️ | ✔️ | N/A | No. UI shows the latest version only. |
| Guardrail (RAI policy) | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |

You can also manage toolboxes conversationally with Foundry MCP Server. See Manage toolboxes with Foundry MCP Server.

You can add the following tools to a toolbox. This table shows SDK and tooling support for each tool and whether the tool can also be attached directly to an agent (outside a toolbox). For how each tool's traffic flows when your project uses network isolation, see [Network isolation for a toolbox](toolbox-network-isolation.md).

| Tool | In a toolbox | Direct tool integration | Python SDK | REST API | .NET SDK | JavaScript SDK | Azure Developer CLI | Foundry Toolkit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Model Context Protocol (MCP)](model-context-protocol.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Web search](web-search.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Foundry IQ](ai-search.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Code interpreter](code-interpreter.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [File search](file-search.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [OpenAPI](openapi.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | No |
| [Agent-to-agent (A2A)](agent-to-agent.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | No |
| [Browser automation](browser-automation.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | No |
| [Fabric IQ](fabric-iq.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Work IQ](work-iq.md) | ✅ Yes | ✅ Yes | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Tool search](tool-search.md) | ✅ Yes | ❌ No | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Skills](skills.md) | ✅ Yes | Yes, for prompt agents that use the [Microsoft Copilot harness](../use-tools-skills-copilot-harness.md#add-a-skill) | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | No |

Tool availability also depends on your project's region and model. Before you deploy a toolbox, verify that your target region supports the tool types you plan to use. See [Tool support by region and model](../../concepts/limits-quotas-regions.md#tool-support-by-region-and-model).

## Create a toolbox version

Create a toolbox version based on the tools you need.

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import MCPToolboxTool, ToolSearchToolboxTool, WebSearchToolboxTool

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"
project = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

# Create toolbox version with web search and MCP tools
toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    description="Toolbox with web search and an MCP server",
    tools=[
        WebSearchToolboxTool(),
        MCPToolboxTool(
            server_label="myserver",
            server_url="https://your-mcp-server.example.com",
            require_approval="never",
            project_connection_id="my-key-auth-connection",
        ),
        ToolSearchToolboxTool(),
    ],
)
print(f"Created toolbox: {toolbox_version.name}, version: {toolbox_version.version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
using Azure.Identity;
using Azure.AI.Projects;

// Create Foundry project client
var projectEndpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>";
AIProjectClient projectClient = new(new Uri(projectEndpoint), new DefaultAzureCredential());
AgentToolboxes toolboxClient = projectClient.AgentAdministrationClient.GetAgentToolboxes();

WebSearchToolboxTool webTool = new();
MCPToolboxTool mcpTool = new(serverLabel: "myserver")
{
  ServerUri = new Uri("https://your-mcp-server.example.com"),
  ToolCallApprovalPolicy = new McpToolCallApprovalPolicy(
    GlobalMcpToolCallApprovalPolicy.NeverRequireApproval),
};

ToolSearchToolboxTool searchTool = new() { Name = "ToolBoxSearch" };

ToolboxVersion toolboxVersion = await toolboxClient.CreateVersionAsync(
  name: "my-toolbox",
    tools: [webTool, mcpTool, searchTool],
    description: "Toolbox with web search, MCP, and tool search"
);
Console.WriteLine($"Created toolbox: {toolboxVersion.Name}, version: {toolboxVersion.Version}");
```

::: zone-end

::: zone pivot="rest-api"

```http
POST {project_endpoint}/toolboxes/my-toolbox/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{
  "description": "Toolbox with web search, MCP, and tool search",
  "tools": [
    {
      "type": "web_search",
      "description": "Search the web for current information"
    },
    {
      "type": "mcp",
      "server_label": "myserver",
      "server_url": "https://your-mcp-server.example.com",
      "require_approval": "never",
      "project_connection_id": "my-key-auth-connection"
    },
    {
      "type": "toolbox_search"
    }
  ]
}
```

Note

Use token scope `https://ai.azure.com/.default` when getting the bearer token.

::: zone-end

::: zone pivot="javascript"

```javascript
import { DefaultAzureCredential } from "@azure/identity";
import { AIProjectClient } from "@azure/ai-projects";

// Create Foundry project client
const projectEndpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>";

const project = new AIProjectClient(projectEndpoint, new DefaultAzureCredential());

const toolboxVersion = await project.toolboxes.createVersion(
  "my-toolbox",
  [
    {
      type: "web_search",
      description: "Search the web for current information",
    },
    {
      type: "mcp",
      server_label: "myserver",
      server_url: "https://your-mcp-server.example.com",
      require_approval: "never",
      project_connection_id: "my-key-auth-connection",
    },
    { type: "toolbox_search" },
  ],
  {
    description: "Toolbox with web search, MCP, and tool search",
  },
);
console.log(`Created toolbox: ${toolboxVersion.name}, version: ${toolboxVersion.version}`);
```

::: zone-end

::: zone pivot="vscode"

Use the Microsoft Foundry Toolkit for Visual Studio Code extension to create and publish a toolbox from the **Tools** view.

1. Select **Foundry Toolkit** in the Activity Bar.
2. Under **My Resources**, expand **Your project name** &gt; **Tools**.
3. Select the **+ Add Toolbox** icon.
4. On the **Build a Custom Toolbox** tab, enter the toolbox name and description, and add the tools you want.
5. To enable intent-based tool routing, select **Tool search**.
6. Select **Publish**.

Publishing a new toolbox creates its first version. That version becomes the default version automatically.

[![Screenshot of Foundry Toolkit showing the toolbox name, description, tools, and Publish action.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/toolbox/toolbox-vscode-create.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/toolbox/toolbox-vscode-create.png#lightbox)

::: zone-end

::: zone pivot="azd"

With the unified `microsoft.foundry` extension bundle (see Prerequisites), create a toolbox in two steps:

1. Use `azd ai connection create` to register each project connection that the toolbox references (one call per credential record).
2. Use `azd ai toolbox create --from-file <toolbox.yaml>` to create the toolbox. The YAML references connections by name and never embeds credentials.

The pattern is the same for every connection kind and auth type:

1. Set the active project once per shell:

    ```bash
    azd ai project set $PROJECT_ENDPOINT
    ```
2. Create a connection with `azd ai connection create`. The flags differ per auth type, but the command shape is always:

    ```bash
    azd ai connection create <name> \
      --kind <remote-tool|remote-a2a|cognitive-search|GroundingWithCustomSearch> \
      --target <endpoint-url> \
      --auth-type <none|custom-keys|api-key|oauth2|user-entra-token|project-managed-identity|agentic-identity> \
      [--custom-key "Header=Value" | --key <key> | --client-id ... --client-secret ... --authorization-url ... --token-url ... | --audience <aad-resource-uri>]
    ```

    Use `azd ai connection list` and `azd ai connection show <name>` to inspect connections, and `azd ai connection delete <name> --force` to remove them.
3. Author a toolbox YAML that references one or more existing connections by name. The YAML never embeds credentials:

    ```yaml
    # my-toolbox.yaml
    description: <human-readable description>
    connections:
      - name: <project-connection-name>   # must already exist in the project
    # Optional: add connectionless built-in tools and policies.
    tools:
      - type: web_search
        name: web
      - type: code_interpreter
        container: { type: auto }
        name: code
      # Tool search is connectionless.
      - type: toolbox_search
      # For Azure AI Search, set the index in the tool entry:
      # - type: azure_ai_search
      #   name: search
      #   azure_ai_search:
      #     indexes:
      #       - project_connection_id: <azure-ai-search-connection-name>
      #         index_name: <search-index-name>
      # For Bing Custom Search, set the instance in the tool entry:
      # - type: web_search
      #   name: bing
      #   custom_search_configuration:
      #     project_connection_id: <bing-connection-name>
      #     instance_name: <bing-instance-name>
    # Optional: attach existing project skills as MCP resources.
    skills:
      - name: <skill-name>          # uses the skill's default version
      - name: <other-skill>
        version: "2"               # pin to a specific skill version (string)
    policies:
      raiConfig:
        raiPolicyName: <policy-name>    # must already exist on the project
    ```

    At least one of `connections`, `skills`, or `tools` must be non-empty. Skill references must point to skills that already exist in the same Foundry project; see [Use skills in Foundry](skills.md) to create them with `azd ai skill create`. For end-to-end Tool Search setup details, see [Use tool search](tool-search.md).
4. Create the toolbox from that file:

    ```bash
    azd ai toolbox create <toolbox-name> --from-file ./my-toolbox.yaml
    ```

    The first version becomes the default automatically. Use `azd ai toolbox list`, `azd ai toolbox show <name>`, `azd ai toolbox versions list <name>`, and `azd ai toolbox delete <name> --force` to manage toolboxes.

To build a local toolbox definition incrementally, use `azd ai toolbox add connection <connection-name>` and `azd ai toolbox add skill <skill-name>@<version>`. These commands edit `toolbox.yaml` by default; use `--file` to select another file. They don't change Foundry resources.

For repeatable deployment, declare the definition inline in an `azure.ai.toolbox` service in `azure.yaml` and run `azd deploy <service>`. Toolbox services don't load `toolbox.yaml` automatically or support a root `$ref`.

**Example: MCP server with key-based auth**

```bash
# 1. Create the connection
azd ai connection create my-gh-conn \
  --kind remote-tool \
  --target https://api.githubcopilot.com/mcp/ \
  --auth-type custom-keys \
  --custom-key "Authorization=Bearer $GITHUB_PAT"

# 2. Create the toolbox
azd ai toolbox create my-toolbox \
  --from-file ./my-toolbox.yaml \
  --no-prompt
```

```yaml
# my-toolbox.yaml
description: GitHub MCP toolbox
connections:
  - name: my-gh-conn
```

::: zone-end

## Get the toolbox MCP endpoint

Two endpoint patterns exist depending on your role:

| Role | Endpoint | When to use |
| --- | --- | --- |
| **Toolbox developer** | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test or validate a specific version before promoting it to default. |
| **Toolbox consumer** | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Connect agents to the toolbox. Always serves the `default_version`. The first version you create is automatically set as the default. |

Replace the placeholders with your own values:

- `{project_endpoint}` is your Foundry project endpoint, in the form `https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>`. Copy it from the **Overview** page of your project in the [Foundry portal](https://ai.azure.com), or from the **Endpoint URL** column in the **Toolboxes** view of the Microsoft Foundry Toolkit for Visual Studio Code.
- `{toolbox_name}` and `{version}` are the toolbox name and version you created in Create a toolbox version.

Tip

Connect agents to the **toolbox consumer** endpoint. It always serves the `default_version`, so you can promote new versions without changing agent code or redeploying. Reserve the **toolbox developer** (version-specific) endpoint for testing a version before you promote it.

Note

The first version of a new toolbox is automatically promoted to `default_version` (v1). If you need to change the default later, see Promote a version to default.

::: zone pivot="vscode"

In the Microsoft Foundry Toolkit for Visual Studio Code extension, copy the toolbox consumer endpoint from the **Toolboxes** view.

1. Select **Foundry Toolkit** in the Activity Bar.
2. Under **My Resources**, expand **Your project name** &gt; **Tools**.
3. On the **Toolboxes** tab, locate your toolbox.
4. In the **Endpoint URL** column, copy the endpoint.

The **Endpoint URL** value is the toolbox consumer endpoint. To construct a version-specific endpoint, use the developer pattern shown in the previous table.

::: zone-end

## Verify tool availability

Before running the full agent, confirm that the toolbox loads the expected tools by using an MCP client SDK against the endpoint. Use the **version-specific endpoint** to validate a version before promoting it to default.

::: zone pivot="python"

Install the MCP client SDK:

```bash
pip install mcp
```

### Connect to the toolbox and list tools

```python
import asyncio
from azure.identity import DefaultAzureCredential
from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession

url = "https://<account>.services.ai.azure.com/api/projects/<proj>/toolboxes/<name>/versions/<version>/mcp?api-version=v1"

token = DefaultAzureCredential().get_token("https://ai.azure.com/.default").token
headers = {
    "Authorization": f"Bearer {token}",
}

async def verify_toolbox():
    async with streamablehttp_client(url, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # List available tools
            tools_result = await session.list_tools()
            print(f"Tools found: {len(tools_result.tools)}")
            for tool in tools_result.tools:
                print(f"  - {tool.name}: {(tool.description or '')[:80]}")

            # Call a tool (replace with actual tool name and arguments)
            result = await session.call_tool("<tool_name>", arguments={})
            print(result)

asyncio.run(verify_toolbox())
```

::: zone-end

::: zone pivot="dotnet"

Note

Use the REST API tab to verify tool availability from .NET, or use the Python MCP client SDK.

::: zone-end

::: zone pivot="rest-api"

Use the version-specific endpoint (`/versions/{version}/mcp`) to validate a version before promoting it.

**1. Initialize the MCP session**:

```http
POST {project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"test","version":"1.0"}}}
```

**2. Send the initialized notification**:

```http
POST {project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{"jsonrpc":"2.0","method":"notifications/initialized"}
```

**3. List available tools**:

```http
POST {project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
```

**4. Call a tool**:

```http
POST {project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"<TOOL_NAME>","arguments":{}}}
```

::: zone-end

::: zone pivot="javascript"

Install the MCP client SDK:

```bash
npm install @modelcontextprotocol/sdk
```

### Connect to the toolbox and list tools

```javascript
import { DefaultAzureCredential } from "@azure/identity";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";

const url = "https://<account>.services.ai.azure.com/api/projects/<proj>/toolboxes/<name>/versions/<version>/mcp?api-version=v1";

const credential = new DefaultAzureCredential();
const token = await credential.getToken("https://ai.azure.com/.default");

const transport = new StreamableHTTPClientTransport(
  new URL(url),
  {
    requestInit: {
      headers: {
        Authorization: `Bearer ${token.token}`,
      },
    },
  },
);

const client = new Client({ name: "test", version: "1.0" });
await client.connect(transport);

// List available tools
const toolsResult = await client.listTools();
console.log(`Tools found: ${toolsResult.tools.length}`);
for (const tool of toolsResult.tools) {
  console.log(`  - ${tool.name}: ${(tool.description || "").slice(0, 80)}`);
}

// Call a tool (replace with actual tool name and arguments)
const result = await client.callTool({ name: "<tool_name>", arguments: {} });
console.log(result);

await client.close();
```

::: zone-end

::: zone pivot="vscode"

Use the toolbox MCP endpoint with a scaffolded hosted agent sample to validate toolbox loading in VS Code.

1. In **Foundry Toolkit**, under **My Resources** &gt; **Your project name** &gt; **Tools**, locate the toolbox you want to test.
2. Select **Scaffold code template**.
3. Choose a project folder when prompted.
4. Follow the generated `README.md` to install dependencies, configure environment variables, and run the sample locally.
5. For Python samples, add `PYTHONNOUSERSITE: "1"` to the agent service's `env` map in `azure.yaml`, or set `ENV PYTHONNOUSERSITE=1` in the Python Dockerfile. See [Configure Python startup](../configure-hosted-agent-env-variables.md#configure-python-startup) for dependency compatibility.
6. Use **Agent Inspector** or run `python main.py` to confirm the toolbox tools load and respond.

For version-specific validation before you promote a new toolbox version, use the Python or REST API tab in this step.

::: zone-end

::: zone pivot="azd"

Note

Use the REST API tab to verify tool availability, or use the Python MCP client SDK.

::: zone-end

**Check - initialize**: Confirm that initialization succeeds without an HTTP or JSON-RPC error. A successful initialization doesn't confirm that downstream tools are available. If you skip initialization, subsequent calls fail.

**Check — `tools/list`**:

- Confirm that the request succeeds before interpreting the tool list. An HTTP denial, JSON-RPC error, or timeout isn't a successful empty listing.
- For a toolbox that contains tools, confirm that the expected tool names are present. If they're missing, see Troubleshoot. For a skills-only toolbox, validate skill discovery and resource reads instead of requiring a nonempty tool list.
- Each tool has `name`, `description`, and `inputSchema`. For tool naming conventions, see the [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/server/tools).
- `inputSchema` has a `properties` field (some MCP servers omit this field, which breaks OpenAI).
- Tool names are namespaced by tool type:

    | Tool type | Tool name format | Example |
    | --- | --- | --- |
    | MCP | `{server_label}.{tool_name}` | `myserver.some_tool` |
    | OpenAPI | `{openapi_name}.{operationId}` | `weatherapi.getForecast` |
    | A2A | The tool's `name` (agent name), or the connection name if `name` is omitted | `myagent` |
    | All other tool types | The `name` field value or the default tool name | `web_search` |
- MCP tools include a `_meta.tool_configuration` block containing runtime settings such as `require_approval`. See [Enforce tool approval](use-toolbox-hosted-agent.md#enforce-tool-approval).
- Note the exact parameter names for the call step (for example `query` vs `queries`).

**Check - `tools/call`**:

- No top-level `error` field. If present, inspect `error.code`. For standard MCP error codes, see the [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/server/tools#error-handling):
    - `-32006` → OAuth consent required (extract URL from `error.message`).
    - Other codes → server-side failure.
- `result.content[]` contains entries with `"type": "text"` - this is the tool output.
- For AI Search, check `result.structuredContent.documents[]` for chunk metadata (`title`, `url`, `id`, `score`).
- For File Search, check `result.content[].resource._meta` for chunk metadata (`title`, `file_id`, `document_chunk_id`, `score`).
- For Web Search, check `result.content[].resource._meta.annotations[]` for URL citations (`type`, `url`, `title`, `start_index`, `end_index`).
- For Fabric IQ, check `result.structuredContent.documents[]` for citation chunks. Each document includes `title` and `url` fields pointing back to the Fabric item (Ontology, data agent, or Power BI semantic model) used to ground the response.
- Watch for `"ServerError"` in text content - the tool executed but hit an internal error.

Tool-specific `tools/call` argument examples:

| Tool type | Arguments |
| --- | --- |
| AI Search | `{"query": "search text"}` |
| File Search | `{"queries": ["search text"]}` — or `{"queries": ["search text"], "vector_store_ids": ["<VECTOR_STORE_ID>"]}` when vector store is passed dynamically |
| Code Interpreter | `{"code": "print(2 ** 100)"}` |
| Web Search | `{"search_query": "weather in seattle"}` |
| A2A | `{"message": {"parts": [{"kind": "text", "text": "Hello"}]}}` |
| Fabric IQ | Varies by exposed tool — typically `{"query": "..."}` for query tools |
| Work IQ | `{"message": {"parts": [{"type": "text", "text": "Hello"}]}}` |
| MCP | `{"query": "what is agent service"}` |

### Diagnose discovery failures

If initialization or `tools/list` fails, the request doesn't reach tool execution. Use the same toolbox endpoint, version, and caller context as the failing agent when possible. Record any differences in a comparison test.

1. Record the failing MCP method, HTTP status, JSON-RPC error, UTC timestamp, and available request or correlation IDs. Include the project, toolbox version, connection authentication type, caller identity, and network-isolation configuration. Don't include tokens, keys, or other credential values.
2. Check agent-to-toolbox access separately from the downstream tool's connection authentication. See [Toolbox authentication](tool-authentication.md). A successful connection creation or initialization doesn't verify that the remote tools can load.
3. For intermittent failures, capture a successful attempt and a failed attempt against the same version. Record the time spent in initialization and `tools/list`, and whether each attempt follows an idle period. Changing a tool-execution timeout doesn't establish a fix for a discovery timeout.
4. Where permitted, compare with a direct request to the remote MCP or A2A endpoint using its supported authentication. Success on that path doesn't verify the agent-to-toolbox path. Keep required authentication and network isolation in place.
5. If the failure persists, provide these details to Microsoft support. After a configuration or service correction, repeat the failing operation through the original agent, then verify an approved tool call.

## Integrate the toolbox into your agent

For user delegation with MCP and other tools, connect those tools through a Foundry toolbox. OpenAPI tools don't support OAuth identity passthrough (`oauth2`), even in a toolbox. See [OpenAPI tool limitations](openapi.md#understand-limitations). Use the Toolbox integration for your agent framework, such as Microsoft Agent Framework or LangGraph. For other runtimes, use a compatible MCP client that forwards the hosted-agent call context. See [Use a toolbox with a hosted agent](use-toolbox-hosted-agent.md).

::: zone pivot="python"

### LangGraph

**Hosted integration fragment requirements:** Install `langchain-azure-ai[hosting]>=1.3.0`, `langchain-mcp-adapters`, and `httpx`. The fragment uses `AzureAIProjectToolbox`; use the [maintained LangGraph sample](https://aka.ms/foundry-toolbox-langgraph) for the complete agent, package set, and deployment files.

**`.env` file**:

```
FOUNDRY_PROJECT_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>
TOOLBOX_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/versions/<version>/mcp?api-version=v1
TOOLBOX_NAME=agent-tools
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o
```

**`main.py`** (key pattern):

```python
from langchain_azure_ai.tools import AzureAIProjectToolbox

toolbox = AzureAIProjectToolbox(toolbox_name=TOOLBOX_NAME)
tools = await toolbox.get_tools()
```

Important

For hosted agents that use per-user delegation, install `langchain-azure-ai[hosting]>=1.3.0`, `langchain-mcp-adapters`, and `httpx`.

### Microsoft Agent Framework

Install `agent-framework-foundry` in addition to the prerequisite Azure Identity package. For the complete implementation, see the [maintained Agent Framework sample](https://github.com/microsoft/agent-framework/tree/main/python/samples/04-hosting/foundry-hosted-agents/responses/foundry_toolbox).

Use `FoundryToolbox` from the Agent Framework SDK to connect to the toolbox endpoint. The class handles toolbox authentication and forwards the hosted-agent call context.

**`.env` file**:

```
FOUNDRY_PROJECT_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>
TOOLBOX_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/versions/<version>/mcp?api-version=v1
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o
```

**`main.py`** (key pattern):

```python
from agent_framework.foundry import FoundryToolbox
from azure.identity import DefaultAzureCredential

credential = DefaultAzureCredential()

# Toolbox MCP endpoint (platform-injected at runtime via TOOLBOX_ENDPOINT)
TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/versions/<version>/mcp?api-version=v1"

toolbox = FoundryToolbox(
    credential,
    url=TOOLBOX_ENDPOINT,
)

agent = chat_client.as_agent(
    name="my-toolbox-agent",
    instructions="You are a helpful assistant with access to Foundry toolbox tools.",
    tools=[toolbox],
)
```

To host this agent, use the [Microsoft Agent Framework hosting integration](../../../how-to/develop/framework-hosted-agents.md).

### Copilot SDK

**Hosted integration fragment requirements:** Install the GitHub Copilot SDK for your runtime. The outline depends on application-owned `McpBridge` and `_get_toolbox_token` helpers that aren't implemented here. Follow the existing [toolbox endpoint and authentication contract](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/microsoft-foundry/foundry-agent/toolbox/toolbox.md) and [hosted-agent integration patterns](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/microsoft-foundry/foundry-agent/create/references/use-toolbox-in-hosted-agent.md). A maintained full sample isn't yet available.

Use the GitHub Copilot SDK to build a toolbox-powered agent that bridges Copilot's tool invocation to the Foundry toolbox MCP endpoint.

Note

The Copilot SDK rejects tool names containing dots. The bridge automatically replaces `.` with `_` in tool names. For example, `myserver.get_info` becomes `myserver_get_info`.

**`.env` file**:

```
GITHUB_TOKEN=<your-github-token>
TOOLBOX_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/versions/<version>/mcp?api-version=v1
```

**`agent.py`** (key pattern — MCP bridge):

```python
# 1. Open an MCP session to the toolbox endpoint
bridge = McpBridge(endpoint=TOOLBOX_ENDPOINT, token=_get_toolbox_token())
await bridge.initialize()
mcp_tools = await bridge.list_tools()

# 2. Map MCP tool list to Copilot SDK tool definitions
#    Dots in tool names are replaced with underscores (Copilot SDK requirement)
copilot_tools = [
    {
        "name": t["name"].replace(".", "_"),
        "description": t.get("description", ""),
        "parameters": t.get("inputSchema", {}),
    }
    for t in mcp_tools
]

# 3. Wire tool calls back to the MCP session
async def tool_handler(name: str, arguments: dict) -> str:
    return await bridge.call_tool(name.replace("_", ".", 1), arguments)

# 4. Run the Copilot SDK agent
agent = Agent(
    tools=copilot_tools,
    tool_handler=tool_handler,
    token=os.environ["GITHUB_TOKEN"],
)
```

::: zone-end

::: zone pivot="dotnet"

### Microsoft Agent Framework

Install `Microsoft.Agents.AI.Foundry.Hosting` and `Azure.Identity`. For a complete project, see the public [Agent Framework hosted-toolbox sample](https://github.com/microsoft/agent-framework/tree/main/dotnet/samples/04-hosting/FoundryHostedAgents/responses/Hosted-Toolbox).

Use `AddFoundryToolboxes` to register one or more toolboxes with the hosted agent. The integration resolves the managed MCP endpoint, authenticates requests, and includes toolbox health in the readiness probe.

**Environment variables**:

```
AZURE_AI_PROJECT_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o
TOOLBOX_NAME=<toolbox-name>
```

**`Program.cs`** (key pattern):

```csharp
using Azure.AI.Projects;
using Azure.Identity;
using Microsoft.Agents.AI;
using Microsoft.Agents.AI.Foundry.Hosting;

string projectEndpoint = Environment.GetEnvironmentVariable("AZURE_AI_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("AZURE_AI_PROJECT_ENDPOINT is not set.");
string deploymentName = Environment.GetEnvironmentVariable(
    "AZURE_AI_MODEL_DEPLOYMENT_NAME") ?? "gpt-4o";
string toolboxName = Environment.GetEnvironmentVariable("TOOLBOX_NAME")
    ?? throw new InvalidOperationException("TOOLBOX_NAME is not set.");

var credential = new DefaultAzureCredential();
AIAgent agent = new AIProjectClient(new Uri(projectEndpoint), credential)
    .AsAIAgent(
        model: deploymentName,
        instructions: "You are a helpful assistant with access to toolbox tools.",
        name: "hosted-toolbox-agent");

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddFoundryResponses(agent);
builder.Services.AddFoundryToolboxes(credential, toolboxName);

var app = builder.Build();
app.MapFoundryResponses();
app.Run();
```

::: zone-end

::: zone pivot="rest-api"

Note

Integration samples for this step are available for Python and .NET only.

::: zone-end

::: zone pivot="javascript"

Note

Integration samples for this step are available for Python and .NET only.

::: zone-end

::: zone pivot="vscode"

Use the Microsoft Foundry Toolkit for Visual Studio Code extension to scaffold a Hosted agent sample that's already wired to your toolbox.

1. Select **Foundry Toolkit** in the Activity Bar.
2. Under **My Resources**, expand **Your project name** &gt; **Tools**.
3. On the **Toolboxes** tab, locate the toolbox you want to consume, and then select **Scaffold code template**.
4. In the Command Palette, choose a project folder when prompted.
5. Open the generated `README.md` and follow the setup, local run, and deployment steps for the scaffold.

The generated project includes the Hosted agent entry point, deployment files, and a `README.md` with the exact setup, run, and deployment steps.

If you want to integrate a toolbox into an existing hosted agent project instead of generating a new sample, use the toolbox MCP endpoint with the Python or .NET patterns in this section.

::: zone-end

::: zone pivot="azd"

### Pass the toolbox endpoint to your agent

After you create the toolbox, retrieve its MCP endpoint by using `azd ai toolbox show` and pass that endpoint to your agent code as an environment variable. The agent reads the variable at startup and uses it to connect to the toolbox.

1. Get the toolbox endpoint:

    ```bash
    azd ai toolbox show <toolbox-name> --output json
    ```

    The `endpoint` field in the response identifies the selected version. Use it to test that version before promotion. For an agent that should follow `default_version`, construct the unversioned consumer endpoint shown in Get the toolbox MCP endpoint.
2. Set the endpoint as an environment variable that your agent reads at startup:

    ```bash
    # .env (or however your runtime loads environment variables)
    TOOLBOX_ENDPOINT=https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1
    ```
3. In your agent code, read `TOOLBOX_ENDPOINT` and connect to it with an MCP client. Use the Python or .NET integration patterns earlier in this section as a reference for the client setup, and the Entra token (`https://ai.azure.com/.default` scope).

::: zone-end

### Handle tool approval requirements

The toolbox returns a `_meta.tool_configuration` object into every tool entry returned by `tools/list`. When a tool has `require_approval` set to `"always"`, the agent runtime must present the pending action to the user and wait for confirmation before invoking the tool. The MCP endpoint doesn't block `tools/call`. Enforcement is entirely the agent runtime's responsibility.

After your toolbox is created and tested, connect it to an agent. The integration pattern depends on the agent type:

- **Hosted agent** (your own code running in Foundry Agent Service): see [Use a toolbox with a hosted agent](use-toolbox-hosted-agent.md) for Agent Framework, LangGraph, Visual Studio Code, and Azure Developer CLI integration patterns and runtime approval requirements.

## Configure `require_approval` on a tool

Set `require_approval` when you create a toolbox version. The MCP tool examples in Create a toolbox version show both `"always"` and `"never"` values. To set it through the SDK:

::: zone pivot="python"

```python
from azure.ai.projects.models import MCPToolboxTool

# Set require_approval on an MCP tool
toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    tools=[
        MCPToolboxTool(
            server_label="myserver",
            server_url="https://your-mcp-server.example.com",
            require_approval="always",  # "always" | "never"
            project_connection_id="my-connection",
        )
    ],
)
```

::: zone-end

::: zone pivot="rest-api"

```json
{
  "tools": [
    {
      "type": "mcp",
      "server_label": "myserver",
      "server_url": "https://your-mcp-server.example.com",
      "require_approval": "always",
      "project_connection_id": "my-connection"
    }
  ]
}
```

::: zone-end

::: zone pivot="dotnet"

```csharp
MCPToolboxTool mcpTool = new(serverLabel: "myserver")
{
  ServerUri = new Uri("https://your-mcp-server.example.com"),
  ToolCallApprovalPolicy = new McpToolCallApprovalPolicy(
    GlobalMcpToolCallApprovalPolicy.AlwaysRequireApproval),
};
```

::: zone-end

::: zone pivot="javascript"

```javascript
const tools = [
  {
    type: "mcp",
    server_label: "myserver",
    server_url: "https://your-mcp-server.example.com",
    require_approval: "always",
    project_connection_id: "my-connection",
  },
];
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, REST API, or Azure Developer CLI tab to configure `require_approval` in your toolbox definition. The Microsoft Foundry Toolkit for Visual Studio Code extension workflow in this article focuses on creating and consuming the toolbox in Visual Studio Code.

::: zone-end

::: zone pivot="azd"

```yaml
resources:
  - kind: toolbox
    name: my-toolbox
    tools:
      - type: mcp
        server_label: myserver
        server_url: https://your-mcp-server.example.com
        require_approval: always
        project_connection_id: my-connection
```

::: zone-end

## Manage toolbox versions

Note

The Azure Developer CLI also supports version deletion with `azd ai toolbox delete <name> --version <version>`. You can't delete the default version while other versions exist; publish a different default first. Deleting the only remaining version requires `--force` and also removes the toolbox.

Toolbox versions are immutable snapshots of a toolbox's tool configuration. Every call to the create endpoint produces a new `ToolboxVersionObject`. The parent `ToolboxObject` has a `default_version` field that controls which version the MCP endpoint serves. Creating a new version doesn't automatically promote it - you decide when to update `default_version`. This process lets you stage changes, test a new version independently, and promote it to production on your own schedule.

Note

For the Azure Developer CLI, `azd ai toolbox connection add`, `azd ai toolbox connection remove`, `azd ai toolbox skill add`, and `azd ai toolbox skill remove` create a **new** version branched from the latest version, not the default. Sequential changes accumulate. Use `--from-version` to branch from a specific version. These commands don't change `default_version`; run `azd ai toolbox publish <toolbox-name> <version>` to promote the result. Inspect an unpublished version with `azd ai toolbox show <name> --version <n>`.

| Object | Key fields | Description |
| --- | --- | --- |
| `ToolboxObject` | `id`, `name`, `default_version` | The toolbox container. `default_version` points to the active version. |
| `ToolboxVersionObject` | `id`, `name`, `version`, `description`, `created_at`, `tools[]`, `policies` | An immutable snapshot of the toolbox's tool list at a point in time. `policies.rai_config.rai_policy_name` specifies the optional guardrail applied to this version. |

### Create a new version

Each create call produces a new version. If the toolbox doesn't exist yet, the process automatically creates it. When you create the first version of a new toolbox, the default version is `v1` until you **manually** update to another version.

::: zone pivot="python"

```python
# Create a new toolbox version
toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    description="Updated tools v2",
    tools=[...],
)
print(f"Created version: {toolbox_version.version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
ToolboxVersion toolboxVersion = await toolboxClient.CreateVersionAsync(
  name: "<toolbox-name>",
    tools: [tool],
    description: "Updated tools v2"
);
Console.WriteLine($"Created version: {toolboxVersion.Version}");
```

::: zone-end

::: zone pivot="rest-api"

```

POST {project_endpoint}/toolboxes/<toolbox-name>/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{
  "description": "Updated tools v2",
  "tools": [...]
}
```

::: zone-end

::: zone pivot="javascript"

```javascript
const toolboxVersion = await project.toolboxes.createVersion(
  "<toolbox-name>",
  [/* tools array */],
  { description: "Updated tools v2" },
);
console.log(`Created version: ${toolboxVersion.version}`);
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, or REST API tab to create a new toolbox version. The Microsoft Foundry Toolkit for Visual Studio Code extension workflow in this article focuses on creating a toolbox and scaffolding a Hosted agent that consumes it.

::: zone-end

::: zone pivot="azd"

This operation isn't supported with the Azure Developer CLI. To create a toolbox version, use the **Python**, **.NET**, **REST API**, or **JavaScript** tab.

::: zone-end

The response is a `ToolboxVersionObject` containing the new `version` identifier.

### List versions

::: zone pivot="python"

```python
# List all toolbox versions
versions = list(project.toolboxes.list_toolbox_versions(name="<toolbox-name>"))
for v in versions:
    print(f"{v.version} — created {v.created_at}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
List<ToolboxVersion> versions = await toolboxClient
    .GetToolboxVersionsAsync("<toolbox-name>")
    .ToListAsync();
Console.WriteLine($"Found {versions.Count} toolbox version(s).");
foreach (ToolboxVersion v in versions)
{
    Console.WriteLine($"  - {v.Name} ({v.Version})");
}
```

::: zone-end

::: zone pivot="rest-api"

```http
GET {project_endpoint}/toolboxes/<toolbox-name>/versions?api-version=v1
Authorization: Bearer {token}
```

::: zone-end

::: zone pivot="javascript"

```javascript
const versions = project.toolboxes.listVersions("<toolbox-name>");
for await (const v of versions) {
  console.log(`${v.version} — created ${v.created_at}`);
}
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, or REST API tab to list toolbox versions.

::: zone-end

::: zone pivot="azd"

```bash
# The current default version is marked with *
azd ai toolbox versions list <toolbox-name>
```

::: zone-end

### Get a specific version

::: zone pivot="python"

```python
# Get a specific toolbox version
version_obj = project.toolboxes.get_toolbox_version(
    toolbox_name="<toolbox-name>",
    version="<version_id>",
)
```

::: zone-end

::: zone pivot="dotnet"

```csharp
ToolboxVersion versionObj = await toolboxClient.GetToolboxVersionAsync(
    "<toolbox-name>",
    "<version_id>"
);
Console.WriteLine($"Retrieved toolbox: {versionObj.Name} ({versionObj.Id})");
```

::: zone-end

::: zone pivot="rest-api"

```http
GET {project_endpoint}/toolboxes/<toolbox-name>/versions/{version}?api-version=v1
Authorization: Bearer {token}
```

::: zone-end

::: zone pivot="javascript"

```javascript
const versionObj = await project.toolboxes.getVersion(
  "<toolbox-name>",
  "<version_id>",
);
console.log(`Retrieved version: ${versionObj.version}`);
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, or REST API tab to get a specific toolbox version.

::: zone-end

::: zone pivot="azd"

```bash
azd ai toolbox version get <toolbox-name> <version_id>
```

::: zone-end

### Promote a version to default

The MCP endpoint always serves the `default_version`. To switch which version is active, update the toolbox:

::: zone pivot="python"

```python
# Promote a version to default
toolbox = project.toolboxes.update(
    toolbox_name="<toolbox-name>",
    default_version="<version_id>",
)
print(f"Active version: {toolbox.default_version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
ToolboxRecord record = await toolboxClient.UpdateToolboxAsync(
    "<toolbox-name>",
    "<version_id>"
);
Console.WriteLine($"Active version: {record.DefaultVersion}");
```

::: zone-end

::: zone pivot="rest-api"

```http
PATCH {project_endpoint}/toolboxes/<toolbox-name>?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{
  "default_version": "<version_id>"
}
```

`default_version` can't be empty. Replace it with a new version.

::: zone-end

::: zone pivot="javascript"

```javascript
const toolbox = await project.toolboxes.update(
  "<toolbox-name>",
  "<version_id>",
);
console.log(`Active version: ${toolbox.default_version}`);
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, or REST API tab to promote a toolbox version to default.

::: zone-end

::: zone pivot="azd"

Toolbox versions are immutable. Use `publish` to make any existing version the new default:

```bash
# Roll back or forward to a specific version
azd ai toolbox publish <toolbox-name> <version_id> --no-prompt
```

`publish` is the only path that changes `default_version` from the CLI; mutating verbs (`connection add/remove`, `skill add/remove`) always create a new version without promoting it.

::: zone-end

### Delete a version

::: zone pivot="python"

```python
# Delete a toolbox version
project.toolboxes.delete_version(
    name="<toolbox-name>",
    version="<version_id>",
)
```

::: zone-end

::: zone pivot="dotnet"

```csharp
await toolboxClient.DeleteToolboxVersionAsync(
    "<toolbox-name>",
    "<version_id>"
);
```

::: zone-end

::: zone pivot="rest-api"

```http
DELETE {project_endpoint}/toolboxes/<toolbox-name>/versions/{version}?api-version=v1
Authorization: Bearer {token}
```

::: zone-end

::: zone pivot="javascript"

```javascript
await project.toolboxes.deleteVersion(
  "<toolbox-name>",
  "<version_id>",
);
```

::: zone-end

::: zone pivot="vscode"

Use the Python, .NET, JavaScript, or REST API tab to delete a toolbox version.

::: zone-end

::: zone pivot="azd"

This operation isn't supported with the Azure Developer CLI. To delete a toolbox version, use the **Python**, **.NET**, **REST API**, or **JavaScript** tab.

::: zone-end

## Manage toolboxes with Foundry MCP Server

Foundry MCP Server (preview) exposes toolbox management as MCP tools, so you can retrieve, version, update, and delete toolboxes from an MCP client such as GitHub Copilot in Visual Studio Code. To set up the server, see [Get started with Foundry MCP Server (preview)](../../../mcp/get-started.md).

| Tool | Access | Description |
| --- | --- | --- |
| `toolbox_get` | read | Retrieve a toolbox and its current default version. |
| `toolbox_version_get` | read | List toolbox versions, or retrieve a specific version. |
| `toolbox_version_create` | write | Create an immutable toolbox version. If the toolbox doesn't exist, this tool also creates it. |
| `toolbox_update` | write | Create or update a toolbox, including its default version. |
| `toolbox_delete` | write | Delete a toolbox. |
| `toolbox_version_delete` | write | Delete a specific toolbox version. |

The same versioning rules apply as with the SDKs. Creating a version for an existing toolbox doesn't change the default version. To promote a version, call `toolbox_update` with `defaultVersion` set to the new version. Before you delete the current default version, set another version as the default.

Example prompts:

- "Show me the `customer-support-tools` toolbox."
- "Get version 2 of `customer-support-tools`."
- "Create a new version of `customer-support-tools`."
- "Set version 2 of `customer-support-tools` as the default."
- "Set version 1 of `customer-support-tools` as the default, then delete version 2."
- "Delete the `old-support-tools` toolbox."

For the full tool reference, see [Available tools and example prompts for Foundry MCP Server](../../../mcp/available-tools.md).

## Configure tools

Choose the tool type and authentication pattern that match your scenario. Select the tab for your preferred SDK or deployment method.

Each tool's **azd** tab below shows declarative toolbox YAML. To create a toolbox imperatively without an agent project, use the `azd ai toolbox create --from-file` workflow and apply the per-tool data shown in the following sections. To deploy a toolbox with a hosted agent, model it as an `azure.ai.toolbox` service in `azure.yaml` and wire the agent to it with `uses:` or `toolboxes:`.

### Choose authentication for a custom MCP server

Choose an authentication type that the remote endpoint supports, not just one that the connection accepts when saved. For shared identity options, see [MCP authentication](../mcp-authentication.md#choose-an-authentication-method). If the tool needs the signed-in user's identity:

- Use [OAuth identity passthrough](../mcp-authentication.md#oauth-identity-passthrough) for a separate per-user sign-in. For a custom Microsoft Entra-protected MCP server, use your own OAuth app and an audience you control. Handle the new user's authorization flow before retrying discovery or a tool call. The CLI value is `oauth2`; the connection API value is `OAuth2`.
- For Microsoft Entra on-behalf-of-user access to a custom MCP server, follow the [`AgentOnBehalfOfUser` preview setup](../configure-user-delegation.md#configure-agentonbehalfofuser-preview). It requires the `AgentBlueprint` endpoint authorization scheme and explicit delegated scopes for the downstream resource.
- Use `UserEntraToken` (CLI value `user-entra-token`) only for its [supported MCP endpoints](../mcp-authentication.md#supported-mcp-endpoints), not an arbitrary custom MCP URL.

Complete the required consent, verify tool discovery, and test a tool call through the intended agent. Saving a connection alone doesn't validate this flow.

### Multiple tool types

A single toolbox can bundle different tool types. The following example combines Web Search, Foundry IQ, and an MCP server in one toolbox:

```json
{
  "description": "Web search, knowledge base search, and custom MCP server",
  "tools": [
    {
      "type": "web_search",
      "description": "Search the web for current information"
    },
    {
      "type": "azure_ai_search",
      "name": "my_aisearch",
      "description": "Search internal product documentation",
      "azure_ai_search": {
        "indexes": [
          {
            "index_name": "<INDEX_NAME>",
            "project_connection_id": "<CONNECTION_NAME>"
          }
        ]
      }
    },
    {
      "type": "mcp",
      "server_label": "myserver",
      "server_url": "https://your-mcp-server.example.com",
      "require_approval": "never",
      "project_connection_id": "my-key-auth-connection"
    }
  ]
}
```

Note

Each tool type (`web_search`, `azure_ai_search`, `code_interpreter`, `file_search`) can appear at most once without a `name` field. To include multiple instances of the same type, set a unique `name` on each instance - see the next example.

#### Multi-tool restrictions

You can include at most one instance of each built-in tool type without a `name` field in a toolbox. If you include two instances of the same type without a `name`, the API returns:

```
400 invalid_payload: Multiple tools without identifiers found...
```

### Two instances of the same tool type

Use the `name` field to include multiple instances of the same tool type in one toolbox. Each named instance is treated as a separate tool and must have a unique name.

```json
{
  "description": "Two Azure AI Search indexes in a single toolbox",
  "tools": [
    {
      "type": "azure_ai_search",
      "name": "product-search",
      "description": "Search product catalog and specifications",
      "azure_ai_search": {
        "indexes": [
          {
            "index_name": "<PRODUCT_INDEX_NAME>",
            "project_connection_id": "<PRODUCT_CONNECTION_NAME>"
          }
        ]
      }
    },
    {
      "type": "azure_ai_search",
      "name": "support-search",
      "description": "Search support tickets and troubleshooting guides",
      "azure_ai_search": {
        "indexes": [
          {
            "index_name": "<SUPPORT_INDEX_NAME>",
            "project_connection_id": "<SUPPORT_CONNECTION_NAME>"
          }
        ]
      }
    }
  ]
}
```

Each tool type has its own toolbox configuration - connection authentication types, per-language SDK snippets, and any toolbox-specific behavior. Those details live in each tool's reference article. See the Feature support table for a link to each tool.

For toolbox-specific behavior - such as File Search dynamic vector store (parameter override) or resource-level file uploads for Code Interpreter and File Search - see the linked article for each tool.

## Configure guardrails

Apply a named [guardrail policy](../../../guardrails/guardrails-overview.md) to a toolbox version to enforce responsible AI content filtering on tool inputs and outputs. The guardrail runs at the toolbox layer, independently of any model-level content filter.

Reference a guardrail by its policy name, which you configure in the Foundry portal under **Guardrails**. Set `policies.rai_config.rai_policy_name` to the name of the policy when creating a toolbox version.

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import WebSearchToolboxTool

endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"
project = AIProjectClient(endpoint=endpoint, credential=DefaultAzureCredential())

toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    description="Toolbox with guardrail",
    tools=[WebSearchToolboxTool()],
    policies={
        "rai_config": {
            "rai_policy_name": "/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account-name>/raiPolicies/<policy-name>"
        }
    },
)
print(f"Created version: {toolbox_version.version}")
```

::: zone-end

::: zone pivot="rest-api"

```http
POST {endpoint}/toolboxes/{toolbox_name}/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json

{
  "description": "Toolbox with guardrail",
  "tools": [{ "type": "web_search" }],
  "policies": {
    "rai_config": {
      "rai_policy_name": "/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account-name>/raiPolicies/<policy-name>"
    }
  }
}
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
using Azure.AI.Projects;
using Azure.AI.Projects.Agents;
using Azure.Identity;

var projectEndpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT");
DefaultAzureCredential credential = new();
AIProjectClient projectClient = new(endpoint: new Uri(projectEndpoint), tokenProvider: credential);
AgentToolboxes toolboxClient = projectClient.AgentAdministrationClient.GetAgentToolboxes();

var toolboxVersion = toolboxClient.CreateVersion(
  name: "my-toolbox",
    description: "Toolbox with guardrail",
    tools: [new WebSearchToolboxTool()],
    policies: new ToolboxPolicies
    {
        RaiConfig = new RaiConfig { RaiPolicyName = "/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account-name>/raiPolicies/<policy-name>" }
    });
Console.WriteLine($"Created version: {toolboxVersion.Version}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const toolboxVersion = await project.toolboxes.createVersion(
  "my-toolbox",
  [{ type: "web_search" }],
  {
    description: "Toolbox with guardrail",
    policies: {
      rai_config: {
        rai_policy_name: "/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account-name>/raiPolicies/<policy-name>",
      },
    },
  },
);
console.log(`Created version: ${toolboxVersion.version}`);
```

::: zone-end

::: zone pivot="azd"

```yaml
name: my-toolbox
description: Toolbox with guardrail
policies:
  raiConfig:
    raiPolicyName: /subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account-name>/raiPolicies/<policy-name>
tools:
  - type: web_search
```

::: zone-end

::: zone pivot="vscode"

Guardrail configuration isn't yet available in the VS Code extension. Use the REST API, SDK, or Azure Developer CLI to configure guardrails.

::: zone-end

## Attach skills to a toolbox

Attach [skills](skills.md) through the toolbox version's top-level `skills` array, alongside `tools`. These references don't require a shell tool and are separate from skills configured through one.

Each skill reference specifies the skill name and an optional version. Omit `version` to use the skill's `default_version`; pin a `version` string to use an immutable snapshot.

A toolbox version can contain tools, skills, or both. The following examples create a toolbox version that contains a single skill reference. To add skills to a toolbox that already has tools, include the same `tools` you used in Create a toolbox version along with the `skills` array.

Important

Skills attached to a toolbox must exist in the same Foundry project. Cross-project references aren't supported.

Use an MCP client or agent framework that supports the [MCP Skills extension](https://modelcontextprotocol.io/extensions/skills/overview) (`io.modelcontextprotocol/skills`). After confirming that the toolbox endpoint advertises the extension, call `skills/list` to discover skill entries. Use `skills/get` to retrieve an entry by URI.

After any required user approval, the client uses `resources/read` to read `SKILL.md`. For entries with a file manifest, it verifies file sizes and digests before loading the content. Supporting files are read as needed.

MCP Resources support alone doesn't provide skill discovery and loading, and reading a resource alone doesn't activate a skill.

Before relying on a deployed agent, verify discovery and resource reads with its runtime identity.

Note

In Python, use the LangChain Azure SDKs to load toolbox skills as MCP resources for LangGraph, LangChain, or Deep Agents. The SDKs can also prepare skill files for the `SkillsMiddleware` provided by Deep Agents. See [Load skills from a toolbox](../../../how-to/develop/langchain-toolbox.md#load-skills-from-a-toolbox) and [Load skills for deep agents](../../../how-to/develop/langchain-toolbox.md#load-skills-for-deep-agents).

::: zone pivot="rest-api"

```http
POST {endpoint}/toolboxes/{toolbox_name}/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json
Accept: application/json
Foundry-Features: Skills=V1Preview

{
  "description": "Toolbox with a skill reference",
  "tools": [],
  "skills": [
    {
      "type": "skill_reference",
      "name": "greeting"
    }
  ]
}
```

To pin a specific version:

```json
{
  "skills": [
    {
      "type": "skill_reference",
      "name": "greeting",
      "version": "v1"
    }
  ]
}
```

::: zone-end

::: zone pivot="python"

```python
from azure.ai.projects.models import ToolboxSkillReference

toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    description="Toolbox with a skill reference",
    tools=[],
    skills=[
        ToolboxSkillReference(name="greeting"),              # use default version
        # ToolboxSkillReference(name="greeting", version="1"),  # pin to version 1
    ],
)
print(f"Created toolbox version: {toolbox_version.id}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// Reuse the AgentToolboxes client (toolboxClient) from Step 1.
ToolboxSkillReference skillRef = new("greeting");
// To pin a version: new ToolboxSkillReference("greeting") { Version = "1" }

ToolboxVersion toolboxVersion = toolboxClient.CreateVersion(
    name: "my-toolbox",
    tools: [],
    skills: [skillRef],
    description: "Toolbox with a skill reference"
);
Console.WriteLine($"Created toolbox version: {toolboxVersion.Id}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const toolboxVersion = await project.toolboxes.createVersion(
  "my-toolbox",
  [],
  {
    description: "Toolbox with a skill reference",
    skills: [
      { type: "skill_reference", name: "greeting" },
      // { type: "skill_reference", name: "greeting", version: "v1" },  // pin to v1
    ],
  },
);
console.log(`Created toolbox version: ${toolboxVersion.id}`);
```

::: zone-end

::: zone pivot="azd"

The Azure Developer CLI supports skill references in two places: declaratively as a top-level `skills:` block in the `azd ai toolbox create --from-file` YAML, and imperatively with the `azd ai toolbox skill add/list/remove` verbs. Each reference takes a `name` (required) and an optional `version` (string). Omit `version` to follow the skill's `default_version`; pin a version string to lock the toolbox to an immutable snapshot.

**Declare skills when you create the toolbox**

```yaml
# my-toolbox.yaml
description: Toolbox with skill references
connections:
  - name: my-gh-conn
skills:
  - name: greeting              # follows the skill's default version
  - name: review-checklist
    version: "2"               # pin to skill version 2
```

```bash
azd ai toolbox create my-toolbox --from-file ./my-toolbox.yaml --no-prompt
```

**Add, list, and remove skills on an existing toolbox**

```bash
# Add a skill (follows default version)
azd ai toolbox skill add my-toolbox greeting

# Add a skill pinned to a specific version
azd ai toolbox skill add my-toolbox review-checklist@2

# Add multiple skills from a file (same shape as the create YAML's skills block)
azd ai toolbox skill add my-toolbox --from-file ./skills.yaml

# List skill references on the current default version
azd ai toolbox skill list my-toolbox --output table

# Remove a skill (--force skips the confirmation prompt; multiple names allowed)
azd ai toolbox skill remove my-toolbox greeting --force
```

`skill list` shows only the default version. Pinned skills show their version; unpinned skills show `(default)`. To inspect skills on a pending version, run `azd ai toolbox show <toolbox> --version <n> --output json` and read the `skills` array.

Important

`skill add` and `skill remove` each create a new toolbox version that carries forward every previously attached connection and skill with the requested change applied. **They don't promote the new version to default**, so changes aren't visible to MCP clients until you run `azd ai toolbox publish <toolbox> <version>`. To change the pinned version of a skill that's already attached — for example, upgrade `greeting` from v1 to v2 — run three commands in order: `skill remove`, `publish` the new version, then `skill add <name>@<new-version>` (`skill add` blocks duplicates when checked against the current default version).

Skill names must match `^[a-z0-9](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/[a-z0-9\-]*[a-z0-9])?$` (lowercase letters, digits, and hyphens; max 64 characters; no leading or trailing hyphen). A trailing `@` in `<name>@<version>` (an empty version) is rejected.

::: zone-end

::: zone pivot="vscode"

Skill references aren't currently configurable through the VS Code extension. Use the REST API or SDK to configure skills.

::: zone-end

::: zone pivot="python"

### Validate skill discovery

After attaching skills to a toolbox version, verify that you can discover them through the toolbox MCP endpoint by using the MCP Python SDK:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def list_skills():
    credential = DefaultAzureCredential()
    token = credential.get_token("https://ai.azure.com/.default").token
    toolbox_url = "{endpoint}/toolboxes/my-toolbox/mcp?api-version=v1"
    headers = {
        "Authorization": f"Bearer {token}",
    }
    async with streamablehttp_client(toolbox_url, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            resources = await session.list_resources()
            for resource in resources.resources:
                print(f"Skill: {resource.uri} - {resource.name}")

asyncio.run(list_skills())
```

Skills appear as MCP resources with URIs in the format `skill://{name}`.

::: zone-end

::: zone pivot="dotnet"

### Consume skills from an agent (Microsoft Agent Framework, .NET)

In .NET, use `AgentSkillsProviderBuilder().UseMcpSkills(mcpClient)` from the Microsoft Agent Framework SDK to discover MCP-based skills from a toolbox endpoint and inject them as `AIContextProviders` on the agent. The agent then loads each skill's instructions at runtime when the model decides it's relevant. The following `Program.cs` hosts the agent with the Responses hosting layer (`AddFoundryResponses` and `MapFoundryResponses`).

```csharp
using System.Net.Http.Headers;
using Azure.AI.Projects;
using Azure.Core;
using Azure.Identity;
using DotNetEnv;
using Microsoft.Agents.AI;
using Microsoft.Agents.AI.Foundry.Hosting;
using Microsoft.Extensions.AI;
using ModelContextProtocol.Client;

// Load .env file if present (for local development).
Env.TraversePath().Load();

string projectEndpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("FOUNDRY_PROJECT_ENDPOINT environment variable is not set.");

string deployment = Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME")
    ?? throw new InvalidOperationException("AZURE_AI_MODEL_DEPLOYMENT_NAME environment variable is not set.");

string toolboxName = Environment.GetEnvironmentVariable("TOOLBOX_NAME")
    ?? throw new InvalidOperationException("TOOLBOX_NAME environment variable is not set.");

// Build the Foundry Toolbox MCP URL from the project endpoint and toolbox name.
string toolboxMcpServerUrl = $"{projectEndpoint.TrimEnd('/')}/toolboxes/{toolboxName}/mcp?api-version=v1";

TokenCredential credential = new DefaultAzureCredential();

// HttpClient that attaches a fresh Foundry bearer token to every request.
// CheckCertificateRevocationList = true satisfies CA5399.
using var httpClient = new HttpClient(
    new BearerTokenHandler(credential, "https://ai.azure.com/.default")
    {
        CheckCertificateRevocationList = true,
    });

Console.WriteLine($"Connecting to Foundry Toolbox '{toolboxName}' MCP server...");

// Connect to the Foundry Toolbox MCP endpoint.
await using var mcpClient = await McpClient.CreateAsync(
    new HttpClientTransport(
        new HttpClientTransportOptions
        {
            Endpoint = new Uri(toolboxMcpServerUrl),
            Name = toolboxName,
            TransportMode = HttpTransportMode.StreamableHttp,
        },
        httpClient));

// AgentSkillsProvider implements progressive disclosure over the MCP-discovered skills:
// names and descriptions are advertised in the system prompt, and the full skill body
// (and any supplementary resources) is loaded on demand when the model decides it is
// relevant.
var skillsProvider = new AgentSkillsProviderBuilder()
    .UseMcpSkills(mcpClient)
    .Build();

AIAgent agent = new AIProjectClient(new Uri(projectEndpoint), credential)
    .AsAIAgent(new ChatClientAgentOptions
    {
        Name = "foundry-toolbox-mcp-skills",
        Description = "Agent that discovers MCP-based skills from a Foundry Toolbox and exposes them via AgentSkillsProvider.",
        ChatOptions = new ChatOptions
        {
            ModelId = deployment,
            Instructions = "You are a helpful assistant.",
        },
        AIContextProviders = [skillsProvider],
    });

var builder = AgentHost.CreateBuilder(args);
builder.Services.AddFoundryResponses(agent);
builder.RegisterProtocol("responses", endpoints => endpoints.MapFoundryResponses());

var app = builder.Build();
app.Run();

// HttpClientHandler that attaches a fresh Foundry bearer token to every outgoing request.
internal sealed class BearerTokenHandler(TokenCredential credential, string scope) : HttpClientHandler
{
    private readonly TokenRequestContext _tokenContext = new([scope]);

    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
    {
        AccessToken token = await credential.GetTokenAsync(this._tokenContext, cancellationToken).ConfigureAwait(false);
        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token.Token);
        return await base.SendAsync(request, cancellationToken).ConfigureAwait(false);
    }
}
```

For the complete sample, including project files and deployment steps, see the [Skills in Toolbox sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/agent-framework/foundry-toolbox-mcp-skills).

::: zone-end

### Verify hosted skill access

Discovering a skill doesn't prove that a hosted agent can read `SKILL.md` or its supporting resources. Local tests can use your development identity instead of the deployed client's identity.

1. Through the deployed client, discover the skill and use `resources/read` to read its returned `SKILL.md` URI. Check any supporting resources the skill needs, using the same toolbox version and runtime identity.
2. If a read returns `403` or `Failed to read resource`, identify the identity used by the deployed MCP client. Ask an authorized project owner to verify its required read permissions on the resource being accessed. See [Assign permissions to the agent identity](../../concepts/agent-identity.md#assign-permissions-to-the-agent-identity).
3. After an access correction, repeat the same resource read and verify a skill-backed agent response. A discovery-only test isn't sufficient.

A failed resource read alone isn't a reason to recreate project connections or change tool-search settings.

### Reminder

The `reminder_preview` tool enables a hosted agent to schedule *itself* to run again at a future time. When the agent calls this tool, it specifies a delay in minutes. After that delay, Foundry re-invokes the same agent on the same conversation.

## Troubleshoot

Distinguish a failed discovery request from a successful response with no tools. For the request details to collect and comparison steps, see Diagnose discovery failures.

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `tools/list` returns `403 Forbidden`, or the agent reports `403 Forbidden while enumerating tools` | Access to the toolbox or a downstream endpoint was denied during discovery. This response isn't a successful empty listing. | Check the selected project, version, caller identity, and applicable access and network configuration. Identify the rejecting endpoint before changing credentials. Apply the `UserEntraToken` role guidance only when the connection uses that authentication mode. |
| Initialization or `tools/list` returns HTTP `431` | A server or intermediary rejected request headers as too large. | Collect the discovery diagnostics and ask support to identify the rejecting hop and any applicable service correction. Preserve required authentication headers and private networking. Changing permissions or reducing the tool count isn't a general fix. |
| Discovery reports `DEADLINE_EXCEEDED` or `Timeout encountered while enumerating tools` | Initialization or remote connection resolution timed out before tool execution. | Capture successful and failed attempts, including phase timings and whether they follow an idle period. Follow Diagnose discovery failures. Check authentication compatibility, but don't treat a timeout alone as proof of an authentication fault. |
| `tools/list` reports an `AgenticIdentityToken` requirement for `AgentInstanceClientId` and `AgentBlueprintClientId`, or `ApplicationName` | Required agent identity context isn't available while resolving the remote A2A connection. | Check the [A2A connection configuration](agent-to-agent.md#create-an-a2a-connection) and supported [hosted-agent integration](use-toolbox-hosted-agent.md#authenticate-the-agent-to-the-toolbox). Don't add guessed connection properties based on the error. If it persists, provide the full error and request identifiers to support. |
| `tools/list` reports `Toolbox shell requires feature flag 'Agents.Toolbox.Tools.EnableShell'.` | A shell source in the saved toolbox isn't enabled. | Inspect the saved version, even if the portal doesn't show the shell source. If shell is intended, ask support about availability. Otherwise, create and test a version with only the intended sources before promoting it. If the source remains hidden or can't be removed, contact support. Top-level skill references don't require shell. |
| Skill discovery succeeds, but `resources/read` fails for `SKILL.md`, possibly with HTTP `403` | The deployed client's identity might lack permission to read skill content, even when local loading succeeds. | Verify hosted skill access. Check the actual runtime identity and resource-read permissions, then retest the read and a skill-backed response. |
| `tools/list` returns zero tools for MCP or A2A tools | Possible causes include invalid connection credentials or missing permissions for the identity used to contact the remote endpoint. | Verify that `project_connection_id` exists in your Foundry project and uses a supported authentication type. Check credentials and the required role assignments on the target resource. Use the discovery diagnostics to compare the managed path with an authorized direct connection. |
| `tools/list` returns zero tools for OpenAPI tools | Invalid OpenAPI spec. The toolbox constructs the tool manifest from the spec, which fails if the spec is malformed. | Validate your OpenAPI spec content. Check that it conforms to OpenAPI 3.0 or 3.1 and includes valid `paths`, `operationId` values, and parameter schemas. If using managed identity auth, also verify RBAC role assignments on the target service. |
| `tools/list` returns fewer tools than expected | The `allowed_tools` filter contains incorrect or misspelled tool names. Tool names are case-sensitive and must follow the [MCP specification for tool names](https://modelcontextprotocol.io/specification/2025-03-26/server/tools) (no whitespace or special characters). | Remove `allowed_tools` temporarily and call `tools/list` to get the full tool list. Use the exact names from the response to set values for `allowed_tools`. |
| `tools/list` returns zero tools (other tool types) | Toolbox not fully provisioned or tool type unsupported in region. For built-in tools (Web Search, AI Search, Code Interpreter, File Search), tool manifests are constructed server-side and don't require auth — if they return empty, the toolbox version might not be provisioned yet. | Wait 10 seconds and retry. |
| `400 Multiple tools without identifiers` | Two unnamed tool types in one toolbox | Keep at most one unnamed type; add `server_label` to all MCP tools. |
| `CONSENT_REQUIRED` (code `-32006`) | OAuth connection requires user consent | Open the consent URL in a browser and complete the OAuth flow, then retry. |
| `401` on MCP calls | Expired token or wrong scope | Use scope `https://ai.azure.com/.default` and refresh the token. |
| An agent that calls the toolbox through a `UserEntraToken` connection fails with `tool_user_error` (`A user error occurred while executing a tool call.`) or `403` | The calling user might lack a role on the project that hosts the toolbox. With `UserEntraToken`, the calling user's identity reaches the toolbox, so that user needs access there. | If missing project access is confirmed, assign the user the **Foundry User** role on the toolbox's project or its parent Foundry resource. Role assignments can take several minutes to apply. Retest with a tool call, not only `tools/list`. |
| Tool names not matching | MCP tool names are prefixed with `server_label` | Use `{server_label}.{tool_name}` format (for example, `myserver.get_info`). |
| `500` on `send_ping()` | Toolbox MCP server doesn't implement the MCP `ping` method. | Don't call `send_ping()` directly. Use your framework's Toolbox integration, such as `FoundryToolbox` for Microsoft Agent Framework or `AzureAIProjectToolbox` for LangGraph. For other MCP clients, disable automatic ping calls. |
| `500` on `prompts/list` | The Foundry MCP server doesn't implement `prompts/list`. | Pass `load_prompts=False` (or equivalent) to your MCP client constructor. |
| `500` with non-streaming `tools/call` | Non-streaming mode (`stream=False`) isn't supported for toolbox MCP endpoints. | Always use `stream=True` when calling toolbox MCP tools. |
| `500` on `tools/list` | Transient server error | Retry after a few seconds. |
| Environment variables overwritten at runtime | The platform reserves all environment variables prefixed with `FOUNDRY_` and might silently overwrite user-defined values. | Rename custom environment variables to avoid the `FOUNDRY_` prefix (for example, use `TOOLBOX_MCP_ENDPOINT` instead of `FOUNDRY_TOOLBOX_ENDPOINT`). |

The reminder tool is available only for hosted agents. You can't use the reminder tool with prompt agents.

For full setup instructions, usage examples, and limitations, see [Reminder tool for self-scheduling agents](reminder-tool.md).

## Region and model compatibility

Toolbox availability depends on two factors beyond the project region:

- **Region**: Some tool types aren't available in every region that supports the agent service. For example, a region that supports the toolbox endpoint might not support all built-in tool types.

Before deploying a toolbox, verify that your target region supports the tool types you plan to use. For the full compatibility tables, see [Tool support by region and model](../../concepts/limits-quotas-regions.md#tool-support-by-region-and-model).