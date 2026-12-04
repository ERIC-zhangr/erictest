---
title: "REST Resource: projects.locations.reasoningEngines.sandboxEnvironments"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments?hl=zh-cn
---

## Resource: SandboxEnvironment

SandboxEnvironment is a containerized environment that provides a customizable secure execution runtime for AI agents.

Fields

`name`

`string`

Identifier. The name of the SandboxEnvironment.

`displayName`

`string`

Required. The display name of the SandboxEnvironment.

`createTime`

`string (Timestamp format)`

Output only. The timestamp when this SandboxEnvironment was created.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`updateTime`

`string (Timestamp format)`

Output only. The timestamp when this SandboxEnvironment was most recently updated.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`state`

`enum (State)`

Output only. The runtime state of the SandboxEnvironment.

`spec`

`object (SandboxEnvironmentSpec)`

Optional. The configuration of the SandboxEnvironment.

`sandboxEnvironmentTemplate`

`string`

Optional. The name of the SandboxEnvironmentTemplate specified in the parent Agent Engine resource that this SandboxEnvironment is created from.

`connectionInfo`

`object (ConnectionInfo)`

Output only. The connection information of the SandboxEnvironment.

`latestSandboxEnvironmentSnapshot`

`string`

Output only. The resource name of the latest snapshot taken for this SandboxEnvironment.

`owner`

`string`

Optional. owner information for this sandbox environment. A Sandbox can only be restored from a snapshot that belongs to the same owner. If not set, sandbox will be created as the default owner.

`sandboxEnvironmentSnapshot`

`string`

Optional. The resource name of the SandboxEnvironmentSnapshot to use for creating this SandboxEnvironment. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshot}`

`expiration`

`Union type`

The expiration of the SandboxEnvironment. If not set, the SandboxEnvironment will not be automatically deleted. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`expireTime`

`string (Timestamp format)`

Optional. timestamp in UTC of when this SandboxEnvironment is considered expired. This is *always* provided on output, regardless of what `expiration` was sent on input.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`ttl`

`string (Duration format)`

Optional. Input only. The TTL for the sandbox environment. The expiration time is computed: now + TTL.

A duration in seconds with up to nine fractional digits, ending with '`s`'. Example: `"3.5s"`.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` State ``` |

## State

The state of the SandboxEnvironment.

| Enums |  |
| --- | --- |
| `STATE_UNSPECIFIED` | The default value. This value is unused. |
| `STATE_PROVISIONING` | Runtime resources are being allocated for the sandbox environment. |
| `STATE_RUNNING` | Sandbox runtime is ready for serving. |
| `STATE_DEPROVISIONING` | Sandbox runtime is halted, performing tear down tasks. |
| `STATE_TERMINATED` | Sandbox has terminated with underlying runtime failure. |
| `STATE_DELETED` | Sandbox runtime has been deleted. |
| `STATE_PAUSED` | Sandbox runtime is paused. |
| `STATE_PAUSING` | Sandbox runtime is pausing. |
| `STATE_RESUMING` | Sandbox runtime is resuming. |
| `STATE_STOPPING` | Sandbox runtime is stopping. |

## SandboxEnvironmentSpec

The specification of a SandboxEnvironment.

Fields

`useGkeTd`

`boolean`

Optional. Immutable. Whether to provision the SandboxEnvironment via the GKE TD pool. Immutable.

`sandbox_environment_category`

`Union type`

The supported sandbox runtime environment categories. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`computerUseEnvironment`

`object (ComputerUseEnvironment)`

Optional. The computer use environment.

`codeExecutionEnvironment`

`object (CodeExecutionEnvironment)`

Optional. The code execution environment.

`shellEnvironment`

`object (ShellEnvironment)`

Optional. The shell environment for executing shell commands and scripts.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` ComputerUseEnvironment ``` |

## ComputerUseEnvironment

This type has no fields.

The computer use environment with customized settings.

## CodeExecutionEnvironment

The code execution environment with customized settings.

Fields

`machineConfig`

`enum (MachineConfig)`

The machine config of the code execution environment.

`codeLanguage`

`enum (Language)`

The coding language supported in this environment.

| JSON representation |
| --- |
| ``` MachineConfig ``` |

## MachineConfig

The machine config of the code execution environment.

| Enums |  |
| --- | --- |
| `MACHINE_CONFIG_UNSPECIFIED` | The default value: milligcu 2000, memory 1.5Gib |
| `MACHINE_CONFIG_VCPU4_RAM4GIB` | The default value: milligcu 4000, memory 4 Gib |

## Language

The coding language supported by the code execution environment.

| Enums |  |
| --- | --- |
| `LANGUAGE_UNSPECIFIED` | The default value. This value is unused. |
| `LANGUAGE_PYTHON` | The coding language is Python. |
| `LANGUAGE_JAVASCRIPT` | The coding language is JavaScript. |

## ShellEnvironment

This type has no fields.

The shell environment.

## ConnectionInfo

The connection information of the SandboxEnvironment.

Fields

`loadBalancerIp`

`string`

Output only. The IP address of the load balancer.

`loadBalancerHostname`

`string`

Output only. The hostname of the load balancer.

`sandboxInternalIp`

`string`

Output only. The internal IP address of the SandboxEnvironment.

`routingToken`

`string`

Output only. The routing token for the SandboxEnvironment.

`serviceAttachment`

`string`

Output only. The name of the PSC-E service attachment created for private ingress to this SandboxEnvironment. Only populated when the template enables private ingress (see SandboxEnvironmentTemplate.ingress_control_config). VPC-SC customers use this to create a PSC endpoint in their VPC.

| JSON representation |
| --- |
| ``` { "loadBalancerIp": string, "loadBalancerHostname": string, "sandboxInternalIp": string, "routingToken": string, "serviceAttachment": string } ``` |

| ## Methods |  |
| --- | --- |
| ### `authorizeAccess` | Checks whether the caller is authorized to access the sandbox environment. |
| ### `bidiExecute` | Executes using a sandbox environment with bidirectional streaming. |
| ### `create` | Creates a `SandboxEnvironment` in a given reasoning engine. |
| ### `delete` | Deletes the specific `SandboxEnvironment`. |
| ### `execute` | Executes using a sandbox environment. |
| ### `get` | Gets details of the specific `SandboxEnvironment`. |
| ### `list` | Lists `SandboxEnvironment`s in a given reasoning engine. |
| ### `pause` | Pauses the specific `SandboxEnvironment`. |
| ### `resume` | Resumes the specific `SandboxEnvironment`. |
| ### `snapshot` | Snapshots the specific `SandboxEnvironment` resource and creates a `SandboxEnvironmentSnapshot` resource. |
