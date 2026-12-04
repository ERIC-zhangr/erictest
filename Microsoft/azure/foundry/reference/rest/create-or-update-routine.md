# Create or update a routine | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/create-or-update-routine

Routines

# Create or update a routine

 `PUT`  `/routines/{routine_name}` 

Creates a new routine or replaces an existing routine with the supplied definition.

## Header parameters

- `Foundry-Features` `enum`

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `Routines=V2Preview`

## Path parameters

- `routine_name` `string` required

  The unique name of the routine.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

`Content-Type: application/json`

- `description` `string`

  A human-readable description of the routine.

- `enabled` `boolean`

  Whether the routine is enabled.

- `triggers` `object`

  The triggers configured for the routine. In v1, exactly one trigger entry is supported.

  - `[key: string]` `schedule | timer | github_issue | custom`

    Base model for a routine trigger.

     One of the following: 

    - `schedule` `ScheduleRoutineTrigger`

      A recurring cron-based routine trigger.

      - `type` `enum` required

        The trigger type.

        `schedule`

      - `cron_expression` `string` required

        A 5-field cron expression. The service enforces a minimum interval of five minutes by default.

      - `time_zone` `string` required

        An IANA or Windows time zone identifier for the schedule.

    - `timer` `TimerRoutineTrigger`

      A one-shot timer routine trigger.

      - `type` `enum` required

        The trigger type.

        `timer`

      - `at` `integer`

    - `github_issue` `GitHubIssueRoutineTrigger`

      A GitHub issue routine trigger.

      - `type` `enum` required

        The trigger type.

        `github_issue`

      - `connection_id` `string` required

        The workspace connection identifier that resolves the GitHub configuration for the trigger.

      - `owner` `string` required

        The GitHub owner or organization that scopes which issues can fire the trigger.

      - `repository` `string` required

        The GitHub repository filter that scopes which issues can fire the trigger.

      - `issue_event` `string | enum` required

        Known GitHub issue events that can fire a routine.

         Any of the following: 

        - `string`

        - `enum`

          `opened` `closed`

    - `custom` `CustomRoutineTrigger`

      A custom event routine trigger.

      - `type` `enum` required

        The trigger type.

        `custom`

      - `provider` `string` required

        The external provider that emits the custom event.

      - `event_name` `string`

        The provider-specific event name that fires the routine.

      - `parameters` `object` required

        Provider-specific trigger parameters.

- `action` `invoke_agent_responses_api | invoke_agent_invocations_api`

  Base model for a routine action.

   One of the following: 

  - `invoke_agent_responses_api` `InvokeAgentResponsesApiRoutineAction`

    Dispatches a routine through the responses API. Exactly one of agent\_name or agent\_endpoint\_id must be provided.

    - `type` `enum` required

      The action type.

      `invoke_agent_responses_api`

    - `agent_name` `string`

      The project-scoped agent name for routine dispatch.

    - `agent_endpoint_id` `string`

      Legacy endpoint-scoped agent identifier for routine dispatch.

    - `input` `InvokeAgentResponsesApiRoutineAction`

      Static JSON value sent as the complete downstream input when the routine fires. The value is passed through as-is; no templating is applied.

    - `conversation` `string`

      An optional existing conversation identifier to continue during the downstream dispatch.

  - `invoke_agent_invocations_api` `InvokeAgentInvocationsApiRoutineAction`

    Dispatches a routine through the raw invocations API. Exactly one of agent\_name or agent\_endpoint\_id must be provided.

    - `type` `enum` required

      The action type.

      `invoke_agent_invocations_api`

    - `agent_name` `string`

      The project-scoped agent name for routine dispatch.

    - `agent_endpoint_id` `string`

      Legacy endpoint-scoped agent identifier for routine dispatch.

    - `input` `InvokeAgentInvocationsApiRoutineAction`

      Static JSON value sent as the complete downstream input when the routine fires. The value is passed through as-is; no templating is applied.

    - `session_id` `string`

      An optional existing hosted-agent session identifier to continue during the downstream dispatch.

- `authorization` `RoutineAuthorization`

  Optional authorization configuration for a routine dispatch.

  - `identity` `string | enum`

    The supported identities for routine dispatch authorization.

     Any of the following: 

    - `string`

    - `enum`

      `agent` `creator`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `name` `string`

  The routine name.

- `description` `string`

  A human-readable description of the routine.

- `enabled` `boolean` required

  Whether the routine is enabled.

- `triggers` `object`

  The triggers configured for the routine.

  - `[key: string]` `schedule | timer | github_issue | custom`

    Base model for a routine trigger.

     One of the following: 

    - `schedule` `ScheduleRoutineTrigger`

      A recurring cron-based routine trigger.

      - `type` `enum` required

        The trigger type.

        `schedule`

      - `cron_expression` `string` required

        A 5-field cron expression. The service enforces a minimum interval of five minutes by default.

      - `time_zone` `string` required

        An IANA or Windows time zone identifier for the schedule.

    - `timer` `TimerRoutineTrigger`

      A one-shot timer routine trigger.

      - `type` `enum` required

        The trigger type.

        `timer`

      - `at` `integer`

    - `github_issue` `GitHubIssueRoutineTrigger`

      A GitHub issue routine trigger.

      - `type` `enum` required

        The trigger type.

        `github_issue`

      - `connection_id` `string` required

        The workspace connection identifier that resolves the GitHub configuration for the trigger.

      - `owner` `string` required

        The GitHub owner or organization that scopes which issues can fire the trigger.

      - `repository` `string` required

        The GitHub repository filter that scopes which issues can fire the trigger.

      - `issue_event` `string | enum` required

        Known GitHub issue events that can fire a routine.

         Any of the following: 

        - `string`

        - `enum`

          `opened` `closed`

    - `custom` `CustomRoutineTrigger`

      A custom event routine trigger.

      - `type` `enum` required

        The trigger type.

        `custom`

      - `provider` `string` required

        The external provider that emits the custom event.

      - `event_name` `string`

        The provider-specific event name that fires the routine.

      - `parameters` `object` required

        Provider-specific trigger parameters.

- `action` `invoke_agent_responses_api | invoke_agent_invocations_api`

  Base model for a routine action.

   One of the following: 

  - `invoke_agent_responses_api` `InvokeAgentResponsesApiRoutineAction`

    Dispatches a routine through the responses API. Exactly one of agent\_name or agent\_endpoint\_id must be provided.

    - `type` `enum` required

      The action type.

      `invoke_agent_responses_api`

    - `agent_name` `string`

      The project-scoped agent name for routine dispatch.

    - `agent_endpoint_id` `string`

      Legacy endpoint-scoped agent identifier for routine dispatch.

    - `input` `InvokeAgentResponsesApiRoutineAction`

      Static JSON value sent as the complete downstream input when the routine fires. The value is passed through as-is; no templating is applied.

    - `conversation` `string`

      An optional existing conversation identifier to continue during the downstream dispatch.

  - `invoke_agent_invocations_api` `InvokeAgentInvocationsApiRoutineAction`

    Dispatches a routine through the raw invocations API. Exactly one of agent\_name or agent\_endpoint\_id must be provided.

    - `type` `enum` required

      The action type.

      `invoke_agent_invocations_api`

    - `agent_name` `string`

      The project-scoped agent name for routine dispatch.

    - `agent_endpoint_id` `string`

      Legacy endpoint-scoped agent identifier for routine dispatch.

    - `input` `InvokeAgentInvocationsApiRoutineAction`

      Static JSON value sent as the complete downstream input when the routine fires. The value is passed through as-is; no templating is applied.

    - `session_id` `string`

      An optional existing hosted-agent session identifier to continue during the downstream dispatch.

- `created_at` `integer`

- `updated_at` `integer`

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
PUT /routines/{routine_name} HTTP/1.1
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