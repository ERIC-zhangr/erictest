查询会话快照详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSessionSnapshot`

要执行的操作，取值：GetSessionSnapshot。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SnapshotId** string 必选 `示例值：snap-3tigy72q3u3vj0x2****`

快照 ID。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Snapshot** object `示例值：--`

快照信息。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

创建时间。

**Reason** string `示例值：--`

错误信息。

**SessionId** string `示例值：s-3tigy72q3u3vj0x2****`

关联的会话 ID。

**SnapshotId** string `示例值：snap-3tigy72q3u3vj0x2****`

快照 ID。

**Status** string `示例值：Ready`

快照状态。取值：

* Pending：待处理。

* Running：处理中。

* Ready：已就绪。

* Failed：失败。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

所属工具 ID。

**UserSessionId** string `示例值：session-test`

用户会话信息。

## 请求示例

```json
POST /?Action=GetSessionSnapshot&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T090316Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "SnapshotId": "snap-3tigy72q3u3vj0x2****",
  "ToolId": "t-3tigy72q3u3vj0x2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026112717032717525504512****",
    "Action": "GetSessionSnapshot",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Snapshot": {}
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.SnapshotId |The required parameter SnapshotId is not supplied. |参数SnapshotId不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
