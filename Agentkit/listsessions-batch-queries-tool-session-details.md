通过自定义筛选条件批量查询工具的会话详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSessions`

要执行的操作，取值：ListSessions。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**CreateTimeBefore** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前创建的工具。（RFC3339格式）

**CreateTimeAfter** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点后创建的工具。（RFC3339格式）

**ExpireTimeBefore** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前更新的工具。（RFC3339格式）

**ExpireTimeAfter** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前更新的工具。（RFC3339格式）

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**Filters.N.Name** string[] `可选` `示例值：UserSessionId`

支持精确过滤的字段名。

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用`&`分隔，为“或”的关系。

* 取值：

   * Id：会话ID。

   * UserSessionId：会话信息。

   * Status：会话状态。

> **说明**

> 当`Filters.N.Name`和`Filters.N.NameContains`同时传入时，仅`Filters.N.Name`生效。

**Filters.N.NameContains** string[] `可选` `示例值：Status`

模糊过滤的字段名，取值：

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用`&`分隔，为“或”的关系。

* 取值：

   * Id：会话 ID。

   * UserSessionId：会话信息。

   * Status：会话状态。

> **说明**

> 当`Filters.N.Name`和`Filters.N.NameContains`同时传入时，仅`Filters.N.Name`生效。

**Filters.N.Values.N** string[] `可选` `示例值：Ready`

过滤字段的值。

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用`&`分隔。

当过滤字段为`Status`时，取值：

* Starting: 启动中。

* Ready: 运行中。

* Failed: 启动失败。

* Terminating: 终止中。

**NextToken** string `可选` `示例值：unique-token`

分页查询凭证，用于标记分页的位置，初次调用该接口时无需设置。下次查询时，取值为上一次API调用返回的`NextToken`参数值。

**MaxResults** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 最小值：1。

* 最大值：100。

* 默认值：100。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1～100。

* 默认值：100。

**Metadata.N.Key** string[] 必选 `示例值：env`

元数据的标签键，如 env、version 等自定义标识。

* 参数 \- N：表示标签 Key 的序号，取值范围：1～10。

* 单个Key的长度限制为 128 个字符。

* 多个字段名之间用`&`分隔，且不可重复。

**Metadata.N.Value** string[] `可选` `示例值：production`

元数据的标签值。

* 参数 \- N：表示标签值的序号，取值范围：1～10。

* 单个值的长度限制为 256 个字符，多个字段名之间用`&`分隔。

**Metadata.N.Type** string[] `可选` `示例值：system`

标签类型。

* 取值：

   * system：系统标签。

   * custom：用户标签。

* 参数 \- N：表示标签类型的序号，取值范围：1～10。

**Source** string `可选` `示例值：Agentkit`

查询来源。取值：

* Agentkit（默认）

* E2B

* Idle

> **说明**

* > source=Idle 时仅返回预热池中 assign_status=ready 的底层 Sandbox，不支持创建时间或过期时间过滤，filters 仅支持按`sandbox_id`精确过滤。

* > 返回项不对应本地会话，session_id、user_session_id、endpoint 等会话字段为空，底层 Sandbox ID 通过`e2b_sandbox_id`字段返回。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**NextToken** string `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

本次调用返回的查询凭证值，返回为空表示该页为末页。

**SessionInfos** object[] `示例值：--`

符合查询条件的实例信息。

**AssignStatus** string `示例值：assigned`

底层 Sandbox 分配状态，仅 E2B、Idle 查询来源透传 FaaS 返回值，可能为空。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

会话创建时间。

**E2BSandboxId** string `示例值：sb-3tigy72q3u3vj0x2****`

E2B Sandbox ID，对应底层 Sandbox ID。

**EfsMountConfigs** object[] `示例值：--`

会话实例 EFS 挂载配置。

**FilespaceId** string `示例值：filespace-3tigy72q3u3vj0x2****`

EFS Filespace ID。

**FilespaceName** string `示例值：agentkit-session-fs`

EFS Filespace 名称。

**LocalMountPath** string `示例值：/mnt/efs/`

沙箱内本地挂载路径。

**ReadOnly** boolean `示例值：false`

是否只读挂载。取值：

* true：只读挂载。

* false：读写挂载。

**Endpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com`

会话公网访问端点。

**ExpireAt** string `示例值：2006-01-02T15:04:05Z07:00`

会话过期时间。

**InternalEndpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com`

会话私网访问端点。

**Metadata** object[] `示例值：--`

元数据的信息。

**Key** string `示例值：evn`

元数据的 Key。

**Type** string `示例值：String`

元数据的类型。

**Value** string `示例值：production`

元数据的值。

**SessionId** string `示例值：s-3tigy72q3u3vj0x2****`

会话 ID。

**SessionMeta** object `示例值：--`

会话元数据。

**VncUrl** string `示例值：http://sd3s4ng567ui2e1ad****.apigateway-cn-beijing.volceapi.com/terminal?faasInstanceName=vefaas-bf5xfrv4-qa6b0ee7db-d3vh9b033fo44goh****-sandbox`

会话 VNC 访问链接。

**WebshellUrl** string `示例值：http://sd3s4ng567ui2e1ad****.apigateway-cn-beijing.volceapi.com/vnc/index.html?faasInstanceName=vefaas-bf5xfrv4-qa6b0ee7db-d3vh9b033fo44goh****-sandbox`

会话 Webshell 访问链接。

**Source** string `示例值：Agentkit`

会话来源。取值：

* Agentkit

* E2B

* Idle

**Status** string `示例值：Ready`

会话状态，取值：

* Starting: 启动中。

* Ready: 运行中。

* Failed: 启动失败。

* Terminating: 终止中。

**ToolType** string `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* VibeSkill：智能工坊自动创建的VibeSkill。

* Private: 自定义工具。

**TosMountPoints** object[] `示例值：--`

会话实例 TOS 挂载点信息。

**BucketName** string `示例值：bucket01`

TOS 存储桶名称。

**BucketPath** string `示例值：http://tos-cn-beijing.ivolces.com`

TOS 存储桶路径。

**LocalMountPath** string `示例值：/home/app`

本地挂载路径。

**UserSessionId** string `示例值：session-test`

用户会话信息。

**PageNumber** integer `示例值：1`

当前页码。

**PageSize** integer `示例值：10`

分页查询时设置的每页行数。

**TotalCount** integer `示例值：10`

总结果数量。

## 请求示例

```json
POST /?Action=ListSessions&Version=2025-10-30&Metadata.1.Type=system HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T080835Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "CreateTimeBefore": "2006-01-02T15:04:05Z07:00",
  "CreateTimeAfter": "2006-01-02T15:04:05Z07:00",
  "ExpireTimeBefore": "2006-01-02T15:04:05Z07:00",
  "ExpireTimeAfter": "2006-01-02T15:04:05Z07:00",
  "ToolId": "t-3tigy72q3u3vj0x2****",
  "NextToken": "unique-token",
  "MaxResults": 100,
  "PageNumber": 1,
  "PageSize": 10,
  "Source": "Agentkit"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202611271608531312422290****",
    "Action": "ListSessions",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "NextToken": "bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******",
    "SessionInfos": [],
    "PageNumber": 1,
    "PageSize": 10,
    "TotalCount": 10
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |LimitExceeded.MaximumFilters |The number of specified Filters exceeds the maximum limit. |指定的Filters超过最大限制。 |
|400 |MissingParameter.Key |The required parameter Key is not supplied. |参数Key不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
