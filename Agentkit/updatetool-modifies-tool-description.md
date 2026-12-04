更新沙箱工具的配置。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：UpdateTool`

要执行的操作，取值：UpdateTool。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**Description** string `可选` `示例值：tool01`

工具的描述，取值：长度限制为 1000 以内的 Unicode 字符。

**ApmplusEnable** boolean `可选` `示例值：true`

是否开启 APMPlus 和日志服务，以提供对 Runtime 的监控并写入日志。取值：

* true（默认）：开启。

* false：不开启。

**ToolType** string `可选` `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* PersonalAssistant：预置工具OpenClaw。

* VibeSkill：智能工坊自动创建的VibeSkill。

* Private: 自定义工具。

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

**Envs.N.Key** string[] 必选 `示例值：Envs.1.Key=k1`

工具环境变量的键。

* 参数 \- N：表示环境变量的序号，取值 1～30。

* 取值：只能包含字母、数字、下划线，且只能以下划线字母开头， 长度限制为 1 ~ 63 个字符。

**Envs.N.Value** string[] `可选` `示例值：Envs.1.Value=v1`

工具环境变量的值。

* 参数 \- N：表示环境变量的序号，取值 1～30。

**TosMountConfig.EnableTos** boolean `可选` `示例值：false`

是否启用TOS挂载。挂载后，工具实例对应目录产生的数据将存储至TOS服务。取值：

* true：开启。

* false：不开启。

**TosMountConfig.Credentials.AccessKeyId** string `可选` `示例值：GY2OGJiOTdl****`

输入平台的 Access Key ID。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.Credentials.SecretAccessKey** string `可选` `示例值：emRoTnpVNU5HU****`

安全访问密钥。

> **说明**

> 当`TosMountConfig.EnableTos`配置为`true`时必填。

**TosMountConfig.MountPoints.N.Endpoint** string[] `可选` `示例值：tmp/abc`

TOS 存储桶端点。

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

本地挂载路径。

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

> 选择`IAM_ROLE`时无需填写 AK/SK，由平台通过 IAM 角色扮演获取临时凭证。

**CpuMilli** integer `可选` `示例值：2000`

实例的 vCPU 规格，单位为毫核（milli CPU）。

> **说明**

> 1000 milli CPU = 1 vCPU（即 1 核）。例如取值为 2000 时，表示 2 vCPU（2 核）。

**MemoryMb** integer `可选` `示例值：4096`

实例 Memory 规格。单位：MiB。取值范围：512~131072。

**ModelAgentName** string `可选` `示例值：doubao-seed-1.6`

推理模型接入点。

**UseCodingPlan** boolean `可选` `示例值：false`

是否使用 CodingPlan。

* true：使用 CodingPlan。

* false：不使用 CodingPlan。

**LarkAppId** string `可选` `示例值：cli_a909a8738678****`

飞书应用 ID。

**LarkAppSecret** string `可选` `示例值：mm****ewyqecODxHRctptbjHRAae****`

飞书应用密钥。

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

* > 传入时必须大于等于 1 且不超过`tool/sessions`配额。

* > 传入后不能小于`idle_instance`。

**IdleInstance** integer `可选` `示例值：2`

工具预热实例数。

> **说明**

* > 未传时默认为 0。

* > 传入时必须大于等于 0，不超过`tool/sessions`配额，且不能超过生效`max_instance`。

* > `max_instance`未传时以tool/sessions配额作为生效`max_instance`。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

## 请求示例

```json
POST /?Action=UpdateTool&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T084432Z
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
    "RequestId": "202611271644410211460260****",
    "Action": "UpdateTool",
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
|400 |InvalidDescription.Malformed |The specified Description is malformed. |指定的描述格式错误。 |
|400 |InvalidImageFormat.Unsupported |The specified ImageUrl format is not supported. Nydus images must use Nydus v6. |指定的镜像格式不支持，Nydus 镜像必须为 Nydus v6。 |
|400 |InvalidKey.Malformed |The specified Key is malformed. |指定的Key不合法。 |
|400 |InvalidModelAgentName.Malformed |The specified ModelAgentName is malformed. |指定的ModelAgentName不合法。 |
|400 |InvalidParameter.ImageUrl |The specified parameter ImageUrl is invalid. |指定的ImageUrl无效。 |
|400 |InvalidParameter.Port |The specified Port is invalid. |指定Port无效。 |
|400 |InvalidParameter.RoleName |The specified RoleName is invalid. |参数RoleName无效。 |
|400 |InvalidParameter.ToolIdleInstance |IdleInstance must be a non\-negative integer. |工具预热实例数必须为非负整数。 |
|400 |InvalidParameter.ToolMaxInstance |MaxInstance must be a positive integer. |工具最大实例数必须为正整数。 |
|400 |InvalidParameter.ToolType |The specified ToolType is invalid. |指定ToolType无效。 |
|400 |InvalidParameter.UnsupportedOperation |The specified operation is not supported for this runtime provider. |当前运行时提供方不支持该操作。 |
|400 |InvalidResourceStatus |The status of the specified resource does not support this request. |当前资源的状态不支持此操作。 |
|400 |MissingParameter.ImageUrl |The required parameter ImageUrl is not supplied. |参数ImageUrl不能为空。 |
|400 |MissingParameter.Key |The required parameter Key is not supplied. |参数Key不能为空。 |
|400 |MissingParameter.RoleName |The required parameter RoleName is not supplied. |参数RoleName不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
|400 |OperationDenied.MCPUpdateRequiresKeyAuth |Updating EnableMcp is only supported for tools that use KeyAuth. |只有使用 KeyAuth 鉴权的工具才能更新 MCP 开关。 |
|400 |QuotaExceeded.ToolSessions |The specified tool has reached its effective session capacity. Release unused sessions or increase MaxInstance. If MaxInstance has reached the [tool/sessions] quota, request a quota increase. |指定工具的有效会话数已达到 MaxInstance 上限。请释放不再使用的会话或提高 MaxInstance；如果 MaxInstance 已达到 tool/sessions 配额上限，请申请提升配额。 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |指定资源不存在。 |
|429 |ErrTooManyRequests |Too many requests, please try again later. |请求次数过多，请稍后重试。 |
|500 |InternalError.ImageConfigOperationFailed |Get image config failed. |获取镜像配置失败。 |
|500 |InternalError.ToolInstanceQuotaUnavailable |Failed to obtain a valid tool session quota. |无法获取有效的工具会话配额。 |
