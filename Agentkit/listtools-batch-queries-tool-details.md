通过自定义筛选条件批量查询工具详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListTools`

要执行的操作，取值：ListTools。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**CreateTimeBefore** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前创建的工具。（RFC3339格式）

**CreateTimeAfter** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点后创建的工具。（RFC3339格式）

**UpdateTimeBefore** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前更新的工具。（RFC3339格式）

**UpdateTimeAfter** string `可选` `示例值：2006-01-02T15:04:05Z07:00`

筛选该时间点前更新的工具。（RFC3339格式）

**Filters.N.Name** string[] `可选` `示例值：name`

精确过滤的字段名，取值：

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用&分隔，为“或”的关系。

* 取值：

   * Id：工具ID。

   * Name：工具名称。

   * Description：工具描述。

   * Status：工具状态。

> **说明**

> 当`Filters.N.Name`和`Filters.N.NameContains`同时传入时，仅`Filters.N.Name`生效。

**Filters.N.NameContains** string[] `可选` `示例值：name`

模糊过滤的字段名，取值：

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用&分隔，为“或”的关系。

* 取值：

   * Id：工具ID。

   * Name：工具名称。

   * Description：工具描述。

   * Status：工具状态。

> **说明**

> 当`Filters.N.Name`和`Filters.N.NameContains`同时传入时，仅`Filters.N.Name`生效。

**Filters.N.Values.N** string[] `可选` `示例值：Ready`

过滤字段的值。

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用`&`分隔。

当过滤字段为`Status`时，取值：

* Creating：创建中。

* Error：错误。

* Ready：运行中。

* Deleting：删除中。

* Updating：更新中。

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

**TagFilters.N.Key** string[] `可选` `示例值：TagFilters.1.Key=k1`

为资源添加标签键。

* 参数 \- N：表示标签键的序号。

* 取值范围：1～10，多个标签键之间用`&`分隔。

* 不允许重复。

**TagFilters.N.Values.N** string[] `可选` `示例值：TagFilters.1.Values.1=v1`

为资源添加标签键。

* 第一个N：表示标签键的序号，取值范围：1～10。

* 第二个N：表示标签值的序号，同一标签键最多支持同时查询 3 个标签值。取值范围：1～3。

* 多个标签值之间用`&`分隔。

> **说明**

* > 如果传入该参数，则必须先传入`TagFilters.N.Key`。

* > 不传则表示查询同一标签键下的所有标签值。

* > 传入空字符串时，表示查询标签值为空的标签。

**ProjectName** string `可选` `示例值：default`

项目名称。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**NextToken** string `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

本次调用返回的查询凭证值，返回为空表示该页为末页。

**Tools** object[] `示例值：--`

符合条件的工具信息。

**ApmplusEnable** boolean `示例值：true`

是否开启 APMPlus 和日志服务，以提供对 Runtime 的监控并写入日志。取值：

* true：开启。

* false：不开启。

**AuthorizerConfiguration** object `示例值：--`

访问工具身份认证信息。

**CustomJwtAuthorizer** object `示例值：--`

Inbound 认证信息，CustomJWTAuthorizer 方式。

**AccessToken** string `示例值：--`

OAuth 模式下的访问令牌。

**AllowedClients** string[] `示例值：["client1"]`

允许访问的客户端列表。

**DiscoveryUrl** string `示例值：https://example.com/.well-known/openid-configuration`

认证服务地址。

**KeyAuth** object `示例值：--`

API Key 认证配置。

**ApiKey** string `示例值：22243eefff**`

API Key 的值。

**ApiKeyLocation** string `示例值：header`

API Key 传递的位置。取值为`header`或`query`，默认`header`。

**ApiKeyName** string `示例值：test-key`

API Key 名称。

**ApiKeys** object[] `示例值：--`

Runtime 共用的 API Key 列表，包含该 Runtime 当前生效的全部 API Key 信息，最多 5 把。返回结果不包含 API Key 明文，仅用于查看 Key 的基础信息和配置状态；所有 Key 共用 ApiKeyLocation。

**Key** string `示例值：e7f888d4c6****`

API Key 值。

**Name** string `示例值：apikey_****`

API Key 名称，长度为 4～64 的字符串，由字母、数字、“\-”和“_”组成。

**Command** string `示例值：bash /root/sandbox/scripts/run.sh`

工具启动命令。

> **说明**

> 当工具类型为自定义工具时有返回值。

**CpuMilli** integer `示例值：2000`

实例的 vCPU 规格，单位为毫核（milli CPU）。

> **说明**

> 1000 milli CPU = 1 vCPU（即 1 核）。例如取值为 2000 时，表示 2 vCPU（2 核）。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

创建时间。

**Description** string `示例值：this is a tool`

工具的描述。长度限制为 200 以内的 Unicode 字符。

**DiskMB** integer `示例值：10240`

实例磁盘大小，单位 MB。默认 10240 MB（10 GB）。

> **说明**

> `PersonalAssistant`类型不返回。

**E2BTemplateId** string `示例值：e7f8****`

E2B Template ID。

**EnableE2B** boolean `示例值：false`

是否开启 E2B 能力。取值：

* true：开启。

* false：不开启。

**EnableMcp** boolean `示例值：false`

是否开启 AgentGateway MCP 能力。取值：

* true：开启。

* false：不开启。

**EnableSnapshot** boolean `示例值：true`

是否在实例过期前自动创建快照。取值：

* true：创建。

* false：不创建。

**Envs** object[] `示例值：--`

环境变量。

**Key** string `示例值：k1`

环境变量的 key，只能包含字母、数字、下划线，且只能以下划线字母开头， 长度限制为 1 ~ 63 个字符。

**Value** string `示例值：v1`

环境变量的值。

**IdleInstance** integer `示例值：2`

工具预热实例数。0 表示未开启预热池。

**ImageUrl** string `示例值：test-cn-beijing.cr.volcs.com/test/my-agent:latest`

工具镜像地址。

**MemoryMb** integer `示例值：4096`

实例 Memory 规格,单位 MiB。

**ModelAgentName** string `示例值：doubao-seed-1.6`

推理模型接入点。

**Name** string `示例值：tool-test`

工具的名称。支持大小写英文字母、数字、中划线（\-）、下划线(_)，长度限制为 4~64 个字符。

**NetworkConfigurations** object[] `示例值：--`

运行时的访问信息，包括公网和 VPC。

**Endpoint** string `示例值：https://sd3p0u******.apigateway-cn-beijing.volceapi.com`

运行时访问域名。

**EndpointType** string `示例值：Formal`

运行时访问域名所属版本类型。取值：

* Latest：最新版本域名，用于访问当前最新发布的运行时版本。

* Formal：正式版本域名，用于访问当前正式生效的运行时版本。

**NetworkType** string `示例值：public`

运行时访问域名的类型，取值：

* public：公网访问。

* private：私网访问。

**VpcConfiguration** object `示例值：--`

VPC 私网配置。

**EnableSharedInternetAccess** boolean `示例值：false`

公网出口配置。取值：

* ture：开启，表示工具使用平台提供的公网出口访问公网。

* false：未开启，表示工具使用私有网络中已配置的公网NAT网关出口访问公网。

> **说明**

> 仅当网络配置为私网访问时有返回。

**SecurityGroupIds** string[] `示例值：["sg-w08tvkc3e****"]`

安全组 ID 列表。

**SubnetIds** string[] `示例值：["subnet-1234567890"]`

子网 ID 列表。

**VpcId** string `示例值：vpc-257gqcdfvx6n****`

VPC 的 ID。

**Port** integer `示例值：8000`

工具监听端口。

**ProjectName** string `示例值：default`

工具所属项目名称。

**RoleName** string `示例值：MyTestRole`

工具绑定的 IAM角 色名称。

**Status** string `示例值：Ready`

工具状态，取值：

* Creating：创建中。

* Error：错误。

* Ready：运行中。

* Deleting：删除中。

* Updating：更新中。

**Tags** object[] `示例值：--`

工具标签。

**Key** string `示例值：k1`

标签键。

**Type** string `示例值：system`

标签类型。

* system：系统标签。

* custom：用户标签。

**Value** string `示例值：v1`

标签值。

**TlsConfiguration** object `示例值：--`

日志服务（TLS）相关配置。

**EnableLog** boolean `示例值：true`

是否启用日志功能。取值：

* true：开启，函数的 stdout / stderr 日志将被采集至日志服务的指定日志项目和日志主题中。

* false：关闭，不采集日志。

**TlsProjectId** string `示例值：48f49d74-cd50-4591-a3d0-****`

TLS 日志项目 ID。

**TlsTopicId** string `示例值：0cd4e4c4-5436-4b05-b39e-****`

TLS 日志主题 ID。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

**ToolType** string `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* VibeSkill：智能工坊自动创建的VibeSkill。

* Private: 自定义工具。

* CodeEnv：预置工具Code Sandbox。

**UpdatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

更新时间。

**PageNumber** integer `示例值：1`

当前页码。

**PageSize** integer `示例值：10`

分页查询时设置的每页行数。

**TotalCount** integer `示例值：10`

符合条件的工具总个数。

## 请求示例

```json
POST /?Action=ListTools&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T074821Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "CreateTimeBefore": "2006-01-02T15:04:05Z07:00",
  "CreateTimeAfter": "2006-01-02T15:04:05Z07:00",
  "UpdateTimeBefore": "2006-01-02T15:04:05Z07:00",
  "UpdateTimeAfter": "2006-01-02T15:04:05Z07:00",
  "NextToken": "unique-token",
  "MaxResults": 10,
  "PageNumber": 1,
  "PageSize": 100,
  "ProjectName": "default"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026112715483208718600****",
    "Action": "ListTools",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "NextToken": "bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******",
    "Tools": [],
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
|400 |InvalidWorkspaceId.Malformed |The specified WorkspaceId is malformed. |指定的WorkspaceId不合法。 |
|400 |LimitExceeded.MaximumFilters |The number of specified Filters exceeds the maximum limit. |指定的Filters超过最大限制。 |
