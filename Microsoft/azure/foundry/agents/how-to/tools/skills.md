# Use skills with Microsoft Foundry agents (preview) - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

As agents grow beyond simple prototypes, teams accumulate behavioral guidelines that must stay consistent across every conversation. A support agent follows a fixed escalation policy. A code-review agent applies the same checklist each time. A sales agent respects set messaging constraints. When you embed these guidelines in each agent's system prompt or code, you create duplication. If the policy changes, you update and redeploy every agent that uses it.

Skills solve this problem by decoupling behavioral guidelines from agent code. A skill is a folder with a `SKILL.md` file at its root and can include scripts, reference material, assets, and other supporting files. Skills follow the open [Agent Skills](https://agentskills.io) format and are stored centrally in Foundry through the versioned Skills API. You can reference a skill from a prompt agent that uses the Microsoft Copilot harness, attach it to a toolbox so compatible MCP clients discover it alongside tools, or download it into a hosted or local agent project. Skills are versioned: every update creates a new immutable version, and the parent skill tracks a `default_version`. To update a skill, you create a new version, test it, then promote it to default.

In this article, you learn how to:

- Author a `SKILL.md` file and upload it as a versioned skill.
- Reference a skill from a prompt agent that uses the Copilot harness.
- Attach a skill to a toolbox for MCP clients.
- Download and use skill content in a hosted agent.
- Manage skills and their immutable versions after deployment.

Caution

Customers are responsible for understanding the behaviors of any skills deployed and the data handling practices of any external endpoints receiving data.

## Prerequisites

- An active [Microsoft Foundry project](../../../how-to/create-projects.md).
- **RBAC**: Foundry User role on the Foundry project.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- [Visual Studio Code (VS Code)](https://code.visualstudio.com/).
- Install the [Microsoft Foundry Toolkit for Visual Studio Code extension](https://aka.ms/foundrytk) from the Visual Studio Code Marketplace.

## Create and use a skill

First, author and upload the skill. Then reference it from a prompt agent, attach it to a toolbox, or download it for a hosted or local agent.

You can also [generate skills from recorded agent conversations](../optimize-skills-from-traces.md). Skill optimization publishes skill versions with individual outcomes and evidence for review. It doesn't automatically attach them to an agent or toolbox.

| Phase | Task |
| --- | --- |
| Author | Create the `SKILL.md` file and validate its name, description, and instructions. |
| Upload | Create a skill version from inline content, a `SKILL.md` file, or a ZIP archive. |
| Generate | [Optimize skills](../optimize-skills-from-traces.md) and review confirmed published versions instead of authoring them manually. |
| Reference | [Use a skill with a prompt agent](../use-tools-skills-copilot-harness.md#add-a-skill) that uses the Copilot harness by adding a skill reference to the agent definition. |
| Attach | Attach the skill to a toolbox so compatible MCP clients can discover it. |
| Use | Download and use the skill in a hosted agent when you want to bundle it with the agent project. |
| Manage | List, retrieve, version, or delete skills after the first workflow succeeds. |

## Author a skill

Skills follow the [Agent Skills](https://agentskills.io) specification format. Each skill folder has a required `SKILL.md` file with a YAML front matter block:

```markdown
---
name: greeting
description: Generate a personalized greeting for the user.
---

# Greeting Skill

You're a friendly greeting assistant for Foundry Hosted Agents.

## Instructions

- Include the user's name if they provided one.
- Keep greetings concise, 1 to 2 sentences.
- Thank the user for trying out Foundry Hosted Agents and this sample skill.
```

| Field | Required | Rules |
| --- | --- | --- |
| `name` | Yes | **Skill name** used when creating a new skill. Use lowercase letters, numbers, and hyphens only. Don't start or end with a hyphen. Maximum 64 characters. Foundry validation pattern: `^[a-z0-9](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/[a-z0-9\-]*[a-z0-9])?$`. **Must be unquoted** in YAML. |
| `description` | Yes | One-liner shown in skill listings. Maximum 1,024 characters. **Must be unquoted** in YAML. |
| Body | Yes | Free Markdown. Becomes the skill's injected instructions. |

Important

- The `name` and `description` values must be unquoted in the YAML front matter.
- Foundry validates skill names against the pattern `^[a-z0-9](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/[a-z0-9\-]*[a-z0-9])?$` (lowercase, numbers, and hyphens, no leading or trailing hyphens, max 64 characters). Invalid names cause an `invalid_payload` error on version creation.
- To follow the Agent Skills specification, avoid consecutive hyphens (`--`).

Place each skill in its own subdirectory under the agent root directory. For example, `greeting/SKILL.md`, not `SKILL.md` at the root.

## Attach skills to a toolbox (preview)

After you create skill versions, add references to the toolbox version's top-level `skills` array, alongside `tools`. These references don't require a shell tool and are separate from attaching a skill to one.

Compatible clients discover and load these skills through the [MCP Skills extension](https://modelcontextprotocol.io/extensions/skills/overview) (`io.modelcontextprotocol/skills`). Toolbox-based skill discovery is in preview.

Important

Skills attached to a toolbox must exist in the same Foundry project. Cross-project references aren't supported.

The client uses the following flow:

1. Confirm that the toolbox endpoint advertises the `io.modelcontextprotocol/skills` extension.
2. Call `skills/list` to discover skill entries, or `skills/get` to retrieve an entry by its URI.
3. After any required user approval, read `SKILL.md` with `resources/read`. Read supporting files only as needed.

For entries with a file manifest, the client verifies file sizes and digests before loading the content. Reading a resource alone doesn't activate a skill.

For hosted clients, [verify skill-resource reads using the deployed identity](toolbox.md#verify-hosted-skill-access). Successful discovery or a local test doesn't prove that the deployed client can read `SKILL.md` and supporting resources.

MCP tools and Resources support alone doesn't enable skill loading. For the legacy Agent Framework discovery flow, see Consume toolbox skills in Microsoft Agent Framework.

Create a toolbox version that references the `greeting` skill you created earlier. Omit `version` to follow the skill's `default_version`, or pin a `version` string to lock the reference to an immutable snapshot.

The toolbox SDK examples use the project clients from [Create a toolbox version](toolbox.md#create-a-toolbox-version).

::: zone pivot="rest-api"

```http
POST {endpoint}/toolboxes/my-toolbox/versions?api-version=v1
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

::: zone-end

::: zone pivot="python"

```python
from azure.ai.projects.models import ToolboxSkillReference

# Reuse the AIProjectClient from the toolbox article.
toolbox_version = project.toolboxes.create_version(
    name="my-toolbox",
    description="Toolbox with a skill reference",
    tools=[],
    skills=[ToolboxSkillReference(name="greeting")],  # add version="1" to pin
)
print(f"Created toolbox version: {toolbox_version.version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// Reuse toolboxClient from the toolbox article.
ToolboxSkillReference skillRef = new("greeting");  // add { Version = "1" } to pin

ToolboxVersion toolboxVersion = toolboxClient.CreateVersion(
    name: "my-toolbox",
    tools: [],
    skills: [skillRef],
    description: "Toolbox with a skill reference"
);
Console.WriteLine($"Created toolbox version: {toolboxVersion.Version}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
// Reuse the AIProjectClient from the toolbox article.
const toolboxVersion = await project.toolboxes.createVersion(
  "my-toolbox",
  [],
  {
    description: "Toolbox with a skill reference",
    skills: [{ type: "skill_reference", name: "greeting" }],  // add version: "1" to pin
  },
);
console.log(`Created toolbox version: ${toolboxVersion.version}`);
```

::: zone-end

::: zone pivot="azd"

Declare skills in the `azd ai toolbox create --from-file` YAML, or attach them to an existing toolbox with `azd ai toolbox skill add`.

```yaml
# my-toolbox.yaml
description: Toolbox with a skill reference
skills:
  - name: greeting              # follows the skill's default version
  # - name: greeting
  #   version: "1"              # pin to a specific skill version (string)
```

```bash
azd ai toolbox create my-toolbox --from-file ./my-toolbox.yaml --no-prompt
```

::: zone-end

::: zone pivot="vscode"

In the Microsoft Foundry Toolkit for Visual Studio Code extension, attach skills to a toolbox in two ways:

- **During toolbox creation**: On the **Build a Custom Toolbox** tab, select **+ Add** &gt; **Add skills**. In the **Select skills** dialog, select one or more configured skills, and then select **Add**.
- **From an existing skill**: In the **Tools** view, open the **Skills** tab and select **Use in a toolbox** in the skill's row.

Only skills already configured in your Foundry project appear in the **Select skills** dialog. To create a skill first, see Create a skill version.

::: zone-end

For the full toolbox workflow — including connections, versioning, and the `azd ai toolbox skill add`, `azd ai toolbox skill list`, and `azd ai toolbox skill remove` commands — see the [Attach skills to a toolbox](toolbox.md#attach-skills-to-a-toolbox) section in the toolbox article. Changes from the imperative `azd` skill commands don't take effect for MCP clients until you promote the new version with `azd ai toolbox publish`.

### Consume toolbox skills in Microsoft Agent Framework

After you attach skills to a toolbox, an agent can discover and load them from the toolbox MCP endpoint at runtime instead of bundling `SKILL.md` files locally. For a complete C# example, see the [Skills in Toolbox sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/hosted-agents/agent-framework/foundry-toolbox-mcp-skills). The sample hosts an agent with the Microsoft Agent Framework Responses hosting layer and uses an `AgentSkillsProvider`, built with `AgentSkillsProviderBuilder.UseMcpSkills`, to apply the [Agent Skills](https://agentskills.io/) progressive-disclosure pattern:

1. **Advertise**: The provider injects skill names and descriptions into the system prompt so the agent knows which skills are available.
2. **Load**: When the agent decides a skill is relevant, it retrieves the full skill body from the toolbox.
3. **Read resources**: If a skill includes supplementary content, such as reference documents or assets, the agent reads them on demand.

The agent fetches the full skill body and resources from the toolbox only when it needs them, which reduces token usage. The sample consumes skills from an existing toolbox; it doesn't create or provision them.

Note

The sample's `UseMcpSkills` integration uses `skill://index.json` discovery. For the MCP Skills extension flow, use a client that supports `skills/list` and `skills/get`.

### Consume toolbox skills in LangChain and LangGraph

For Python agents built with LangChain, LangGraph, or Deep Agents, `AzureAIProjectToolbox` in `langchain-azure-ai` loads skills directly from the toolbox MCP endpoint at runtime. For usage and Deep Agents setup, see [Load skills from a toolbox](../../../how-to/develop/langchain-toolbox.md#load-skills-from-a-toolbox) and [Load skills for deep agents](../../../how-to/develop/langchain-toolbox.md#load-skills-for-deep-agents).

## Use a skill with a prompt agent (preview)

A prompt agent that uses the Copilot harness can reference an existing skill in the same Foundry project. The skill reference is a field in the prompt agent definition.

Pin a skill version when the agent must keep using an immutable snapshot. If you omit the version, Foundry resolves the skill's current default version and stores that immutable version on the new agent version.

For the `azure.yaml` configuration and harness-specific considerations, see [Add a skill to a prompt agent that uses the Copilot harness](../use-tools-skills-copilot-harness.md#add-a-skill).

## Feature support

Skills support private networking. For setup instructions, see [Set up private networking for Foundry Agent Service](../virtual-networks.md).

| Feature | REST API | Python | .NET | JavaScript | VS Code | Toolbox | Hosted agent |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Create skill version (JSON inline content) | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A | N/A |
| Create skill version (ZIP file upload) | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A | N/A |
| List, get, and delete skills and versions | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A | N/A |
| Download skill content | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A | N/A |
| Update skill default version | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A | N/A |
| Attach skills to a toolbox | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | N/A |

## Manage skills with the REST API

The Skills API is versioned: creating a skill version auto-creates the skill if it doesn't exist yet. Each update creates a new immutable `SkillVersion`. The parent `Skill` object tracks `default_version` (the active version) and `latest_version`.

**Skills endpoint:**`{FOUNDRY_PROJECT_ENDPOINT}/skills`

**Authentication:** Bearer token from `DefaultAzureCredential` with scope `https://ai.azure.com/.default`.

**Preview header:** All Skills API calls require `Foundry-Features: Skills=V1Preview`.

| Object | Key fields | Description |
| --- | --- | --- |
| `Skill` | `id`, `name`, `description`, `created_at`, `default_version`, `latest_version` | The skill container. `default_version` points to the active version. |
| `SkillVersion` | `id`, `skill_id`, `name`, `version`, `description`, `created_at` | An immutable snapshot of the skill content. |

Tip

For an end-to-end Python CRUD walkthrough, see the [`sample_skills_crud.py`](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/skills/sample_skills_crud.py) sample in the `azure-ai-projects` SDK. It shows how to create two versions, switch `default_version`, fetch, list, and delete.

### Create a skill version

When you create a version, you also create the parent skill if it doesn't already exist. To activate the new version in the same REST request, set `default` to `true` in the JSON body or multipart form. You can also change the active version later by using Update default version.

You can create a version in two ways: submit `inline_content` as JSON, or upload files as multipart form data. For multipart uploads, send one ZIP archive or individual files such as `SKILL.md`.

Both creation methods return HTTP 200 with a `SkillVersion` object. In the response, `id` identifies the new version, and `skill_id` identifies its parent skill. Use the skill name and the `version` string in subsequent requests for that version.

#### Option 1: Create from inline content (JSON)

Use this option when you want to supply the skill's `instructions` text directly without packaging a file.

::: zone pivot="rest-api"

```http
POST {endpoint}/skills/greeting/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json
Accept: application/json
Foundry-Features: Skills=V1Preview

{
  "default": true,
  "inline_content": {
    "description": "Generate a personalized greeting for the user.",
    "instructions": "You are a friendly greeting assistant. Keep greetings brief and warm."
  }
}
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import SkillInlineContent

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # Create skill version from inline content
    created = project.beta.skills.create(
        name="greeting",
        inline_content=SkillInlineContent(
            description="Generate a personalized greeting for the user.",
            instructions="You are a friendly greeting assistant. Keep greetings brief and warm.",
        ),
    )
    print(
        f"Created skill: {created.name} version: {created.version}"
    )
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
using Azure.AI.Projects.Agents;
using Azure.Identity;
using System.ClientModel.Primitives;

var projectEndpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT");
AgentAdministrationClientOptions options = new();
options.AddPolicy(new FeaturePolicy("Skills=V1Preview"), PipelinePosition.PerCall);
AgentAdministrationClient agentsClient = new(endpoint: new Uri(projectEndpoint), tokenProvider: new DefaultAzureCredential(), options: options);
ProjectAgentSkills skillsClient = agentsClient.GetAgentSkills();

SkillVersion created = skillsClient.CreateSkillVersion(
    name: "greeting",
    inlineContent: new SkillInlineContent(
        description: "Generate a personalized greeting for the user.",
        instructions: "You are a friendly greeting assistant. Keep greetings brief and warm."));
Console.WriteLine($"Created skill: {created.Name}, Id: {created.SkillId}");

// FeaturePolicy: inject the preview feature header on every request.
internal class FeaturePolicy(string feature) : PipelinePolicy
{
    public override void Process(PipelineMessage msg, IReadOnlyList<PipelinePolicy> pipeline, int idx)
    {
        msg.Request.Headers.Add("Foundry-Features", feature);
        ProcessNext(msg, pipeline, idx);
    }
    public override async ValueTask ProcessAsync(PipelineMessage msg, IReadOnlyList<PipelinePolicy> pipeline, int idx)
    {
        msg.Request.Headers.Add("Foundry-Features", feature);
        await ProcessNextAsync(msg, pipeline, idx);
    }
}
```

::: zone-end

::: zone pivot="javascript"

```javascript
import { DefaultAzureCredential } from "@azure/identity";
import { AIProjectClient } from "@azure/ai-projects";

// Create Foundry project client
const projectEndpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>";
const project = new AIProjectClient(projectEndpoint, new DefaultAzureCredential());

const skillVersion = await project.beta.skills.create("greeting", {
  inlineContent: {
    description: "Generate a personalized greeting for the user.",
    instructions: "You are a friendly greeting assistant. Keep greetings brief and warm.",
  },
});
console.log(`Created skill: ${skillVersion.name} version: ${skillVersion.version}`);
```

::: zone-end

::: zone pivot="azd"

Use the `azd ai skill` commands from the [Azure Developer CLI Foundry extensions](../install-cli-foundry-extensions.md).

**Prerequisites:**

```pwsh
azd extension install microsoft.foundry
azd auth login

azd ai project set "https://<account>.services.ai.azure.com/api/projects/<project>"
```

**Create the first version** with inline metadata:

```pwsh
azd ai skill create greeting `
  --description "Generate a personalized greeting for the user." `
  --instructions "You are a friendly greeting assistant. Keep greetings brief and warm." `
  --no-prompt
```

Or from a `SKILL.md` file. The `name:` field in the file must equal the positional argument:

```markdown
---
name: greeting
description: Generate a personalized greeting for the user.
---
# Greeting assistant

You are a friendly greeting assistant. Keep greetings brief and warm.
```

```pwsh
azd ai skill create greeting --file ./SKILL.md --no-prompt
```

**Add a new version** to an existing skill (auto-promoted to `default_version`):

```pwsh
azd ai skill update greeting --file ./SKILL.md --no-prompt

# Or with inline flags:
azd ai skill update greeting `
  --description "Updated description." `
  --instructions "Updated instructions." `
  --no-prompt
```

::: zone-end

::: zone pivot="vscode"

The Microsoft Foundry Toolkit for Visual Studio Code extension gives you two no-code ways to add a skill: browse the prebuilt catalog, or author a new skill in the editor.

**Add a prebuilt skill from the catalog**

1. Select **Foundry Toolkit** in the Activity Bar.
2. Under **Developer Tools** &gt; **Agent Dev Tools**, select **Tool Catalog**.
3. In the **Skills** section, select **Add** on a skill card to register it in your Foundry project.

The catalog displays ready-to-use skills grouped by category:

| Category | Skills |
| --- | --- |
| **Office documents** | `docx`, `pptx`, `xlsx`, `pdf` |
| **Design & creative** | `canvas-design`, `algorithmic-art`, `brand-guidelines`, `theme-factory` |
| **Writing & comms** | `doc-coauthoring`, `internal-comms`, `slack-gif-creator` |

**Author a new skill**

1. In the **Tools** view, open the **Skills** tab.
2. Select **Add skill** &gt; **Create skill**.
3. In the authoring panel, edit the `SKILL.md` template. Set the `name` and `description` in the YAML front matter, and define the instructions in the body.
4. Select **Create**.

::: zone-end

Example REST response (`SkillVersion` object):

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "skillver_abc123",
  "skill_id": "skill_abc123",
  "name": "greeting",
  "version": "1",
  "description": "Generate a personalized greeting for the user.",
  "created_at": 1741305600
}
```

#### Option 2: Create from a SKILL.md ZIP

Use multipart form upload when you have a `SKILL.md` file. The skill name comes from the `{name}` path parameter. Upload a single ZIP file or multiple individual files. The `SKILL.md` is parsed to populate the version description and instructions.

::: zone pivot="rest-api"

```http
POST {endpoint}/skills/greeting/versions?api-version=v1
Authorization: Bearer {token}
Content-Type: multipart/form-data; boundary=boundary
Accept: application/json
Foundry-Features: Skills=V1Preview

--boundary
Content-Disposition: form-data; name="files"; filename="SKILL.md"
Content-Type: text/markdown

<SKILL.md content>
--boundary
Content-Disposition: form-data; name="default"
Content-Type: text/plain

true
--boundary--
```

For multiple files, repeat the `files` form field and set each file's `filename` to its relative path within the skill directory.

::: zone-end

::: zone pivot="python"

```python
from pathlib import Path
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import CreateSkillVersionFromFilesBody

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # Create skill version from ZIP / SKILL.md file
    skill_zip_path = Path("greeting.zip")
    imported = project.beta.skills.create_from_files(
      "greeting",
      content=CreateSkillVersionFromFilesBody(
        files=[(skill_zip_path.name, skill_zip_path.read_bytes())]
      ),
    )
    print(
        f"Created skill: {imported.name} version: {imported.version}"
    )
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// See the FeaturePolicy class definition and client setup in the Create a skill section above.

using var uploadForm = new System.Net.Http.MultipartFormDataContent();
using var archivePart = new System.Net.Http.StreamContent(File.OpenRead("greeting.zip"));
archivePart.Headers.ContentType =
    new System.Net.Http.Headers.MediaTypeHeaderValue("application/zip");
uploadForm.Add(archivePart, "files", "greeting.zip");

using var uploadBody = System.ClientModel.BinaryContent.Create(
    BinaryData.FromBytes(await uploadForm.ReadAsByteArrayAsync()));
var uploadResult = skillsClient.CreateSkillVersionFromFiles(
    "greeting", uploadBody, uploadForm.Headers.ContentType!.ToString());
var imported = uploadResult.GetRawResponse().Content
    .ToObjectFromJson<System.Text.Json.JsonElement>();
Console.WriteLine(
    $"Created skill: {imported.GetProperty("name").GetString()} version: {imported.GetProperty("version").GetString()}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
import { readFileSync } from "fs";

const zipBytes = readFileSync("greeting.zip");
const skillVersion = await project.beta.skills.createFromFiles("greeting", {
  files: [{ contents: zipBytes, filename: "greeting.zip", contentType: "application/zip" }],
});
console.log(`Created skill: ${skillVersion.name} version: ${skillVersion.version}`);
```

::: zone-end

::: zone pivot="azd"

The CLI accepts a `.zip` archive or a directory containing `SKILL.md` at its root, plus any sibling assets. Directory input is packaged automatically:

```pwsh
azd ai skill create greeting --file ./skill-src --no-prompt
```

To publish updated content without losing prior versions, use `update`. It accepts the same four input forms as `create`: inline description and instructions, a `SKILL.md` file, a ZIP archive, or a directory:

```pwsh
azd ai skill update greeting --file ./greeting-v2.zip --no-prompt
```

The new version becomes the default. To select an earlier version without uploading content, use `azd ai skill update greeting --set-default-version <version>`.

Use `create --force` only when you intend to delete the existing skill and **all its versions** before recreating it.

To keep a skill in your project's deployment configuration rather than create it immediately, use:

```pwsh
azd ai skill add greeting --file ./skill-src
azd deploy greeting
```

`skill add` updates only the `azure.ai.skill` declaration in `azure.yaml`; deployment reconciles it with Foundry.

::: zone-end

::: zone pivot="vscode"

1. In the **Tools** view, open the **Skills** tab.
2. Select **Add skill** &gt; **Upload a skill**.
3. Select **Browse**, and then choose a skill file (`.md`) or a `.zip` folder that contains a `SKILL.md` file.
4. Select **Create**.

To replace an existing skill with a new version, select the **...** (more actions) menu in the skill's row, and then select **Replace**. Upload the updated file. For more information, see Delete a skill.

::: zone-end

Note

For ZIP uploads, the server extracts and validates the `SKILL.md` content. For individual file uploads, files are validated as-is.

Example REST response (`SkillVersion` object):

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "skillver_def456",
  "skill_id": "skill_def456",
  "name": "greeting",
  "version": "1",
  "description": "Generate a personalized greeting for the user.",
  "created_at": 1741305600
}
```

### List skills

::: zone pivot="rest-api"

```http
GET {endpoint}/skills?api-version=v1&limit=20&order=desc
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # List all skills in the project
    skills = list(project.beta.skills.list())
    print(f"Found {len(skills)} skill(s)")
    for skill in skills:
        print(f"  {skill.name} (default: {skill.default_version})")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// See the FeaturePolicy class definition and client setup in the Create a skill section above.

List<AgentsSkill> skills = [.. skillsClient.GetSkills()];
Console.WriteLine($"Found {skills.Count} skill(s).");
foreach (AgentsSkill item in skills)
{
    Console.WriteLine($"  - {item.Name} (default: {item.DefaultVersion})");
}
```

::: zone-end

::: zone pivot="javascript"

```javascript
const skills = project.beta.skills.list({ limit: 20, order: "desc" });
for await (const skill of skills) {
  console.log(`${skill.name} (default: ${skill.default_version})`);
}
```

::: zone-end

::: zone pivot="azd"

```pwsh
azd ai skill list -o table
```

::: zone-end

::: zone pivot="vscode"

In the **Tools** view, open the **Skills** tab to list every skill in your project. Each row shows the skill name, description, and default version, along with actions to use the skill in a toolbox, view it, or manage it.

::: zone-end

Example response:

```json
{
  "data": [
    {
      "id": "skill_abc123",
      "name": "greeting",
      "description": "Generate a personalized greeting for the user.",
      "created_at": 1741305600,
      "default_version": "1",
      "latest_version": "1"
    }
  ],
  "has_more": false,
  "first_id": "skill_abc123",
  "last_id": "skill_abc123"
}
```

Use `last_id` with the `after` query parameter for forward cursor-based pagination.

### Get a skill

::: zone pivot="rest-api"

```http
GET {endpoint}/skills/{name}?api-version=v1
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # Get skill by name
    skill = project.beta.skills.get(name="greeting")
    print(f"{skill.name}: default version {skill.default_version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// See the FeaturePolicy class definition and client setup in the Create a skill section above.

AgentsSkill skill = skillsClient.GetSkill(name: "greeting");
Console.WriteLine($"Retrieved skill: {skill.Name}, description: {skill.Description}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const skill = await project.beta.skills.get("greeting");
console.log(`${skill.name}: ${skill.description}`);
```

::: zone-end

::: zone pivot="azd"

```pwsh
azd ai skill show greeting
```

::: zone-end

::: zone pivot="vscode"

The **Skills** tab shows each skill's metadata, including its name, description, and default version. To open the skill content, select **View skill** in the skill's row.

::: zone-end

Returns the skill metadata. Returns HTTP 404 if the skill doesn't exist.

### Download skill content

Downloads the skill content as a ZIP archive. Use the default version endpoint to get the active version, or the version-specific endpoint to get a specific version.

::: zone pivot="rest-api"

```http
# Download default version content
GET {endpoint}/skills/{name}/content?api-version=v1
Authorization: Bearer {token}
Accept: application/zip
Foundry-Features: Skills=V1Preview

# Download a specific version's content
GET {endpoint}/skills/{name}/versions/1/content?api-version=v1
Authorization: Bearer {token}
Accept: application/zip
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
import tempfile
from datetime import datetime
from pathlib import Path
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"
download_folder = Path(tempfile.gettempdir()).resolve()

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # Download skill package
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    download_path = download_folder / f"greeting_{timestamp}.zip"
    download_path.write_bytes(
        b"".join(project.beta.skills.download_content("greeting"))
    )
    print(f"Downloaded skill package to: {download_path}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// See the FeaturePolicy class definition and client setup in the Create a skill section above.

string savePath = Path.GetFullPath("greeting.zip");
BinaryData content = skillsClient.GetSkillContent("greeting");
File.WriteAllBytes(savePath, content.ToArray());
Console.WriteLine($"Skill saved to: {savePath}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
import { createWriteStream } from "node:fs";
import { pipeline } from "node:stream/promises";

// For a specific version, use downloadVersion(name, version).
const response = await project.beta.skills.download("greeting");
if (!response.readableStreamBody) {
  throw new Error("The skill download response has no readable stream.");
}
await pipeline(response.readableStreamBody, createWriteStream("greeting.zip"));
console.log("Downloaded skill package to greeting.zip");
```

::: zone-end

::: zone pivot="azd"

Default mode extracts the skill into a directory (defaults to `./.agents/skills/<name>/`):

```pwsh
# Default version
azd ai skill download greeting --output-dir ./downloaded --no-prompt

# A specific version
azd ai skill download greeting --version 2 --output-dir ./downloaded-v2 --no-prompt
```

Raw mode keeps the original `.zip` archive untouched:

```pwsh
azd ai skill download greeting --raw --output-dir ./downloaded-raw --no-prompt
```

Pass `--force` to overwrite existing files in the output directory.

::: zone-end

::: zone pivot="vscode"

In the **Skills** tab, select **View skill** in the skill's row. A multi-file skill downloads as a `.zip` archive; a single-file skill opens directly in the editor.

::: zone-end

Note

The response body is a binary ZIP archive (`Content-Type: application/zip`).

### Delete a skill

::: zone pivot="rest-api"

```http
DELETE {endpoint}/skills/{name}?api-version=v1
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Create Foundry project client
endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    # Delete skill
    deleted = project.beta.skills.delete(name="greeting")
    print(f"Deleted skill: {deleted}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
// See the FeaturePolicy class definition and client setup in the Create a skill section above.

skillsClient.DeleteSkill("greeting");
Console.WriteLine("Skill deleted.");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const result = await project.beta.skills.delete("greeting");
console.log(`Deleted: ${result.name} (${result.deleted})`);
```

::: zone-end

::: zone pivot="azd"

```pwsh
azd ai skill delete greeting --force
```

::: zone-end

::: zone pivot="vscode"

In the **Skills** tab, select the **...** (more actions) menu in the skill's row, and then select **Delete**. The same menu includes **Replace**, which uploads a new version of the skill.

[![Screenshot of the more actions menu in the Skills tab showing the Replace and Delete options for a skill.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/skills/skills-vs-code-replace-delete.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/skills/skills-vs-code-replace-delete.png#lightbox)

::: zone-end

Returns HTTP 200 on success:

```json
{
  "id": "skill_abc123",
  "name": "greeting",
  "deleted": true
}
```

### List skill versions

::: zone pivot="rest-api"

```http
GET {endpoint}/skills/{name}/versions?api-version=v1
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    versions = list(project.beta.skills.list_versions("greeting"))
    for v in versions:
        print(f"  {v.name} version: {v.version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
List<SkillVersion> versions = [.. skillsClient.GetSkillVersions("greeting")];
foreach (var v in versions)
    Console.WriteLine($"  {v.Name} version: {v.Version}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const versions = project.beta.skills.listVersions("greeting");
for await (const v of versions) {
  console.log(`  ${v.name} version: ${v.version}`);
}
```

::: zone-end

::: zone pivot="vscode"

The **Default Version** dropdown in the **Skills** tab lists a skill's available versions. For full version metadata, use the REST API, Python, .NET, or JavaScript tab.

::: zone-end

Example response:

```json
{
  "data": [
    {
      "id": "skillver_abc123",
      "skill_id": "skill_abc123",
      "name": "greeting",
      "version": "1",
      "description": "Generate a personalized greeting for the user.",
      "created_at": 1741305600
    }
  ],
  "has_more": false
}
```

### Get a skill version

::: zone pivot="rest-api"

```http
GET {endpoint}/skills/{name}/versions/1?api-version=v1
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    v = project.beta.skills.get_version(name="greeting", version="1")
    print(f"{v.name} version: {v.version}, description: {v.description}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
SkillVersion v = skillsClient.GetSkillVersion("greeting", "1");
Console.WriteLine($"{v.Name} version: {v.Version}, description: {v.Description}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const v = await project.beta.skills.getVersion("greeting", "1");
console.log(`${v.name} version: ${v.version}`);
```

::: zone-end

::: zone pivot="vscode"

To inspect a specific skill version, use the REST API, Python, .NET, or JavaScript tab.

::: zone-end

### Delete a skill version

To inspect a specific skill version, use the REST API, Python, .NET, or JavaScript tab.

::: zone pivot="rest-api"

```http
DELETE {endpoint}/skills/{name}/versions/1?api-version=v1
Authorization: Bearer {token}
Accept: application/json
Foundry-Features: Skills=V1Preview
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    result = project.beta.skills.delete_version("greeting", "1")
    print(f"Deleted version: {result.version} ({result.deleted})")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
skillsClient.DeleteSkillVersion("greeting", "1");
Console.WriteLine("Skill version deleted.");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const result = await project.beta.skills.deleteVersion("greeting", "1");
console.log(`Deleted version: ${result.version} (${result.deleted})`);
```

::: zone-end

::: zone pivot="vscode"

To delete a specific skill version, use the REST API, Python, .NET, or JavaScript tab.

::: zone-end

Returns HTTP 200 on success:

```json
{
  "id": "skillver_abc123",
  "name": "greeting",
  "deleted": true,
  "version": "1"
}
```

### Update default version

Change which version the skill resolves to by default. Toolbox references that omit `version` follow `default_version`. Existing prompt-agent versions keep their resolved skill versions; create a new agent version to use a new default.

::: zone pivot="rest-api"

```http
POST {endpoint}/skills/{name}?api-version=v1
Authorization: Bearer {token}
Content-Type: application/json
Accept: application/json
Foundry-Features: Skills=V1Preview

{
  "default_version": "2"
}
```

::: zone-end

::: zone pivot="python"

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project>"

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential, allow_preview=True
    ) as project,
):
    result = project.beta.skills.update("greeting", default_version="2")
    print(f"New default version: {result.default_version}")
```

::: zone-end

::: zone pivot="dotnet"

```csharp
#pragma warning disable AAIP001
AgentsSkill updated = skillsClient.UpdateDefaultVersion("greeting", "2");
Console.WriteLine($"New default version: {updated.DefaultVersion}");
```

::: zone-end

::: zone pivot="javascript"

```javascript
const result = await project.beta.skills.update("greeting", "2");
console.log(`New default version: ${result.default_version}`);
```

::: zone-end

::: zone pivot="azd"

```pwsh
azd ai skill update greeting --set-default-version 2 --no-prompt
```

`--set-default-version` is a metadata-only repoint — no upload, no new version. Use it to roll back (or forward) without touching skill content.

::: zone-end

::: zone pivot="vscode"

In the **Skills** tab, use the **Default Version** dropdown in the skill's row to select a different default version. This changes the skill's `default_version` without changing the content of existing versions.

::: zone-end

## Use skills in a hosted agent

In **direct injection** mode, you download skills from the Foundry Skills API into your agent project directory. The agent reads the `SKILL.md` files at startup and injects their content as extra system instructions for each session. This mode works without a toolbox. Use it when you want to bundle specific skill versions with your agent code.

For the alternative mode — where skills and tools share a single discoverable endpoint that any MCP client can reach — see Attach skills to a toolbox (preview).

The following walkthrough uses a [GitHub Copilot SDK sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/bring-your-own/invocations/github-copilot) that reads `SKILL.md` files from a local `skills/` directory. Use the Download skill content operation to pull skills from Foundry into this directory.

Note

This sample requires a GitHub fine-grained personal access token (PAT) with **Copilot requests: Read-only** permission. Create one at https://github.com/settings/personal-access-tokens/new. Classic tokens (`ghp_`) aren't supported. Store the PAT in an approved secret store, never commit or log it, set the shortest practical expiration, and revoke it when you finish testing.

### Initialize the agent project

Scaffold the project from the sample's `azure.yaml`:

```bash
azd ai agent init -t https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/bring-your-own/invocations/github-copilot/azure.yaml
```

Set the required GitHub token:

```bash
azd env set GITHUB_TOKEN="<github-fine-grained-pat>"
```

The scaffolded project includes a root `azure.yaml`, agent code, configuration files, and a sample `joke` skill:

```
|-- azure.yaml
`-- src/
    `-- <agent-name>/
        |-- main.py          # agent code that loads skills via CopilotClient
        |-- requirements.txt
        `-- skills/
            `-- joke/
                `-- SKILL.md # bundled sample skill
```

In `main.py`, the `skill_directories` parameter tells the Copilot SDK where to find skill files. Any `SKILL.md` in a subdirectory of `skills/` is loaded as extra instructions when a session starts.

### Populate skills from Foundry

Use the Download skill content operation to pull the greeting skill from Foundry. Extract the `SKILL.md` from the downloaded ZIP and save it to `skills/greeting/SKILL.md`:

```bash
mkdir skills/greeting
```

If you haven't stored the greeting skill in Foundry yet, copy the skill content from Author a skill directly into `skills/greeting/SKILL.md`.

The project now includes both skills:

```
|-- azure.yaml
`-- src/
    `-- <agent-name>/
        |-- main.py
        |-- requirements.txt
        `-- skills/
            |-- greeting/
            |   `-- SKILL.md # your greeting skill
            `-- joke/
                `-- SKILL.md
```

### Run and test locally

Start the agent:

```bash
azd ai agent run
```

In a separate terminal, test the greeting skill:

```bash
azd ai agent invoke --local '{"input": "Hi, my name is Alex!"}'
```

Tip

On PowerShell, escape the inner quotes: `azd ai agent invoke --local '{\"input\": \"Hi, my name is Alex!\"}'`

### Deploy and test remotely

Create Azure resources and deploy the agent:

```bash
azd provision
azd deploy
```

Test the deployed agent on Foundry:

```bash
azd ai agent invoke '{"input": "Hi, my name is Alex!"}'
```

## Troubleshooting

For a toolbox skill that is discovered but can't be read, follow [Verify hosted skill access](toolbox.md#verify-hosted-skill-access). For a shell-availability error during toolbox discovery, [inspect the saved toolbox sources](toolbox.md#troubleshoot). Don't enable shell just to load top-level skill references.

| Issue | Resolution |
| --- | --- |
| Skill creation reports an invalid payload. | Confirm that `SKILL.md` contains unquoted `name` and `description` values. Use lowercase letters, numbers, and hyphens for `name`. Make the file name match the skill name supplied to the CLI. |
| The upload has an unsupported archive or file shape. | Upload a ZIP file that contains a `SKILL.md` file, or upload supported individual files. For the CLI, compress a folder before upload. Use `create --force` instead of `update` to replace a skill from a ZIP file. |
| A create or update operation conflicts with an existing version. | Treat versions as immutable. Create a new version, use numeric version strings such as `"1"` and `"2"`, and set `default_version` to an existing version. |
| A version can't be deleted because it's the default or is in use. | Set another version as `default_version`, then remove or update toolbox and agent references to the version before you retry deletion. |
| Skills API operations can't reach the project. | Review your network setup. For private networking, see [Set up private networking for Foundry Agent Service](../virtual-networks.md). |
| A toolbox client doesn't discover an attached skill. | Confirm that the skill and toolbox are in the same Foundry project, publish the toolbox version after imperative `azd` changes, and use a client that supports the MCP Skills extension. |
| A hosted agent doesn't load a downloaded skill. | Extract the package so each skill is in its own subdirectory, such as `skills/greeting/SKILL.md`, and restart the agent so it reads the skill at startup. |