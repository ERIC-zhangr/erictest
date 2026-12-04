# Create a new version of a skill Create a skill version from uploaded files | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/create-skill-version-create-skill-version-from-files

Skills

# Create a new version of a skill Create a skill version from uploaded files

 `POST`  `/skills/{name}/versions` 

Creates a new version of a skill. If the skill does not exist, it will be created. Creates a new version of a skill from uploaded files via multipart form data.

## Path parameters

- `name` `string` required

  The name of the skill. If the skill does not exist, it will be created.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `Skills=V1Preview`

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

The multipart request content.

`Content-Type: application/json`

- `inline_content` `SkillInlineContent`

  Inline content for defining a simple skill without uploading files. Follows the agentskills.io SKILL.md specification.

  - `description` `string` required

    A human-readable description of what the skill does and when to use it.

  - `instructions` `string` required

    The skill instructions in markdown format. This is the body content of the SKILL.md file.

  - `license` `string`

    License name or reference to a bundled license file.

  - `compatibility` `string`

    Environment requirements or compatibility notes for the skill.

  - `metadata` `object`

    Arbitrary key-value metadata for additional properties.

    - `[key: string]` `string`

  - `allowed_tools` `string[]`

    List of pre-approved tools the skill may use. Experimental.

- `default` `boolean`

  Whether to set this version as the default.

`Content-Type: multipart/form-data`

- `files` `any[]` required

  Skill files to upload. Upload a single zip file or multiple individual files with relative paths.

- `default` `boolean`

  Whether to set this version as the default. Defaults to false.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  The unique identifier of the skill version.

- `skill_id` `string` required

  The identifier of the parent skill.

- `name` `string` required

  A skill name following the agentskills.io spec: lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen or contain consecutive hyphens.

- `version` `string` required

  The version identifier. Skill versions are immutable.

- `description` `string` required

  A human-readable description of the skill version.

- `created_at` `integer` required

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
POST /skills/{name}/versions HTTP/1.1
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