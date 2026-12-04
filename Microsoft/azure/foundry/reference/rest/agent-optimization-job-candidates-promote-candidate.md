# Promote a candidate for an agent optimization job | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-optimization-job-candidates-promote-candidate

AgentOptimizationJobs

# Promote a candidate for an agent optimization job

 `POST`  `/agent_optimization_jobs/{jobId}/candidates/{candidateId}:promote` 

Promotes a supported completed candidate to the Foundry agent stored in the parent job's target configuration. A skill-optimization candidate must be the evaluated learned candidate for a supported Prompt or Managed target; baseline, unevaluated, agentless, and unsupported-runtime skill candidates cannot be promoted. Skill promotion releases the exact evaluated candidate configuration without regenerating skills. Prompt-agent promotion creates a new agent version. Hosted-agent promotion currently records promotion metadata without deploying a new hosted-agent version.

## Path parameters

- `jobId` `string` required

  The ID of the parent optimization job.

- `candidateId` `string` required

  The candidate identifier.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `candidate_id` `string` required

  Server-assigned candidate identifier.

- `job_id` `string` required

  Identifier of the parent optimization job.

- `name` `string` required

  Display name of the candidate (e.g., 'baseline', 'instruction-v2').

- `status` `string | enum` required

  The candidate's lifecycle state.

   Any of the following: 

  - `string`

  - `enum`

    `generating` `evaluating` `completed` `failed` `skipped`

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

- `started_at` `integer` required

- `output` `agent_optimization | prompt_optimization | skill_optimization`

  Base candidate output. Job types define derived output models with their own fields.

   One of the following: 

  - `agent_optimization` `AgentOptimizationAgentCandidateOutput`

    Candidate output produced by an agent-optimization job.

    - `type` `enum` required

      `agent_optimization`

    - `mutations` `AgentOptimizationMutation[]`

      Typed configuration mutations applied to the baseline. Omitted for the baseline candidate. LIST without `expand=mutations` returns mutation items with only `type`; expanded LIST and candidate GET populate each mutation's `value`.

  - `prompt_optimization` `AgentOptimizationPromptCandidateOutput`

    Candidate output produced by a prompt-optimization job.

    - `type` `enum` required

      `prompt_optimization`

    - `mutations` `AgentOptimizationMutation[]`

      Typed configuration mutations applied to the baseline. Omitted for the baseline candidate. LIST without `expand=mutations` returns mutation items with only `type`; expanded LIST and candidate GET populate each mutation's `value`.

  - `skill_optimization` `AgentOptimizationSkillCandidateOutput`

    Output of the single generated candidate produced by trace-driven skill optimization. It can contain zero or more independent skill outcomes. Optional reporting-only evaluation reuses a baseline candidate and each candidate's evaluation summary; the baseline is not a generated alternative.

    - `type` `enum` required

      Skill optimization output discriminator.

      `skill_optimization`

    - `skill_results` `AgentOptimizationSkillResult[]`

      Independent proposed skill outcomes. A completed empty array means no changes were proposed, for example because there were no new learnings; no new versions are published in that case. Discovered but untouched skills do not require outcomes. Populated on candidate GET when available and omitted from LIST summaries.

- `execution_summary` `AgentOptimizationSkillExecutionSummary`

  Persisted candidate execution snapshot, including partial runs. Not exposed on the job or candidate list response.

  - `updated_at` `integer` required

  - `steps` `AgentOptimizationSkillExecutionStep[]` required

    At most eleven distinct steps in pipeline order. Older snapshots may omit collect\_feedback or evaluate\_training\_traces.

- `resolved_context` `AgentOptimizationSkillResolvedContext`

  Frozen evidence and discovered baselines, without duplicating requested job configuration.

  - `source_trace_ids` `string[]`

    Complete evidence cohort, including traces that produced no artifact. Omitted before resolution; an empty array means a resolved empty cohort.

  - `agent_skills` `AgentOptimizationSkillReference[]`

    Deduplicated exact baselines discovered from the agent and its toolboxes. Excludes skills supplied only through skill\_references context items and does not imply invocation. Omitted before discovery; empty when none were discovered or the job is agentless.

- `rationale` `string`

  Human-readable explanation of why the optimizer produced this candidate. Populated on candidate GET when available and omitted from LIST.

- `files` `AgentOptimizationCandidateFile[]`

  Metadata for files generated for this candidate, such as trace analysis. Populated on candidate GET when available and omitted from LIST. An empty list means no files were generated; omission means the inventory is not available. Metadata does not provide file content or a download URL.

- `agent_version` `string`

  Foundry agent version associated with this candidate. Omitted when no temporary or evaluated agent version was created.

- `evaluation` `AgentOptimizationCandidateEvaluation`

  Comparative evaluation summary for a candidate.

  - `score` `number`

    Average composite score across evaluated tasks. Omitted until scoring produces an aggregate score.

  - `avg_tokens` `number`

    Average total tokens consumed per task. Omitted when token usage was not measured.

  - `avg_latency_ms` `integer`

    A duration encoded as an integer number of milliseconds.

  - `eval_id` `string`

    Foundry evaluation identifier used to score this candidate. Omitted when unavailable.

  - `eval_run_id` `string`

    Foundry evaluation run identifier used to score this candidate. Omitted when unavailable.

  - `completed_at` `integer`

- `promotion` `AgentOptimizationCandidatePromotionInfo`

  Promotion metadata recorded for a candidate.

  - `promoted_at` `integer` required

  - `promoted_agent` `AgentReference` required

    - `type` `enum` required

      `agent_reference`

    - `name` `string` required

      The name of the agent.

    - `version` `string`

      The version identifier of the agent.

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
POST /agent_optimization_jobs/{jobId}/candidates/{candidateId}:promote HTTP/1.1
```

## Response

```
Status: 200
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