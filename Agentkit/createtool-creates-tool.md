创建沙箱工具，操作说明和注意事项请参见[创建沙箱工具](https://www.volcengine.com/docs/86681/1847934)。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateTool`

要执行的操作，取值：CreateTool。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Name** string 必选 `示例值：tool-test`

工具的名称，取值：

* 支持大小写英文字母、数字、中划线（\-）、下划线(_)。

* 长度限制为4 ~ 64个字符。

**Description** string `可选` `示例值：this is a tool`

工具的描述信息，取值：

* 长度限制为 200 以内的 Unicode 字符。

* 不填默认为空。

**ToolType** string 必选 `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* Private: 自定义工具。

* CodeEnv：预置工具Code Sandbox。

**RoleName** string `可选` `示例值：AgentKit-Runtime-Default-ServiceRole-xbv8s36`

工具绑定的 IAM 角色名称。

**AuthorizerConfiguration.KeyAuth.ApiKey** string `可选` `示例值：22243eefff**`

使用 API Key 进行入站身份认证鉴权时，API Key 的值。允许为空，留空默认随机生成一个字符串。 用户访问运行时需要携带这个 Key。

**AuthorizerConfiguration.KeyAuth.ApiKeyLocation** string `可选` `示例值：header`

使用 API Key 进行入站身份认证鉴权时，API Key 传递的位置。取值是`header`或`query`，默认`header`。

**AuthorizerConfiguration.KeyAuth.ApiKeyName** string `可选` `示例值：test-key`

使用 API Key 进行入站身份认证鉴权时，API Key 的名字。取值：

* 传入本参数时不能为空，长度为 4 ～ 64 的字符串。

* 由字母、数字、“\-”和“_”组成。

**AuthorizerConfiguration.CustomJwtAuthorizer.DiscoveryUrl** string 必选 `示例值：https://example.com/.well-known/openid-configuration`

认证服务地址。

> **说明**

> 当自定义鉴权方式选择 JWT 鉴权时，该参数为必填。

**AuthorizerConfiguration.CustomJwtAuthorizer.AllowedClients.N** string[] `可选` `示例值：["client1"]`

允许访问的客户端列表。

**AuthorizerConfiguration.CustomJwtAuthorizer.AccessToken** string `可选` `示例值：--`

OAuth 模式下的访问令牌。使用 JWT 鉴权时，该令牌由 AgentKit 在服务端自动获取并维护，该字段无需填写，请求时省略即可。

**ApmplusEnable** boolean `可选` `示例值：true`

是否开启APMPlus和日志服务，以提供对 Runtime 的监控并写入日志。取值：

* true（默认）：开启。

* false：不开启。

**Envs.N.Key** string[] 必选 `示例值：Envs.1.Key=k1`

工具环境变量的键。

* 参数 \- N：表示环境变量的序号，取值 1～30。

* 取值：只能包含字母、数字、下划线，且只能以下划线字母开头， 长度限制为 1 ~ 63 个字符。

**Envs.N.Value** string[] `可选` `示例值：Envs.1.Value=v1`

工具环境变量的值。

* 参数 \- N：表示环境变量的序号，取值 1～30。

**Tags.N.Key** string[] 必选 `示例值：Tags.1.Key=k1`

为资源添加的标签的标签键。

* 参数 \- N：表示标签键的序号，取值范围：1～20。

* 多个标签键之间用`&`分隔。

命名规则如下：

* 不能以任何大小写形式的`volc:`或`sys:`开头。

   > **说明**

   > `volc:`或`sys:`开头为系统预留标签键禁止创建。

* 只能包含语言字符、数字、空格和英文符号“_”、“.”、“:”、“/”、“=”、“+”、“\-”、“@”。

* 长度限制在 1～128 个字符之间。

**Tags.N.Value** string[] `可选` `示例值：Tags.1.Value=v1`

为资源添加的标签的标签值。

* 参数 \- N：表示标签值的序号，取值范围：1～20。

* 多个标签值之间用`&`分隔。

命名规则如下：

* 只能包含语言字符、数字、空格和英文符号“_”、“.”、“:”、“/”、“=”、“+”、“\-”、“@”。

* 允许为空，长度限制在 0～256 个字符之间。

**Tags.N.Type** string[] `可选` `示例值：system`

标签类型。

* system：系统标签。

* custom：用户标签。

**ProjectName** string `可选` `示例值：default`

项目名称。

**ClientToken** string `可选` `示例值：333456899ff****`

保证请求幂等性。由客户端自动生成一个参数值，确保不同请求间该参数值唯一，避免当调用API超时或服务器内部错误时，客户端多次重试导致重复性操作。取值：

仅支持ASCII字符，且不能超过 64 个字符。

**NetworkConfiguration.EnablePublicNetwork** boolean `可选` `示例值：false`

是否开启工具的公网访问能力，取值：

* true：开启。

* false（默认）：不开启。

> **说明**

> `EnablePrivateNetwork`和`EnablePublicNetwork`参数，必须传入其中一个。

**NetworkConfiguration.EnablePrivateNetwork** boolean `可选` `示例值：false`

是否开启工具的私网访问能力，取值：

* true：开启。

* false（默认）：不开启。

> **说明**

> `EnablePrivateNetwork`和`EnablePublicNetwork`参数，必须传入其中一个。

**NetworkConfiguration.VpcConfiguration.VpcId** string 必选 `示例值：vpc-257gqcdfvx6n****`

私有网络ID。

> **说明**

> 当`NetworkConfiguration.EnablePrivateNetwork`取值为ture时必选。

**NetworkConfiguration.VpcConfiguration.SubnetIds.N** string[] `可选` `示例值：SubnetIds.1=subnet-ye7s6jatq8rxg218****`

子网 ID 列表，每个可用区只能指定一个子网 ID。

* 参数 N：取值 1～5。

> **说明**

> 当`EnablePrivateNetwork`取值为`true`时必选。

**NetworkConfiguration.VpcConfiguration.SecurityGroupIds.N** string[] `可选` `示例值：SecurityGroupIds.1=sg-w08tvkc3e****`

安全组 ID 列表。

> **说明**

> 当`EnablePrivateNetwork`取值为`true`时必选。

**NetworkConfiguration.VpcConfiguration.EnableSharedInternetAccess** boolean `可选` `示例值：true`

公网出口配置。取值：

* true（默认）：开启，表示工具将使用平台提供的公网出口访问公网。

* false：未开启，表示工具将使用私有网络中已配置的公网 NAT 网关出口访问公网。

> **说明**

> 仅当`NetworkConfiguration.EnablePrivateNetwork`配置为`true`时有效。

**TlsConfiguration.EnableLog** boolean 必选 `示例值：true`

是否启用日志功能，参数值：

* true：开启，函数的 stdout/stderr 日志将被采集至日志服务的指定日志项目和日志主题中。

* false：关闭，不采集日志。

**TlsConfiguration.TlsTopicId** string `可选` `示例值：0cd4e4c4-5436-4b05-b39e-****`

TLS 日志主题 ID。

**TlsConfiguration.TlsProjectId** string `可选` `示例值：48f49d74-cd50-4591-a3d0-****`

TLS 日志项目 ID。

**ImageUrl** string `可选` `示例值：test-cn-beijing.cr.volcs.com/test/my-agent:latest`

工具镜像地址。

> **说明**

> 当`ToolType`取值为自定义工具时必填。

**Command** string `可选` `示例值：bash /root/sandbox/scripts/run.sh`

工具启动命令。

> **说明**

> 当`ToolType`取值为自定义工具时需传入。

**Port** integer `可选` `示例值：8000`

工具监听端口。

> **说明**

> 当`ToolType`取值为自定义工具时需传入，默认值为 8000。

**TosMountConfig.EnableTos** boolean `可选` `示例值：false`

是否启用 TOS 挂载。挂载后，工具实例对应目录产生的数据将存储至 TOS 服务。取值：

* true：开启。

* false（默认）：不开启。

**TosMountConfig.Credentials.AccessKeyId** string `可选` `示例值：GY2OGJiOTdl****`

输入平台的 Access Key ID。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.Credentials.SecretAccessKey** string `可选` `示例值：emRoTnpVNU5HU****`

输入平台的 Secret Access Key ID。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.Endpoint** string[] `可选` `示例值：tmp/abc`

TOS 存储桶子目录。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.BucketName** string[] `可选` `示例值：bucket01`

TOS 存储桶名称。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.BucketPath** string[] `可选` `示例值：http://tos-cn-beijing.ivolces.com`

TOS 存储桶路径。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.LocalMountPath** string[] `可选` `示例值：/home/app`

待挂载的工具实例本地目录。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.ReadOnly** boolean[] `可选` `示例值：false`

指定待挂载的工具实例本地目录的访问权限。取值：

* true：只读权限。

* false（默认）：读写权限。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.CredentialType** string `可选` `示例值：TOS_CREDENTIAL_TYPE_IAM_ROLE`

指定挂载 TOS 时使用的凭证方式。取值：

* `TOS_CREDENTIAL_TYPE_ACCESS_KEY`

* `TOS_CREDENTIAL_TYPE_IAM_ROLE`

> **说明**

> 选择 `IAM_ROLE` 时无需填写 AK/SK，由平台通过 IAM 角色扮演获取临时凭证。

**CpuMilli** integer `可选` `示例值：2000`

实例的 vCPU 规格，单位为毫核（milli CPU）。

> **说明**

> 1000 milli CPU = 1 vCPU（即 1 核）。例如取值为 2000 时，表示 2 vCPU（2 核）。

**MemoryMb** integer `可选` `示例值：4096`

实例 Memory 规格。单位：MiB。取值范围：512~131072。

**ModelAgentName** string `可选` `示例值：doubao-seed-1.6`

推理模型接入点。

**LarkAppId** string `可选` `示例值：cli_a909a8738678****`

飞书应用ID。

**LarkAppSecret** string `可选` `示例值：mm****ewyqecODxHRctptbjHRAae****`

飞书应用密钥。

**UseCodingPlan** boolean `可选` `示例值：false`

是否使用 CodingPlan。

* true：使用 CodingPlan。

* false：不使用 CodingPlan。

**SkillSpaceId** string `可选` `示例值：ss-yedd6rcsu8****`

技能空间 ID。

**EnableSecurity** boolean `可选` `示例值：true`

是否开启 AI 安全助手。

* true（默认）：开启 AI 安全助手。

* false：不开启 AI 安全助手。

**EnableSnapshot** boolean `可选` `示例值：true`

是否在实例过期前自动创建快照。

* true：创建。

* false（默认）：不创建。

**EnableMcp** boolean `可选` `示例值：false`

是否开启 AgentGateway MCP 能力。取值：

* true：开启。

* false（默认）：不开启。

**EnableE2B** boolean `可选` `示例值：false`

是否开启 E2B 能力。取值：

* true：开启。

* false（默认）：不开启。

**MaxInstance** integer `可选` `示例值：10`

工具最大实例数。

> **说明**

* > 未传时使用`tool/sessions`配额。

* > 传入时必须大于等于 1 且不超过该配额。

* > 传入后不能小于`idle_instance`。

**IdleInstance** integer `可选` `示例值：2`

工具预热实例数。

> **说明**

* > 未传时默认为 0。

* > 传入时必须大于等于 0，不超过`tool/sessions`配额，且不能超过生效`max_instance`。

* > `max_instance`未传时以`tool/sessions`配额作为生效`max_instance`。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

## 请求示例

```json
POST /?Action=CreateTool&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T083335Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "Name": "tool-test",
  "ToolType": "All-in-one",
  "AuthorizerConfiguration.CustomJwtAuthorizer.DiscoveryUrl": "https://example.com/.well-known/openid-configuration"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202611271633512431552272****",
    "Action": "CreateTool",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "ToolId": "t-3tigy72q3u3vj0x2****"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidApiKeyLocation.Malformed |The specified ApiKeyLocation is malformed. |指定的ApiKeyLocation格式错误。 |
|400 |InvalidDescription.Malformed |The specified Description is malformed. |指定的描述格式错误。 |
|400 |InvalidEnvKey.Malformed |The environment variable key must start with an underscore or a letter, contain only letters, digits, or underscores, and be at most 63 characters long. |指定的Env Key不合法。 |
|400 |InvalidImageFormat.Unsupported |The specified ImageUrl format is not supported. Nydus images must use Nydus v6. |指定的镜像格式不支持，Nydus 镜像必须为 Nydus v6。 |
|400 |InvalidKey.Malformed |The specified Key is malformed. |指定的Key不合法。 |
|400 |InvalidModelAgentName.Malformed |The specified ModelAgentName is malformed. |指定的ModelAgentName不合法。 |
|400 |InvalidName.Malformed |The specified Name is malformed. |指定的Name不合法。 |
|400 |InvalidParameter.DuplicateTagKey |The specified Tags contains duplicate Key. |指定的Tags包含重复的Key。 |
|400 |InvalidParameter.Envs |The specified Envs parameter is invalid. |指定的Envs参数无效。 |
|400 |InvalidParameter.ImageUrl |The specified parameter ImageUrl is invalid. |指定的ImageUrl无效。 |
|400 |InvalidParameter.LarkAppId |The lark app id is not supplied. |飞书应用ID不能为空。 |
|400 |InvalidParameter.LarkAppSecret |The lark app secret is not supplied. |飞书应用Secret不能为空。 |
|400 |InvalidParameter.ModelAgentName |The specified ModelAgentName is invalid. |指定的ModelAgentName无效。 |
|400 |InvalidParameter.NetworkConfiguration |The specified NetworkConfiguration is invalid. |指定的网络配置无效。 |
|400 |InvalidParameter.Port |The specified Port is invalid. |指定的Port无效。 |
|400 |InvalidParameter.ProjectWorkspaceMismatch |The specified ProjectName and WorkspaceId must be the same. |ProjectName 与 WorkspaceId 必须相同。 |
|400 |InvalidParameter.RoleName |The specified RoleName is invalid. |参数RoleName无效。 |
|400 |InvalidParameter.TlsConfiguration |The supplied parameter TlsConfiguration is invalid. |TLS配置信息无效。 |
|400 |InvalidParameter.TlsTopicValidation |The supplied TlsTopicId is invalid. |TLS topic前置校验未通过，具体原因见服务端日志。 |
|400 |InvalidParameter.ToolIdleInstance |IdleInstance must be a non\-negative integer. |工具预热实例数必须为非负整数。 |
|400 |InvalidParameter.ToolMaxInstance |MaxInstance must be a positive integer. |工具最大实例数必须为正整数。 |
|400 |InvalidParameter.ToolType |The specified ToolType is invalid. |指定的ToolType无效。 |
|400 |InvalidParameter.UnsupportedOperation |The specified operation is not supported for this runtime provider. |当前运行时提供方不支持该操作。 |
|400 |InvalidParameter.VpcConfiguration |The specified VPC configuration is invalid. |指定的VPC配置无效。 |
|400 |InvalidTagKey.Malformed |The specified TagKey is malformed. |指定的标签的键不合法。 |
|400 |InvalidWorkspaceId.Malformed |The specified WorkspaceId is malformed. |指定的WorkspaceId不合法。 |
|400 |LimitExceeded.MaximumSubnetIds |The number of specified SubnetIds exceeds the maximum limit. |指定的SubnetIds超过最大限制。 |
|400 |LimitExceeded.MinimumSubnetIds |The number of specified SubnetIds exceeds the minimum limit. |指定的SubnetIds超过最小限制。 |
|400 |MissingParameter.AccountId |The required parameter AccountId is not supplied. |参数账户ID不能为空。 |
|400 |MissingParameter.ApiKeyName |The required parameter ApiKeyName is not supplied. |参数ApiKeyName不能为空。 |
|400 |MissingParameter.AuthorizerConfiguration |The required parameter AuthorizerConfiguration is not supplied. |参数AuthorizerConfiguration不能为空。 |
|400 |MissingParameter.Command |The required parameter Command is not supplied. |参数Command不能为空。 |
|400 |MissingParameter.DiscoveryUrl |The required parameter DiscoveryUrl is not supplied. |参数DiscoveryUrl不能为空。 |
|400 |MissingParameter.EnableLog |The required parameter EnableLog is not supplied. |参数EnableLog不能为空。 |
|400 |MissingParameter.ImageUrl |The required parameter ImageUrl is not supplied. |参数ImageUrl不能为空。 |
|400 |MissingParameter.Key |The required parameter Key is not supplied. |参数Key不能为空。 |
|400 |MissingParameter.Name |The required parameter Name is not supplied. |名称不能为空。 |
|400 |MissingParameter.NetworkConfiguration |The required parameter NetworkConfiguration is not supplied. |参数NetworkConfiguration不能为空。 |
|400 |MissingParameter.NetworkType |The required parameter NetworkType is not supplied. |参数NetworkType不能为空。 |
|400 |MissingParameter.Port |The required parameter Port is not supplied. |参数Port不能为空。 |
|400 |MissingParameter.RoleName |The required parameter RoleName is not supplied. |参数RoleName不能为空。 |
|400 |MissingParameter.ToolType |The required parameter ToolType is not supplied. |参数ToolType不能为空。 |
|400 |MissingParameter.Value |The required parameter Value is not supplied. |参数Value不能为空。 |
|400 |MissingParameter.VpcId |The required parameter VpcId is not supplied. |参数VpcId不能为空。 |
|400 |OperationDenied.AssumeRoleFailed |Operation is denied because assume role failed. |操作拒绝，因为AssumeRole失败 。 |
|400 |OperationDenied.PrivateLinkServiceRoleNotAuthorized |Operation is denied because the PrivateLink service role has not been authorized. |PrivateLink服务角色未授权，请完成授权后重试。 |
|400 |QuotaExceeded.PersonalAssistant |You've reached the limit on the number of Personal Assistant Tool that you can create, please submit ticket or sign\-on to the Console to request an increase in [personal_assistant_tool] quota. |可创建个人助理工具配额不足，请提工单或前往控制台申请提高配额。 |
|400 |QuotaExceeded.Tool |You've reached the limit on the number of tool that you can create, please submit ticket or sign\-on to the Console to request an increase in [tool] quota. |可创建工具数量配额不足，请提工单或前往控制台申请提高配额。 |
|400 |QuotaExceeded.ToolAPIGResource |The APIG resource quota for creating tools has been exceeded. |创建工具所需的 APIG 资源配额不足。 |
|400 |QuotaExceeded.ToolSessions |The specified tool has reached its effective session capacity. Release unused sessions or increase MaxInstance. If MaxInstance has reached the [tool/sessions] quota, request a quota increase. |指定工具的有效会话数已达到 MaxInstance 上限。请释放不再使用的会话或提高 MaxInstance；如果 MaxInstance 已达到 tool/sessions 配额上限，请申请提升配额。 |
|400 |RoleNotExist |The specified role %s does not exist. |指定的角色不存在。 |
|409 |InvalidParameter.DuplicateName |The specified name already exists. |指定的名称已存在。 |
|412 |InternalError.GetServiceStatusFailed |Failed to get service status. |未能成功获取服务开通状态。 |
|429 |ErrTooManyRequests |Too many requests, please try again later. |请求次数过多，请稍后重试。 |
|500 |InternalError |An internal error has occurred. |内部错误。 |
|500 |InternalError.ImageConfigOperationFailed |Get image config failed. |获取镜像配置失败。 |
|500 |InternalError.TlsOperationFailed |Tls operation failed. |TLS操作失败。 |
|500 |InternalError.ToolInstanceQuotaUnavailable |Failed to obtain a valid tool session quota. |无法获取有效的工具会话配额。 |
