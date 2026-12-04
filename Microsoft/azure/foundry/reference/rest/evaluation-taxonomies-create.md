# Create an evaluation taxonomy | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evaluation-taxonomies-create

Evaluation Taxonomies

# Create an evaluation taxonomy

 `PUT`  `/evaluationtaxonomies/{name}` 

Creates or replaces the specified evaluation taxonomy with the provided definition.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `Evaluations=V1Preview`

## Path parameters

- `name` `string` required

  The name of the evaluation taxonomy.

## Request Body

The evaluation taxonomy.

`Content-Type: application/json`

- `description` `string`

  The asset description text.

- `tags` `object`

  Tag dictionary. Tags can be added, removed, and updated.

  - `[key: string]` `string`

- `taxonomyInput` `agent` required

  Input configuration for the evaluation taxonomy.

   One of the following: 

  - `agent` `AgentTaxonomyInput`

    Input configuration for the evaluation taxonomy when the input type is agent.

    - `type` `enum` required

      Input type of the evaluation taxonomy.

      `agent`

    - `target` `azure_ai_model | azure_ai_agent` required

      Base class for targets with discriminator support.

       One of the following: 

      - `azure_ai_model` `AzureAIModelTarget`

        A target that identifies an Azure AI model. See [evaluate administrator-connected models](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-admin-connected-models?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_model`.

          `azure_ai_model`

        - `model` `string`

          The name of the model deployment to invoke as the evaluation target.

        - `sampling_params` `ModelSamplingParams`

          Represents a set of parameters used to control the sampling behavior of a language model during text generation.

          - `temperature` `number`

            The temperature parameter for sampling. Defaults to 1.0.

          - `top_p` `number`

            The top-p parameter for nucleus sampling. Defaults to 1.0.

          - `seed` `integer`

            The random seed for reproducibility. Defaults to 42.

          - `max_completion_tokens` `integer`

            The maximum number of tokens allowed in the completion.

      - `azure_ai_agent` `AzureAIAgentTarget`

        A target that identifies an Azure AI agent. See [evaluate model or agent targets](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-targets?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_agent`.

          `azure_ai_agent`

        - `name` `string` required

          The name of the Azure AI agent to invoke as the evaluation target.

        - `version` `string`

          The version of the Azure AI agent. When omitted, the latest version is used.

        - `tool_descriptions` `ToolDescription[]`

          Optional descriptions of tools available to the agent.

        - `tools` `OpenAI.Tool[]`

          Tool definitions made available when invoking the agent.

    - `riskCategories` `RiskCategory[]` required

      List of risk categories to evaluate against.

- `taxonomyCategories` `TaxonomyCategory[]`

  List of taxonomy categories.

- `properties` `object`

  Additional properties for the evaluation taxonomy.

  - `[key: string]` `string`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string`

  Asset ID, a unique identifier for the asset

- `name` `string` required

  The name of the resource

- `version` `string` required

  The version of the resource

- `taxonomyInput` `agent` required

  Input configuration for the evaluation taxonomy.

   One of the following: 

  - `agent` `AgentTaxonomyInput`

    Input configuration for the evaluation taxonomy when the input type is agent.

    - `type` `enum` required

      Input type of the evaluation taxonomy.

      `agent`

    - `target` `azure_ai_model | azure_ai_agent` required

      Base class for targets with discriminator support.

       One of the following: 

      - `azure_ai_model` `AzureAIModelTarget`

        A target that identifies an Azure AI model. See [evaluate administrator-connected models](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-admin-connected-models?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_model`.

          `azure_ai_model`

        - `model` `string`

          The name of the model deployment to invoke as the evaluation target.

        - `sampling_params` `ModelSamplingParams`

          Represents a set of parameters used to control the sampling behavior of a language model during text generation.

          - `temperature` `number`

            The temperature parameter for sampling. Defaults to 1.0.

          - `top_p` `number`

            The top-p parameter for nucleus sampling. Defaults to 1.0.

          - `seed` `integer`

            The random seed for reproducibility. Defaults to 42.

          - `max_completion_tokens` `integer`

            The maximum number of tokens allowed in the completion.

      - `azure_ai_agent` `AzureAIAgentTarget`

        A target that identifies an Azure AI agent. See [evaluate model or agent targets](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-targets?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_agent`.

          `azure_ai_agent`

        - `name` `string` required

          The name of the Azure AI agent to invoke as the evaluation target.

        - `version` `string`

          The version of the Azure AI agent. When omitted, the latest version is used.

        - `tool_descriptions` `ToolDescription[]`

          Optional descriptions of tools available to the agent.

        - `tools` `OpenAI.Tool[]`

          Tool definitions made available when invoking the agent.

    - `riskCategories` `RiskCategory[]` required

      List of risk categories to evaluate against.

- `taxonomyCategories` `TaxonomyCategory[]`

  List of taxonomy categories.

- `properties` `object`

  Additional properties for the evaluation taxonomy.

  - `[key: string]` `string`

The request has succeeded and a new resource has been created as a result.

### Body

`Content-Type: application/json`

- `id` `string`

  Asset ID, a unique identifier for the asset

- `name` `string` required

  The name of the resource

- `version` `string` required

  The version of the resource

- `taxonomyInput` `agent` required

  Input configuration for the evaluation taxonomy.

   One of the following: 

  - `agent` `AgentTaxonomyInput`

    Input configuration for the evaluation taxonomy when the input type is agent.

    - `type` `enum` required

      Input type of the evaluation taxonomy.

      `agent`

    - `target` `azure_ai_model | azure_ai_agent` required

      Base class for targets with discriminator support.

       One of the following: 

      - `azure_ai_model` `AzureAIModelTarget`

        A target that identifies an Azure AI model. See [evaluate administrator-connected models](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-admin-connected-models?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_model`.

          `azure_ai_model`

        - `model` `string`

          The name of the model deployment to invoke as the evaluation target.

        - `sampling_params` `ModelSamplingParams`

          Represents a set of parameters used to control the sampling behavior of a language model during text generation.

          - `temperature` `number`

            The temperature parameter for sampling. Defaults to 1.0.

          - `top_p` `number`

            The top-p parameter for nucleus sampling. Defaults to 1.0.

          - `seed` `integer`

            The random seed for reproducibility. Defaults to 42.

          - `max_completion_tokens` `integer`

            The maximum number of tokens allowed in the completion.

      - `azure_ai_agent` `AzureAIAgentTarget`

        A target that identifies an Azure AI agent. See [evaluate model or agent targets](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-targets?tabs=python).

        - `type` `enum` required

          The type of target, always `azure_ai_agent`.

          `azure_ai_agent`

        - `name` `string` required

          The name of the Azure AI agent to invoke as the evaluation target.

        - `version` `string`

          The version of the Azure AI agent. When omitted, the latest version is used.

        - `tool_descriptions` `ToolDescription[]`

          Optional descriptions of tools available to the agent.

        - `tools` `OpenAI.Tool[]`

          Tool definitions made available when invoking the agent.

    - `riskCategories` `RiskCategory[]` required

      List of risk categories to evaluate against.

- `taxonomyCategories` `TaxonomyCategory[]`

  List of taxonomy categories.

- `properties` `object`

  Additional properties for the evaluation taxonomy.

  - `[key: string]` `string`

Client error

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

### Body

`Content-Type: application/json`

- `error` `Azure.Core.Foundations.Error` required

  The error object.

  - `code` `string` required

    One of a server-defined set of error codes.

  - `message` `string` required

    A human-readable representation of the error.

  - `target` `string`

    The target of the error.

  - `details` `Azure.Core.Foundations.Error[]`

    An array of details about specific errors that led to this reported error.

  - `innererror` `Azure.Core.Foundations.InnerError`

    An object containing more specific information about the error. As per Azure REST API guidelines - https://aka.ms/AzureRestApiGuidelines#handling-errors.

    - `code` `string`

      One of a server-defined set of error codes.

    - `innererror` `Azure.Core.Foundations.InnerError`

Server error

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

### Body

`Content-Type: application/json`

- `error` `Azure.Core.Foundations.Error` required

  The error object.

  - `code` `string` required

    One of a server-defined set of error codes.

  - `message` `string` required

    A human-readable representation of the error.

  - `target` `string`

    The target of the error.

  - `details` `Azure.Core.Foundations.Error[]`

    An array of details about specific errors that led to this reported error.

  - `innererror` `Azure.Core.Foundations.InnerError`

    An object containing more specific information about the error. As per Azure REST API guidelines - https://aka.ms/AzureRestApiGuidelines#handling-errors.

    - `code` `string`

      One of a server-defined set of error codes.

    - `innererror` `Azure.Core.Foundations.InnerError`

## Request

```
PUT /evaluationtaxonomies/{name} HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/json
```

```
Status: 201
Content-Type: application/json
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```