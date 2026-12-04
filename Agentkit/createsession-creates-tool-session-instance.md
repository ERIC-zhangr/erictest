创建工具的会话实例。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateSession`

要执行的操作，取值：CreateSession。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具ID。

**Ttl** integer `可选` `示例值：1800`

会话实例存活时长，即工具在一次 “用户 \- 工具交互会话” 中，保持用户状态、操作上下文不丢失的有效时长。会话过期后，只需重新登录或重启操作即可。

* 单位：秒。

* 取值范围：60～86400。

* 默认值为：1800。

**UserSessionId** string `可选` `示例值：session01`

用户会话信息。

* 支持大小写英文字母、数字、中划线（\-）、下划线(_)。

* 长度限制为 0~200 个字符。

**TtlUnit** string `可选` `示例值：second`

会话实例存活时长的单位，取值：

* minute：分。

* second（默认）：秒。

**TosMountPoints.N.BucketName** string[] `可选` `示例值：bucket01`

TOS 存储桶名称。

**TosMountPoints.N.BucketPath** string[] `可选` `示例值：http://tos-cn-beijing.ivolces.com`

TOS 存储桶路径。

**TosMountPoints.N.LocalMountPath** string[] `可选` `示例值：/home/app`

本地挂载路径。

**Envs.N.Key** string[] 必选 `示例值：LOG_LEVEL`

环境变量的Key（键）。

* 只能包含字母、数字、下划线，且只能以下划线字母开头。

* 长度限制为 1 ~ 63 个字符。

**Envs.N.Value** string[] `可选` `示例值：info`

环境变量的值，长度限制为 8192 个字符。

**ImageInfo.Port** integer 必选 `示例值：8080`

镜像对外暴露的端口号（整数）。

**ImageInfo.Image** string 必选 `示例值：registry.example.com/my-app:v1.0.0`

镜像的完整 URL，包含镜像的版本号。

**ImageInfo.Command** string 必选 `示例值：python app.py`

启动时执行的命令。

**Metadata.N.Key** string[] 必选 `示例值：env`

元数据的标签键，如 env、version 等自定义标识。

* 参数 \- N：表示标签Key的序号，取值范围：1～10。

* 单个 Key 的长度限制为 128 个字符。

* 多个字段名之间用`&`分隔，且不可重复。

**Metadata.N.Value** string[] `可选` `示例值：production`

元数据的标签值。

* 参数 \- N：表示标签值的序号，取值范围：1～10。

* 单个值的长度限制为 256 个字符，多个字段名之间用`&`分隔。

**Metadata.N.Type** string[] `可选` `示例值：String`

元数据的标签类型，用于声明标签值（Value）的数据类型，如String、Int等。

* 参数 \- N：表示标签类型的序号，取值范围：1～10。

* 多个字段名之间用`&`分隔。

**EfsMountConfigs.N.FilespaceName** string[] `可选` `示例值：agentkit-session-fs`

EFS Filespace 名称。传入后启用 EFS 挂载。

**EfsMountConfigs.N.LocalMountPath** string[] `可选` `示例值：/mnt/efs/`

沙箱内本地挂载路径，不传时默认`/mnt/efs/`。

**EfsMountConfigs.N.ReadOnly** boolean[] `可选` `示例值：false`

是否只读挂载。取值：

* true：只读挂载。

* false（默认）：读写挂载。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Endpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com`

会话公网访问端点。

**InternalEndpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing-inner.volceapi.com`

会话私网访问端点。

**SessionId** string `示例值：s-3tigy72q3u3vj0x2****`

会话 ID。

**UserSessionId** string `示例值：session1`

会话信息。

## 请求示例

```json
POST /?Action=CreateSession&Version=2025-10-30&EfsMountConfigs.1.FilespaceName=agentkit-session-fs&EfsMountConfigs.1.LocalMountPath=/home/app&EfsMountConfigs.1.ReadOnly=true HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261125T094735Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261125/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "ToolId": "t-3tigy72q3u3vj0x2****",
  "Ttl": 1800,
  "UserSessionId": "session01",
  "TtlUnit": "second"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202611251748201470401****",
    "Action": "CreateSession",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Endpoint": "https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com",
    "InternalEndpoint": "https://sd391h67itqkq7brr****.apigateway-cn-beijing-inner.volceapi.com",
    "SessionId": "s-3tigy72q3u3vj0x2****",
    "UserSessionId": "session1"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |ErrCreateSessionFail |Session start fail, please check console log. |Session创建失败，请在控制台查看日志。 |
|400 |InvalidCreateSession.EFSFeatureGateNotEnabled |Creating a session with EFS mounts is not enabled for the current account. |当前账号尚未开通会话 EFS 挂载能力。 |
|400 |InvalidCreateSession.EFSUnsupported |Creating a session with EFS mounts is not supported when sandbox pause or snapshot capability is enabled. |开启沙箱暂停或快照能力时不支持创建挂载 EFS 的会话。 |
|400 |InvalidKey.Malformed |The specified Key is malformed. |指定的Key不合法。 |
|400 |InvalidParameter.DuplicateUserSessionId |The specified user_session_id already exists. |会话信息已存在。 |
|400 |InvalidParameter.Envs |The specified Envs parameter is invalid. |指定的Envs参数无效。 |
|400 |InvalidParameter.ImageInfo |The specified ImageInfo parameter is invalid, the image is not found in the pre\-cached image list. |指定的ImageInfo参数无效。镜像不在已预热的镜像列表中 |
|400 |InvalidParameter.SessionEFSMountConfig |The specified session EFS mount config is invalid. |会话 EFS 挂载配置无效。 |
|400 |InvalidParameter.SessionEFSMountZoneUnsupported |The EFS mount target zone is not supported by the tool private network. |EFS 挂载接入点可用区不在工具私网子网支持范围内。 |
|400 |InvalidParameter.SessionMetadata |The specified session metadata is invalid. |会话元数据无效。数量不能超过10组，Key 的 UTF\-8 编码长度为1~128字节且不可以重复，Value 的 UTF\-8 编码长度为1~63字节 |
|400 |InvalidParameter.Ttl |The specified parameter Ttl is invalid. |指定的 Ttl 参数无效。 |
|400 |InvalidParameter.TtlUnit |The specified parameter TtlUnit is malformed. Ttl unit must be minute or second | |
|400 |InvalidResourceStatus |The status of the specified resource does not support this request. |当前资源的状态不支持此操作。 |
|400 |InvalidUserSessionId.Malformed |The specified UserSessionId is malformed. |指定的UserSessionId不合法。 |
|400 |MissingParameter.Command |The required parameter Command is not supplied. |参数Command不能为空。 |
|400 |MissingParameter.Image |The required parameter Image is not supplied. |参数镜像不能为空。 |
|400 |MissingParameter.Key |The required parameter Key is not supplied. |参数Key不能为空。 |
|400 |MissingParameter.Port |The required parameter Port is not supplied. |参数Port不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
|400 |OperationDenied.AssumeRoleFailed |Operation is denied because assume role failed. |操作拒绝，因为AssumeRole失败 。 |
|400 |QuotaExceeded.SandboxConcurrency |The sandbox replica or concurrency limit has been exceeded. Wait for existing instances to be released or request a quota increase. |沙箱实例副本数或并发数已达到上限，请等待已有实例释放或申请提升配额。 |
|400 |QuotaExceeded.SandboxResources |The sandbox resource quota has been exceeded. Release unused sandboxes or request a quota increase. |沙箱 CPU 或内存资源配额不足，请释放不再使用的实例或申请提升配额。 |
|400 |QuotaExceeded.ToolSessions |The specified tool has reached its effective session capacity. Release unused sessions or increase MaxInstance. If MaxInstance has reached the [tool/sessions] quota, request a quota increase. |指定工具的有效会话数已达到 MaxInstance 上限。请释放不再使用的会话或提高 MaxInstance；如果 MaxInstance 已达到 tool/sessions 配额上限，请申请提升配额。 |
|400 |QuotaExceeded.ToolSessions |You've reached the limit on the session number of tool that you can create, please submit ticket or sign\-on to the Console to request an increase in [tool/sessions] quota. |工具配额超限，请到配额中心申请tool/sessions配额。 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |资源不存在。 |
|408 |RequestTimeout.CreatePrivateImageSession |The private\-image session did not become ready within the service timeout. Check the image startup logs and session status before retrying. |PrivateImage 会话未能在服务等待时限内就绪，请检查镜像启动日志和会话状态后再重试。 |
|408 |RequestTimeout.CreateSession |The sandbox did not become ready within the requested waiting time. Check the session status before retrying. |沙箱未能在请求等待时间内就绪，请先查询会话状态再决定是否重试。 |
|409 |Conflict.CreateSession |The session already exists, is being created, or conflicts with an existing request. |会话已存在、正在创建，或当前请求与已有会话参数冲突。 |
|429 |RateLimitExceeded.CreateSandbox |The CreateSandbox request rate limit has been exceeded. Reduce the request rate and retry with backoff. |CreateSandbox 创建请求触发限流，请降低请求频率并退避重试。 |
|500 |InternalError.CreateSandboxFailed |Failed to create the sandbox because of an internal service error. |由于内部服务异常，沙箱创建失败。 |
|500 |InternalError.DatabaseOperationFailed |Database operation failed. |数据库操作失败。 |
|500 |InternalError.EFSMountTargetUnavailable |EFS did not return an available mount target. |EFS 未返回可用挂载接入点。 |
|500 |InternalError.EFSOperationFailed |Failed to operate EFS. |操作 EFS 失败。 |
|500 |InternalError.EFSRoleNotConfigured |The EFS role name is not configured for the specified account. |指定账号未配置 EFS role name。 |
|500 |InternalError.EFSWorkspaceNotConfigured |The EFS workspace is not configured for the specified account. |指定账号未配置 EFS workspace。 |
|500 |InternalError.ToolInstanceQuotaUnavailable |Failed to obtain a valid tool session quota. |无法获取有效的工具会话配额。 |
|504 |InternalError.CreateSessionTimeout |The sandbox creation operation timed out. Check whether the session was created before retrying. |沙箱创建操作超时，请先确认会话是否已经创建成功，再决定是否重试。 |
