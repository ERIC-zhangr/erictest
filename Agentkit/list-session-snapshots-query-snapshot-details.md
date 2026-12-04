批量查询会话快照详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSessionSnapshots`

要执行的操作，取值：ListSessionSnapshots。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**SessionId** string `可选` `示例值：s-3tigy72q3u3vj0x2****`

会话 ID，用于筛选特定会话的快照。

**CreateTimeBefore** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前创建的快照。（RFC3339格式）

**CreateTimeAfter** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点后创建的快照。（RFC3339格式）

**NextToken** string `可选` `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

分页查询凭证。用于标记分页的位置，初次调用该接口时无需设置。下次查询时，取值为上一次 API 调用返回的`NextToken`参数值。

**MaxResults** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：100。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：100`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：100。

**UserSessionId** string `可选` `示例值：session-test`

用户会话信息，用于筛选特定用户会话的快照。

**SnapshotType** string `可选` `示例值：USER`

快照类型。取值：

* PAUSE：自动快照。

* USER：手动快照。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**NextToken** string `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

分页查询凭证，用于标记分页的位置。

**Snapshots** object[] `示例值：--`

快照列表。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

创建时间。

**Reason** string `示例值：--`

失败原因。

**SessionId** string `示例值：s-3tigy72q3u3vj0x2****`

关联的会话ID。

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

**PageNumber** integer `示例值：1`

当前页码。

**PageSize** integer `示例值：100`

分页查询时设置的每页行数。

**TotalCount** integer `示例值：1`

符合条件的快照总个数。

## 请求示例

```json
POST /?Action=ListSessionSnapshots&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T085415Z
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
    "RequestId": "20261127165425037114189****",
    "Action": "ListSessionSnapshots",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "NextToken": "bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******",
    "Snapshots": [],
    "PageNumber": 1,
    "PageSize": 100,
    "TotalCount": 1
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidParameter.SnapshotType |The specified SnapshotType is invalid. Valid values are PAUSE and USER. |指定的SnapshotType无效，仅支持PAUSE或USER。 |
|400 |MissingParameter.AccountId |The required parameter AccountId is not supplied. |参数账户ID不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |指定资源不存在。 |
