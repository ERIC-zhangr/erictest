# Use connected models in cloud evaluations - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-admin-connected-models

Connected models were previously called admin-connected models.

Connected models are models hosted behind an enterprise AI gateway, such as [Azure API Management](../../agents/how-to/ai-gateway.md) or a non-Azure AI model gateway, that an administrator connects to your Foundry project. You can use a connected model for cloud evaluation scenarios that accept a model deployment.

Foundry resolves the connection endpoint and authentication, including API key, managed identity, or OAuth 2.0 authentication. Your evaluation request simply references the connection and deployment and the service manages resolving the gateway endpoint resolution and authentication.

Important

Connected models require the connected deployment to expose the OpenAI **Chat Completions API**.

Note

Connected model support in cloud evaluation is in preview and might not be available in all regions.

## Prerequisites

- A [Foundry project](../../how-to/create-projects.md).
- **Foundry User** role on the Foundry project.
- For all evaluation role requirements, see [Set up permissions for evaluation workflows](evaluation-permissions.md).
- An administrator has created an Azure API Management or non-Azure AI model gateway connection on your Foundry resource and added the model under **Manage** &gt; **Resource details** &gt; **Connections**. For setup instructions, see [Bring your own model to Foundry Agent Service](../../agents/how-to/ai-gateway.md).
- The connection name and deployment name for a model that supports the OpenAI Chat Completions API.

## Reference a connected model

Use the following format anywhere a supported evaluation scenario accepts a model deployment:

```text
<connection-name>/<deployment-name>
```

The following table shows common evaluation surfaces and the field that accepts the reference:

| Scenario | Field |
| --- | --- |
| AI-assisted evaluator (judge) | `initialization_parameters.model` |
| Model target | `target.model` |
| Conversation simulation | `model_configuration.model` |

## Use a connected model as an evaluator judge model

Set `initialization_parameters.model` when you configure an AI-assisted evaluator. This example uses the connected model as the judge for the coherence evaluator:

# [Python](#tab/python)
```python
from azure.ai.projects.models import TestingCriterionAzureAIEvaluator

connected_model = "my-apim-connection/my-model-name"

testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="coherence",
        evaluator_name="builtin.coherence",
        initialization_parameters={"model": connected_model},
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{item.response}}",
        },
    ),
]
```

# [C#](#tab/csharp)
```csharp
string connectedModel = "my-apim-connection/gpt-4o";

object[] testingCriteria =
[
    new
    {
        type = "azure_ai_evaluator",
        name = "coherence",
        evaluator_name = "builtin.coherence",
        initialization_parameters = new { model = connectedModel },
        data_mapping = new
        {
            query = "{{item.query}}",
            response = "{{item.response}}"
        }
    }
];
```

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const connectedModel = "my-apim-connection/gpt-4o";

const testingCriteria = [
    {
        type: "azure_ai_evaluator",
        name: "coherence",
        evaluator_name: "builtin.coherence",
        initialization_parameters: { model: connectedModel },
        data_mapping: {
            query: "{{item.query}}",
            response: "{{item.response}}",
        },
    },
];
```

---

- Reference: [`TestingCriterionAzureAIEvaluator`](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.models.testingcriterionazureaievaluator) (Python)
- Reference: [OpenAI Evals API](https://platform.openai.com/docs/api-reference/evals) (`testing_criteria`, all languages)

## Use a connected model as a target

Set `target.model` to send each evaluation input to the connected model:

# [Python](#tab/python)
```python
connected_model = "my-apim-connection/my-model-name"

target = {
    "type": "azure_ai_model",
    "model": connected_model,
    "sampling_params": {
        "top_p": 1.0,
        "max_completion_tokens": 2048,
    },
}
```

# [C#](#tab/csharp)
```csharp
string connectedModel = "my-apim-connection/gpt-4o";

object target = new
{
    type = "azure_ai_model",
    model = connectedModel,
    sampling_params = new
    {
        top_p = 1.0f,
        max_completion_tokens = 2048
    }
};
```

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const connectedModel = "my-apim-connection/gpt-4o";

const target = {
    type: "azure_ai_model",
    model: connectedModel,
    sampling_params: {
        top_p: 1.0,
        max_completion_tokens: 2048,
    },
};
```

---

- Reference: [OpenAI Evals API](https://platform.openai.com/docs/api-reference/evals) (`data_source.target`, all languages)

Use this target with the [model target evaluation flow described in Run evaluations in the cloud](cloud-evaluation-targets.md#evaluate-a-model-target).

## Use other evaluation scenarios

Other model-based scenarios in [Run evaluations in the cloud by using the Microsoft Foundry SDK](cloud-evaluation.md) work similarly with connected models. Wherever the scenario accepts a supported model deployment, replace the deployment name with `<connection-name>/<deployment-name>`. For example, conversation simulation accepts this reference in `model_configuration.model`.

Keep the Foundry project endpoint unchanged, and don't add the gateway endpoint or credentials to the evaluation request. Foundry resolves those values from the connected model connection.

Note

Connected models aren't available for synthetic data generation.