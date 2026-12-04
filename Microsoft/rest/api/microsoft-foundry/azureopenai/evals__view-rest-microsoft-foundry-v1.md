# Microsoft Foundry REST Reference - Azure OpenAI - Evals

来源：https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/evals

**API Version:** v1

**Server:**`{endpoint}/openai/v1` — Azure AI Foundry Models APIs

**Server Variables:**

| Variable | Default | Description |
| --- | --- | --- |
| endpoint |  | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |

## Authentication

### ApiKeyAuth (API Key)

Pass your API key in the `api-key` header.

### ApiKeyAuth\_ (API Key)

Pass your API key in the `authorization` header.

### OAuth2Auth (OAuth 2.0)

**Flow:** implicit

**Authorization URL:**`https://login.microsoftonline.com/common/oauth2/v2.0/authorize`

**Scopes:**

- `https://cognitiveservices.azure.com/.default`

### Security Requirements

Endpoints accept **any one** of the following authentication methods:

1. **ApiKeyAuth**
2. **ApiKeyAuth\_**
3. **OAuth2Auth** (scopes: `https://cognitiveservices.azure.com/.default`)

## List evals

```HTTP
GET {endpoint}/openai/v1/evals
```

List evaluations for a project.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| after | query | No | string | Identifier for the last eval from the previous pagination request.**Serialization:** explode: false |
| limit | query | No | integer (int32) | A limit on the number of evals to be returned in a single pagination response.**Serialization:** explode: false |
| order | query | No | stringPossible values: `asc`, `desc` | Sort order for evals by timestamp. Use `asc` for ascending order or`desc` for descending order.**Serialization:** explode: false |
| order\_by | query | No | stringPossible values: `created_at`, `updated_at` | Evals can be ordered by creation time or last updated time. Use`created_at` for creation time or `updated_at` for last updatedtime.**Serialization:** explode: false |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalList |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Create eval

```HTTP
POST {endpoint}/openai/v1/evals
```

Create the structure of an evaluation that can be used to test a model's performance.

An evaluation is a set of testing criteria and a datasource. After creating an evaluation, you can run it on different models and model parameters. We support several types of graders and datasources.

For more information, see the Evals guide.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |

### Request Body

**Content-Type**: application/json

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data\_source\_config | OpenAI.CreateEvalCustomDataSourceConfig or OpenAI.CreateEvalLogsDataSourceConfig or OpenAI.CreateEvalStoredCompletionsDataSourceConfig | The configuration for the data source used for the evaluation runs. Dictates the schema of the data used in the evaluation. | Yes |  |
| metadata | OpenAI.Metadata or null |  | No |  |
| name | string | The name of the evaluation. | No |  |
| statusCode | enum | Possible values: `201` | Yes |  |
| testing\_criteria | array of OpenAI.CreateEvalLabelModelGrader or OpenAI.EvalGraderStringCheck or OpenAI.EvalGraderTextSimilarity or OpenAI.EvalGraderPython or OpenAI.EvalGraderScoreModel or EvalGraderEndpoint | A list of graders for all eval runs in this group. Graders can reference variables in the data source using double curly braces notation, like `{{item.variable_name}}`. To reference the model's output, use the `sample` namespace (ie, `{{sample.output_text}}`). | Yes |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.Eval |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Get eval

```HTTP
GET {endpoint}/openai/v1/evals/{eval_id}
```

Retrieve an evaluation by its ID. Retrieves an evaluation by its ID.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.Eval |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Update eval

```HTTP
POST {endpoint}/openai/v1/evals/{eval_id}
```

Update select, mutable properties of a specified evaluation.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |

### Request Body

**Content-Type**: application/json

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| metadata | OpenAI.Metadata | Set of 16 key-value pairs that can be attached to an object. This can beuseful for storing additional information about the object in a structuredformat, and querying for objects via API or the dashboard.Keys are strings with a maximum length of 64 characters. Values are stringswith a maximum length of 512 characters. | No |  |
| name | string |  | No |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.Eval |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Delete eval

```HTTP
DELETE {endpoint}/openai/v1/evals/{eval_id}
```

Delete a specified evaluation.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| deleted | boolean |  | Yes |  |
| eval\_id | string |  | Yes |  |
| object | enum | Possible values: `eval.deleted` | Yes |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Get eval runs

```HTTP
GET {endpoint}/openai/v1/evals/{eval_id}/runs
```

Retrieve a list of runs for a specified evaluation.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| after | query | No | string | **Serialization:** explode: false |
| limit | query | No | integer (int32) | **Serialization:** explode: false |
| order | query | No | stringPossible values: `asc`, `desc` | **Serialization:** explode: false |
| status | query | No | stringPossible values: `queued`, `in_progress`, `completed`, `canceled`, `failed` | **Serialization:** explode: false |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRunList |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Create eval run

```HTTP
POST {endpoint}/openai/v1/evals/{eval_id}/runs
```

Create a new evaluation run, beginning the grading process.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |

### Request Body

**Content-Type**: application/json

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data\_source | OpenAI.CreateEvalJsonlRunDataSource or OpenAI.CreateEvalCompletionsRunDataSource or OpenAI.CreateEvalResponsesRunDataSource | Details about the run's data source. | Yes |  |
| metadata | OpenAI.Metadata or null |  | No |  |
| name | string | The name of the run. | No |  |

### Responses

**Status Code:** 201

**Description**: The request has succeeded and a new resource has been created as a result.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRun |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Get eval run

```HTTP
GET {endpoint}/openai/v1/evals/{eval_id}/runs/{run_id}
```

Retrieve a specific evaluation run by its ID.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| run\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRun |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Cancel eval run

```HTTP
POST {endpoint}/openai/v1/evals/{eval_id}/runs/{run_id}
```

Cancel a specific evaluation run by its ID.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| run\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRun |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Delete eval run

```HTTP
DELETE {endpoint}/openai/v1/evals/{eval_id}/runs/{run_id}
```

Delete a specific evaluation run by its ID.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| run\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| deleted | boolean |  | Yes |  |
| eval\_run\_id | string |  | Yes |  |
| object | enum | Possible values: `eval_run.deleted` | Yes |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Get eval run output items

```HTTP
GET {endpoint}/openai/v1/evals/{eval_id}/runs/{run_id}/output_items
```

Get a list of output items for a specified evaluation run.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| run\_id | path | Yes | string |  |
| after | query | No | string | **Serialization:** explode: false |
| limit | query | No | integer (int32) | **Serialization:** explode: false |
| status | query | No | stringPossible values: `fail`, `pass` | **Serialization:** explode: false |
| order | query | No | stringPossible values: `asc`, `desc` | **Serialization:** explode: false |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRunOutputItemList |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Get eval run output item

```HTTP
GET {endpoint}/openai/v1/evals/{eval_id}/runs/{run_id}/output_items/{output_item_id}
```

Retrieve a specific output item from an evaluation run by its ID.

### URI Parameters

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| endpoint | server | Yes | string | A supported Azure AI Foundry Models APIs endpoint, including protocol and hostname.For example:`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`). |
| api-version | query | No | stringPossible values: `v1`, `preview` | The explicit Azure AI Foundry Models API version to use for this request.`v1` if not otherwise specified. |
| eval\_id | path | Yes | string |  |
| run\_id | path | Yes | string |  |
| output\_item\_id | path | Yes | string |  |

### Responses

**Status Code:** 200

**Description**: The request has succeeded.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | OpenAI.EvalRunOutputItem |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

**Status Code:** default

**Description**: An unexpected error response.

| **Content-Type** | **Type** | **Description** |
| --- | --- | --- |
| application/json | object |  |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| inner\_error |  |  | No |  |
| message | string |  | Yes |  |
| param | string or null |  | No |  |
| type | string |  | No |  |

**Response Headers:**

| Header | Type | Description |
| --- | --- | --- |
| apim-request-id | string | A request ID used for troubleshooting purposes. |

## Components

### AzureAIFoundryModelsApiVersion

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `v1``preview` |

### AzureCompletionsSamplingParams

Sampling parameters for controlling the behavior of completions.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| max\_completion\_tokens | integer |  | No |  |
| max\_tokens | integer (int32) | The maximum number of tokens in the generated output. | No |  |
| reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| response\_format | OpenAI.ResponseFormatText or OpenAI.ResponseFormatJsonSchema or OpenAI.ResponseFormatJsonObject |  | No |  |
| seed | integer | A seed value initializes the randomness during sampling. | No | 42 |
| temperature | number | A higher temperature increases randomness in the outputs. | No | 1 |
| tools | array of OpenAI.ChatCompletionTool |  | No |  |
| top\_p | number | An alternative to temperature for nucleus sampling; 1.0 includes all tokens. | No | 1 |

### AzureResponsesSamplingParams

Sampling parameters for controlling the behavior of responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| max\_tokens | integer (int32) | The maximum number of tokens in the generated output. | No |  |
| reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| seed | integer | A seed value initializes the randomness during sampling. | No | 42 |
| temperature | number | A higher temperature increases randomness in the outputs. | No | 1 |
| text | OpenAI.CreateEvalResponsesRunDataSourceSamplingParamsText |  | No |  |
| tools | array of OpenAI.Tool |  | No |  |
| top\_p | number | An alternative to temperature for nucleus sampling; 1.0 includes all tokens. | No | 1 |

### AzureToolApprovalResponse

*Azure tool approval response*

An Azure tool approval response in the request input.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| approval\_request\_id | string | The ID of the approval request being answered. | Yes |  |
| approve | boolean | Whether the request was approved. | Yes |  |
| type | enum | The type of the item. Always `tool_approval_response`.Possible values: `tool_approval_response` | Yes |  |

### EvalGraderEndpoint

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| headers | object or null | Optional HTTP headers to include in requests to the endpoint | No |  |
| name | string | The name of the grader | Yes |  |
| pass\_threshold | number or null | Optional threshold score above which the grade is considered passingIf not specified, all scores are considered valid | No |  |
| rate\_limit | integer or null | Optional rate limit for requests per second to the endpointMust be a positive integer | No |  |
| type | enum | Possible values: `endpoint` | Yes | endpoint |
| url | string | The HTTPS URL of the endpoint to call for grading**Constraints:** pattern: `^https://` | Yes |  |

### OpenAI.Annotation

An annotation that applies to a span of output text.

### Discriminator for OpenAI.Annotation

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `file_citation` | OpenAI.FileCitationBody |
| `url_citation` | OpenAI.UrlCitationBody |
| `container_file_citation` | OpenAI.ContainerFileCitationBody |
| `file_path` | OpenAI.FilePath |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.AnnotationType |  | Yes |  |

### OpenAI.AnnotationType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `file_citation``url_citation``container_file_citation``file_path` |

### OpenAI.ApplyPatchCallOutputStatusParam

*Apply patch call output status*

Outcome values reported for apply\_patch tool call outputs.

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `completed``failed` |

### OpenAI.ApplyPatchCallStatusParam

*Apply patch call status*

Status values reported for apply\_patch tool calls.

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `in_progress``completed` |

### OpenAI.ApplyPatchCreateFileOperationParam

*Apply patch create file operation*

Instruction for creating a new file via the apply\_patch tool.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| diff | string | Unified diff content to apply when creating the file.**Constraints:** maxLength: 10485760 | Yes |  |
| path | string | Path of the file to create relative to the workspace root.**Constraints:** minLength: 1 | Yes |  |
| type | enum | The operation type. Always `create_file`.Possible values: `create_file` | Yes | create\_file |

### OpenAI.ApplyPatchDeleteFileOperationParam

*Apply patch delete file operation*

Instruction for deleting an existing file via the apply\_patch tool.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| path | string | Path of the file to delete relative to the workspace root.**Constraints:** minLength: 1 | Yes |  |
| type | enum | The operation type. Always `delete_file`.Possible values: `delete_file` | Yes | delete\_file |

### OpenAI.ApplyPatchOperationParam

*Apply patch operation*

One of the create\_file, delete\_file, or update\_file operations supplied to the apply\_patch tool.

### Discriminator for OpenAI.ApplyPatchOperationParam

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `create_file` | OpenAI.ApplyPatchCreateFileOperationParam |
| `delete_file` | OpenAI.ApplyPatchDeleteFileOperationParam |
| `update_file` | OpenAI.ApplyPatchUpdateFileOperationParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.ApplyPatchOperationParamType |  | Yes |  |

### OpenAI.ApplyPatchOperationParamType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `create_file``delete_file``update_file` |

### OpenAI.ApplyPatchToolParam

*Apply patch tool*

Allows the assistant to create, delete, or update files using unified diffs.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of the tool. Always `apply_patch`.Possible values: `apply_patch` | Yes | apply\_patch |

### OpenAI.ApplyPatchUpdateFileOperationParam

*Apply patch update file operation*

Instruction for updating an existing file via the apply\_patch tool.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| diff | string | Unified diff content to apply to the existing file.**Constraints:** maxLength: 10485760 | Yes |  |
| path | string | Path of the file to update relative to the workspace root.**Constraints:** minLength: 1 | Yes |  |
| type | enum | The operation type. Always `update_file`.Possible values: `update_file` | Yes | update\_file |

### OpenAI.ApproximateLocation

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| city | string or null |  | No |  |
| country | string or null |  | No |  |
| region | string or null |  | No |  |
| timezone | string or null |  | No |  |
| type | enum | The type of location approximation. Always `approximate`.Possible values: `approximate` | Yes | approximate |

### OpenAI.AutoCodeInterpreterToolParam

*Automatic Code Interpreter Tool Parameters*

Configuration for a code interpreter container. Optionally specify the IDs of the files to run the code on.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_ids | array of string | An optional list of uploaded files to make available to your code.**Constraints:** maxItems: 50 | No |  |
| memory\_limit | OpenAI.ContainerMemoryLimit or null |  | No |  |
| network\_policy | OpenAI.ContainerNetworkPolicyParam | Network access policy for the container. | No |  |
| type | enum | Always `auto`.Possible values: `auto` | Yes | auto |

### OpenAI.ChatCompletionTool

*Function tool*

A function tool that can be used to generate a response.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| function | OpenAI.FunctionObject |  | Yes |  |
| type | enum | The type of the tool. Currently, only `function` is supported.Possible values: `function` | Yes |  |

### OpenAI.ClickButtonType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `left``right``wheel``back``forward` |

### OpenAI.ClickParam

*Click*

A click action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| button | OpenAI.ClickButtonType |  | Yes |  |
| keys | array of string or null |  | No |  |
| type | enum | Specifies the event type. For a click action, this property is always `click`.Possible values: `click` | Yes | click |
| x | integer | The x-coordinate where the click occurred. | Yes |  |
| y | integer | The y-coordinate where the click occurred. | Yes |  |

### OpenAI.CodeInterpreterOutputImage

*Code interpreter output image*

The image output from the code interpreter.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of the output. Always `image`.Possible values: `image` | Yes | image |
| url | string (uri) | The URL of the image output from the code interpreter. | Yes |  |

### OpenAI.CodeInterpreterOutputLogs

*Code interpreter output logs*

The logs output from the code interpreter.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| logs | string | The logs output from the code interpreter. | Yes |  |
| type | enum | The type of the output. Always `logs`.Possible values: `logs` | Yes | logs |

### OpenAI.CodeInterpreterTool

*Code interpreter*

A tool that runs Python code to help generate a response to a prompt.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| container | string or OpenAI.AutoCodeInterpreterToolParam | The code interpreter container. Can be a container ID or an object that specifies uploaded file IDs to make available to your code, along with an optional `memory_limit` setting. | Yes |  |
| type | enum | The type of the code interpreter tool. Always `code_interpreter`.Possible values: `code_interpreter` | Yes |  |

### OpenAI.ComparisonFilter

*Comparison Filter*

A filter used to compare a specified attribute key to a given value using a defined comparison operation.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| key | string | The key to compare against the value. | Yes |  |
| type | enum | Specifies the comparison operator: `eq`, `ne`, `gt`, `gte`, `lt`, `lte`, `in`, `nin`. - `eq`: equals - `ne`: not equal - `gt`: greater than - `gte`: greater than or equal - `lt`: less than - `lte`: less than or equal - `in`: in - `nin`: not inPossible values: `eq`, `ne`, `gt`, `gte`, `lt`, `lte`, `in`, `nin` | Yes | eq |
| value | string or number or boolean or array of string or number | The value to compare against the attribute key; supports string, number, or boolean types. | Yes |  |

### OpenAI.CompoundFilter

*Compound Filter*

Combine multiple filters using `and` or `or`.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| filters | array of OpenAI.ComparisonFilter or object | Array of filters to combine. Items can be `ComparisonFilter` or `CompoundFilter`. | Yes |  |
| type | enum | Type of operation: `and` or `or`.Possible values: `and`, `or` | Yes |  |

### OpenAI.ComputerAction

### Discriminator for OpenAI.ComputerAction

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `click` | OpenAI.ClickParam |
| `double_click` | OpenAI.DoubleClickAction |
| `drag` | OpenAI.DragParam |
| `keypress` | OpenAI.KeyPressAction |
| `move` | OpenAI.MoveParam |
| `screenshot` | OpenAI.ScreenshotParam |
| `scroll` | OpenAI.ScrollParam |
| `type` | OpenAI.TypeParam |
| `wait` | OpenAI.WaitParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.ComputerActionType |  | Yes |  |

### OpenAI.ComputerActionList

*Computer Action List*

Flattened batched actions for `computer_use`. Each action includes an `type` discriminator and action-specific fields.

**Array of**: OpenAI.ComputerAction

### OpenAI.ComputerActionType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `click``double_click``drag``keypress``move``screenshot``scroll``type``wait` |

### OpenAI.ComputerCallSafetyCheckParam

A pending safety check for the computer call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | No |  |
| id | string | The ID of the pending safety check. | Yes |  |
| message | string or null |  | No |  |

### OpenAI.ComputerEnvironment

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `windows``mac``linux``ubuntu``browser` |

### OpenAI.ComputerScreenshotContent

*Computer screenshot*

A screenshot of a computer.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.ImageDetail |  | Yes |  |
| file\_id | string or null |  | Yes |  |
| image\_url | string or null |  | Yes |  |
| type | enum | Specifies the event type. For a computer screenshot, this property is always set to `computer_screenshot`.Possible values: `computer_screenshot` | Yes | computer\_screenshot |

### OpenAI.ComputerScreenshotImage

A computer screenshot image used with the computer use tool.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_id | string | The identifier of an uploaded file that contains the screenshot. | No |  |
| image\_url | string (uri) | The URL of the screenshot image. | No |  |
| type | enum | Specifies the event type. For a computer screenshot, this property is always set to `computer_screenshot`.Possible values: `computer_screenshot` | Yes | computer\_screenshot |

### OpenAI.ComputerTool

*Computer*

A tool that controls a virtual computer.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of the computer tool. Always `computer`.Possible values: `computer` | Yes | computer |

### OpenAI.ComputerUsePreviewTool

*Computer use preview*

A tool that controls a virtual computer.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| display\_height | integer | The height of the computer display. | Yes |  |
| display\_width | integer | The width of the computer display. | Yes |  |
| environment | OpenAI.ComputerEnvironment |  | Yes |  |
| type | enum | The type of the computer use tool. Always `computer_use_preview`.Possible values: `computer_use_preview` | Yes | computer\_use\_preview |

### OpenAI.ContainerAutoParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_ids | array of string | An optional list of uploaded files to make available to your code.**Constraints:** maxItems: 50 | No |  |
| memory\_limit | OpenAI.ContainerMemoryLimit or null |  | No |  |
| network\_policy | OpenAI.ContainerNetworkPolicyParam | Network access policy for the container. | No |  |
| skills | array of OpenAI.ContainerSkill | An optional list of skills referenced by id or inline data.**Constraints:** maxItems: 200 | No |  |
| type | enum | Automatically creates a container for this requestPossible values: `container_auto` | Yes | container\_auto |

### OpenAI.ContainerFileCitationBody

*Container file citation*

A citation for a container file used to generate a model response.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| container\_id | string | The ID of the container file. | Yes |  |
| end\_index | integer | The index of the last character of the container file citation in the message. | Yes |  |
| file\_id | string | The ID of the file. | Yes |  |
| filename | string | The filename of the container file cited. | Yes |  |
| start\_index | integer | The index of the first character of the container file citation in the message. | Yes |  |
| type | enum | The type of the container file citation. Always `container_file_citation`.Possible values: `container_file_citation` | Yes | container\_file\_citation |

### OpenAI.ContainerMemoryLimit

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `1g``4g``16g``64g` |

### OpenAI.ContainerNetworkPolicyAllowlistParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| allowed\_domains | array of string | A list of allowed domains when type is `allowlist`.**Constraints:** minItems: 1 | Yes |  |
| type | enum | Allow outbound network access only to specified domains. Always `allowlist`.Possible values: `allowlist` | Yes | allowlist |

### OpenAI.ContainerNetworkPolicyDisabledParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | Disable outbound network access. Always `disabled`.Possible values: `disabled` | Yes | disabled |

### OpenAI.ContainerNetworkPolicyParam

Network access policy for the container.

### Discriminator for OpenAI.ContainerNetworkPolicyParam

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `disabled` | OpenAI.ContainerNetworkPolicyDisabledParam |
| `allowlist` | OpenAI.ContainerNetworkPolicyAllowlistParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.ContainerNetworkPolicyParamType |  | Yes |  |

### OpenAI.ContainerNetworkPolicyParamType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `disabled``allowlist` |

### OpenAI.ContainerSkill

### Discriminator for OpenAI.ContainerSkill

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `skill_reference` | OpenAI.SkillReferenceParam |
| `inline` | OpenAI.InlineSkillParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.ContainerSkillType |  | Yes |  |

### OpenAI.ContainerSkillType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `skill_reference``inline` |

### OpenAI.CoordParam

*Coordinate*

An x/y coordinate pair, e.g. `{ x: 100, y: 200 }`.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| x | integer | The x-coordinate. | Yes |  |
| y | integer | The y-coordinate. | Yes |  |

### OpenAI.CreateChatCompletionRequestResponseFormat

An object specifying the format that the model must output. Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the Structured Outputs guide. Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

### Discriminator for OpenAI.CreateChatCompletionRequestResponseFormat

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `json_schema` | OpenAI.ResponseFormatJsonSchema |
| `text` | OpenAI.CreateChatCompletionRequestResponseFormatResponseFormatText |
| `json_object` | OpenAI.CreateChatCompletionRequestResponseFormatResponseFormatJsonObject |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.CreateChatCompletionRequestResponseFormatType |  | Yes |  |

### OpenAI.CreateChatCompletionRequestResponseFormatResponseFormatJsonObject

*JSON object*

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `json_object`.Possible values: `json_object` | Yes |  |

### OpenAI.CreateChatCompletionRequestResponseFormatResponseFormatText

*Text*

Default response format. Used to generate text responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `text`.Possible values: `text` | Yes |  |

### OpenAI.CreateChatCompletionRequestResponseFormatType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `text``json_schema``json_object` |

### OpenAI.CreateEvalCompletionsRunDataSource

*CompletionsRunDataSource*

A CompletionsRunDataSource object describing a model sampling configuration.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input\_messages | OpenAI.CreateEvalCompletionsRunDataSourceInputMessagesTemplate or OpenAI.CreateEvalCompletionsRunDataSourceInputMessagesItemReference | Used when sampling from a model. Dictates the structure of the messages passed into the model. Can either be a reference to a prebuilt trajectory (ie, `item.input_trajectory`), or a template with variable references to the `item` namespace. | No |  |
| model | string | The name of the model to use for generating completions (e.g. "o3-mini"). | No |  |
| sampling\_params | AzureCompletionsSamplingParams | Sampling parameters for controlling the behavior of completions. | No |  |
| source | OpenAI.EvalJsonlFileContentSource or OpenAI.EvalJsonlFileIdSource or OpenAI.EvalStoredCompletionsSource | Determines what populates the `item` namespace in this run's data source. | Yes |  |
| type | enum | The type of run data source. Always `completions`.Possible values: `completions` | Yes | completions |

### OpenAI.CreateEvalCompletionsRunDataSourceInputMessagesItemReference

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| item\_reference | string |  | Yes |  |
| type | enum | Possible values: `item_reference` | Yes |  |

### OpenAI.CreateEvalCompletionsRunDataSourceInputMessagesTemplate

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| template | array of OpenAI.EasyInputMessage or OpenAI.EvalItem |  | Yes |  |
| type | enum | Possible values: `template` | Yes |  |

### OpenAI.CreateEvalCompletionsRunDataSourceSamplingParams

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| max\_completion\_tokens | integer |  | No |  |
| reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| response\_format | OpenAI.ResponseFormatText or OpenAI.ResponseFormatJsonSchema or OpenAI.ResponseFormatJsonObject |  | No |  |
| seed | integer | A seed value initializes the randomness during sampling. | No | 42 |
| temperature | number | A higher temperature increases randomness in the outputs. | No | 1 |
| tools | array of OpenAI.ChatCompletionTool |  | No |  |
| top\_p | number | An alternative to temperature for nucleus sampling; 1.0 includes all tokens. | No | 1 |

### OpenAI.CreateEvalCustomDataSourceConfig

*CustomDataSourceConfig*

A CustomDataSourceConfig object that defines the schema for the data source used for the evaluation runs. This schema is used to define the shape of the data that will be:

- Used to define your testing criteria and
- What data is required when creating a run

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| include\_sample\_schema | boolean | Whether the eval should expect you to populate the sample namespace (ie, by generating responses off of your data source) | No |  |
| item\_schema | object | The json schema for each row in the data source. | Yes |  |
| type | enum | The type of data source. Always `custom`.Possible values: `custom` | Yes | custom |

### OpenAI.CreateEvalItem

*CreateEvalItem*

A chat message that makes up the prompt or context. May include variable references to the `item` namespace, ie {{item.name}}.

This component can be one of the following:

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | string |  | Yes |  |
| role | string |  | Yes |  |

- OpenAI.EvalItem

### OpenAI.CreateEvalJsonlRunDataSource

*JsonlRunDataSource*

A JsonlRunDataSource object with that specifies a JSONL file that matches the eval

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| source | OpenAI.EvalJsonlFileContentSource or OpenAI.EvalJsonlFileIdSource | Determines what populates the `item` namespace in the data source. | Yes |  |
| type | enum | The type of data source. Always `jsonl`.Possible values: `jsonl` | Yes | jsonl |

### OpenAI.CreateEvalLabelModelGrader

*LabelModelGrader*

A LabelModelGrader object which uses a model to assign labels to each item in the evaluation.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input | array of OpenAI.CreateEvalItem | A list of chat messages forming the prompt or context. May include variable references to the `item` namespace, ie {{item.name}}. | Yes |  |
| labels | array of string | The labels to classify to each item in the evaluation. | Yes |  |
| model | string | The model to use for the evaluation. Must support structured outputs. | Yes |  |
| name | string | The name of the grader. | Yes |  |
| passing\_labels | array of string | The labels that indicate a passing result. Must be a subset of labels. | Yes |  |
| type | enum | The object type, which is always `label_model`.Possible values: `label_model` | Yes |  |

### OpenAI.CreateEvalLogsDataSourceConfig

*LogsDataSourceConfig*

A data source config which specifies the metadata property of your logs query. This is usually metadata like `usecase=chatbot` or `prompt-version=v2`, etc.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| metadata | object | Metadata filters for the logs data source. | No |  |
| type | enum | The type of data source. Always `logs`.Possible values: `logs` | Yes | logs |

### OpenAI.CreateEvalResponsesRunDataSource

*ResponsesRunDataSource*

A ResponsesRunDataSource object describing a model sampling configuration.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input\_messages | OpenAI.CreateEvalResponsesRunDataSourceInputMessagesTemplate or OpenAI.CreateEvalResponsesRunDataSourceInputMessagesItemReference | Used when sampling from a model. Dictates the structure of the messages passed into the model. Can either be a reference to a prebuilt trajectory (ie, `item.input_trajectory`), or a template with variable references to the `item` namespace. | No |  |
| model | string | The name of the model to use for generating completions (e.g. "o3-mini"). | No |  |
| sampling\_params | AzureResponsesSamplingParams | Sampling parameters for controlling the behavior of responses. | No |  |
| source | OpenAI.EvalJsonlFileContentSource or OpenAI.EvalJsonlFileIdSource or OpenAI.EvalResponsesSource | Determines what populates the `item` namespace in this run's data source. | Yes |  |
| type | enum | The type of run data source. Always `responses`.Possible values: `responses` | Yes | responses |

### OpenAI.CreateEvalResponsesRunDataSourceInputMessagesItemReference

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| item\_reference | string |  | Yes |  |
| type | enum | Possible values: `item_reference` | Yes |  |

### OpenAI.CreateEvalResponsesRunDataSourceInputMessagesTemplate

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| template | array of object or OpenAI.EvalItem |  | Yes |  |
| type | enum | Possible values: `template` | Yes |  |

### OpenAI.CreateEvalResponsesRunDataSourceSamplingParams

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| seed | integer | A seed value initializes the randomness during sampling. | No | 42 |
| temperature | number | A higher temperature increases randomness in the outputs. | No | 1 |
| text | OpenAI.CreateEvalResponsesRunDataSourceSamplingParamsText |  | No |  |
| tools | array of OpenAI.Tool |  | No |  |
| top\_p | number | An alternative to temperature for nucleus sampling; 1.0 includes all tokens. | No | 1 |

### OpenAI.CreateEvalResponsesRunDataSourceSamplingParamsText

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| format | OpenAI.TextResponseFormatConfiguration | An object specifying the format that the model must output.Configuring `{ "type": "json_schema" }` enables Structured Outputs,which ensures the model will match your supplied JSON schema. Learn more in theThe default format is `{ "type": "text" }` with no additional options.**Not recommended for gpt-4o and newer models:**Setting to `{ "type": "json_object" }` enables the older JSON mode, whichensures the message the model generates is valid JSON. Using `json_schema`is preferred for models that support it. | No |  |

### OpenAI.CreateEvalRunRequest

*CreateEvalRunRequest*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data\_source | OpenAI.CreateEvalJsonlRunDataSource or OpenAI.CreateEvalCompletionsRunDataSource or OpenAI.CreateEvalResponsesRunDataSource | Details about the run's data source. | Yes |  |
| metadata | OpenAI.Metadata or null |  | No |  |
| name | string | The name of the run. | No |  |

### OpenAI.CreateEvalStoredCompletionsDataSourceConfig

*StoredCompletionsDataSourceConfig*

Deprecated in favor of LogsDataSourceConfig.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| metadata | object | Metadata filters for the stored completions data source. | No |  |
| type | enum | The type of data source. Always `stored_completions`.Possible values: `stored_completions` | Yes | stored\_completions |

### OpenAI.CustomGrammarFormatParam

*Grammar format*

A grammar defined by the user.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| definition | string | The grammar definition. | Yes |  |
| syntax | OpenAI.GrammarSyntax1 |  | Yes |  |
| type | enum | Grammar format. Always `grammar`.Possible values: `grammar` | Yes | grammar |

### OpenAI.CustomTextFormatParam

*Text format*

Unconstrained free-form text.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | Unconstrained text format. Always `text`.Possible values: `text` | Yes | text |

### OpenAI.CustomToolParam

*Custom tool*

A custom tool that processes input using a specified format. Learn more about custom tools

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| defer\_loading | boolean | Whether this tool should be deferred and discovered via tool search. | No |  |
| description | string | Optional description of the custom tool, used to provide more context. | No |  |
| format | OpenAI.CustomToolParamFormat | The input format for the custom tool. Default is unconstrained text. | No |  |
| └─ type | OpenAI.CustomToolParamFormatType |  | Yes |  |
| name | string | The name of the custom tool, used to identify it in tool calls. | Yes |  |
| type | enum | The type of the custom tool. Always `custom`.Possible values: `custom` | Yes | custom |

### OpenAI.CustomToolParamFormat

The input format for the custom tool. Default is unconstrained text.

### Discriminator for OpenAI.CustomToolParamFormat

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `text` | OpenAI.CustomTextFormatParam |
| `grammar` | OpenAI.CustomGrammarFormatParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.CustomToolParamFormatType |  | Yes |  |

### OpenAI.CustomToolParamFormatType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `text``grammar` |

### OpenAI.DetailEnum

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `low``high``auto``original` |

### OpenAI.DoubleClickAction

*DoubleClick*

A double click action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| keys | array of string or null |  | Yes |  |
| type | enum | Specifies the event type. For a double click action, this property is always set to `double_click`.Possible values: `double_click` | Yes | double\_click |
| x | integer | The x-coordinate where the double click occurred. | Yes |  |
| y | integer | The y-coordinate where the double click occurred. | Yes |  |

### OpenAI.DragParam

*Drag*

A drag action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| keys | array of string or null |  | No |  |
| path | array of OpenAI.CoordParam | An array of coordinates representing the path of the drag action. Coordinates will appear as an array of objects, eg`<br>  [ { x: 100, y: 200 }, { x: 200, y: 300 } ]<br>  ` | Yes |  |
| type | enum | Specifies the event type. For a drag action, this property is always set to `drag`.Possible values: `drag` | Yes | drag |

### OpenAI.EasyInputMessage

*Input message*

A message input to the model with a role indicating instruction following hierarchy. Instructions given with the `developer` or `system` role take precedence over instructions given with the `user` role. Messages with the `assistant` role are presumed to have been generated by the model in previous interactions.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | string or OpenAI.InputMessageContentList | Text, image, or audio input to the model, used to generate a response. Can also contain previous assistant responses. | Yes |  |
| phase | OpenAI.MessagePhase or null |  | No |  |
| role | enum | The role of the message input. One of `user`, `assistant`, `system`, or`developer`.Possible values: `user`, `assistant`, `system`, `developer` | Yes |  |
| status | enum | The status of item. One of `in_progress`, `completed`, or`incomplete`. Populated when items are returned via API.Possible values: `in_progress`, `completed`, `incomplete` | No |  |
| type | enum | The type of the message input. Always `message`.Possible values: `message` | Yes |  |

### OpenAI.EmptyModelParam

**Type**: object

### OpenAI.Eval

*Eval*

An Eval object with a data source config and testing criteria. An Eval represents a task to be done for your LLM integration. Like:

- Improve the quality of my chatbot
- See how well my chatbot handles customer support
- Check if o4-mini is better at my usecase than gpt-4o

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| created\_at | integer (unixtime) | The Unix timestamp (in seconds) for when the eval was created. | Yes |  |
| data\_source\_config | OpenAI.EvalCustomDataSourceConfig or OpenAI.EvalLogsDataSourceConfig or OpenAI.EvalStoredCompletionsDataSourceConfig | Configuration of data sources used in runs of the evaluation. | Yes |  |
| id | string | Unique identifier for the evaluation. | Yes |  |
| metadata | OpenAI.Metadata or null |  | Yes |  |
| name | string | The name of the evaluation. | Yes |  |
| object | enum | The object type.Possible values: `eval` | Yes | eval |
| testing\_criteria | array of OpenAI.CreateEvalLabelModelGrader or OpenAI.EvalGraderStringCheck or OpenAI.EvalGraderTextSimilarity or OpenAI.EvalGraderPython or OpenAI.EvalGraderScoreModel or EvalGraderEndpoint | A list of testing criteria. | Yes |  |

### OpenAI.EvalApiError

*EvalApiError*

An object representing an error response from the Eval API.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string | The error code. | Yes |  |
| message | string | The error message. | Yes |  |

### OpenAI.EvalCustomDataSourceConfig

*CustomDataSourceConfig*

A CustomDataSourceConfig which specifies the schema of your `item` and optionally `sample` namespaces. The response schema defines the shape of the data that will be:

- Used to define your testing criteria and
- What data is required when creating a run

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| schema | object | The json schema for the run data source items. Learn how to build JSON schemas [here](https://json-schema.org/). | Yes |  |
| type | enum | The type of data source. Always `custom`.Possible values: `custom` | Yes | custom |

### OpenAI.EvalGraderPython

*PythonGrader*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| image\_tag | string | The image tag to use for the python script. | No |  |
| name | string | The name of the grader. | Yes |  |
| pass\_threshold | number | The threshold for the score. | No |  |
| source | string | The source code of the python script. | Yes |  |
| type | enum | The object type, which is always `python`.Possible values: `python` | Yes |  |

### OpenAI.EvalGraderScoreModel

*ScoreModelGrader*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input | array of OpenAI.EvalItem | The input messages evaluated by the grader. Supports text, output text, input image, and input audio content blocks, and may include template strings. | Yes |  |
| model | string | The model to use for the evaluation. | Yes |  |
| name | string | The name of the grader. | Yes |  |
| pass\_threshold | number | The threshold for the score. | No |  |
| range | array of number | The range of the score. Defaults to `[0, 1]`. | No |  |
| sampling\_params | OpenAI.EvalGraderScoreModelSamplingParams |  | No |  |
| └─ max\_completions\_tokens | integer or null |  | No |  |
| └─ reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| └─ seed | integer or null |  | No |  |
| └─ temperature | number or null |  | No |  |
| └─ top\_p | number or null |  | No | 1 |
| type | enum | The object type, which is always `score_model`.Possible values: `score_model` | Yes |  |

### OpenAI.EvalGraderScoreModelSamplingParams

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| max\_completions\_tokens | integer or null |  | No |  |
| reasoning\_effort | OpenAI.ReasoningEffort | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. | No |  |
| seed | integer or null |  | No |  |
| temperature | number or null |  | No |  |
| top\_p | number or null |  | No |  |

### OpenAI.EvalGraderStringCheck

*StringCheckGrader*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input | string | The input text. This may include template strings. | Yes |  |
| name | string | The name of the grader. | Yes |  |
| operation | enum | The string check operation to perform. One of `eq`, `ne`, `like`, or `ilike`.Possible values: `eq`, `ne`, `like`, `ilike` | Yes |  |
| reference | string | The reference text. This may include template strings. | Yes |  |
| type | enum | The object type, which is always `string_check`.Possible values: `string_check` | Yes |  |

### OpenAI.EvalGraderTextSimilarity

*TextSimilarityGrader*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| evaluation\_metric | enum | The evaluation metric to use. One of `cosine`, `fuzzy_match`, `bleu`,`gleu`, `meteor`, `rouge_1`, `rouge_2`, `rouge_3`, `rouge_4`, `rouge_5`, or `rouge_l`.Possible values: `cosine`, `fuzzy_match`, `bleu`, `gleu`, `meteor`, `rouge_1`, `rouge_2`, `rouge_3`, `rouge_4`, `rouge_5`, `rouge_l` | Yes |  |
| input | string | The text being graded. | Yes |  |
| name | string | The name of the grader. | Yes |  |
| pass\_threshold | number | The threshold for the score. | Yes |  |
| reference | string | The text being graded against. | Yes |  |
| type | enum | The type of grader.Possible values: `text_similarity` | Yes | text\_similarity |

### OpenAI.EvalItem

*Eval message object*

A message input to the model with a role indicating instruction following hierarchy. Instructions given with the `developer` or `system` role take precedence over instructions given with the `user` role. Messages with the `assistant` role are presumed to have been generated by the model in previous interactions.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | OpenAI.EvalItemContent | Inputs to the model - can contain template strings. Supports text, output text, input images, and input audio, either as a single item or an array of items. | Yes |  |
| role | enum | The role of the message input. One of `user`, `assistant`, `system`, or`developer`.Possible values: `user`, `assistant`, `system`, `developer` | Yes |  |
| type | enum | The type of the message input. Always `message`.Possible values: `message` | No |  |

### OpenAI.EvalItemContent

*Eval content*

Inputs to the model - can contain template strings. Supports text, output text, input images, and input audio, either as a single item or an array of items.

This component can be one of the following:

- OpenAI.EvalItemContentItem
- OpenAI.EvalItemContentArray

### OpenAI.EvalItemContentArray

*An array of Input text, Output text, Input image, and Input audio*

A list of inputs, each of which may be either an input text, output text, input image, or input audio object.

**Array of**: OpenAI.EvalItemContentItem

### OpenAI.EvalItemContentItem

*Eval content item*

A single content item: input text, output text, input image, or input audio.

This component can be one of the following:

- OpenAI.EvalItemContentText
- OpenAI.EvalItemContentItemObject

### OpenAI.EvalItemContentItemObject

*Eval content item*

A single content item: input text, output text, input image, or input audio.

### Discriminator for OpenAI.EvalItemContentItemObject

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `output_text` | OpenAI.EvalItemContentOutputText |
| `input_image` | OpenAI.EvalItemInputImage |
| `input_audio` | OpenAI.InputAudio |
| `input_text` | OpenAI.EvalItemContentItemObjectInputTextContent |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.EvalItemContentItemObjectType |  | Yes |  |

### OpenAI.EvalItemContentItemObjectInputTextContent

*Input text*

A text input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text input to the model. | Yes |  |
| type | enum | The type of the input item. Always `input_text`.Possible values: `input_text` | Yes | input\_text |

### OpenAI.EvalItemContentItemObjectType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `input_text``output_text``input_image``input_audio` |

### OpenAI.EvalItemContentOutputText

*Output text*

A text output from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text output from the model. | Yes |  |
| type | enum | The type of the output text. Always `output_text`.Possible values: `output_text` | Yes |  |

### OpenAI.EvalItemContentText

*Text input*

A text input to the model.

**Type**: string

### OpenAI.EvalItemInputImage

*Input image*

An image input block used within EvalItem content arrays.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | string | The detail level of the image to be sent to the model. One of `high`, `low`, or `auto`. Defaults to `auto`. | No |  |
| image\_url | string (uri) | The URL of the image input. | Yes |  |
| type | enum | The type of the image input. Always `input_image`.Possible values: `input_image` | Yes |  |

### OpenAI.EvalJsonlFileContentSource

*EvalJsonlFileContentSource*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | array of OpenAI.EvalJsonlFileContentSourceContent | The content of the jsonl file. | Yes |  |
| type | enum | The type of jsonl source. Always `file_content`.Possible values: `file_content` | Yes | file\_content |

### OpenAI.EvalJsonlFileContentSourceContent

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| item | object |  | Yes |  |
| sample | object |  | No |  |

### OpenAI.EvalJsonlFileIdSource

*EvalJsonlFileIdSource*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| id | string | The identifier of the file. | Yes |  |
| type | enum | The type of jsonl source. Always `file_id`.Possible values: `file_id` | Yes | file\_id |

### OpenAI.EvalList

*EvalList*

An object representing a list of evals.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data | array of OpenAI.Eval | An array of eval objects. | Yes |  |
| first\_id | string | The identifier of the first eval in the data array. | Yes |  |
| has\_more | boolean | Indicates whether there are more evals available. | Yes |  |
| last\_id | string | The identifier of the last eval in the data array. | Yes |  |
| object | enum | The type of this object. It is always set to "list".Possible values: `list` | Yes | list |

### OpenAI.EvalLogsDataSourceConfig

*LogsDataSourceConfig*

A LogsDataSourceConfig which specifies the metadata property of your logs query. This is usually metadata like `usecase=chatbot` or `prompt-version=v2`, etc. The schema returned by this data source config is used to defined what variables are available in your evals. `item` and `sample` are both defined when using this data source config.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| metadata | OpenAI.Metadata or null |  | No |  |
| schema | object | The json schema for the run data source items. Learn how to build JSON schemas [here](https://json-schema.org/). | Yes |  |
| type | enum | The type of data source. Always `logs`.Possible values: `logs` | Yes | logs |

### OpenAI.EvalResponsesSource

*EvalResponsesSource*

A EvalResponsesSource object describing a run data source configuration.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| created\_after | integer or null |  | No |  |
| created\_before | integer or null |  | No |  |
| instructions\_search | string or null |  | No |  |
| metadata | object or null |  | No |  |
| model | string or null |  | No |  |
| reasoning\_effort | OpenAI.ReasoningEffort or null |  | No |  |
| temperature | number or null |  | No |  |
| tools | array of string or null |  | No |  |
| top\_p | number or null |  | No |  |
| type | enum | The type of run data source. Always `responses`.Possible values: `responses` | Yes |  |
| users | array of string or null |  | No |  |

### OpenAI.EvalRun

*EvalRun*

A schema representing an evaluation run.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| created\_at | integer (unixtime) | Unix timestamp (in seconds) when the evaluation run was created. | Yes |  |
| data\_source | OpenAI.CreateEvalJsonlRunDataSource or OpenAI.CreateEvalCompletionsRunDataSource or OpenAI.CreateEvalResponsesRunDataSource | Information about the run's data source. | Yes |  |
| error | OpenAI.EvalApiError | An object representing an error response from the Eval API. | Yes |  |
| eval\_id | string | The identifier of the associated evaluation. | Yes |  |
| id | string | Unique identifier for the evaluation run. | Yes |  |
| metadata | OpenAI.Metadata or null |  | Yes |  |
| model | string | The model that is evaluated, if applicable. | Yes |  |
| name | string | The name of the evaluation run. | Yes |  |
| object | enum | The type of the object. Always "eval.run".Possible values: `eval.run` | Yes | eval.run |
| per\_model\_usage | array of OpenAI.EvalRunPerModelUsage | Usage statistics for each model during the evaluation run. | Yes |  |
| per\_testing\_criteria\_results | array of OpenAI.EvalRunPerTestingCriteriaResults | Results per testing criteria applied during the evaluation run. | Yes |  |
| report\_url | string (uri) | The URL to the rendered evaluation run report on the UI dashboard. | Yes |  |
| result\_counts | OpenAI.EvalRunResultCounts |  | Yes |  |
| └─ errored | integer |  | Yes |  |
| └─ failed | integer |  | Yes |  |
| └─ passed | integer |  | Yes |  |
| └─ total | integer |  | Yes |  |
| status | string | The status of the evaluation run. | Yes |  |

### OpenAI.EvalRunList

*EvalRunList*

An object representing a list of runs for an evaluation.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data | array of OpenAI.EvalRun | An array of eval run objects. | Yes |  |
| first\_id | string | The identifier of the first eval run in the data array. | Yes |  |
| has\_more | boolean | Indicates whether there are more evals available. | Yes |  |
| last\_id | string | The identifier of the last eval run in the data array. | Yes |  |
| object | enum | The type of this object. It is always set to "list".Possible values: `list` | Yes | list |

### OpenAI.EvalRunOutputItem

*EvalRunOutputItem*

A schema representing an evaluation run output item.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| created\_at | integer (unixtime) | Unix timestamp (in seconds) when the evaluation run was created. | Yes |  |
| datasource\_item | object | Details of the input data source item. | Yes |  |
| datasource\_item\_id | integer | The identifier for the data source item. | Yes |  |
| eval\_id | string | The identifier of the evaluation group. | Yes |  |
| id | string | Unique identifier for the evaluation run output item. | Yes |  |
| object | enum | The type of the object. Always "eval.run.output\_item".Possible values: `eval.run.output_item` | Yes | eval.run.output\_item |
| results | array of OpenAI.EvalRunOutputItemResult | A list of grader results for this output item. | Yes |  |
| run\_id | string | The identifier of the evaluation run associated with this output item. | Yes |  |
| sample | OpenAI.EvalRunOutputItemSample |  | Yes |  |
| └─ error | OpenAI.EvalApiError | An object representing an error response from the Eval API. | Yes |  |
| └─ finish\_reason | string |  | Yes |  |
| └─ input | array of OpenAI.EvalRunOutputItemSampleInput |  | Yes |  |
| └─ max\_completion\_tokens | integer |  | Yes |  |
| └─ model | string |  | Yes |  |
| └─ output | array of OpenAI.EvalRunOutputItemSampleOutput |  | Yes |  |
| └─ seed | integer |  | Yes |  |
| └─ temperature | number |  | Yes |  |
| └─ top\_p | number |  | Yes |  |
| └─ usage | OpenAI.EvalRunOutputItemSampleUsage |  | Yes |  |
| status | string | The status of the evaluation run. | Yes |  |

### OpenAI.EvalRunOutputItemList

*EvalRunOutputItemList*

An object representing a list of output items for an evaluation run.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data | array of OpenAI.EvalRunOutputItem | An array of eval run output item objects. | Yes |  |
| first\_id | string | The identifier of the first eval run output item in the data array. | Yes |  |
| has\_more | boolean | Indicates whether there are more eval run output items available. | Yes |  |
| last\_id | string | The identifier of the last eval run output item in the data array. | Yes |  |
| object | enum | The type of this object. It is always set to "list".Possible values: `list` | Yes | list |

### OpenAI.EvalRunOutputItemResult

*EvalRunOutputItemResult*

A single grader result for an evaluation run output item.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| name | string | The name of the grader. | Yes |  |
| passed | boolean | Whether the grader considered the output a pass. | Yes |  |
| sample | object or null | Optional sample or intermediate data produced by the grader. | No |  |
| score | number | The numeric score produced by the grader. | Yes |  |
| type | string | The grader type (for example, "string-check-grader"). | No |  |

### OpenAI.EvalRunOutputItemSample

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| error | OpenAI.EvalApiError | An object representing an error response from the Eval API. | Yes |  |
| finish\_reason | string |  | Yes |  |
| input | array of OpenAI.EvalRunOutputItemSampleInput |  | Yes |  |
| max\_completion\_tokens | integer |  | Yes |  |
| model | string |  | Yes |  |
| output | array of OpenAI.EvalRunOutputItemSampleOutput |  | Yes |  |
| seed | integer |  | Yes |  |
| temperature | number |  | Yes |  |
| top\_p | number |  | Yes |  |
| usage | OpenAI.EvalRunOutputItemSampleUsage |  | Yes |  |

### OpenAI.EvalRunOutputItemSampleInput

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | string |  | Yes |  |
| role | string |  | Yes |  |

### OpenAI.EvalRunOutputItemSampleOutput

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | string |  | No |  |
| role | string |  | No |  |

### OpenAI.EvalRunOutputItemSampleUsage

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| cached\_tokens | integer |  | Yes |  |
| completion\_tokens | integer |  | Yes |  |
| prompt\_tokens | integer |  | Yes |  |
| total\_tokens | integer |  | Yes |  |

### OpenAI.EvalRunPerModelUsage

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| cached\_tokens | integer |  | Yes |  |
| completion\_tokens | integer |  | Yes |  |
| invocation\_count | integer |  | Yes |  |
| model\_name | string |  | Yes |  |
| prompt\_tokens | integer |  | Yes |  |
| total\_tokens | integer |  | Yes |  |

### OpenAI.EvalRunPerTestingCriteriaResults

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| failed | integer |  | Yes |  |
| passed | integer |  | Yes |  |
| testing\_criteria | string |  | Yes |  |

### OpenAI.EvalRunResultCounts

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| errored | integer |  | Yes |  |
| failed | integer |  | Yes |  |
| passed | integer |  | Yes |  |
| total | integer |  | Yes |  |

### OpenAI.EvalStoredCompletionsDataSourceConfig

*StoredCompletionsDataSourceConfig*

Deprecated in favor of LogsDataSourceConfig.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| metadata | OpenAI.Metadata or null |  | No |  |
| schema | object | The json schema for the run data source items. Learn how to build JSON schemas [here](https://json-schema.org/). | Yes |  |
| type | enum | The type of data source. Always `stored_completions`.Possible values: `stored_completions` | Yes | stored\_completions |

### OpenAI.EvalStoredCompletionsSource

*StoredCompletionsRunDataSource*

A StoredCompletionsRunDataSource configuration describing a set of filters

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| created\_after | integer or null |  | No |  |
| created\_before | integer or null |  | No |  |
| limit | integer or null |  | No |  |
| metadata | OpenAI.Metadata or null |  | No |  |
| model | string or null |  | No |  |
| type | enum | The type of source. Always `stored_completions`.Possible values: `stored_completions` | Yes | stored\_completions |

### OpenAI.FileCitationBody

*File citation*

A citation to a file.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_id | string | The ID of the file. | Yes |  |
| filename | string | The filename of the file cited. | Yes |  |
| index | integer | The index of the file in the list of files. | Yes |  |
| type | enum | The type of the file citation. Always `file_citation`.Possible values: `file_citation` | Yes | file\_citation |

### OpenAI.FileInputDetail

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `low``high` |

### OpenAI.FilePath

*File path*

A path to a file.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_id | string | The ID of the file. | Yes |  |
| index | integer | The index of the file in the list of files. | Yes |  |
| type | enum | The type of the file path. Always `file_path`.Possible values: `file_path` | Yes |  |

### OpenAI.FileSearchTool

*File search*

A tool that searches for relevant content from uploaded files.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| filters | OpenAI.Filters or null |  | No |  |
| max\_num\_results | integer | The maximum number of results to return. This number should be between 1 and 50 inclusive. | No |  |
| ranking\_options | OpenAI.RankingOptions |  | No |  |
| └─ hybrid\_search | OpenAI.HybridSearchOptions | Weights that control how reciprocal rank fusion balances semantic embedding matches versus sparse keyword matches when hybrid search is enabled. | No |  |
| └─ ranker | OpenAI.RankerVersionType | The ranker to use for the file search. | No |  |
| └─ score\_threshold | number | The score threshold for the file search, a number between 0 and 1. Numbers closer to 1 will attempt to return only the most relevant results, but may return fewer results. | No |  |
| type | enum | The type of the file search tool. Always `file_search`.Possible values: `file_search` | Yes | file\_search |
| vector\_store\_ids | array of string | The IDs of the vector stores to search. | Yes |  |

### OpenAI.FileSearchToolCallResults

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| attributes | OpenAI.VectorStoreFileAttributes or null |  | No |  |
| file\_id | string |  | No |  |
| filename | string |  | No |  |
| score | number (float) |  | No |  |
| text | string |  | No |  |

### OpenAI.Filters

**Type**: OpenAI.ComparisonFilter or OpenAI.CompoundFilter

### OpenAI.FunctionAndCustomToolCallOutput

### Discriminator for OpenAI.FunctionAndCustomToolCallOutput

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `input_text` | OpenAI.FunctionAndCustomToolCallOutputInputTextContent |
| `input_image` | OpenAI.FunctionAndCustomToolCallOutputInputImageContent |
| `input_file` | OpenAI.FunctionAndCustomToolCallOutputInputFileContent |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.FunctionAndCustomToolCallOutputType |  | Yes |  |

### OpenAI.FunctionAndCustomToolCallOutputInputFileContent

*Input file*

A file input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.FileInputDetail |  | No |  |
| file\_data | string | The content of the file to be sent to the model. | No |  |
| file\_id | string or null |  | No |  |
| file\_url | string (uri) | The URL of the file to be sent to the model. | No |  |
| filename | string | The name of the file to be sent to the model. | No |  |
| type | enum | The type of the input item. Always `input_file`.Possible values: `input_file` | Yes | input\_file |

### OpenAI.FunctionAndCustomToolCallOutputInputImageContent

*Input image*

An image input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.ImageDetail |  | Yes |  |
| file\_id | string or null |  | No |  |
| image\_url | string or null |  | No |  |
| type | enum | The type of the input item. Always `input_image`.Possible values: `input_image` | Yes | input\_image |

### OpenAI.FunctionAndCustomToolCallOutputInputTextContent

*Input text*

A text input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text input to the model. | Yes |  |
| type | enum | The type of the input item. Always `input_text`.Possible values: `input_text` | Yes | input\_text |

### OpenAI.FunctionAndCustomToolCallOutputType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `input_text``input_image``input_file` |

### OpenAI.FunctionCallItemStatus

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `in_progress``completed``incomplete` |

### OpenAI.FunctionObject

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string | A description of what the function does, used by the model to choose when and how to call the function. | No |  |
| name | string | The name of the function to be called. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64. | Yes |  |
| parameters | OpenAI.FunctionParameters | The parameters the functions accepts, described as a JSON Schema object. See the JSON Schema reference for documentation about the format.Omitting `parameters` defines a function with an empty parameter list. | No |  |
| strict | boolean or null |  | No |  |

### OpenAI.FunctionParameters

The parameters the functions accepts, described as a JSON Schema object. See the JSON Schema reference for documentation about the format. Omitting `parameters` defines a function with an empty parameter list.

**Type**: object

### OpenAI.FunctionShellActionParam

*Shell action*

Commands and limits describing how to run the shell tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| commands | array of string | Ordered shell commands for the execution environment to run. | Yes |  |
| max\_output\_length | integer or null |  | No |  |
| timeout\_ms | integer or null |  | No |  |

### OpenAI.FunctionShellCallItemParamEnvironment

The environment to execute the shell commands in.

### Discriminator for OpenAI.FunctionShellCallItemParamEnvironment

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `local` | OpenAI.FunctionShellCallItemParamEnvironmentLocalEnvironmentParam |
| `container_reference` | OpenAI.FunctionShellCallItemParamEnvironmentContainerReferenceParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.FunctionShellCallItemParamEnvironmentType |  | Yes |  |

### OpenAI.FunctionShellCallItemParamEnvironmentContainerReferenceParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| container\_id | string | The ID of the referenced container. | Yes |  |
| type | enum | References a container created with the /v1/containers endpointPossible values: `container_reference` | Yes | container\_reference |

### OpenAI.FunctionShellCallItemParamEnvironmentLocalEnvironmentParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| skills | array of OpenAI.LocalSkillParam | An optional list of skills.**Constraints:** maxItems: 200 | No |  |
| type | enum | Use a local computer environment.Possible values: `local` | Yes | local |

### OpenAI.FunctionShellCallItemParamEnvironmentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `local``container_reference` |

### OpenAI.FunctionShellCallItemStatus

*Shell call status*

Status values reported for shell tool calls.

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `in_progress``completed``incomplete` |

### OpenAI.FunctionShellCallOutputContentParam

*Shell output content*

Captured stdout and stderr for a portion of a shell tool call output.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| outcome | OpenAI.FunctionShellCallOutputOutcomeParam | The exit or timeout outcome associated with this shell call. | Yes |  |
| └─ type | OpenAI.FunctionShellCallOutputOutcomeParamType |  | Yes |  |
| stderr | string | Captured stderr output for the shell call.**Constraints:** maxLength: 10485760 | Yes |  |
| stdout | string | Captured stdout output for the shell call.**Constraints:** maxLength: 10485760 | Yes |  |

### OpenAI.FunctionShellCallOutputExitOutcomeParam

*Shell call exit outcome*

Indicates that the shell commands finished and returned an exit code.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| exit\_code | integer | The exit code returned by the shell process. | Yes |  |
| type | enum | The outcome type. Always `exit`.Possible values: `exit` | Yes | exit |

### OpenAI.FunctionShellCallOutputOutcomeParam

*Shell call outcome*

The exit or timeout outcome associated with this shell call.

### Discriminator for OpenAI.FunctionShellCallOutputOutcomeParam

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `timeout` | OpenAI.FunctionShellCallOutputTimeoutOutcomeParam |
| `exit` | OpenAI.FunctionShellCallOutputExitOutcomeParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.FunctionShellCallOutputOutcomeParamType |  | Yes |  |

### OpenAI.FunctionShellCallOutputOutcomeParamType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `timeout``exit` |

### OpenAI.FunctionShellCallOutputTimeoutOutcomeParam

*Shell call timeout outcome*

Indicates that the shell call exceeded its configured time limit.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The outcome type. Always `timeout`.Possible values: `timeout` | Yes | timeout |

### OpenAI.FunctionShellToolParam

*Shell tool*

A tool that allows the model to execute shell commands.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| environment | OpenAI.FunctionShellToolParamEnvironment or null |  | No |  |
| type | enum | The type of the shell tool. Always `shell`.Possible values: `shell` | Yes | shell |

### OpenAI.FunctionShellToolParamEnvironment

### Discriminator for OpenAI.FunctionShellToolParamEnvironment

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `local` | OpenAI.FunctionShellToolParamEnvironmentLocalEnvironmentParam |
| `container_reference` | OpenAI.FunctionShellToolParamEnvironmentContainerReferenceParam |
| `container_auto` | OpenAI.ContainerAutoParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.FunctionShellToolParamEnvironmentType |  | Yes |  |

### OpenAI.FunctionShellToolParamEnvironmentContainerReferenceParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| container\_id | string | The ID of the referenced container. | Yes |  |
| type | enum | References a container created with the /v1/containers endpointPossible values: `container_reference` | Yes | container\_reference |

### OpenAI.FunctionShellToolParamEnvironmentLocalEnvironmentParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| skills | array of OpenAI.LocalSkillParam | An optional list of skills.**Constraints:** maxItems: 200 | No |  |
| type | enum | Use a local computer environment.Possible values: `local` | Yes | local |

### OpenAI.FunctionShellToolParamEnvironmentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `container_auto``local``container_reference` |

### OpenAI.FunctionTool

*Function*

Defines a function in your own code the model can choose to call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| defer\_loading | boolean | Whether this function is deferred and loaded via tool search. | No |  |
| description | string or null |  | No |  |
| name | string | The name of the function to call. | Yes |  |
| parameters | object or null |  | Yes |  |
| strict | boolean or null |  | Yes |  |
| type | enum | The type of the function tool. Always `function`.Possible values: `function` | Yes | function |

### OpenAI.FunctionToolParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| defer\_loading | boolean | Whether this function should be deferred and discovered via tool search. | No |  |
| description | string or null |  | No |  |
| name | string | **Constraints:** minLength: 1, maxLength: 128, pattern: `^[a-zA-Z0-9_-]+$` | Yes |  |
| parameters | OpenAI.EmptyModelParam or null |  | No |  |
| strict | boolean or null |  | No |  |
| type | enum | Possible values: `function` | Yes | function |

### OpenAI.GrammarSyntax1

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `lark``regex` |

### OpenAI.HybridSearchOptions

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| embedding\_weight | number | The weight of the embedding in the reciprocal ranking fusion. | Yes |  |
| text\_weight | number | The weight of the text in the reciprocal ranking fusion. | Yes |  |

### OpenAI.ImageDetail

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `low``high``auto``original` |

### OpenAI.ImageGenActionEnum

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `generate``edit``auto` |

### OpenAI.ImageGenTool

*Image generation tool*

A tool that generates images using the GPT image models.

**Valid models:**

```
gpt-image-1
gpt-image-1-mini
gpt-image-1.5
```

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| action | OpenAI.ImageGenActionEnum |  | No |  |
| background | enum | Background type for the generated image. One of `transparent`,`opaque`, or `auto`. Default: `auto`.Possible values: `transparent`, `opaque`, `auto` | No | auto |
| input\_fidelity | OpenAI.InputFidelity or null |  | No |  |
| input\_image\_mask | OpenAI.ImageGenToolInputImageMask |  | No |  |
| └─ file\_id | string |  | No |  |
| └─ image\_url | string (uri) |  | No |  |
| model | string (see valid models below) |  | No |  |
| moderation | enum | Moderation level for the generated image. Default: `auto`.Possible values: `auto`, `low` | No | auto |
| output\_compression | integer | Compression level for the output image. Default: 100.**Constraints:** min: 0, max: 100 | No | 100 |
| output\_format | enum | The output format of the generated image. One of `png`, `webp`, or`jpeg`. Default: `png`.Possible values: `png`, `webp`, `jpeg` | No | png |
| partial\_images | integer | Number of partial images to generate in streaming mode, from 0 (default value) to 3.**Constraints:** min: 0, max: 3 | No |  |
| quality | enum | The quality of the generated image. One of `low`, `medium`, `high`, or `auto`. Default: `auto`.Possible values: `low`, `medium`, `high`, `auto` | No | auto |
| size | string (see valid models below) | The size of the generated images. For `gpt-image-2` and `gpt-image-2-2026-04-21`, arbitrary resolutions are supported as `WIDTHxHEIGHT` strings, for example `1536x864`. Width and height must both be divisible by 16 and the requested aspect ratio must be between 1:3 and 3:1. Resolutions above `2560x1440` are experimental, and the maximum supported resolution is `3840x2160`. The requested size must also satisfy the model's current pixel and edge limits. The standard sizes `1024x1024`, `1536x1024`, and `1024x1536` are supported by the GPT image models; `auto` is supported for models that allow automatic sizing. For `dall-e-2`, use one of `256x256`, `512x512`, or `1024x1024`. For `dall-e-3`, use one of `1024x1024`, `1792x1024`, or `1024x1792`. | No |  |
| type | enum | The type of the image generation tool. Always `image_generation`.Possible values: `image_generation` | Yes | image\_generation |

### OpenAI.ImageGenToolInputImageMask

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| file\_id | string |  | No |  |
| image\_url | string (uri) |  | No |  |

### OpenAI.InlineSkillParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string | The description of the skill. | Yes |  |
| name | string | The name of the skill. | Yes |  |
| source | OpenAI.InlineSkillSourceParam | Inline skill payload | Yes |  |
| └─ data | string | Base64-encoded skill zip bundle.**Constraints:** minLength: 1, maxLength: 70254592 | Yes |  |
| └─ media\_type | enum | The media type of the inline skill payload. Must be `application/zip`.Possible values: `application/zip` | Yes | application/zip |
| └─ type | enum | The type of the inline skill source. Must be `base64`.Possible values: `base64` | Yes | base64 |
| type | enum | Defines an inline skill for this request.Possible values: `inline` | Yes | inline |

### OpenAI.InlineSkillSourceParam

Inline skill payload

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data | string | Base64-encoded skill zip bundle.**Constraints:** minLength: 1, maxLength: 70254592 | Yes |  |
| media\_type | enum | The media type of the inline skill payload. Must be `application/zip`.Possible values: `application/zip` | Yes | application/zip |
| type | enum | The type of the inline skill source. Must be `base64`.Possible values: `base64` | Yes | base64 |

### OpenAI.InputAudio

*Input audio*

An audio input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| input\_audio | OpenAI.InputAudioInputAudio |  | Yes |  |
| type | enum | The type of the input item. Always `input_audio`.Possible values: `input_audio` | Yes |  |

### OpenAI.InputAudioInputAudio

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| data | string |  | Yes |  |
| format | enum | Possible values: `mp3`, `wav` | Yes |  |

### OpenAI.InputContent

### Discriminator for OpenAI.InputContent

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `input_text` | OpenAI.InputContentInputTextContent |
| `input_image` | OpenAI.InputContentInputImageContent |
| `input_file` | OpenAI.InputContentInputFileContent |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.InputContentType |  | Yes |  |

### OpenAI.InputContentInputFileContent

*Input file*

A file input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.FileInputDetail |  | No |  |
| file\_data | string | The content of the file to be sent to the model. | No |  |
| file\_id | string or null |  | No |  |
| file\_url | string (uri) | The URL of the file to be sent to the model. | No |  |
| filename | string | The name of the file to be sent to the model. | No |  |
| type | enum | The type of the input item. Always `input_file`.Possible values: `input_file` | Yes | input\_file |

### OpenAI.InputContentInputImageContent

*Input image*

An image input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.ImageDetail |  | Yes |  |
| file\_id | string or null |  | No |  |
| image\_url | string or null |  | No |  |
| type | enum | The type of the input item. Always `input_image`.Possible values: `input_image` | Yes | input\_image |

### OpenAI.InputContentInputTextContent

*Input text*

A text input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text input to the model. | Yes |  |
| type | enum | The type of the input item. Always `input_text`.Possible values: `input_text` | Yes | input\_text |

### OpenAI.InputContentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `input_text``input_image``input_file` |

### OpenAI.InputFidelity

Control how much effort the model will exert to match the style and features, especially facial features, of input images. This parameter is only supported for `gpt-image-1` and `gpt-image-1.5` and later models, unsupported for `gpt-image-1-mini`. Supports `high` and `low`. Defaults to `low`.

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `high``low` |

### OpenAI.InputFileContentParam

*Input file*

A file input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.FileInputDetail |  | No |  |
| file\_data | string or null |  | No |  |
| file\_id | string or null |  | No |  |
| file\_url | string or null |  | No |  |
| filename | string or null |  | No |  |
| type | enum | The type of the input item. Always `input_file`.Possible values: `input_file` | Yes | input\_file |

### OpenAI.InputImageContentParamAutoParam

*Input image*

An image input to the model. Learn about image inputs

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.DetailEnum or null |  | No |  |
| file\_id | string or null |  | No |  |
| image\_url | string or null |  | No |  |
| type | enum | The type of the input item. Always `input_image`.Possible values: `input_image` | Yes | input\_image |

### OpenAI.InputItem

An item representing part of the context for the response to be generated by the model. Can contain text, images, and audio inputs, as well as previous assistant responses and tool call outputs.

### Discriminator for OpenAI.InputItem

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `message` | OpenAI.EasyInputMessage |
| `item_reference` | OpenAI.ItemReferenceParam |
| `output_message` | OpenAI.InputItemOutputMessage |
| `file_search_call` | OpenAI.InputItemFileSearchToolCall |
| `computer_call` | OpenAI.InputItemComputerToolCall |
| `computer_call_output` | OpenAI.InputItemComputerCallOutputItemParam |
| `web_search_call` | OpenAI.InputItemWebSearchToolCall |
| `function_call` | OpenAI.InputItemFunctionToolCall |
| `function_call_output` | OpenAI.InputItemFunctionCallOutputItemParam |
| `tool_search_call` | OpenAI.InputItemToolSearchCallItemParam |
| `tool_search_output` | OpenAI.InputItemToolSearchOutputItemParam |
| `reasoning` | OpenAI.InputItemReasoningItem |
| `compaction` | OpenAI.InputItemCompactionSummaryItemParam |
| `image_generation_call` | OpenAI.InputItemImageGenToolCall |
| `code_interpreter_call` | OpenAI.InputItemCodeInterpreterToolCall |
| `local_shell_call` | OpenAI.InputItemLocalShellToolCall |
| `local_shell_call_output` | OpenAI.InputItemLocalShellToolCallOutput |
| `shell_call` | OpenAI.InputItemFunctionShellCallItemParam |
| `shell_call_output` | OpenAI.InputItemFunctionShellCallOutputItemParam |
| `apply_patch_call` | OpenAI.InputItemApplyPatchToolCallItemParam |
| `apply_patch_call_output` | OpenAI.InputItemApplyPatchToolCallOutputItemParam |
| `mcp_list_tools` | OpenAI.InputItemMcpListTools |
| `mcp_approval_request` | OpenAI.InputItemMcpApprovalRequest |
| `mcp_approval_response` | OpenAI.InputItemMcpApprovalResponse |
| `mcp_call` | OpenAI.InputItemMcpToolCall |
| `custom_tool_call_output` | OpenAI.InputItemCustomToolCallOutput |
| `custom_tool_call` | OpenAI.InputItemCustomToolCall |
| `tool_approval_response` | AzureToolApprovalResponse |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.InputItemType |  | Yes |  |

### OpenAI.InputItemApplyPatchToolCallItemParam

*Apply patch tool call*

A tool call representing a request to create, delete, or update files using diff patches.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | The unique ID of the apply patch tool call generated by the model.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| id | string or null |  | No |  |
| operation | OpenAI.ApplyPatchOperationParam | One of the create\_file, delete\_file, or update\_file operations supplied to the apply\_patch tool. | Yes |  |
| └─ type | OpenAI.ApplyPatchOperationParamType |  | Yes |  |
| status | OpenAI.ApplyPatchCallStatusParam | Status values reported for apply\_patch tool calls. | Yes |  |
| type | enum | The type of the item. Always `apply_patch_call`.Possible values: `apply_patch_call` | Yes | apply\_patch\_call |

### OpenAI.InputItemApplyPatchToolCallOutputItemParam

*Apply patch tool call output*

The streamed output emitted by an apply patch tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | The unique ID of the apply patch tool call generated by the model.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| id | string or null |  | No |  |
| output | string or null |  | No |  |
| status | OpenAI.ApplyPatchCallOutputStatusParam | Outcome values reported for apply\_patch tool call outputs. | Yes |  |
| type | enum | The type of the item. Always `apply_patch_call_output`.Possible values: `apply_patch_call_output` | Yes | apply\_patch\_call\_output |

### OpenAI.InputItemCodeInterpreterToolCall

*Code interpreter tool call*

A tool call to run code.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | string or null |  | Yes |  |
| container\_id | string | The ID of the container used to run the code. | Yes |  |
| id | string | The unique ID of the code interpreter tool call. | Yes |  |
| outputs | array of OpenAI.CodeInterpreterOutputLogs or OpenAI.CodeInterpreterOutputImage or null |  | Yes |  |
| status | enum | The status of the code interpreter tool call. Valid values are `in_progress`, `completed`, `incomplete`, `interpreting`, and `failed`.Possible values: `in_progress`, `completed`, `incomplete`, `interpreting`, `failed` | Yes |  |
| type | enum | The type of the code interpreter tool call. Always `code_interpreter_call`.Possible values: `code_interpreter_call` | Yes | code\_interpreter\_call |

### OpenAI.InputItemCompactionSummaryItemParam

*Compaction item*

A compaction item generated by the `v1/responses/compact` API.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| encrypted\_content | string | The encrypted content of the compaction summary.**Constraints:** maxLength: 10485760 | Yes |  |
| id | string or null |  | No |  |
| type | enum | The type of the item. Always `compaction`.Possible values: `compaction` | Yes | compaction |

### OpenAI.InputItemComputerCallOutputItemParam

*Computer tool call output*

The output of a computer tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| acknowledged\_safety\_checks | array of OpenAI.ComputerCallSafetyCheckParam or null |  | No |  |
| call\_id | string | The ID of the computer tool call that produced the output.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| id | string or null |  | No |  |
| output | OpenAI.ComputerScreenshotImage | A computer screenshot image used with the computer use tool. | Yes |  |
| status | OpenAI.FunctionCallItemStatus or null |  | No |  |
| type | enum | The type of the computer tool call output. Always `computer_call_output`.Possible values: `computer_call_output` | Yes | computer\_call\_output |

### OpenAI.InputItemComputerToolCall

*Computer tool call*

A tool call to a computer use tool.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| action | OpenAI.ComputerAction |  | No |  |
| actions | OpenAI.ComputerActionList | Flattened batched actions for `computer_use`. Each action includes an`type` discriminator and action-specific fields. | No |  |
| call\_id | string | An identifier used when responding to the tool call with output. | Yes |  |
| id | string | The unique ID of the computer call. | Yes |  |
| pending\_safety\_checks | array of OpenAI.ComputerCallSafetyCheckParam | The pending safety checks for the computer call. | Yes |  |
| status | enum | The status of the item. One of `in_progress`, `completed`, or`incomplete`. Populated when items are returned via API.Possible values: `in_progress`, `completed`, `incomplete` | Yes |  |
| type | enum | The type of the computer call. Always `computer_call`.Possible values: `computer_call` | Yes | computer\_call |

### OpenAI.InputItemCustomToolCall

*Custom tool call*

A call to a custom tool created by the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | An identifier used to map this custom tool call to a tool call output. | Yes |  |
| id | string | The unique ID of the custom tool call in the OpenAI platform. | No |  |
| input | string | The input for the custom tool call generated by the model. | Yes |  |
| name | string | The name of the custom tool being called. | Yes |  |
| namespace | string | The namespace of the custom tool being called. | No |  |
| type | enum | The type of the custom tool call. Always `custom_tool_call`.Possible values: `custom_tool_call` | Yes |  |

### OpenAI.InputItemCustomToolCallOutput

*Custom tool call output*

The output of a custom tool call from your code, being sent back to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | The call ID, used to map this custom tool call output to a custom tool call. | Yes |  |
| id | string | The unique ID of the custom tool call output in the OpenAI platform. | No |  |
| output | string or array of OpenAI.FunctionAndCustomToolCallOutput | The output from the custom tool call generated by your code. Can be a string or an list of output content. | Yes |  |
| type | enum | The type of the custom tool call output. Always `custom_tool_call_output`.Possible values: `custom_tool_call_output` | Yes |  |

### OpenAI.InputItemFileSearchToolCall

*File search tool call*

The results of a file search tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| id | string | The unique ID of the file search tool call. | Yes |  |
| queries | array of string | The queries used to search for files. | Yes |  |
| results | array of OpenAI.FileSearchToolCallResults or null |  | No |  |
| status | enum | The status of the file search tool call. One of `in_progress`,`searching`, `incomplete` or `failed`,Possible values: `in_progress`, `searching`, `completed`, `incomplete`, `failed` | Yes |  |
| type | enum | The type of the file search tool call. Always `file_search_call`.Possible values: `file_search_call` | Yes |  |

### OpenAI.InputItemFunctionCallOutputItemParam

*Function tool call output*

The output of a function tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | The unique ID of the function tool call generated by the model.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| id | string or null |  | No |  |
| output | string or array of OpenAI.InputTextContentParam or OpenAI.InputImageContentParamAutoParam or OpenAI.InputFileContentParam | Text, image, or file output of the function tool call. | Yes |  |
| status | OpenAI.FunctionCallItemStatus or null |  | No |  |
| type | enum | The type of the function tool call output. Always `function_call_output`.Possible values: `function_call_output` | Yes | function\_call\_output |

### OpenAI.InputItemFunctionShellCallItemParam

*Shell tool call*

A tool representing a request to execute one or more shell commands.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| action | OpenAI.FunctionShellActionParam | Commands and limits describing how to run the shell tool call. | Yes |  |
| └─ commands | array of string | Ordered shell commands for the execution environment to run. | Yes |  |
| └─ max\_output\_length | integer or null |  | No |  |
| └─ timeout\_ms | integer or null |  | No |  |
| call\_id | string | The unique ID of the shell tool call generated by the model.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| environment | OpenAI.FunctionShellCallItemParamEnvironment or null |  | No |  |
| id | string or null |  | No |  |
| status | OpenAI.FunctionShellCallItemStatus or null |  | No |  |
| type | enum | The type of the item. Always `shell_call`.Possible values: `shell_call` | Yes | shell\_call |

### OpenAI.InputItemFunctionShellCallOutputItemParam

*Shell tool call output*

The streamed output items emitted by a shell tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string | The unique ID of the shell tool call generated by the model.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| id | string or null |  | No |  |
| max\_output\_length | integer or null |  | No |  |
| output | array of OpenAI.FunctionShellCallOutputContentParam | Captured chunks of stdout and stderr output, along with their associated outcomes. | Yes |  |
| status | OpenAI.FunctionShellCallItemStatus or null |  | No |  |
| type | enum | The type of the item. Always `shell_call_output`.Possible values: `shell_call_output` | Yes | shell\_call\_output |

### OpenAI.InputItemFunctionToolCall

*Function tool call*

A tool call to run a function.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| arguments | string | A JSON string of the arguments to pass to the function. | Yes |  |
| call\_id | string | The unique ID of the function tool call generated by the model. | Yes |  |
| id | string (read-only) | The unique ID of the function tool call. | Yes |  |
| name | string | The name of the function to run. | Yes |  |
| namespace | string | The namespace of the function to run. | No |  |
| status | enum | The status of the item. One of `in_progress`, `completed`, or`incomplete`. Populated when items are returned via API.Possible values: `in_progress`, `completed`, `incomplete` | No |  |
| type | enum | The type of the function tool call. Always `function_call`.Possible values: `function_call` | Yes |  |

### OpenAI.InputItemImageGenToolCall

*Image generation call*

An image generation request made by the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| id | string | The unique ID of the image generation call. | Yes |  |
| result | string or null |  | Yes |  |
| status | enum | The status of the image generation call.Possible values: `in_progress`, `completed`, `generating`, `failed` | Yes |  |
| type | enum | The type of the image generation call. Always `image_generation_call`.Possible values: `image_generation_call` | Yes |  |

### OpenAI.InputItemLocalShellToolCall

*Local shell call*

A tool call to run a command on the local shell.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| action | OpenAI.LocalShellExecAction | Execute a shell command on the server. | Yes |  |
| call\_id | string | The unique ID of the local shell tool call generated by the model. | Yes |  |
| id | string | The unique ID of the local shell call. | Yes |  |
| status | enum | The status of the local shell call.Possible values: `in_progress`, `completed`, `incomplete` | Yes |  |
| type | enum | The type of the local shell call. Always `local_shell_call`.Possible values: `local_shell_call` | Yes |  |

### OpenAI.InputItemLocalShellToolCallOutput

*Local shell call output*

The output of a local shell tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| id | string | The unique ID of the local shell tool call generated by the model. | Yes |  |
| output | string | A JSON string of the output of the local shell tool call. | Yes |  |
| status | string or null |  | No |  |
| type | enum | The type of the local shell tool call output. Always `local_shell_call_output`.Possible values: `local_shell_call_output` | Yes |  |

### OpenAI.InputItemMcpApprovalRequest

*MCP approval request*

A request for human approval of a tool invocation.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| arguments | string | A JSON string of arguments for the tool. | Yes |  |
| id | string | The unique ID of the approval request. | Yes |  |
| name | string | The name of the tool to run. | Yes |  |
| server\_label | string | The label of the MCP server making the request. | Yes |  |
| type | enum | The type of the item. Always `mcp_approval_request`.Possible values: `mcp_approval_request` | Yes |  |

### OpenAI.InputItemMcpApprovalResponse

*MCP approval response*

A response to an MCP approval request.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| approval\_request\_id | string | The ID of the approval request being answered. | Yes |  |
| approve | boolean | Whether the request was approved. | Yes |  |
| id | string or null |  | No |  |
| reason | string or null |  | No |  |
| type | enum | The type of the item. Always `mcp_approval_response`.Possible values: `mcp_approval_response` | Yes |  |

### OpenAI.InputItemMcpListTools

*MCP list tools*

A list of tools available on an MCP server.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| error | OpenAI.RealtimeMCPError |  | No |  |
| id | string | The unique ID of the list. | Yes |  |
| server\_label | string | The label of the MCP server. | Yes |  |
| tools | array of OpenAI.MCPListToolsTool | The tools available on the server. | Yes |  |
| type | enum | The type of the item. Always `mcp_list_tools`.Possible values: `mcp_list_tools` | Yes |  |

### OpenAI.InputItemMcpToolCall

*MCP tool call*

An invocation of a tool on an MCP server.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| approval\_request\_id | string or null |  | No |  |
| arguments | string | A JSON string of the arguments passed to the tool. | Yes |  |
| error | OpenAI.RealtimeMCPError |  | No |  |
| id | string | The unique ID of the tool call. | Yes |  |
| name | string | The name of the tool that was run. | Yes |  |
| output | string or null |  | No |  |
| server\_label | string | The label of the MCP server running the tool. | Yes |  |
| status | OpenAI.MCPToolCallStatus |  | No |  |
| type | enum | The type of the item. Always `mcp_call`.Possible values: `mcp_call` | Yes |  |

### OpenAI.InputItemOutputMessage

*Output message*

An output message from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | array of OpenAI.OutputMessageContent | The content of the output message. | Yes |  |
| id | string | The unique ID of the output message. | Yes |  |
| phase | OpenAI.MessagePhase or null |  | No |  |
| role | enum | The role of the output message. Always `assistant`.Possible values: `assistant` | Yes |  |
| status | enum | The status of the message input. One of `in_progress`, `completed`, or`incomplete`. Populated when input items are returned via API.Possible values: `in_progress`, `completed`, `incomplete` | Yes |  |
| type | enum | The type of the output message. Always `message`.Possible values: `output_message` | Yes |  |

### OpenAI.InputItemReasoningItem

*Reasoning*

A description of the chain of thought used by a reasoning model while generating a response. Be sure to include these items in your `input` to the Responses API for subsequent turns of a conversation if you are manually managing context.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| content | array of OpenAI.ReasoningTextContent | Reasoning text content. | No |  |
| encrypted\_content | string or null |  | No |  |
| id | string | The unique identifier of the reasoning content. | Yes |  |
| status | enum | The status of the item. One of `in_progress`, `completed`, or`incomplete`. Populated when items are returned via API.Possible values: `in_progress`, `completed`, `incomplete` | No |  |
| summary | array of OpenAI.SummaryTextContent | Reasoning summary content. | Yes |  |
| type | enum | The type of the object. Always `reasoning`.Possible values: `reasoning` | Yes |  |

### OpenAI.InputItemToolSearchCallItemParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| arguments | OpenAI.EmptyModelParam |  | Yes |  |
| call\_id | string or null |  | No |  |
| execution | OpenAI.ToolSearchExecutionType |  | No |  |
| id | string or null |  | No |  |
| status | OpenAI.FunctionCallItemStatus or null |  | No |  |
| type | enum | The item type. Always `tool_search_call`.Possible values: `tool_search_call` | Yes | tool\_search\_call |

### OpenAI.InputItemToolSearchOutputItemParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| call\_id | string or null |  | No |  |
| execution | OpenAI.ToolSearchExecutionType |  | No |  |
| id | string or null |  | No |  |
| status | OpenAI.FunctionCallItemStatus or null |  | No |  |
| tools | array of OpenAI.Tool | The loaded tool definitions returned by the tool search output. | Yes |  |
| type | enum | The item type. Always `tool_search_output`.Possible values: `tool_search_output` | Yes | tool\_search\_output |

### OpenAI.InputItemType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `message``output_message``file_search_call``computer_call``computer_call_output``web_search_call``function_call``function_call_output``tool_search_call``tool_search_output``reasoning``compaction``image_generation_call``code_interpreter_call``local_shell_call``local_shell_call_output``shell_call``shell_call_output``apply_patch_call``apply_patch_call_output``mcp_list_tools``mcp_approval_request``mcp_approval_response``mcp_call``custom_tool_call_output``custom_tool_call``item_reference``tool_approval_response` |

### OpenAI.InputItemWebSearchToolCall

*Web search tool call*

The results of a web search tool call.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| action | OpenAI.WebSearchActionSearch or OpenAI.WebSearchActionOpenPage or OpenAI.WebSearchActionFind | An object describing the specific action taken in this web search call. Includes details on how the model used the web (search, open\_page, find\_in\_page). | Yes |  |
| id | string | The unique ID of the web search tool call. | Yes |  |
| status | enum | The status of the web search tool call.Possible values: `in_progress`, `searching`, `completed`, `failed` | Yes |  |
| type | enum | The type of the web search tool call. Always `web_search_call`.Possible values: `web_search_call` | Yes |  |

### OpenAI.InputMessageContentList

*Input item content list*

A list of one or many input items to the model, containing different content types.

**Array of**: OpenAI.InputContent

### OpenAI.InputTextContentParam

*Input text*

A text input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text input to the model.**Constraints:** maxLength: 10485760 | Yes |  |
| type | enum | The type of the input item. Always `input_text`.Possible values: `input_text` | Yes | input\_text |

### OpenAI.ItemReferenceParam

*Item reference*

An internal identifier for an item to reference.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| id | string | The ID of the item to reference. | Yes |  |
| type | enum | The type of item to reference. Always `item_reference`.Possible values: `item_reference` | Yes | item\_reference |

### OpenAI.KeyPressAction

*KeyPress*

A collection of keypresses the model would like to perform.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| keys | array of string | The combination of keys the model is requesting to be pressed. This is an array of strings, each representing a key. | Yes |  |
| type | enum | Specifies the event type. For a keypress action, this property is always set to `keypress`.Possible values: `keypress` | Yes | keypress |

### OpenAI.LocalShellExecAction

*Local shell exec action*

Execute a shell command on the server.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| command | array of string | The command to run. | Yes |  |
| env | object | Environment variables to set for the command. | Yes |  |
| timeout\_ms | integer or null |  | No |  |
| type | enum | The type of the local shell action. Always `exec`.Possible values: `exec` | Yes | exec |
| user | string or null |  | No |  |
| working\_directory | string or null |  | No |  |

### OpenAI.LocalShellToolParam

*Local shell tool*

A tool that allows the model to execute shell commands in a local environment.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of the local shell tool. Always `local_shell`.Possible values: `local_shell` | Yes | local\_shell |

### OpenAI.LocalSkillParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string | The description of the skill. | Yes |  |
| name | string | The name of the skill. | Yes |  |
| path | string | The path to the directory containing the skill. | Yes |  |

### OpenAI.LogProb

*Log probability*

The log probability of a token.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| bytes | array of integer |  | Yes |  |
| logprob | number |  | Yes |  |
| token | string |  | Yes |  |
| top\_logprobs | array of OpenAI.TopLogProb |  | Yes |  |

### OpenAI.MCPListToolsTool

*MCP list tools tool*

A tool available on an MCP server.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| annotations | OpenAI.MCPListToolsToolAnnotations or null |  | No |  |
| description | string or null |  | No |  |
| input\_schema | OpenAI.MCPListToolsToolInputSchema |  | Yes |  |
| name | string | The name of the tool. | Yes |  |

### OpenAI.MCPListToolsToolAnnotations

**Type**: object

### OpenAI.MCPListToolsToolInputSchema

**Type**: object

### OpenAI.MCPTool

*MCP tool*

Give the model access to additional tools via remote Model Context Protocol (MCP) servers.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| allowed\_tools | array of string or OpenAI.MCPToolFilter or null |  | No |  |
| authorization | string | An OAuth access token that can be used with a remote MCP server, either with a custom MCP server URL or a service connector. Your application must handle the OAuth authorization flow and provide the token here. | No |  |
| connector\_id | enum | Identifier for service connectors, like those available in ChatGPT. One of`server_url` or `connector_id` must be provided. Learn more about service connectors here. Currently supported `connector_id` values are: - Dropbox: `connector_dropbox` - Gmail: `connector_gmail` - Google Calendar: `connector_googlecalendar` - Google Drive: `connector_googledrive` - Microsoft Teams: `connector_microsoftteams` - Outlook Calendar: `connector_outlookcalendar` - Outlook Email: `connector_outlookemail` - SharePoint: `connector_sharepoint`Possible values: `connector_dropbox`, `connector_gmail`, `connector_googlecalendar`, `connector_googledrive`, `connector_microsoftteams`, `connector_outlookcalendar`, `connector_outlookemail`, `connector_sharepoint` | No |  |
| defer\_loading | boolean | Whether this MCP tool is deferred and discovered via tool search. | No |  |
| headers | object or null |  | No |  |
| require\_approval | OpenAI.MCPToolRequireApproval or string or null |  | No |  |
| server\_description | string | Optional description of the MCP server, used to provide more context. | No |  |
| server\_label | string | A label for this MCP server, used to identify it in tool calls. | Yes |  |
| server\_url | string (uri) | The URL for the MCP server. One of `server_url` or `connector_id` must be provided. | No |  |
| type | enum | The type of the MCP tool. Always `mcp`.Possible values: `mcp` | Yes |  |

### OpenAI.MCPToolCallStatus

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `in_progress``completed``incomplete``calling``failed` |

### OpenAI.MCPToolFilter

*MCP tool filter*

A filter object to specify which tools are allowed.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| read\_only | boolean | Indicates whether or not a tool modifies data or is read-only. If an MCP server is [annotated with `readOnlyHint`](https://modelcontextprotocol.io/specification/2025-06-18/schema#toolannotations-readonlyhint), it will match this filter. | No |  |
| tool\_names | array of string | List of allowed tool names. | No |  |

### OpenAI.MCPToolRequireApproval

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| always | OpenAI.MCPToolFilter | A filter object to specify which tools are allowed. | No |  |
| never | OpenAI.MCPToolFilter | A filter object to specify which tools are allowed. | No |  |

### OpenAI.MessageContent

A content part that makes up an input or output item.

### Discriminator for OpenAI.MessageContent

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `text` | OpenAI.TextContent |
| `computer_screenshot` | OpenAI.ComputerScreenshotContent |
| `input_text` | OpenAI.MessageContentInputTextContent |
| `output_text` | OpenAI.MessageContentOutputTextContent |
| `reasoning_text` | OpenAI.MessageContentReasoningTextContent |
| `refusal` | OpenAI.MessageContentRefusalContent |
| `input_image` | OpenAI.MessageContentInputImageContent |
| `input_file` | OpenAI.MessageContentInputFileContent |
| `summary_text` | OpenAI.SummaryTextContent |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.MessageContentType |  | Yes |  |

### OpenAI.MessageContentInputFileContent

*Input file*

A file input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.FileInputDetail |  | No |  |
| file\_data | string | The content of the file to be sent to the model. | No |  |
| file\_id | string or null |  | No |  |
| file\_url | string (uri) | The URL of the file to be sent to the model. | No |  |
| filename | string | The name of the file to be sent to the model. | No |  |
| type | enum | The type of the input item. Always `input_file`.Possible values: `input_file` | Yes | input\_file |

### OpenAI.MessageContentInputImageContent

*Input image*

An image input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| detail | OpenAI.ImageDetail |  | Yes |  |
| file\_id | string or null |  | No |  |
| image\_url | string or null |  | No |  |
| type | enum | The type of the input item. Always `input_image`.Possible values: `input_image` | Yes | input\_image |

### OpenAI.MessageContentInputTextContent

*Input text*

A text input to the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text input to the model. | Yes |  |
| type | enum | The type of the input item. Always `input_text`.Possible values: `input_text` | Yes | input\_text |

### OpenAI.MessageContentOutputTextContent

*Output text*

A text output from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| annotations | array of OpenAI.Annotation | The annotations of the text output. | Yes |  |
| logprobs | array of OpenAI.LogProb |  | Yes |  |
| text | string | The text output from the model. | Yes |  |
| type | enum | The type of the output text. Always `output_text`.Possible values: `output_text` | Yes | output\_text |

### OpenAI.MessageContentReasoningTextContent

*Reasoning text*

Reasoning text from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The reasoning text from the model. | Yes |  |
| type | enum | The type of the reasoning text. Always `reasoning_text`.Possible values: `reasoning_text` | Yes | reasoning\_text |

### OpenAI.MessageContentRefusalContent

*Refusal*

A refusal from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| refusal | string | The refusal explanation from the model. | Yes |  |
| type | enum | The type of the refusal. Always `refusal`.Possible values: `refusal` | Yes | refusal |

### OpenAI.MessageContentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `input_text``output_text``text``summary_text``reasoning_text``refusal``input_image``computer_screenshot``input_file` |

### OpenAI.MessagePhase

Labels an `assistant` message as intermediate commentary (`commentary`) or the final answer (`final_answer`). For models like `gpt-5.3-codex` and beyond, when sending follow-up requests, preserve and resend phase on all assistant messages — dropping it can degrade performance. Not used for user messages.

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `commentary``final_answer` |

### OpenAI.Metadata

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

**Type**: object

### OpenAI.MoveParam

*Move*

A mouse move action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| keys | array of string or null |  | No |  |
| type | enum | Specifies the event type. For a move action, this property is always set to `move`.Possible values: `move` | Yes | move |
| x | integer | The x-coordinate to move to. | Yes |  |
| y | integer | The y-coordinate to move to. | Yes |  |

### OpenAI.NamespaceToolParam

*Namespace*

Groups function/custom tools under a shared namespace.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string | A description of the namespace shown to the model.**Constraints:** minLength: 1 | Yes |  |
| name | string | The namespace name used in tool calls (for example, `crm`).**Constraints:** minLength: 1 | Yes |  |
| tools | array of OpenAI.FunctionToolParam or OpenAI.CustomToolParam | The function/custom tools available inside this namespace.**Constraints:** minItems: 1 | Yes |  |
| type | enum | The type of the tool. Always `namespace`.Possible values: `namespace` | Yes | namespace |

### OpenAI.OutputMessageContent

### Discriminator for OpenAI.OutputMessageContent

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `output_text` | OpenAI.OutputMessageContentOutputTextContent |
| `refusal` | OpenAI.OutputMessageContentRefusalContent |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.OutputMessageContentType |  | Yes |  |

### OpenAI.OutputMessageContentOutputTextContent

*Output text*

A text output from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| annotations | array of OpenAI.Annotation | The annotations of the text output. | Yes |  |
| logprobs | array of OpenAI.LogProb |  | Yes |  |
| text | string | The text output from the model. | Yes |  |
| type | enum | The type of the output text. Always `output_text`.Possible values: `output_text` | Yes | output\_text |

### OpenAI.OutputMessageContentRefusalContent

*Refusal*

A refusal from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| refusal | string | The refusal explanation from the model. | Yes |  |
| type | enum | The type of the refusal. Always `refusal`.Possible values: `refusal` | Yes | refusal |

### OpenAI.OutputMessageContentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `output_text``refusal` |

### OpenAI.RankerVersionType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `auto``default-2024-11-15` |

### OpenAI.RankingOptions

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| hybrid\_search | OpenAI.HybridSearchOptions |  | No |  |
| └─ embedding\_weight | number | The weight of the embedding in the reciprocal ranking fusion. | Yes |  |
| └─ text\_weight | number | The weight of the text in the reciprocal ranking fusion. | Yes |  |
| ranker | OpenAI.RankerVersionType |  | No |  |
| score\_threshold | number | The score threshold for the file search, a number between 0 and 1. Numbers closer to 1 will attempt to return only the most relevant results, but may return fewer results. | No |  |

### OpenAI.RealtimeMCPError

### Discriminator for OpenAI.RealtimeMCPError

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `protocol_error` | OpenAI.RealtimeMCPProtocolError |
| `tool_execution_error` | OpenAI.RealtimeMCPToolExecutionError |
| `http_error` | OpenAI.RealtimeMCPHTTPError |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.RealtimeMcpErrorType |  | Yes |  |

### OpenAI.RealtimeMCPHTTPError

*Realtime MCP HTTP error*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | integer |  | Yes |  |
| message | string |  | Yes |  |
| type | enum | Possible values: `http_error` | Yes |  |

### OpenAI.RealtimeMCPProtocolError

*Realtime MCP protocol error*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| code | integer |  | Yes |  |
| message | string |  | Yes |  |
| type | enum | Possible values: `protocol_error` | Yes |  |

### OpenAI.RealtimeMCPToolExecutionError

*Realtime MCP tool execution error*

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| message | string |  | Yes |  |
| type | enum | Possible values: `tool_execution_error` | Yes |  |

### OpenAI.RealtimeMcpErrorType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `protocol_error``tool_execution_error``http_error` |

### OpenAI.ReasoningEffort

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response.

- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.
- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.
- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.
- `xhigh` is supported for all models after `gpt-5.1-codex-max`.

| Property | Value |
| --- | --- |
| **Description** | Constrains effort on reasoning forreasoning models.Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Reducingreasoning effort can result in faster responses and fewer tokens usedon reasoning in a response.- `gpt-5.1` defaults to `none`, which does not perform reasoning. The supported reasoning values for `gpt-5.1` are `none`, `low`, `medium`, and `high`. Tool calls are supported for all reasoning values in gpt-5.1.- All models before `gpt-5.1` default to `medium` reasoning effort, and do not support `none`.- The `gpt-5-pro` model defaults to (and only supports) `high` reasoning effort.- `xhigh` is supported for all models after `gpt-5.1-codex-max`. |
| **Type** | string |
| **Values** | `none``minimal``low``medium``high``xhigh` |

### OpenAI.ReasoningTextContent

*Reasoning text*

Reasoning text from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The reasoning text from the model. | Yes |  |
| type | enum | The type of the reasoning text. Always `reasoning_text`.Possible values: `reasoning_text` | Yes | reasoning\_text |

### OpenAI.ResponseFormatJsonObject

*JSON object*

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `json_object`.Possible values: `json_object` | Yes |  |

### OpenAI.ResponseFormatJsonSchema

*JSON schema*

JSON Schema response format. Used to generate structured JSON responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| json\_schema | OpenAI.ResponseFormatJsonSchemaJsonSchema |  | Yes |  |
| └─ description | string |  | No |  |
| └─ name | string |  | Yes |  |
| └─ schema | OpenAI.ResponseFormatJsonSchemaSchema | The schema for the response format, described as a JSON Schema object.Learn how to build JSON schemas [here](https://json-schema.org/). | No |  |
| └─ strict | boolean or null |  | No |  |
| type | enum | The type of response format being defined. Always `json_schema`.Possible values: `json_schema` | Yes |  |

### OpenAI.ResponseFormatJsonSchemaJsonSchema

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string |  | No |  |
| name | string |  | Yes |  |
| schema | OpenAI.ResponseFormatJsonSchemaSchema | The schema for the response format, described as a JSON Schema object.Learn how to build JSON schemas [here](https://json-schema.org/). | No |  |
| strict | boolean or null |  | No |  |

### OpenAI.ResponseFormatJsonSchemaSchema

*JSON schema*

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

**Type**: object

### OpenAI.ResponseFormatText

*Text*

Default response format. Used to generate text responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `text`.Possible values: `text` | Yes |  |

### OpenAI.ScreenshotParam

*Screenshot*

A screenshot action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | Specifies the event type. For a screenshot action, this property is always set to `screenshot`.Possible values: `screenshot` | Yes | screenshot |

### OpenAI.ScrollParam

*Scroll*

A scroll action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| keys | array of string or null |  | No |  |
| scroll\_x | integer | The horizontal scroll distance. | Yes |  |
| scroll\_y | integer | The vertical scroll distance. | Yes |  |
| type | enum | Specifies the event type. For a scroll action, this property is always set to `scroll`.Possible values: `scroll` | Yes | scroll |
| x | integer | The x-coordinate where the scroll occurred. | Yes |  |
| y | integer | The y-coordinate where the scroll occurred. | Yes |  |

### OpenAI.SearchContentType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `text``image` |

### OpenAI.SearchContextSize

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `low``medium``high` |

### OpenAI.SkillReferenceParam

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| skill\_id | string | The ID of the referenced skill.**Constraints:** minLength: 1, maxLength: 64 | Yes |  |
| type | enum | References a skill created with the /v1/skills endpoint.Possible values: `skill_reference` | Yes | skill\_reference |
| version | string | Optional skill version. Use a positive integer or 'latest'. Omit for default. | No |  |

### OpenAI.SummaryTextContent

*Summary text*

A summary text from the model.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | A summary of the reasoning output from the model so far. | Yes |  |
| type | enum | The type of the object. Always `summary_text`.Possible values: `summary_text` | Yes | summary\_text |

### OpenAI.TextContent

*Text Content*

A text content.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string |  | Yes |  |
| type | enum | Possible values: `text` | Yes | text |

### OpenAI.TextResponseFormatConfiguration

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the

The default format is `{ "type": "text" }` with no additional options. **Not recommended for gpt-4o and newer models:** Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

### Discriminator for OpenAI.TextResponseFormatConfiguration

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `json_schema` | OpenAI.TextResponseFormatJsonSchema |
| `text` | OpenAI.TextResponseFormatConfigurationResponseFormatText |
| `json_object` | OpenAI.TextResponseFormatConfigurationResponseFormatJsonObject |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.TextResponseFormatConfigurationType |  | Yes |  |

### OpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

*JSON object*

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `json_object`.Possible values: `json_object` | Yes |  |

### OpenAI.TextResponseFormatConfigurationResponseFormatText

*Text*

Default response format. Used to generate text responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The type of response format being defined. Always `text`.Possible values: `text` | Yes |  |

### OpenAI.TextResponseFormatConfigurationType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `text``json_schema``json_object` |

### OpenAI.TextResponseFormatJsonSchema

*JSON schema*

JSON Schema response format. Used to generate structured JSON responses.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string | A description of what the response format is for, used by the model to determine how to respond in the format. | No |  |
| name | string | The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64. | Yes |  |
| schema | OpenAI.ResponseFormatJsonSchemaSchema | The schema for the response format, described as a JSON Schema object.Learn how to build JSON schemas [here](https://json-schema.org/). | Yes |  |
| strict | boolean or null |  | No |  |
| type | enum | The type of response format being defined. Always `json_schema`.Possible values: `json_schema` | Yes |  |

### OpenAI.Tool

A tool that can be used to generate a response.

### Discriminator for OpenAI.Tool

This component uses the property `type` to discriminate between different types:

| Type Value | Schema |
| --- | --- |
| `code_interpreter` | OpenAI.CodeInterpreterTool |
| `function` | OpenAI.FunctionTool |
| `file_search` | OpenAI.FileSearchTool |
| `computer_use_preview` | OpenAI.ComputerUsePreviewTool |
| `web_search` | OpenAI.WebSearchTool |
| `mcp` | OpenAI.MCPTool |
| `image_generation` | OpenAI.ImageGenTool |
| `local_shell` | OpenAI.LocalShellToolParam |
| `shell` | OpenAI.FunctionShellToolParam |
| `custom` | OpenAI.CustomToolParam |
| `web_search_preview` | OpenAI.WebSearchPreviewTool |
| `apply_patch` | OpenAI.ApplyPatchToolParam |
| `computer` | OpenAI.ComputerTool |
| `namespace` | OpenAI.NamespaceToolParam |
| `tool_search` | OpenAI.ToolSearchToolParam |

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | OpenAI.ToolType |  | Yes |  |

### OpenAI.ToolSearchExecutionType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `server``client` |

### OpenAI.ToolSearchToolParam

*Tool search tool*

Hosted or BYOT tool search configuration for deferred tools.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| description | string or null |  | No |  |
| execution | OpenAI.ToolSearchExecutionType |  | No |  |
| parameters | OpenAI.EmptyModelParam or null |  | No |  |
| type | enum | The type of the tool. Always `tool_search`.Possible values: `tool_search` | Yes | tool\_search |

### OpenAI.ToolType

| Property | Value |
| --- | --- |
| **Type** | string |
| **Values** | `function``file_search``computer``computer_use_preview``web_search``mcp``code_interpreter``image_generation``local_shell``shell``custom``namespace``tool_search``web_search_preview``apply_patch` |

### OpenAI.TopLogProb

*Top log probability*

The top log probability of a token.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| bytes | array of integer |  | Yes |  |
| logprob | number |  | Yes |  |
| token | string |  | Yes |  |

### OpenAI.TypeParam

*Type*

An action to type in text.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| text | string | The text to type. | Yes |  |
| type | enum | Specifies the event type. For a type action, this property is always set to `type`.Possible values: `type` | Yes | type |

### OpenAI.UrlCitationBody

*URL citation*

A citation for a web resource used to generate a model response.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| end\_index | integer | The index of the last character of the URL citation in the message. | Yes |  |
| start\_index | integer | The index of the first character of the URL citation in the message. | Yes |  |
| title | string | The title of the web resource. | Yes |  |
| type | enum | The type of the URL citation. Always `url_citation`.Possible values: `url_citation` | Yes | url\_citation |
| url | string (uri) | The URL of the web resource. | Yes |  |

### OpenAI.VectorStoreFileAttributes

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters, booleans, or numbers.

**Type**: object

### OpenAI.WaitParam

*Wait*

A wait action.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | Specifies the event type. For a wait action, this property is always set to `wait`.Possible values: `wait` | Yes | wait |

### OpenAI.WebSearchActionFind

*Find action*

Action type "find\_in\_page": Searches for a pattern within a loaded page.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| pattern | string | The pattern or text to search for within the page. | Yes |  |
| type | enum | The action type.Possible values: `find_in_page` | Yes |  |
| url | string (uri) | The URL of the page searched for the pattern. | Yes |  |

### OpenAI.WebSearchActionOpenPage

*Open page action*

Action type "open\_page" - Opens a specific URL from search results.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | The action type.Possible values: `open_page` | Yes |  |
| url | string or null | The URL opened by the model. | No |  |

### OpenAI.WebSearchActionSearch

*Search action*

Action type "search" - Performs a web search query.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| queries | array of string | The search queries. | No |  |
| query | string (deprecated) | [DEPRECATED] The search query. | Yes |  |
| sources | array of OpenAI.WebSearchActionSearchSources | The sources used in the search. | No |  |
| type | enum | The action type.Possible values: `search` | Yes |  |

### OpenAI.WebSearchActionSearchSources

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| type | enum | Possible values: `url` | Yes |  |
| url | string (uri) |  | Yes |  |

### OpenAI.WebSearchApproximateLocation

*Web search approximate location*

The approximate location of the user.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| city | string or null |  | No |  |
| country | string or null |  | No |  |
| region | string or null |  | No |  |
| timezone | string or null |  | No |  |
| type | enum | The type of location approximation. Always `approximate`.Possible values: `approximate` | Yes | approximate |

### OpenAI.WebSearchPreviewTool

*Web search preview*

Note: web\_search is not yet available via Azure OpenAI.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| search\_content\_types | array of OpenAI.SearchContentType |  | No |  |
| search\_context\_size | OpenAI.SearchContextSize |  | No |  |
| type | enum | The type of the web search tool. One of `web_search_preview` or `web_search_preview_2025_03_11`.Possible values: `web_search_preview` | Yes | web\_search\_preview |
| user\_location | OpenAI.ApproximateLocation or null |  | No |  |

### OpenAI.WebSearchTool

*Web search*

Note: web\_search is not yet available via Azure OpenAI.

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| filters | OpenAI.WebSearchToolFilters or null |  | No |  |
| search\_context\_size | enum | High level guidance for the amount of context window space to use for the search. One of `low`, `medium`, or `high`. `medium` is the default.Possible values: `low`, `medium`, `high` | No | medium |
| type | enum | The type of the web search tool. One of `web_search` or `web_search_2025_08_26`.Possible values: `web_search` | Yes | web\_search |
| user\_location | OpenAI.WebSearchApproximateLocation or null |  | No |  |

### OpenAI.WebSearchToolFilters

| Name | Type | Description | Required | Default |
| --- | --- | --- | --- | --- |
| allowed\_domains | array of string or null |  | No |  |