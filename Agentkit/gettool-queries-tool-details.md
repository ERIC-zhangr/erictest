查询工具详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetTool`

要执行的操作，取值：GetTool。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**ApmplusEnable** boolean `示例值：true`

是否开启APMPlus和日志服务，以提供对Runtime的监控并写入日志。取值：

* true（默认）：开启。

* false：不开启。

**AssociatedRuntimes** object[] `示例值：--`

工具关联的智能体运行时。

**Id** string `示例值：r-ye7agye1a8cr38iu****`

运行时 ID。

**Name** string `示例值：runtime-01`

运行时名称。

**AuthorizerConfiguration** object `示例值：--`

访问工具身份认证信息。

**CustomJwtAuthorizer** object `示例值：--`

Inbound 认证信息，CustomJWTAuthorizer 方式。

**AllowedClients** string[] `示例值：["client1"]`

允许访问的客户端列表。

**DiscoveryUrl** string `示例值：https://example.com/.well-known/openid-configuration`

认证服务地址。

**KeyAuth** object `示例值：--`

API Key 认证配置。

**ApiKey** string `示例值：22243eefff**`

API Key 的值。

**ApiKeyLocation** string `示例值：Header`

API Key 传递的位置。取值为`Header`或`Query`，默认`Header`。

**ApiKeyName** string `示例值：test-key`

API Key 名称。

**Command** string `示例值：bash /root/sandbox/scripts/run.sh`

工具启动命令。

> **说明**

> 当工具类型为自定义工具时有返回值。

**CpuMilli** integer `示例值：2000`

实例的 vCPU 规格，单位为毫核（milli CPU）。

> **说明**

> 1000 milli CPU = 1 vCPU（即 1 核）。例如取值为 2000 时，表示 2 vCPU（2 核）。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

工具的创建时间。

**Description** string `示例值：this is a tool`

工具的描述。长度限制为 200 以内的 Unicode 字符。

**E2BTemplateId** string `示例值：o7qf****`

E2B Template ID，对应底层函数 ID。

**EnableE2B** boolean `示例值：false`

是否开启 E2B 能力。取值：

* true：开启。

* false：不开启。

**EnableMcp** boolean `示例值：false`

是否开启 AgentGateway MCP 能力。取值：

* true：开启。

* false：不开启。

**EnableSecurity** boolean `示例值：true`

是否开启 AI 助手安全。取值：

* true：开启 AI 助手安全。

* false：不开启 AI 助手安全。

**EnableSnapshot** boolean `示例值：false`

是否在实例过期前自动创建快照。取值：

* true：创建。

* false：不创建。

**Envs** object[] `示例值：--`

工具的环境变量。

**Key** string `示例值：k1`

环境变量的 key，只能包含字母、数字、下划线，且只能以下划线字母开头， 长度限制为 1 ~ 63 个字符。

**Value** string `示例值：v1`

环境变量的值。

**ErrorCode** string `示例值：ToolReleaseTimeout`

工具异步操作的稳定错误码。仅当工具状态为`Error`时有值。

**IdleInstance** integer `示例值：2`

工具预热实例数。0 表示未开启预热池。

**ImageUrl** string `示例值：http://***`

工具镜像地址。

> **说明**

> 当工具类型为自定义工具时有返回值。

**LarkAppId** string `示例值：cli_a909a8738678****`

飞书应用 ID。

**MaxInstance** integer `示例值：null`

工具最大实例数。尚未取得实际配置时为 null。

**MemoryMb** integer `示例值：4096`

实例 Memory 规格，单位：MiB。

**ModelAgentName** string `示例值：doubao-seed-1.6`

推理模型接入点。

**Name** string `示例值：tool-test`

工具的名称。支持大小写英文字母、数字、中划线（\-）、下划线(_)，长度限制为 4~64 个字符。

**NetworkConfigurations** object[] `示例值：--`

工具的网络配置信息，包括公网和 VPC。

**Endpoint** string `示例值：https://sd3p0u******.apigateway-cn-beijing.volceapi.com`

工具访问域名。

**NetworkType** string `示例值：public`

工具访问域名的类型，取值：

* public：公网访问。

* private：私网访问。

**VpcConfiguration** object `示例值：--`

VPC 私网配置。

**EnableSharedInternetAccess** boolean `示例值：false`

公网出口配置。取值：

* ture：开启，表示工具使用平台提供的公网出口访问公网。

* false：未开启，表示工具使用私有网络中已配置的公网NAT网关出口访问公网。

> **说明**

> 仅当网络配置为私网访问时有返回。

**SecurityGroupIds** string[] `示例值：["sg-w08tvkc3e****"]`

安全组 ID 列表。

**SubnetIds** string[] `示例值：["subnet-123456****"]`

子网 ID 列表。

**VpcId** string `示例值：vpc-257gqcdfvx6n****`

VPC 的 ID。

**Port** integer `示例值：8000`

工具监听端口。

**ProjectName** string `示例值：default`

工具所属项目名称。

**RoleName** string `示例值：AgentKit-Runtime-Default-ServiceRole-****`

工具绑定的 IAM 角色名称。

**SkillSpaceId** string `示例值：ss-yedd6rcsu8****`

技能空间 ID。

**Status** string `示例值：Ready`

工具状态，取值：

* Creating：创建中。

* Error：错误。

* Ready：运行中。

* Deleting：删除中。

* Updating：更新中。

**StatusMessage** string `示例值：Tool release timed out. Please retry later.`

工具异步操作失败的英文用户可读说明，与 error_code 一一对应。仅当工具状态为 Error 时有值。

**Tags** object[] `示例值：--`

工具标签。

**Key** string `示例值：k1`

标签键。

**Type** string `示例值：system`

标签类型。

* system：系统标签。

* custom：用户标签。

**Value** string `示例值：v1`

标签值。

**TlsConfiguration** object `示例值：--`

日志服务（TLS）相关配置。

**EnableLog** boolean `示例值：true`

是否启用日志功能，参数值：

* true：开启，函数的 stdout / stderr 日志将被采集至日志服务的指定日志项目和日志主题中。

* false：关闭，不采集日志。

**TlsProjectId** string `示例值：48f49d74-cd50-4591-a3d0-****`

TLS 日志项目 ID。

**TlsTopicId** string `示例值：0cd4e4c4-5436-4b05-b39e-****`

TLS 日志主题 ID。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**ToolType** string `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* VibeSkill：智能工坊自动创建的VibeSkill。

* Private: 自定义工具。

* CodeEnv：预置工具Code Sandbox。

**TosMountConfig** object `示例值：--`

TOS 挂载配置。

**Credentials** object `示例值：--`

TOS 凭证。

**AccessKeyId** string `示例值：GY2OGJiOTdl****`

访问密钥 ID。

**SecretAccessKey** string `示例值：emRoTnpVNU5HU****`

安全访问密钥。

**EnableTos** boolean `示例值：true`

是否启用 TOS 挂载。挂载后，工具实例对应目录产生的数据将存储至 TOS 服务。取值：

* true：开启。

* false：不开启。

**MountPoints** object[] `示例值：--`

TOS 挂载点列表。

**BucketName** string `示例值：bucket01`

TOS 存储桶名称。

**BucketPath** string `示例值：http://tos-cn-beijing.ivolces.com`

TOS 存储桶路径。

**Endpoint** string `示例值：tmp/abc`

TOS 端点。

**LocalMountPath** string `示例值：/home/app`

本地挂载路径。

**ReadOnly** boolean `示例值：false`

指定待挂载的 Sandbox 工具实例的访问权限。取值：

* true：只读权限。

* false：读写权限。

**UpdatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

工具的更新时间。

**UseCodingPlan** boolean `示例值：true`

是否使用 CodingPlan。

* true：使用 CodingPlan。

* false：不使用 CodingPlan。

**Endpoint** string `示例值：--`

访问域名。

## 请求示例

```json
POST /?Action=GetTool&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T065552Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "ToolId": "t-3tigy72q3u3vj0x2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202611271455582532391641****",
    "Action": "GetTool",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "ApmplusEnable": true,
    "AssociatedRuntimes": [],
    "AuthorizerConfiguration": {},
    "Command": "bash /root/sandbox/scripts/run.sh",
    "CpuMilli": 2000,
    "CreatedAt": "2006-01-02T15:04:05Z07:00",
    "Description": "this is a tool",
    "E2BTemplateId": "o7qf****",
    "EnableE2B": true,
    "EnableMcp": true,
    "EnableSecurity": true,
    "EnableSnapshot": true,
    "Envs": [],
    "ErrorCode": "ToolReleaseTimeout",
    "IdleInstance": 2,
    "ImageUrl": "http://***",
    "LarkAppId": "cli_a909a8738678****",
    "MaxInstance": 0,
    "MemoryMb": 4096,
    "ModelAgentName": "doubao-seed-1.6",
    "Name": "tool-test",
    "NetworkConfigurations": [],
    "Port": 8000,
    "ProjectName": "default",
    "RoleName": "AgentKit-Runtime-Default-ServiceRole-****",
    "SkillSpaceId": "ss-yedd6rcsu8****",
    "Status": "Ready",
    "StatusMessage": "Tool release timed out. Please retry later.",
    "Tags": [],
    "TlsConfiguration": {},
    "ToolId": "t-3tigy72q3u3vj0x2****",
    "ToolType": "All-in-one",
    "TosMountConfig": {},
    "UpdatedAt": "2006-01-02T15:04:05Z07:00",
    "UseCodingPlan": true,
    "Endpoint": "--"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |指定资源不存在。 |
