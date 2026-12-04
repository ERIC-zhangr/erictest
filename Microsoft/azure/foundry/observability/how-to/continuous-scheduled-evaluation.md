# Set up continuous and scheduled evaluation for agents - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/continuous-scheduled-evaluation

Evaluate your agent's production quality on an ongoing basis by using evaluation rules in Microsoft Foundry:

- **Scheduled evaluation** runs on a fixed schedule. It can evaluate the agent's recent traces, or send a fixed set of queries to the agent and score its responses.
- **Continuous evaluation** evaluates agent responses as they complete.

Results appear on the **Evaluations** page and in the evaluation charts on the agent's **Monitor** tab. For the dashboard, see [Monitor agents with the Agent Monitoring Dashboard](how-to-monitor-agents-dashboard.md).

## Prerequisites

- A [Foundry project](../../how-to/create-projects.md) with an [Application Insights resource](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview) connected. See [Set up tracing in Microsoft Foundry](trace-agent-setup.md).
- An [agent](../../agents/overview.md), or permissions to create one.
- A model deployment to use as the judge model for AI-assisted evaluators.
- **Owner** or **User Access Administrator** on the Foundry resource, so you can assign roles to the project's managed identity.
- For the SDK steps: Python 3.10 or later, the [.NET SDK](https://dotnet.microsoft.com/download), or Node.js 22 or later.

## Install the SDK

# [Python](#tab/python)
```bash
pip install "azure-ai-projects>=2.11.0" azure-identity python-dotenv
```

# [C#](#tab/csharp)
```bash
dotnet add package Azure.AI.Projects --prerelease
dotnet add package Azure.AI.Projects.Agents
dotnet add package Azure.AI.Extensions.OpenAI
dotnet add package Azure.Identity
```

# [JavaScript/TypeScript](#tab/javascript)
```bash
npm install @azure/ai-projects @azure/identity dotenv
```

# [Foundry portal](#tab/portal)
No installation is needed. Sign in to the [Foundry portal](https://ai.azure.com) and open your project.

---

Set these environment variables with your own values:

- `AZURE_AI_PROJECT_ENDPOINT`: The Foundry project endpoint, as found on the project overview page in the Foundry portal.
- `AZURE_AI_AGENT_NAME`: The name of the agent to use for evaluation.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: The deployment name of the model.

## Assign permissions

To enable evaluation rules, assign the project managed identity the **Foundry User** role.

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

For all evaluation rule role requirements, see [Set up permissions for evaluation workflows](evaluation-permissions.md#find-the-roles-for-your-workflow).

1. In the Azure portal, open the resource for your Foundry project.
2. Select **Access control (IAM)**, and then select **Add**.
3. Create a role assignment for **Foundry User**.
4. For the member, select your Foundry project's managed identity.

## Create an agent

# [Python](#tab/python)
```python
import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    PromptAgentDefinition,
)

load_dotenv()

endpoint = os.environ["AZURE_AI_PROJECT_ENDPOINT"]

# Later sections reuse these clients and the agent.
credential = DefaultAzureCredential()
project_client = AIProjectClient(endpoint=endpoint, credential=credential)
openai_client = project_client.get_openai_client()

agent = project_client.agents.create_version(
    agent_name=os.environ["AZURE_AI_AGENT_NAME"],
    definition=PromptAgentDefinition(
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        instructions="You are a helpful assistant that answers general questions",
    ),
)
print(f"Agent created (id: {agent.id}, name: {agent.name}, version: {agent.version})")
```

References: [AIProjectClient](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.aiprojectclient), [DefaultAzureCredential](https://learn.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential)

# [C#](#tab/csharp)
```csharp
using System.ClientModel;
using System.ClientModel.Primitives;
using System.Text.Json;
using Azure.AI.Projects;
using Azure.AI.Projects.Agents;
using Azure.AI.Projects.Evaluation;
using Azure.AI.Extensions.OpenAI;
using Azure.Identity;
using OpenAI.Evals;

var endpoint = Environment.GetEnvironmentVariable("AZURE_AI_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("AZURE_AI_PROJECT_ENDPOINT environment variable is not set.");

AIProjectClient projectClient = new(new Uri(endpoint), new DefaultAzureCredential());
#pragma warning disable OPENAI001 // Suppress experimental API warning for EvaluationClient (preview)
EvaluationClient evaluationClient = projectClient.ProjectOpenAIClient.GetEvaluationClient();
#pragma warning restore OPENAI001

DeclarativeAgentDefinition agentDefinition = new(
    model: Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME"))
{
    Instructions = "You are a helpful assistant that answers general questions",
};

ProjectsAgentVersion agentVersion = await projectClient.AgentAdministrationClient.CreateAgentVersionAsync(
    agentName: Environment.GetEnvironmentVariable("AZURE_AI_AGENT_NAME"),
    options: new(agentDefinition));

Console.WriteLine(
    $"Agent created (id: {agentVersion.Id}, name: {agentVersion.Name}," +
    $" version: {agentVersion.Version})");
```

References: [AIProjectClient](https://learn.microsoft.com/en-us/dotnet/api/azure.ai.projects.aiprojectclient), [DefaultAzureCredential](https://learn.microsoft.com/en-us/dotnet/api/azure.identity.defaultazurecredential)

# [JavaScript/TypeScript](#tab/javascript)
```javascript
import { DefaultAzureCredential } from "@azure/identity";
import { AIProjectClient } from "@azure/ai-projects";
import "dotenv/config";

const endpoint = process.env["AZURE_AI_PROJECT_ENDPOINT"] || "";

const project = new AIProjectClient(endpoint, new DefaultAzureCredential());
const openAIClient = project.getOpenAIClient();

const agent = await project.agents.createVersion(
  process.env["AZURE_AI_AGENT_NAME"] || "",
  {
    kind: "prompt",
    model: process.env["AZURE_AI_MODEL_DEPLOYMENT_NAME"] || "",
    instructions: "You are a helpful assistant that answers general questions",
  },
);
console.log(
  `Agent created (id: ${agent.id}, name: ${agent.name}, version: ${agent.version})`,
);
```

References: [AIProjectClient class](https://learn.microsoft.com/en-us/javascript/api/@azure/ai-projects/aiprojectclient), [DefaultAzureCredential class](https://learn.microsoft.com/en-us/javascript/api/@azure/identity/defaultazurecredential)

# [Foundry portal](#tab/portal)
1. Open the [Foundry portal](https://ai.azure.com) and go to your project.
2. On the **Build** page, select **Agents**.
3. Use the agent creation wizard to create an agent.

---

## Create a recurring evaluation

Scheduled and continuous evaluations are both evaluation rules. A scheduled rule uses a timer trigger, and a continuous rule runs when agent responses complete. The following examples target a Foundry agent by name. For an [external agent](../../agents/how-to/register-external-agent.md), use a scheduled trace evaluation and set `agent_id` to the agent's `otel_agent_id` in the trace source instead of `agent_name`. Continuous evaluation runs when Foundry agent responses complete, so it doesn't apply to external agents.

# [Python](#tab/python)
The following examples continue from the previous section, which creates `project_client`, `openai_client`, and `agent`.

**Scheduled trace evaluation**: Evaluate up to 10 of the agent's traces every hour.

```python
import time
from azure.ai.projects.models import (
    EvaluationRule,
    EvaluationRuleEventType,
    HourlyRecurrenceSchedule,
    RecurrenceTrigger,
    ScheduleProvisioningStatus,
    TraceEvaluationRuleAction,
    TracesEvalRunDataSource,
)

model_deployment_name = os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"]
PENDING_STATUSES = (ScheduleProvisioningStatus.CREATING, ScheduleProvisioningStatus.UPDATING)

trace_eval = openai_client.evals.create(
    name="Scheduled Trace Evaluation",
    data_source_config={"type": "azure_ai_source", "scenario": "traces"},  # type: ignore
    testing_criteria=[  # type: ignore
        {
            "type": "azure_ai_evaluator",
            "name": "coherence",
            "evaluator_name": "builtin.coherence",
            "initialization_parameters": {"deployment_name": model_deployment_name},
            "data_mapping": {"query": "{{item.query}}", "response": "{{item.response}}"},
        }
    ],
)

trace_eval_rule = project_client.evaluation_rules.create_or_update(
    id="my-trace-eval-rule",
    evaluation_rule=EvaluationRule(
        display_name="My Trace Eval Rule",
        description="An eval rule that evaluates agent traces every hour",
        action=TraceEvaluationRuleAction(
            eval_id=trace_eval.id,
            source=TracesEvalRunDataSource(agent_name=agent.name, max_traces=10),
        ),
        event_type=EvaluationRuleEventType.TIMER_TRIGGER,
        schedule=RecurrenceTrigger(interval=1, schedule=HourlyRecurrenceSchedule()),
        enabled=True,
    ),
)

# The schedule is provisioned in the background.
# Wait for it before you update or delete the rule.
while trace_eval_rule.provisioning_status in PENDING_STATUSES:
    time.sleep(5)
    trace_eval_rule = project_client.evaluation_rules.get(id=trace_eval_rule.id)
print(f"Trace Evaluation Rule provisioning status: {trace_eval_rule.provisioning_status}")
```

**Scheduled dataset evaluation**: Every day at 9 AM UTC, send a fixed set of queries to the agent and score its responses. The evaluator reads the agent's response from `sample.output_text`.

```python
from azure.ai.projects.models import (
    AzureAIAgentTargetParam,
    DailyRecurrenceSchedule,
    DatasetEvaluationRuleAction,
    TargetCompletionEvalRunDataSource,
)
from openai.types.evals.create_eval_completions_run_data_source_param import (
    SourceFileContent,
    SourceFileContentContent,
)

dataset_eval = openai_client.evals.create(
    name="Scheduled Agent Evaluation",
    data_source_config={  # type: ignore
        "type": "custom",
        "item_schema": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
        },
        "include_sample_schema": True,
    },
    testing_criteria=[  # type: ignore
        {
            "type": "azure_ai_evaluator",
            "name": "coherence",
            "evaluator_name": "builtin.coherence",
            "initialization_parameters": {"deployment_name": model_deployment_name},
            "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_text}}"},
        }
    ],
)

agent_queries = TargetCompletionEvalRunDataSource(
    type="azure_ai_target_completions",
    source=SourceFileContent(
        type="file_content",
        content=[
            SourceFileContentContent(item={"query": "How many days are in a leap year?"}),
            SourceFileContentContent(item={"query": "How many legs does a spider have?"}),
        ],
    ),
    input_messages={
        "type": "template",  # type: ignore
        "template": [
            {"type": "message", "role": "user", "content": {"type": "input_text", "text": "{{item.query}}"}}
        ],
    },
    target=AzureAIAgentTargetParam(type="azure_ai_agent", name=agent.name, version=agent.version),
)

dataset_eval_rule = project_client.evaluation_rules.create_or_update(
    id="my-dataset-eval-rule",
    evaluation_rule=EvaluationRule(
        display_name="My Agent Dataset Eval Rule",
        description="An eval rule that evaluates an agent on a fixed set of queries every day",
        action=DatasetEvaluationRuleAction(eval_id=dataset_eval.id, source=agent_queries),
        event_type=EvaluationRuleEventType.TIMER_TRIGGER,
        schedule=RecurrenceTrigger(interval=1, schedule=DailyRecurrenceSchedule(hours=[9]), time_zone="UTC"),
        enabled=True,
    ),
)

while dataset_eval_rule.provisioning_status in PENDING_STATUSES:
    time.sleep(5)
    dataset_eval_rule = project_client.evaluation_rules.get(id=dataset_eval_rule.id)
print(f"Dataset Evaluation Rule provisioning status: {dataset_eval_rule.provisioning_status}")
```

To pause a scheduled rule without deleting it, set `enabled` to `False`, call `create_or_update` again, and wait for provisioning to finish.

**Continuous evaluation**: Evaluate agent responses as they complete.

```python
from azure.ai.projects.models import (
    ContinuousEvaluationRuleAction,
    EvaluationRuleFilter,
)

continuous_eval = openai_client.evals.create(
    name="Continuous Evaluation",
    data_source_config={"type": "azure_ai_source", "scenario": "responses"},  # type: ignore
    testing_criteria=[  # type: ignore
        {"type": "azure_ai_evaluator", "name": "violence_detection", "evaluator_name": "builtin.violence"}
    ],
)

continuous_eval_rule = project_client.evaluation_rules.create_or_update(
    id="my-continuous-eval-rule",
    evaluation_rule=EvaluationRule(
        display_name="My Continuous Eval Rule",
        description="An eval rule that runs on agent response completions",
        action=ContinuousEvaluationRuleAction(eval_id=continuous_eval.id, max_hourly_runs=100),
        event_type=EvaluationRuleEventType.RESPONSE_COMPLETED,
        filter=EvaluationRuleFilter(agent_name=agent.name),
        enabled=True,
    ),
)
print(f"Continuous Evaluation Rule created (id: {continuous_eval_rule.id})")
```

References: [EvaluationRuleEventType](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.evaluationruleeventtype), [EvaluationRule](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.evaluationrule)

# [C#](#tab/csharp)
The following examples continue from the previous section, which creates `projectClient`, `evaluationClient`, and `agentVersion`.

**Scheduled trace evaluation**: Evaluate up to 10 of the agent's traces every hour.

```csharp
string modelDeploymentName = Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME");

// Create an evaluation and return its ID.
async Task<string> CreateEvaluationAsync(object config)
{
    using BinaryContent content = BinaryContent.Create(BinaryData.FromObjectAsJson(config));
    ClientResult result = await evaluationClient.CreateEvaluationAsync(content);
    using JsonDocument doc = JsonDocument.Parse(result.GetRawResponse().Content);
    return doc.RootElement.GetProperty("id").GetString()!;
}

// Wait until the rule's schedule finishes provisioning.
async Task<EvaluationRule> WaitForProvisioningAsync(string ruleId)
{
    EvaluationRule rule = await projectClient.EvaluationRules.GetAsync(ruleId);
    while (rule.ProvisioningStatus == ScheduleProvisioningStatus.Creating
        || rule.ProvisioningStatus == ScheduleProvisioningStatus.Updating)
    {
        await Task.Delay(TimeSpan.FromSeconds(5));
        rule = await projectClient.EvaluationRules.GetAsync(ruleId);
    }
    return rule;
}

string traceEvaluationId = await CreateEvaluationAsync(new
{
    name = "Scheduled Trace Evaluation",
    data_source_config = new { type = "azure_ai_source", scenario = "traces" },
    testing_criteria = new[]
    {
        new
        {
            type = "azure_ai_evaluator",
            name = "coherence",
            evaluator_name = "builtin.coherence",
            initialization_parameters = new { deployment_name = modelDeploymentName },
            data_mapping = new { query = "{{item.query}}", response = "{{item.response}}" },
        },
    },
});

TracesEvalRunDataSource traceSource = new()
{
    AgentName = agentVersion.Name,
    MaxTraces = 10,
};
TraceEvaluationRuleAction traceAction = new(
    evalId: traceEvaluationId,
    source: ModelReaderWriter.Write(traceSource, ModelReaderWriterOptions.Json));
EvaluationRule traceRule = new(
    action: traceAction,
    eventType: EvaluationRuleEventType.TimerTrigger,
    enabled: true)
{
    DisplayName = "My Trace Eval Rule",
    Description = "An eval rule that evaluates agent traces every hour",
    Schedule = new RecurrenceTrigger(interval: 1, schedule: new HourlyRecurrenceSchedule()),
};

EvaluationRule traceEvalRule = await projectClient.EvaluationRules.CreateOrUpdateAsync(
    id: "my-trace-eval-rule",
    evaluationRule: traceRule);
traceEvalRule = await WaitForProvisioningAsync(traceEvalRule.Id);
Console.WriteLine($"Trace evaluation rule provisioning status: {traceEvalRule.ProvisioningStatus}");
```

**Scheduled dataset evaluation**: Every day at 9 AM UTC, send a fixed set of queries to the agent and score its responses. The evaluator reads the agent's response from `sample.output_text`.

```csharp
string datasetEvaluationId = await CreateEvaluationAsync(new
{
    name = "Scheduled Agent Evaluation",
    data_source_config = new
    {
        type = "custom",
        item_schema = new
        {
            type = "object",
            properties = new { query = new { type = "string" } },
            required = new[] { "query" },
        },
        include_sample_schema = true,
    },
    testing_criteria = new[]
    {
        new
        {
            type = "azure_ai_evaluator",
            name = "coherence",
            evaluator_name = "builtin.coherence",
            initialization_parameters = new { deployment_name = modelDeploymentName },
            data_mapping = new { query = "{{item.query}}", response = "{{sample.output_text}}" },
        },
    },
});

BinaryData agentQueries = BinaryData.FromObjectAsJson(new
{
    type = "azure_ai_target_completions",
    source = new
    {
        type = "file_content",
        content = new[]
        {
            new { item = new { query = "How many days are in a leap year?" } },
            new { item = new { query = "How many legs does a spider have?" } },
        },
    },
    input_messages = new
    {
        type = "template",
        template = new[]
        {
            new
            {
                type = "message",
                role = "user",
                content = new { type = "input_text", text = "{{item.query}}" },
            },
        },
    },
    target = new
    {
        type = "azure_ai_agent",
        name = agentVersion.Name,
        version = agentVersion.Version,
    },
});

DatasetEvaluationRuleAction datasetAction = new(
    evalId: datasetEvaluationId,
    source: agentQueries);
EvaluationRule datasetRule = new(
    action: datasetAction,
    eventType: EvaluationRuleEventType.TimerTrigger,
    enabled: true)
{
    DisplayName = "My Agent Dataset Eval Rule",
    Description = "An eval rule that evaluates an agent on a fixed set of queries every day",
    Schedule = new RecurrenceTrigger(interval: 1, schedule: new DailyRecurrenceSchedule(hours: [9]))
    {
        TimeZone = "UTC",
    },
};

EvaluationRule datasetEvalRule = await projectClient.EvaluationRules.CreateOrUpdateAsync(
    id: "my-dataset-eval-rule",
    evaluationRule: datasetRule);
datasetEvalRule = await WaitForProvisioningAsync(datasetEvalRule.Id);
Console.WriteLine($"Dataset evaluation rule provisioning status: {datasetEvalRule.ProvisioningStatus}");
```

To pause a scheduled rule without deleting it, set `Enabled` to `false`, call `CreateOrUpdateAsync` again, and wait for provisioning to finish.

**Continuous evaluation**: Evaluate agent responses as they complete.

```csharp
string continuousEvaluationId = await CreateEvaluationAsync(new
{
    name = "Continuous Evaluation",
    data_source_config = new { type = "azure_ai_source", scenario = "responses" },
    testing_criteria = new[]
    {
        new
        {
            type = "azure_ai_evaluator",
            name = "violence_detection",
            evaluator_name = "builtin.violence",
        },
    },
});

ContinuousEvaluationRuleAction continuousAction = new(continuousEvaluationId)
{
    MaxHourlyRuns = 100,
};
EvaluationRule continuousRule = new(
    action: continuousAction,
    eventType: EvaluationRuleEventType.ResponseCompleted,
    enabled: true)
{
    Filter = new EvaluationRuleFilter(agentName: agentVersion.Name),
    DisplayName = "My Continuous Eval Rule",
    Description = "An eval rule that runs on agent response completions",
};

EvaluationRule continuousEvalRule = await projectClient.EvaluationRules.CreateOrUpdateAsync(
    id: "my-continuous-eval-rule",
    evaluationRule: continuousRule);
Console.WriteLine($"Continuous evaluation rule created (id: {continuousEvalRule.Id})");
```

References: [EvaluationRuleEventType](https://learn.microsoft.com/en-us/dotnet/api/azure.ai.projects.evaluation.evaluationruleeventtype), [EvaluationRule](https://learn.microsoft.com/en-us/dotnet/api/azure.ai.projects.evaluation.evaluationrule)

# [JavaScript/TypeScript](#tab/javascript)
The following examples continue from the previous section, which creates `project`, `openAIClient`, and `agent`.

**Scheduled trace evaluation**: Evaluate up to 10 of the agent's traces every hour.

```javascript
const modelDeploymentName = process.env["AZURE_AI_MODEL_DEPLOYMENT_NAME"] || "";
const pendingStatuses = ["Creating", "Updating"];
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const traceEval = await openAIClient.evals.create({
  name: "Scheduled Trace Evaluation",
  data_source_config: { type: "azure_ai_source", scenario: "traces" },
  testing_criteria: [
    {
      type: "azure_ai_evaluator",
      name: "coherence",
      evaluator_name: "builtin.coherence",
      initialization_parameters: { deployment_name: modelDeploymentName },
      data_mapping: { query: "{{item.query}}", response: "{{item.response}}" },
    },
  ],
});

let traceEvalRule = await project.evaluationRules.createOrUpdate(
  "my-trace-eval-rule",
  {
    displayName: "My Trace Eval Rule",
    description: "An eval rule that evaluates agent traces every hour",
    action: {
      type: "traceEvaluation",
      evalId: traceEval.id,
      source: { type: "azure_ai_traces", agent_name: agent.name, max_traces: 10 },
    },
    eventType: "timerTrigger",
    schedule: { type: "Recurrence", interval: 1, schedule: { type: "Hourly" } },
    enabled: true,
  },
);

// The schedule is provisioned in the background.
// Wait for it before you update or delete the rule.
while (pendingStatuses.includes(traceEvalRule.provisioningStatus)) {
  await sleep(5000);
  traceEvalRule = await project.evaluationRules.get(traceEvalRule.id);
}
console.log(
  `Trace Evaluation Rule provisioning status: ${traceEvalRule.provisioningStatus}`,
);
```

**Scheduled dataset evaluation**: Every day at 9 AM UTC, send a fixed set of queries to the agent and score its responses. The evaluator reads the agent's response from `sample.output_text`.

```javascript
const datasetEval = await openAIClient.evals.create({
  name: "Scheduled Agent Evaluation",
  data_source_config: {
    type: "custom",
    item_schema: {
      type: "object",
      properties: { query: { type: "string" } },
      required: ["query"],
    },
    include_sample_schema: true,
  },
  testing_criteria: [
    {
      type: "azure_ai_evaluator",
      name: "coherence",
      evaluator_name: "builtin.coherence",
      initialization_parameters: { deployment_name: modelDeploymentName },
      data_mapping: { query: "{{item.query}}", response: "{{sample.output_text}}" },
    },
  ],
});

const agentQueries = {
  type: "azure_ai_target_completions",
  source: {
    type: "file_content",
    content: [
      { item: { query: "How many days are in a leap year?" } },
      { item: { query: "How many legs does a spider have?" } },
    ],
  },
  input_messages: {
    type: "template",
    template: [
      {
        type: "message",
        role: "user",
        content: { type: "input_text", text: "{{item.query}}" },
      },
    ],
  },
  target: { type: "azure_ai_agent", name: agent.name, version: agent.version },
};

let datasetEvalRule = await project.evaluationRules.createOrUpdate(
  "my-dataset-eval-rule",
  {
    displayName: "My Agent Dataset Eval Rule",
    description: "An eval rule that evaluates an agent on a fixed set of queries every day",
    action: { type: "datasetEvaluation", evalId: datasetEval.id, source: agentQueries },
    eventType: "timerTrigger",
    schedule: {
      type: "Recurrence",
      interval: 1,
      schedule: { type: "Daily", hours: [9] },
      timeZone: "UTC",
    },
    enabled: true,
  },
);

while (pendingStatuses.includes(datasetEvalRule.provisioningStatus)) {
  await sleep(5000);
  datasetEvalRule = await project.evaluationRules.get(datasetEvalRule.id);
}
console.log(
  `Dataset Evaluation Rule provisioning status: ${datasetEvalRule.provisioningStatus}`,
);
```

To pause a scheduled rule without deleting it, set `enabled` to `false`, call `createOrUpdate` again, and wait for provisioning to finish.

**Continuous evaluation**: Evaluate agent responses as they complete.

```javascript
const dataSourceConfig = { type: "azure_ai_source", scenario: "responses" };
const testingCriteria = [
  {
    type: "azure_ai_evaluator",
    name: "violence_detection",
    evaluator_name: "builtin.violence",
  },
];

const continuousEval = await openAIClient.evals.create({
  name: "Continuous Evaluation",
  data_source_config: dataSourceConfig,
  testing_criteria: testingCriteria,
});
console.log(
  `Evaluation created (id: ${continuousEval.id}, name: ${continuousEval.name})`,
);

// Create a continuous evaluation rule that runs on agent response
// completions
const continuousEvalRule = await project.evaluationRules.createOrUpdate(
  "my-continuous-eval-rule",
  {
    displayName: "My Continuous Eval Rule",
    description: "An eval rule that runs on agent response completions",
    action: {
      type: "continuousEvaluation",
      evalId: continuousEval.id,
      maxHourlyRuns: 100,
    },
    eventType: "responseCompleted",
    filter: { agentName: agent.name },
    enabled: true,
  },
);
console.log(
  `Continuous Evaluation Rule created (id: ${continuousEvalRule.id}, ` +
    `name: ${continuousEvalRule.displayName})`,
);
```

References: [AIProjectClient.evaluationRules](https://learn.microsoft.com/en-us/javascript/api/@azure/ai-projects/aiprojectclient) (`createOrUpdate`, `get`)

# [Foundry portal](#tab/portal)
Create scheduled evaluations in the evaluation creation wizard:

1. Open the [Foundry portal](https://ai.azure.com) and go to your project.
2. In the left pane, under **Improve**, select **Evaluations**, and then select **Create** to open **Create new evaluation**.
3. In **Target**, select your agent. Then complete **Scope**.
4. In **Data**, under **Dataset source**, choose how the evaluation gets its data:
    - **Live traffic**: Evaluates a sample of the agent's new traces at a regular interval. Set **Run every** (for example, **1** / **Hourly**), choose a **Traffic sampling method** (**Random** or [**Intelligent**](cloud-evaluation-deployed-interactions.md#intelligent-sampling)), and set the number of traces per run.
    - **Existing dataset**: Sends the dataset's queries to the agent and scores its responses. Select the dataset, and then complete **Field mapping** and **Configure agents**.
5. In **Criteria**, select a **Judge model**, and then select evaluators from the **Evaluator catalog**. Use the **Recommended**, **Built-in**, or **Custom** views to filter the list. To add a new evaluator, select **Create a custom evaluator**.
6. If you chose **Existing dataset**, in **Frequency**, select **Scheduled**, and then choose a **Run interval**, such as **Hourly**.
7. In **Review**, check your settings, and then submit the evaluation.

Continuous evaluation isn't available in this wizard. To set it up:

1. Open the agent, and then select the **Monitor** tab.
2. Select the gear icon to open [Monitor settings](how-to-monitor-agents-dashboard.md#configure-settings).
3. Select **Recurring evaluations**, and then select **Create recurring evaluation**.

---

## Verify evaluation results

1. For trace-based or continuous evaluation, generate agent traffic (for example, run your app or test the agent in the portal).
2. In the Foundry portal, open the agent and select **Monitor**.
3. Review evaluation-related charts for the selected time range.

If the setup is successful, the evaluation-related charts display scores for your selected time range, and the evaluation runs list shows entries with status **Completed**.

You can also list recent evaluation runs and open the report URL. The following examples check the continuous evaluation. To check a scheduled rule, use its evaluation ID instead: `trace_eval.id` or `dataset_eval.id` in Python, `traceEvaluationId` or `datasetEvaluationId` in C#, or `traceEval.id` or `datasetEval.id` in JavaScript.

# [Python](#tab/python)
```python
eval_run_list = openai_client.evals.runs.list(
    eval_id=continuous_eval.id,
    order="desc",
    limit=10,
)

if len(eval_run_list.data) > 0 and eval_run_list.data[0].report_url:
    print(f"Report URL: {eval_run_list.data[0].report_url}")
```

References: [Get cloud evaluation results](cloud-evaluation-results.md)

# [C#](#tab/csharp)
```csharp
// List recent evaluation runs using a protocol method
ClientResult runsResult = await evaluationClient.GetEvaluationRunsAsync(
    continuousEvaluationId, null, null, null, null, new());

using JsonDocument runsDoc = JsonDocument.Parse(
    runsResult.GetRawResponse().Content);
var runs = runsDoc.RootElement.GetProperty("data");

if (runs.GetArrayLength() > 0)
{
    var firstRun = runs[0];
    if (firstRun.TryGetProperty("report_url", out JsonElement reportUrlElement))
    {
        Console.WriteLine($"Report URL: {reportUrlElement.GetString()}");
    }
}
```

# [JavaScript/TypeScript](#tab/javascript)
```javascript
const evalRunList = await openAIClient.evals.runs.list(continuousEval.id, {
    order: "desc",
    limit: 10,
});

if (evalRunList.data.length > 0 && evalRunList.data[0].report_url) {
    console.log(`Report URL: ${evalRunList.data[0].report_url}`);
}
```

References: [Get cloud evaluation results](cloud-evaluation-results.md)

# [Foundry portal](#tab/portal)
1. In the left pane, under **Improve**, select **Evaluations**.
2. Find your recurring evaluation in one of these ways:
    - On the **Runs** subtab, set the **Frequency** filter to **Recurring**. The **Runs** column shows how many times each evaluation runs.
    - Select the **Recurring configs** subtab.
3. Select the evaluation name to review its runs, or select the link under **Last run** to open the latest results.

---

## Use custom evaluators

In addition to built-in evaluators, you can add your own evaluators to evaluation rules. [Rubric evaluators](../../concepts/evaluation-evaluators/rubric-evaluators.md) are generally available. Other [custom evaluator](../../concepts/evaluation-evaluators/custom-evaluators.md) types, such as code-based, prompt-based, and endpoint-based evaluators, are in preview.

In the portal, select your evaluators in the **Custom** view of the **Evaluator catalog**. In code, set `evaluator_name` in `testing_criteria` to your evaluator's name.

## Full sample code

To view the full sample code, see:

- [Continuous evaluation sample (Python)](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_continuous_evaluation_rule.py).
- [Scheduled trace evaluation sample (Python)](https://github.com/Azure/azure-sdk-for-python/blob/feature/azure-ai-projects/vnext/sdk/ai/azure-ai-projects/samples/evaluations/sample_trace_evaluation_rule.py).
- [Scheduled dataset evaluation sample (Python)](https://github.com/Azure/azure-sdk-for-python/blob/feature/azure-ai-projects/vnext/sdk/ai/azure-ai-projects/samples/evaluations/sample_dataset_evaluation_rule.py).

## Troubleshooting

| Issue | Cause | Resolution |
| --- | --- | --- |
| Continuous evaluation results don't appear | Continuous evaluation isn't enabled or rule creation failed | Confirm that your rule is enabled and that agent traffic is flowing. Confirm the project managed identity has the **Foundry User** role. See [Set up permissions for evaluation workflows](evaluation-permissions.md#find-the-roles-for-your-workflow). |
| Scheduled evaluation never runs | The schedule didn't finish provisioning, the rule is disabled, or no traces match the agent name | Get the rule, and confirm that `provisioning_status` succeeded and `enabled` is true. For trace evaluation, confirm that the agent has recent traces. |
| Continuous evaluation runs are skipped | Hourly run limit reached | Increase `max_hourly_runs` in the continuous evaluation rule, or wait for the next hour. The default limit is 100 runs per hour. |