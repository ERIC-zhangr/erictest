查询一个会话资源详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSessionStore`

要执行的操作，取值：GetSessionStore。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SessionStoreId** string 必选 `示例值：ss-yefjbwgpa8c1kdto****`

会话资源ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**AssociatedAgents** object[] `示例值：--`

关联的智能体信息。

**Id** string `示例值：r-yefiu7g5q8c1kdto****`

运行时ID。

**Name** string `示例值：my_agent`

运行时名称。

**UpdateTime** string `示例值：2025-09-17T10:00:00+8:00`

关联时间。（RFC3339）

**CreateTime** string `示例值：2026-02-11T10:00:00+8:00`

会话资源创建时间。（RFC3339）

**DatabaseConfiguration** object `示例值：--`

数据库配置信息。

**AccountName** string `示例值：user_admin`

数据库账号名称。

**Database** string `示例值：mydb`

数据库名称。

**EndpointConfiguration** object `示例值：--`

数据库连接点配置信息。

**EndpointId** string `示例值：mysql-6284d149****-cluster`

连接点ID。

* RDS_MYSQL：EndpointId。

* RDS_PG：EndpointId。

**PrivateEndpoint** string `示例值：mysql33f0bf03*****.rds.ivolces.com:3306`

私网连接地址。

**PublicEndpoint** string `示例值：mysql-33f0bf03****-public.rds.volces.com:3306`

公网连接地址。

**InstanceId** string `示例值：mysql-33f0bf03****`

数据库实例ID。

* RDS_MYSQL：InstanceId，例如“mysql\-33f0bf03\*\*\*\*”。

* RDS_PG：InstanceId，例如“postgres\-8a4cf530\*\*\*\*”。

**Description** string `示例值：sample description`

会话资源描述。

**Managed** boolean `示例值：true`

是否由平台管理。

**Name** string `示例值：my_session_store`

会话资源名称。

**ProjectName** string `示例值：default`

所属项目名称。

**ProviderType** string `示例值：RDS_MYSQL`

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

**Trn** string `示例值：trn:appo:SessionStore:cn-beijing:123456:sessionstore/ss-yefjbwgpa8c1kdto****`

资源TRN。

**UpdateTime** string `示例值：2026-02-11T18:00:00+8:00`

会话资源更新时间。（RFC3339）

**VpcId** string `示例值：vpc-257gqcdfvx6n****`

私有网络ID。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=GetSessionStore&Version=2025-10-30 HTTP/1.1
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
    "Action": "GetSessionStore",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
  "SessionStoreId": "ss-yefjbwgpa8c1kdto****",
  "Name": "my_session_store",
  "Description": "sample description",
  "Trn": "trn:appo:SessionStore:cn-beijing:123456:sessionstore/ss-yefjbwgpa8c1kdto****",
  "DatabaseConfiguration": {
    "InstanceId": "mysql-33f0bf03****",
    "EndpointConfiguration": {
      "EndpointId": "mysql-6284d149****-cluster",
      "PublicEndpoint": "mysql-33f0bf03****-public.rds.volces.com:3306",
      "PrivateEndpoint": "mysql33f0bf03*****.rds.ivolces.com:3306"
    },
    "Database": "mydb",
    "AccountName": "user_admin"
  },
  "ProviderType": "RDS_MYSQL",
  "Status": "Ready",
  "CreateTime": "2026-02-11T10:00:00+8:00"
}
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.SessionStoreId |The required parameter SessionStoreId is not supplied. |参数SessionStoreId不能为空。 |
