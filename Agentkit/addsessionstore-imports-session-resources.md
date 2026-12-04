导入会话资源。操作说明和注意事项请参见[导入会话资源](https://www.volcengine.com/docs/86681/2221520)。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：AddSessionStore`

要执行的操作，取值：AddSessionStore。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**DatabaseConfiguration.AccountName** string 必选 `示例值：user_admin`

数据库账号名称。

**DatabaseConfiguration.Database** string 必选 `示例值：mydb`

数据库名称。

**DatabaseConfiguration.EndpointConfiguration.EndpointId** string 必选 `示例值：ep-15d73b055d662534****`

连接点ID。

* RDS_MYSQL：EndpointId。

* RDS_PG：EndpointId。

**DatabaseConfiguration.InstanceId** string 必选 `示例值：cp-sound-flash-37ae****`

数据库实例ID。

* RDS_MYSQL：InstanceId，例如“mysql\-33f0bf03\*\*\*\*”。

* RDS_PG：InstanceId，例如“postgres\-8a4cf530\*\*\*\*”。

**Description** string `可选` `示例值：my session store`

会话资源描述。

* 长度限制为0~200以内的Unicode字符。

**Name** string `可选` `示例值：my_session_store`

会话资源名称。

* 由字母、数字、“\-”和“_”组成。

* 长度为2～48个字符串。

**ProjectName** string `可选` `示例值：default`

所属项目名称。

**ProviderType** string `可选` `示例值：RDS_PG`

底层存储类型。取值：

* RDS_MYSQL: 关系型MySQL，即云数据库MySQL。

* RDS_PG: 关系型PostgreSQL，即云数据库PostgreSQL。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Description** string `示例值：sample description`

会话资源描述。

**Name** string `示例值：my_session_store`

会话资源名称。

**ProviderType** string `示例值：RDS_PG`

底层存储类型。

* RDS_MYSQL: 关系型MySQL，即云数据库MySQL。

* RDS_PG: 关系型PostgreSQL，即云数据库PostgreSQL。

**SessionStoreId** string `示例值：ss-yefjbwgpa8c1kdto****`

会话资源ID。

**Status** string `示例值：Ready`

会话库状态，包括：

* Creating：创建中。

* CreateFailed：创建失败。

* Ready：可用。

* Deleting：删除中。

* DeleteFailed：删除失败。

* Deleted：资源失效。

* Error：错误。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=AddSessionStore&Version=2025-10-30 HTTP/1.1
Content-Type: application/json; charset=UTF-8
{
  "Name": "my_agent_session",
  "Description": "sample description",
  "ProviderType": "RDS_PG",
  "DatabaseConfiguration": {
    "InstanceId": "pg-***",
    "EndpointConfiguration": {
      "EndpointId": "ep-***"
    },
    "Database": "mydb",
    "AccountName": "admin"
  }
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20251125162502098132110105524B2F",
    "Action": "AddSessionStore",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "SessionStoreId": "ss-123",
    "ProviderType": "RDS_PG",
    "Status": "Ready"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidDescription.Malformed |The specified Description is malformed. |指定的描述格式错误。 |
|400 |InvalidName.Malformed |The specified Name is malformed. |指定的Name不合法。 |
|400 |InvalidProjectName.Malformed |The specified ProjectName is malformed. |指定的ProjectName不合法。 |
|400 |MissingParameter.AccountName |The required parameter AccountName is not supplied. |参数AccountName不能为空。 |
|400 |MissingParameter.Database |The required parameter Database is not supplied. |参数Database不能为空。 |
|400 |MissingParameter.DatabaseConfiguration |The required parameter DatabaseConfiguration is not supplied. |参数DatabaseConfiguration不能为空。 |
|400 |MissingParameter.EndpointId |The required parameter EndpointId is not supplied. |参数EndpointId不能为空。 |
|400 |MissingParameter.InstanceId |The required parameter InstanceId is not supplied. |instance_id 不能为空。 |
