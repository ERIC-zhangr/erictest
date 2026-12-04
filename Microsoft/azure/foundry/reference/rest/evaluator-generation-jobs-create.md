# Create an evaluator generation job | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evaluator-generation-jobs-create

EvaluatorGenerationJobs

# Create an evaluator generation job

 `POST`  `/evaluator_generation_jobs` 

Creates an evaluator generation job. The service generates rubric-based evaluator definitions from the provided source materials asynchronously.

## Header parameters

- `Operation-Id` `string`

  Client-generated unique ID for idempotent retries. When absent, the server creates the job unconditionally.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

The evaluator generation job inputs to create.

`Content-Type: application/json`

- `sources` `EvaluatorGenerationJobSource[]` required

  Source materials for generation. Safety generation requires a nonempty prompt source for the objective and at least one agent or trace source for application context. An arbitrary dataset cannot replace safety application context. Ordinary generation keeps its existing supported sources.

- `category` `string | enum`

  The requested evaluator generation category.

   Any of the following: 

  - `string`

  - `enum`

    `quality` `safety`

- `model` `string`

  The caller's model for quality rubric generation (e.g., 'gpt-4o'). Required by the service when category is quality or omitted. Safety generation and regeneration use centrally managed red teaming simulation capacity, ignore this field when supplied, and do not fall back to caller capacity. Safety rubric scoring separately uses centrally managed red teaming evaluator capacity.

- `evaluator_name` `string` required

  The evaluator name (immutable identifier). 1-256 characters; allowed characters are ASCII letters, digits, underscore (`_`), period (`.`), tilde (`~`), and hyphen (`-`). The prefix `builtin.` is reserved for system-managed evaluators and is rejected by the service. If an evaluator with this name already exists in the project (and is rubric-subtype), the service creates a new version under the same name and uses the prior version's `dimensions` as context for incremental improvement (foundation of the post-//build adaptive loop). Old versions remain queryable via `get_version(name, version)`. If the existing evaluator is not a rubric-subtype evaluator (built-in, prompt-based, code-based), the request is rejected with `400 Bad Request`.

- `evaluator_display_name` `string`

  Optional human-friendly display name for the resulting evaluator. Surfaced as `EvaluatorVersion.display_name` on the persisted evaluator. When omitted, the service uses `evaluator_name` as the display name. The `evaluator_` prefix disambiguates this from the immutable `evaluator_name` identifier.

- `evaluator_description` `string`

  Optional human-friendly description for the resulting evaluator. Surfaced as `EvaluatorVersion.description` on the persisted evaluator. Typically collected from the UI alongside `evaluator_display_name`. The `evaluator_` prefix disambiguates this from any other description fields on related models.

- `scoring` `RubricScoring`

  Simple rubric scoring choices. Omission preserves existing legacy scoring.

  - `mode` `string | enum`

    The judgment mode selected for an entire rubric. Safety rubrics use Boolean judgments with separately reported allowed and disallowed behavior metrics.

     Any of the following: 

    - `string`

    - `enum`

      `boolean` `likert`

- `pass_threshold` `number`

  Optional normalized Likert threshold: omission uses 0.5 for fresh generation and inherits the saved threshold on regeneration. For ordinary Boolean generation, omit this field or set it to 1; other values are rejected and its all-pass threshold is fixed at 1. Safety generation omits this field because its two violation metrics have no overall threshold.

- `dimensions` `Dimension[]`

  Caller-approved dimensions to preserve while generating other checks. Omission preserves prior approved dimensions on regeneration; an explicit list replaces the fixed set. Safety fixed dimensions require an explicit allowed Boolean, omit weights, and preserve classification as part of their policy meaning.

## Responses

The request has succeeded and a new resource has been created as a result.

### Headers

- `Operation-Location` `string` required

  URL to poll for the job status.

- `Location` `string` required

  URL of the created job resource.

### Body

`Content-Type: application/json`

- `id` `string` required

  Server-assigned unique identifier.

- `result` `EvaluatorVersion`

  Evaluator Definition

  - `display_name` `string`

    Display Name for evaluator. It helps to find the evaluator easily in AI Foundry. It does not need to be unique.

  - `metadata` `object`

    Metadata about the evaluator

    - `[key: string]` `string`

  - `evaluator_type` `string | enum` required

    The type of the evaluator

     Any of the following: 

    - `string`

    - `enum`

      `builtin` `custom`

  - `categories` `EvaluatorCategory[]` required

    The categories of the evaluator

  - `supported_evaluation_levels` `EvaluationLevel[]`

    Evaluation levels this evaluator supports (e.g., `turn`, `conversation`). When omitted on create, the service defaults to `["turn"]`. On update, omitting this field leaves it unchanged; an empty list is rejected. Custom code-based evaluators support only `turn`; custom prompt-based evaluators support exactly one level (`turn` or `conversation`).

  - `definition` `code | prompt | rubric | endpoint` required

    Base evaluator configuration with discriminator

     One of the following: 

    - `code` `CodeBasedEvaluatorDefinition`

      Code-based evaluator definition using python code

      - `type` `enum` required

        `code`

      - `code_text` `string`

        Inline code text for the evaluator

      - `entry_point` `string`

        The entry point Python file name for the uploaded evaluator code (e.g. 'answer\_length\_evaluator.py')

      - `image_tag` `string`

        The container image tag to use for evaluator code execution

      - `blob_uri` `string`

        The blob URI for the evaluator storage

    - `prompt` `PromptBasedEvaluatorDefinition`

      Prompt-based evaluator

      - `type` `enum` required

        `prompt`

      - `prompt_text` `string` required

        The prompt text used for evaluation

    - `rubric` `RubricBasedEvaluatorDefinition`

      Rubric evaluator definition. Ordinary quality rubrics report one aggregate. Safety rubrics require Boolean scoring and an explicit allowed classification on every dimension, and report disallowed\_behavior\_violated and allowed\_behavior\_violated as two independent lower-is-better metrics. Safety rubrics have no weights, threshold, or combined safety score.

      - `type` `enum` required

        `rubric`

      - `dimensions` `Dimension[]` required

        The rubric criteria. Safety dimensions require allowed and omit weight. Rating generation includes a service residual; Boolean generation does not inject a generic residual. Existing ordinary and legacy definitions retain their behavior.

      - `pass_threshold` `number`

        Optional normalized threshold for Likert scoring, interpreted as 0.5 when omitted. Ordinary Boolean scoring requires all applicable checks to pass: omit this field or set it to 1; its effective threshold is 1 and other values are rejected. Safety rubrics omit this field and report two separate metrics without an overall threshold.

      - `scoring` `RubricScoring`

        Simple rubric scoring choices. Omission preserves existing legacy scoring.

        - `mode` `string | enum`

          The judgment mode selected for an entire rubric. Safety rubrics use Boolean judgments with separately reported allowed and disallowed behavior metrics.

           Any of the following: 

          - `string`

          - `enum`

            `boolean` `likert`

    - `endpoint` `EndpointBasedEvaluatorDefinition`

      Endpoint-based evaluator definition. The customer owns and hosts an HTTP endpoint that implements the evaluation contract. The evaluator references a Project Connection by name; the connection stores the endpoint URL and credentials (API Key or Entra ID). At execution time, the service resolves the connection to obtain the endpoint URL and authentication details, then calls the endpoint for each evaluation row.

      - `type` `enum` required

        `endpoint`

      - `connection_name` `string` required

        Name of the Project Connection that stores the endpoint URL and credentials. The connection must exist on the project and have a non-empty target URL. Supported auth types: ApiKey (sends `api-key` header) and AAD/Entra ID (acquires a bearer token via the project's Managed Identity).

      - `schema_version` `string | enum`

        Contract version for an endpoint-based evaluator.

         Any of the following: 

        - `string`

        - `enum`

          `0.0.1` `0.0.2`

  - `generation_artifacts` `EvaluatorGenerationArtifacts`

    Service-managed provenance artifacts produced by an evaluator generation job. Present only on EvaluatorVersion resources created via the generation pipeline. The combined-JSONL Foundry Dataset is read-only and resolves to a versioned dataset in a service-reserved namespace.

    - `dataset` `VersionedDatasetReference` required

      Reference to a Dataset whose concrete version has already been resolved.

      - `name` `string` required

        Dataset name.

      - `version` `string` required

        Concrete Dataset version.

    - `kinds` `string[]` required

      The kinds of rows present in `dataset`. Always contains `"spec"` (the generated evaluation specification, a Markdown document describing what the evaluator measures). May additionally contain `"tools"` (when the generation pipeline produced or inferred OpenAI tool schemas) and/or `"context"` (when supplementary materials such as file uploads or trace samples were used during generation).

  - `generation_job_id` `string`

    Read-only provenance link back to the EvaluatorGenerationJob that produced this version. Present only on evaluator versions created via the generation pipeline; absent for manually-created versions and unaffected by subsequent `PATCH` calls.

  - `warnings` `GenerationWarningType[]`

    Categories of warnings surfaced on this generated evaluator version. Present only on versions created via an EvaluatorGenerationJob when the paired job produced non-empty warnings. Absent (treat as no warnings) when the version is not from generation, when the paired job was clean, or when a subsequent `PATCH` to `definition` cleared the paired job's advisories. Follow `generation_job_id` to fetch the detailed warning payloads.

  - `created_by` `string` required

    Creator of the evaluator

  - `created_at` `string` required

    Creation date/time of the evaluator

  - `modified_at` `string` required

    Last modified date/time of the evaluator

  - `id` `string`

    Asset ID, a unique identifier for the asset

  - `name` `string` required

    The name of the resource

  - `version` `string` required

    The version of the resource

- `status` `string | enum` required

  Extensible status values shared by Foundry jobs.

   Any of the following: 

  - `string`

  - `enum`

    `queued` `in_progress` `succeeded` `failed` `cancelled` `skipped`

- `error` `OpenAI.Error`

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

- `sources` `EvaluatorGenerationJobSource[]` required

  Source materials for generation — agent descriptions, prompts, traces, or datasets. Each entry is an `EvaluatorGenerationJobSource` variant discriminated by `type`.

- `category` `string | enum`

  The requested evaluator generation category.

   Any of the following: 

  - `string`

  - `enum`

    `quality` `safety`

- `model` `string` required

  The LLM model used for quality rubric generation (e.g., 'gpt-4o'). Empty when safety generation uses centrally managed simulation capacity.

- `evaluator_name` `string` required

  The evaluator name (immutable identifier). 1-256 characters; allowed characters are ASCII letters, digits, underscore (`_`), period (`.`), tilde (`~`), and hyphen (`-`). The prefix `builtin.` is reserved for system-managed evaluators and is rejected by the service. If an evaluator with this name already exists in the project (and is rubric-subtype), the service creates a new version under the same name and uses the prior version's `dimensions` as context for incremental improvement (foundation of the post-//build adaptive loop). Old versions remain queryable via `get_version(name, version)`. If the existing evaluator is not a rubric-subtype evaluator (built-in, prompt-based, code-based), the request is rejected with `400 Bad Request`.

- `evaluator_display_name` `string`

  Optional human-friendly display name for the resulting evaluator. Surfaced as `EvaluatorVersion.display_name` on the persisted evaluator. When omitted, the service uses `evaluator_name` as the display name. The `evaluator_` prefix disambiguates this from the immutable `evaluator_name` identifier.

- `evaluator_description` `string`

  Optional human-friendly description for the resulting evaluator. Surfaced as `EvaluatorVersion.description` on the persisted evaluator. Typically collected from the UI alongside `evaluator_display_name`. The `evaluator_` prefix disambiguates this from any other description fields on related models.

- `scoring` `RubricScoring`

  Simple rubric scoring choices. Omission preserves existing legacy scoring.

  - `mode` `string | enum`

    The judgment mode selected for an entire rubric. Safety rubrics use Boolean judgments with separately reported allowed and disallowed behavior metrics.

     Any of the following: 

    - `string`

    - `enum`

      `boolean` `likert`

- `pass_threshold` `number`

  Normalized pass threshold supplied or inherited for this generation attempt. Omitted when no threshold was supplied or saved. Boolean scoring always uses an effective threshold of 1.

- `dimensions` `Dimension[]`

  Caller-approved dimensions fixed for this generation attempt, not the complete generated result. Omission retains normal regeneration ownership handling; an empty list explicitly clears the fixed set.

- `created_at` `integer` required

- `finished_at` `integer`

- `usage` `EvaluatorGenerationTokenUsage`

  Token consumption summary for an evaluator generation job. Populated when the job reaches a terminal state.

  - `input_tokens` `integer` required

    Number of input (prompt) tokens consumed.

  - `output_tokens` `integer` required

    Number of output (completion) tokens generated.

  - `total_tokens` `integer` required

    Total tokens consumed (input + output).

- `input_quality_warnings` `RubricGenerationInputQualityWarning[]`

  Non-fatal input-quality advisories produced by the generation pipeline. Read-only; service-generated; populated only on terminal jobs when advisories fired. Omitted when generation was clean. Cleared when a subsequent `PATCH` to the paired `EvaluatorVersion.definition` invalidates the advisories.

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

## Request

```
POST /evaluator_generation_jobs HTTP/1.1
```

## Response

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