# Create evaluation datasets from annotations (preview) - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/human-in-the-loop-create-datasets

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Add annotated traces to an evaluation dataset. Foundry copies each reviewer's expected output into the dataset and can generate a task-level rubric, which is scoring criteria for that one test case. For an overview, see [Human in the loop](human-in-the-loop.md).

## Prerequisites

- Annotated traces or conversations. See [Annotate traces for evaluation](human-in-the-loop-annotate.md).
- Permissions to access traces and create evaluation datasets. See [Set up permissions for evaluation workflows](evaluation-permissions.md), including the additional permissions for trace-based workflows.
- A supported region for trace-based data generation. See [Supported regions for data generation](../../concepts/evaluation-regions-limits-virtual-network.md#supported-regions-for-data-generation).
- A model deployment, if you turn on rubric generation.

## Add annotated traces to a dataset

# [Foundry portal](#tab/portal)
1. In the Foundry portal, open **Traces**, and then open **Trace view** or **Conversation view**.
2. Select the annotated traces or conversations to include.
3. Select **Add to dataset**.
4. Choose an existing dataset or create one.
5. To generate task-level rubrics, turn on rubric generation and select a model deployment.
6. Select **Create**.
7. When the notification appears, open the dataset to review the generated rows.

# [Python SDK](#tab/python)
Submit a data generation job for the annotated traces, and set `generate_test_case_rubric=True` with a model deployment. List the trace IDs you want in `trace_ids`. `OVERWRITE` creates the first version of a new dataset. To add rows to the latest version of an existing dataset instead, use `MERGE`. `MERGE` fails if the dataset doesn't exist yet. Rubric generation requires `azure-ai-projects` 2.11.0 or later.

```python
import os
from datetime import datetime, timedelta, timezone

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    DataGenerationJobOutputWriteMode,
    DataGenerationModelOptions,
    DatasetDataGenerationJobOutput,
    EvaluationDataGenerationJobInputs,
    EvaluationDataGenerationJobOutputConfiguration,
    TracesDataGenerationJobConfiguration,
    TracesDataGenerationJobSource,
)
from azure.identity import DefaultAzureCredential

endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
model_deployment = os.environ["MODEL_DEPLOYMENT_NAME"]
dataset_name = "refund-agent-annotated"

end_time = datetime.now(tz=timezone.utc)
start_time = end_time - timedelta(days=7)

with DefaultAzureCredential() as credential, AIProjectClient(
    endpoint=endpoint, credential=credential
) as project_client:
    poller = project_client.datasets.begin_create_generation_job(
        job=EvaluationDataGenerationJobInputs(
            name=f"{dataset_name}-job",
            sources=[
                TracesDataGenerationJobSource(
                    description="Annotated refund agent traces.",
                    agent_name="refund-agent",
                    start_time=start_time,
                    end_time=end_time,
                    trace_ids=["<trace-id-1>", "<trace-id-2>"],
                ),
            ],
            generation_configuration=TracesDataGenerationJobConfiguration(
                generate_test_case_rubric=True,
                model_options=DataGenerationModelOptions(
                    model=model_deployment
                ),
            ),
            output_configuration=(
                EvaluationDataGenerationJobOutputConfiguration(
                    name=dataset_name,
                    write_mode=DataGenerationJobOutputWriteMode.OVERWRITE,
                )
            ),
        ),
    )
    result = poller.result()

    output = next(
        o
        for o in result.outputs or []
        if isinstance(o, DatasetDataGenerationJobOutput)
    )
    dataset = project_client.datasets.get(
        name=output.name, version=output.version
    )
    print(f"Dataset {dataset.name} v{dataset.version}: {dataset.id}")
```

The job creates a new dataset version. For job options such as sampling and redaction, see [Generate an evaluation dataset from traces (SDK)](traces-to-dataset.md#generate-an-evaluation-dataset-from-traces-sdk).

To create one row per whole conversation instead, use `ConversationsDataGenerationJobConfiguration`. The job groups the selected traces into whole conversations. List the annotated traces in `trace_ids` so the dataset includes only reviewed conversations. Set `generate_test_case_description=True` to add a scenario brief for simulation. `ConversationsDataGenerationJobConfiguration` requires `azure-ai-projects` 2.11.0 or later. This excerpt replaces `sources` and `generation_configuration` in the previous example:

```python
from azure.ai.projects.models import (
    ConversationsDataGenerationJobConfiguration,
    DataGenerationModelOptions,
    TracesDataGenerationJobSource,
)

sources = [
    TracesDataGenerationJobSource(
        description="Annotated shopping-list agent conversations.",
        agent_name="shopping-list-agent",
        start_time=start_time,
        end_time=end_time,
        trace_ids=["<trace-id-1>", "<trace-id-2>"],
    ),
]

generation_configuration = ConversationsDataGenerationJobConfiguration(
    generate_test_case_description=True,
    generate_test_case_rubric=True,
    model_options=DataGenerationModelOptions(model=model_deployment),
)
```

Conversation datasets are in preview. The SDK sends the required preview header for data generation jobs. This excerpt is based on the SDK model definitions rather than a published sample.

---

Trace-based data generation redacts private content by default.

## What gets generated

Each row is one test case. Trace rows contain the interaction as `query` and `response`. Conversation rows contain it as `messages` and `tool_definitions`. Rows also contain these fields:

| Field | What it contains |
| --- | --- |
| `test_case_id` | A stable ID for the test case. Re-adding the same conversation replaces the row with this ID. Conversations only. |
| `annotation` | The reviewer annotations: rating, comment, tags, and expected output. |
| `expected` | Expected outputs copied directly from annotations, without model changes. Trace rows use `output`; conversation rows use `outcome`. Each entry keeps its `annotationId`. |
| `rubric_dimensions` | Up to 20 criteria for this test case, each with a service-generated UUID `id` and a `description`. No weights. |
| `rubric_metadata` | Generation status, the annotations used, and the generator model. |
| `test_case_description` | A scenario brief for simulation. Conversations only. |
| `metadata` | Source trace, conversation, and agent IDs, plus generation details. |

### Example conversation row

The following row comes from a shopping-list agent conversation that a reviewer rated as good. It's abbreviated: the agent's instructions, `tool_definitions`, `metadata`, most criteria, and part of the description are shortened or omitted.

```json
{
  "test_case_id": "conversation-64f11dd5dd2b762e98c615d4c275caae",
  "messages": [
    {
      "role": "developer",
      "content": [{ "type": "text", "content": "You are a simple shopping-list assistant. ..." }]
    },
    {
      "role": "user",
      "content": [{ "type": "text", "content": "hi, give me coffee and apples" }]
    },
    {
      "role": "assistant",
      "content": [{ "type": "text", "content": "Added." }]
    },
    {
      "role": "user",
      "content": [{ "type": "text", "content": "also eggs.. what do I have now" }]
    },
    {
      "role": "assistant",
      "content": [{ "type": "text", "content": "1. coffee\n2. apples\n3. eggs" }]
    }
  ],
  "annotation": [
    {
      "rating": "good",
      "comment": "did what I asked",
      "tags": ["Task outcome:Success"],
      "role": "builder",
      "human_evaluation_id": "da090929-b325-44be-9414-2eef6d661f53",
      "expected_output": "coffee, apples and eggs"
    }
  ],
  "expected": [
    {
      "annotationId": "da090929-b325-44be-9414-2eef6d661f53",
      "outcome": "coffee, apples and eggs"
    }
  ],
  "rubric_dimensions": [
    {
      "id": "b702089d-6465-4602-88de-1e7381247974",
      "description": "When the user requests adding items, appends every requested item to the list (if multiple items are requested in one utterance, add all of them)."
    },
    {
      "id": "6bdbdad8-665d-44b3-8dc4-de7e70e4657e",
      "description": "When performing an add operation, replies exactly with \"Added.\" and nothing else."
    },
    {
      "id": "6b56c76d-b3fe-4c85-ab7d-208189751fd9",
      "description": "When the user asks to show the list, returns a plain numbered list of items in the exact order they were added, including all entries."
    }
  ],
  "rubric_metadata": {
    "generation_status": "success",
    "failure_description": "",
    "source_annotation_count": 1,
    "annotations_ids": ["da090929-b325-44be-9414-2eef6d661f53"],
    "generator_model": "gpt-5-mini"
  },
  "test_case_description": "Situation: You asked the assistant to give you specific items ... and then asked \"what do I have now\".\n\nExit criteria: You consider the interaction complete when the assistant tells you what you have now ...\n\nVoice: You write in very short, direct messages ...\n\nUser excerpts: \"hi, give me coffee and apples\" \"also eggs.. what do I have now\""
}
```

The criteria cover behavior from the agent's instructions as well as the reviewer's feedback.

Generated rows store message text in the `content` property of each `text` item, as shown. This format differs from the `text` property in [Evaluation dataset schema](evaluation-dataset-schema.md).

The `test_case_description` describes the user's situation, when the user is done, and how the user writes, so you can use it as scenario input to [simulate conversations](cloud-evaluation-simulate-conversations.md).

## Review the generated rows

Before you evaluate, check that each row's criteria:

- Match the reviewer's feedback and the conversation context.
- Describe specific, observable behavior.
- Use your actual policies and expected outcomes.
- Don't repeat the expected output, which is checked separately.
- Don't add requirements that the trace or annotations don't support.

Also check sensitive content, and confirm each row has enough context to evaluate.

### Empty criteria

An empty `rubric_dimensions` array can mean two things. Check `rubric_metadata.generation_status`:

| Status | Meaning |
| --- | --- |
| `"success"` | The model found no criteria to add. This result is valid. |
| `"failed"` | Generation failed for this row, even if the overall job succeeded. Fix or remove the row before you evaluate. |

An empty rubric doesn't mean the agent behaved correctly.

### Updates and regeneration

Editing annotations in an existing dataset doesn't regenerate its criteria. To refresh criteria, add the traces to the dataset again:

- **Traces**: Traces with changed annotations get new criteria. Unchanged rows that failed aren't retried.
- **Conversations**: Each re-added conversation replaces its earlier version, and only new or replaced conversations get new criteria.

## Evaluate with the dataset

Use the task-level rubric evaluator (`builtin.task_level_rubric`) to score each row against its own criteria and expected output. A shared rubric evaluator uses only its own criteria. If you run both evaluators, they score independently. For details, see [Rubric evaluators](../../concepts/evaluation-evaluators/rubric-evaluators.md).

The following examples score the responses already stored in the dataset. To test an updated agent version against the same rows, run an agent-targeted evaluation that generates new responses, and map the generated response instead of `item.response`. See [Evaluate your AI agents](evaluate-agent.md).

Set `DATASET_ID` to the ID of the dataset to evaluate.

# [Trace](#tab/trace)
The following example evaluates a dataset created from traces. Trace rows store the interaction as `query` and `response`, so the example maps those fields.

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
dataset_id = os.environ["DATASET_ID"]

with DefaultAzureCredential() as credential, AIProjectClient(
    endpoint=endpoint, credential=credential
) as project:
    openai_client = project.get_openai_client()
    eval_obj = openai_client.evals.create(
        name="refund-agent-task-level",
        data_source_config={
            "type": "custom",
            "item_schema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "response": {"type": "string"},
                    "expected": {"type": "array"},
                    "rubric_dimensions": {"type": "array"},
                },
                "required": ["query", "response", "rubric_dimensions"],
            },
            "include_sample_schema": True,
        },
        testing_criteria=[
            {
                "type": "azure_ai_evaluator",
                "name": "task_level_rubric",
                "evaluator_name": "builtin.task_level_rubric",
                "initialization_parameters": {
                    "deployment_name": deployment_name
                },
                "data_mapping": {
                    "query": "{{item.query}}",
                    "response": "{{item.response}}",
                    "expected": "{{item.expected}}",
                    "rubric_dimensions": "{{item.rubric_dimensions}}",
                },
            }
        ],
    )

    run = openai_client.evals.runs.create(
        eval_id=eval_obj.id,
        name="refund-agent-task-level-run",
        data_source={
            "type": "jsonl",
            "source": {"type": "file_id", "id": dataset_id},
        },
    )
    print(f"Started run {run.id}")
```

# [Conversation](#tab/conversation)
For a conversation dataset, created with `ConversationsDataGenerationJobConfiguration`, the evaluator scores the whole conversation. Set `evaluation_level` to `conversation`, and map `test_case_description`, which conversation-level evaluation requires.

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
dataset_id = os.environ["DATASET_ID"]

with DefaultAzureCredential() as credential, AIProjectClient(
    endpoint=endpoint, credential=credential
) as project:
    openai_client = project.get_openai_client()
    eval_obj = openai_client.evals.create(
        name="shopping-agent-task-level",
        data_source_config={
            "type": "custom",
            "item_schema": {
                "type": "object",
                "properties": {
                    "messages": {"type": "array"},
                    "test_case_description": {"type": "string"},
                    "expected": {"type": "array"},
                    "rubric_dimensions": {"type": "array"},
                },
                "required": [
                    "messages",
                    "test_case_description",
                    "rubric_dimensions",
                ],
            },
            "include_sample_schema": True,
        },
        testing_criteria=[
            {
                "type": "azure_ai_evaluator",
                "name": "task_level_rubric",
                "evaluator_name": "builtin.task_level_rubric",
                "initialization_parameters": {
                    "deployment_name": deployment_name
                },
                "data_mapping": {
                    "messages": "{{item.messages}}",
                    "test_case_description": (
                        "{{item.test_case_description}}"
                    ),
                    "expected": "{{item.expected}}",
                    "rubric_dimensions": "{{item.rubric_dimensions}}",
                },
            }
        ],
    )

    run = openai_client.evals.runs.create(
        eval_id=eval_obj.id,
        name="shopping-agent-task-level-run",
        extra_body={"evaluation_level": "conversation"},
        data_source={
            "type": "jsonl",
            "source": {"type": "file_id", "id": dataset_id},
        },
    )
    print(f"Started run {run.id}")
```

---

The evaluator returns a pass/fail result named `task_level_rubric` for each row, with an explanation for each criterion. To view results, see [Get evaluation results](cloud-evaluation-results.md).