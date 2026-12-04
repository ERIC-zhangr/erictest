删除会话资源。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteSessionStore`

要执行的操作，取值：DeleteSessionStore。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SessionStoreId** string 必选 `示例值：ss-yefjbwgpa8c1kdto****`

会话资源ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**ProviderType** string `示例值：RDS_PG`

底层存储类型。

* RDS_MYSQL: 关系型MySQL，即云数据库MySQL。

* RDS_PG: 关系型PostgreSQL，即云数据库PostgreSQL。

**SessionStoreId** string `示例值：ss-yefjbwgpa8c1kdto****`

会话资源ID。

**Status** string `示例值：Ready`

会话库状态，取值：

* Creating：创建中。

* CreateFailed：创建失败。

* Ready：可用。

* Deleting：删除中。

* DeleteFailed：删除失败。

* Deleted：资源失效。

* Error：错误。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteSessionStore&Version=2025-10-30 HTTP/1.1
Content-Type: application/json; charset=UTF-8
{
  "SessionStoreId": "ss-yefjbwgpa8c1kdto****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20251125162502098132110105524B2F",
    "Action": "DeleteSessionStore",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
  "SessionStoreId": "ss-yefjbwgpa8c1kdto****",
  "ProviderType": "RDS_PG"
}
}

```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.SessionStoreId |The required parameter SessionStoreId is not supplied. |参数SessionStoreId不能为空。 |
