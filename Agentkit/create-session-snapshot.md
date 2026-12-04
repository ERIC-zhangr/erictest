手动创建会话快照。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateSessionSnapshot`

要执行的操作，取值：CreateSessionSnapshot。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SessionId** string 必选 `示例值：s-3tigy72q3u3vj0x2****`

会话 ID。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**RetentionCount** integer `可选` `示例值：1`

快照保留份数，取值范围 1～5，默认保留 1 份。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**SnapshotId** string `示例值：snaprecyf0****`

快照 ID。

**Status** string `示例值：Ready`

手动快照状态。取值：

Ready：已就绪。

> **说明**

> 仅在创建成功时返回并记录快照，因此状态只包含`Ready`，如果创建失败，接口会直接返回错误，不会生成快照记录。

## 请求示例

```json
POST /?Action=CreateSessionSnapshot&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261126T075635Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261126/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "SessionId": "s-3tigy72q3u3vj0x2****",
  "ToolId": "t-3tigy72q3u3vj0x2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20261126155641224198055****",
    "Action": "CreateSessionSnapshot",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "SnapshotId": "snaprecyf0****",
    "Status": "Ready"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidCreateSessionSnapshot.CapabilityNotEnabled |Sandbox pause and snapshot capability is not enabled for the specified function. |指定函数尚未开通沙箱暂停和快照能力，请联系平台开通后重试。 |
|400 |InvalidCreateSessionSnapshot.EFSUnsupported |Creating a session snapshot is not supported for sandboxes with EFS mounts. |挂载 EFS 的沙箱不支持创建会话快照。 |
|400 |InvalidResourceStatus |The status of the specified resource does not support this request. |当前资源的状态不支持此操作。 |
|400 |InvalidSession.Expired |The specified session has expired and cannot be snapshotted. Use an active session or restore from an existing snapshot. |指定的会话已过期，无法创建快照。请使用未过期的会话，或从已有快照恢复。 |
|400 |LimitExceeded.MaximumRetentionCount |The specified RetentionCount exceeds the maximum limit of 5. |指定的RetentionCount超过最大限制5。 |
|400 |MissingParameter.AccountId |The required parameter AccountId is not supplied. |参数账户ID不能为空。 |
|400 |MissingParameter.SessionId |The required parameter SessionId is not supplied. |session id不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
|400 |QuotaExceeded.SandboxSnapshots |The sandbox snapshot quota has been exceeded. Delete unused snapshots or request a quota increase. |沙箱快照数量已达到配额上限，请删除不再使用的快照或申请提升配额。 |
|403 |AccessDenied.Unauthorized |The specified action on the resource is denied. |指定的操作被拒绝。角色权限不足 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |指定资源不存在。 |
|404 |InvalidSession.SandboxNotFound |The sandbox corresponding to the specified session does not exist or is no longer available. |指定会话对应的沙箱不存在、已释放或当前不可见。 |
|500 |InternalError.CreateSnapshotFailed |Failed to create snapshot for the specified session. Please check whether the sandbox exists and the account has permission to create sandbox snapshots. |为指定会话创建快照失败。请检查沙箱是否存在，以及账号是否具备创建沙箱快照权限。 |
|500 |InternalError.DatabaseOperationFailed |Database operation failed. |数据库操作失败。 |
|500 |InternalError.InvalidSnapshotMetadata |The snapshot metadata is invalid. |快照元数据不完整。 |
