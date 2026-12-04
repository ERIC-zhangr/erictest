# Evaluate recorded voice conversations with the Microsoft Foundry SDK - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-audio-conversations

Use the Microsoft Foundry SDK to evaluate existing voice conversation recordings. Audio evaluators assess each complete conversation for qualities such as task completion and coherence.

You can also select audio evaluators when you [run evaluations from the Foundry portal](../../how-to/evaluate-generative-ai-app.md#quality-evaluators).

Audio evaluators grade the recording itself, so a transcript isn't required. You can grade recordings from these sources:

- **Existing recordings**: Follow this article.
- **Simulated conversations**: [Simulate voice conversations](cloud-evaluation-simulate-conversations.md) with your agent, and evaluate the generated recordings in the same run.
- **Deployed voice agent conversations**: [Evaluate conversations from Application Insights traces](cloud-evaluation-deployed-conversations.md) by trace or conversation ID.

## Prerequisites

- Complete the [cloud evaluation prerequisites](cloud-evaluation.md#prerequisites) and [client setup](cloud-evaluation.md#set-up-the-sdk-client).
- A recording of each complete conversation.
- An Azure OpenAI deployment of a `gpt-realtime` family model to act as the judge. Audio evaluators accept only these models. Set `AZURE_AI_MODEL_DEPLOYMENT_NAME` to this deployment.

The Python, C#, and JavaScript/TypeScript examples use the SDK client and judge deployment configured in [Set up the SDK client](cloud-evaluation.md#set-up-the-sdk-client).

## Prepare the dataset

The evaluation reads a JSONL dataset that points to your recordings.

1. Put the recordings in a local folder. Each file contains one complete conversation in the [supported recording format](evaluation-dataset-schema.md#audio-conversation-recordings). For example:

    ```text
    recordings/
    └── calls/
        ├── order-status.wav
        └── billing-question.wav
    ```
2. Register the folder as a versioned folder dataset in the same project. In Python, you can use [`project_client.datasets.upload_folder`](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.operations.datasetsoperations#azure-ai-projects-operations-datasetsoperations-upload-folder). Keep the returned dataset ID.
3. Create a JSONL file with one row per recording, using the [audio conversation schema](evaluation-dataset-schema.md#audio-conversation-recordings). In each row, set `conversation_artifacts.audio.asset_id` to the folder dataset ID from the previous step and `asset_file_path` to the recording's path within that folder. For the preceding folder:

    ```jsonl
    {"conversation_artifacts":{"audio":{"asset_id":"<folder-dataset-id>","asset_file_path":"calls/order-status.wav"}}}
    {"conversation_artifacts":{"audio":{"asset_id":"<folder-dataset-id>","asset_file_path":"calls/billing-question.wav"}}}
    ```
4. [Upload the JSONL file](cloud-evaluation-datasets.md#upload-a-dataset-recommended) as a separate dataset. Its ID is the data source for the evaluation run.

## Define the data schema and evaluator

Define a data schema that requires `conversation_artifacts`, and add an audio evaluator with your judge deployment. Audio evaluators read `conversation_artifacts.audio` automatically, so omit `data_mapping` and `audio_path` overrides. For other audio evaluators and their scores, see [Audio evaluators](../../concepts/built-in-evaluators.md#audio-evaluators).

# [Python](#tab/python)
```python
from azure.ai.projects.models import TestingCriterionAzureAIEvaluator
from openai.types.eval_create_params import DataSourceConfigCustom

data_source_config = DataSourceConfigCustom(
    type="custom",
    item_schema={
        "type": "object",
        "properties": {
            "conversation_artifacts": {
                "type": "object",
                "properties": {"audio": {"type": "object"}},
                "required": ["audio"],
            }
        },
        "required": ["conversation_artifacts"],
    },
    include_sample_schema=False,
)
testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="task_completion_audio",
        evaluator_name="builtin.task_completion_audio",
        evaluator_version="1",
        initialization_parameters={"deployment_name": model_deployment_name},
    )
]
```

Reference: [`TestingCriterionAzureAIEvaluator`](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.testingcriterionazureaievaluator)

# [C#](#tab/csharp)
```csharp
  object dataSourceConfig = new
  {
    type = "custom",
    item_schema = new
    {
      type = "object",
      properties = new
      {
        conversation_artifacts = new
        {
          type = "object",
          properties = new { audio = new { type = "object" } },
          required = new[] { "audio" }
        }
      },
      required = new[] { "conversation_artifacts" }
    },
    include_sample_schema = false
  };
  object[] testingCriteria =
  [
    new
    {
      type = "azure_ai_evaluator",
      name = "task_completion_audio",
      evaluator_name = "builtin.task_completion_audio",
      evaluator_version = "1",
      initialization_parameters = new { deployment_name = modelDeploymentName }
    }
  ];
```

Reference: [Set up the SDK client](cloud-evaluation.md#set-up-the-sdk-client)

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const dataSourceConfig = {
  type: "custom" as const,
  item_schema: {
    type: "object",
    properties: {
      conversation_artifacts: {
        type: "object",
        properties: { audio: { type: "object" } },
        required: ["audio"],
      },
    },
    required: ["conversation_artifacts"],
  },
  include_sample_schema: false,
};

const testingCriteria = [
  {
    type: "azure_ai_evaluator",
    name: "task_completion_audio",
    evaluator_name: "builtin.task_completion_audio",
    evaluator_version: "1",
    initialization_parameters: { deployment_name: modelDeploymentName },
  },
];
```

Reference: [Azure SDK for JavaScript evaluation samples](https://github.com/Azure/azure-sdk-for-js/tree/main/sdk/ai/ai-projects/samples-dev/evaluations)

# [cURL](#tab/curl)
```bash
curl --request POST \
  --url "https://${ACCOUNT}.services.ai.azure.com/api/projects/${PROJECT}/openai/evals?api-version=2025-11-15-preview" \
  --header "Authorization: ******" \
  --header "Content-Type: application/json" \
  --data '{
    "name": "recorded-voice-conversation-evaluation",
    "data_source_config": {
      "type": "custom",
      "item_schema": {
        "type": "object",
        "properties": {
          "conversation_artifacts": {
            "type": "object",
            "properties": {"audio": {"type": "object"}},
            "required": ["audio"]
          }
        },
        "required": ["conversation_artifacts"]
      },
      "include_sample_schema": false
    },
    "testing_criteria": [
      {
        "type": "azure_ai_evaluator",
        "name": "task_completion_audio",
        "evaluator_name": "builtin.task_completion_audio",
        "evaluator_version": "1",
        "initialization_parameters": {"deployment_name": "YOUR_JUDGE_DEPLOYMENT"}
      }
    ]
  }'
```

---

## Create the evaluation and run

Follow [Create evaluation and run](cloud-evaluation-conversations.md#create-evaluation-and-run) with this schema and evaluator. Skip the sample download and upload, and use your JSONL dataset ID as the run's data source. Give the run a name and set `evaluation_level` to `conversation`.

To poll for completion and interpret results, see [Get cloud evaluation results](cloud-evaluation-results.md). Check that each requested evaluator returned a numeric score for each recording. A score of zero is a valid task-completion result.