查询A2A智能体列表。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListA2aAgents`

要执行的操作，取值：ListA2aAgents。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**Filter** object `可选` `示例值：--`

智能体过滤器。

**Id** string `可选` `示例值：a-yeh4hhuscg30lppp****`

A2A智能体的ID。

**Name** string `可选` `示例值：Agent`

A2A智能体名称。

**Version** string `可选` `示例值：1.0.0`

A2A智能体的版本。

**Skill** string `可选` `示例值：chat`

A2A智能体的技能。

**Source** string[] `可选` `示例值：["Runtime"]`

A2A智能体的注册来源。

* Runtime：通过智能体运行时的地址，将智能体运行时中的A2A智能体注册至A2A智能体空间。

* Standard：通过导入注册A2A智能体的JSON文件或者AgentCard地址，将A2A智能体注册至A2A智能体空间。

**SpaceId** string 必选 `示例值：as-yeglyhjytc3srhse****`

A2A智能体空间的ID。

**ProjectName** string `可选` `示例值：default`

A2A智能体所属项目名称。

**TagFilters** object[] `可选` `示例值：--`

标签过滤器。

**Key** string 必选 `示例值：key1`

标签的键。

**Values** string[] 必选 `示例值：value1`

标签的值。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

符合条件的A2A智能体的总个数

**Items** object[] `示例值：--`

智能体详情。

**Id** string `示例值：a-yeh6nxnpxcy63nqw****`

A2A智能体的ID。

**Name** string `示例值：agent`

A2A智能体的名称。

**Source** string `示例值：Runtime`

A2A智能体的注册来源。

* Runtime：通过智能体运行时的地址，将智能体运行时中的A2A智能体注册至A2A智能体空间。

* Standard：通过导入注册A2A智能体的JSON文件或者AgentCard地址，将A2A智能体注册至A2A智能体空间。

**DefaultVersion** string `示例值：1.0.0`

A2A智能体的默认版本的版本号。

**Host** string `示例值：https://sd6khs4kjd57adbvg****.apigateway-cn-beijing.volceapi.com`

A2A智能体的域名。

**Capabilities** string[] `示例值：["Streaming"]`

A2A智能体的能力。

**Skills** string[] `示例值：["model"]`

A2A智能体的技能。

**CreateTimeStamp** string `示例值：177219****`

A2A智能体的创建时间。

**UpdateTimeStamp** string `示例值：177224****`

A2A智能体的更新时间。

**Status** string `示例值：running`

A2A智能体的状态。

* running：注册成功。

* failed：注册失败。

**Reason** string `示例值：--`

错误信息。

## 请求示例

```json
POST /?Action=ListA2aAgents&Version=2025-10-30 HTTP/1.1
Host: agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20260309T121910Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20260309/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "PageNumber": 1,
  "PageSize": 10,
  "Filter": {
    "Id": "a-yeh4hhuscg30lppp****",
    "Name": "Agent",
    "Version": "1.0.0",
    "Skill": "chat",
    "Source": [
      "["Runtime"]"
    ]
  },
  "SpaceId": "as-yeglyhjytc3srhse****",
  "ProjectName": "default",
  "TagFilters": [
    {
      "Key": "key1",
      "Values": [
        "value1"
      ]
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20260309201925086076184153ED6E18",
    "Action": "ListA2aAgents",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "TotalCount": 1,
    "Items": [
      {
        "Id": "a-yeh6nxnpxcy63nqw****",
        "Name": "agent",
        "Source": "Runtime",
        "DefaultVersion": "1.0.0",
        "Host": "https://sd6khs4kjd57adbvg****.apigateway-cn-beijing.volceapi.com",
        "Capabilities": [
          ["Streaming"]
        ],
        "Skills": [
          ["model"]
        ],
        "CreateTimeStamp": "177219****",
        "UpdateTimeStamp": "177224****",
        "Status": "running",
        "Reason": "--"
      }
    ]
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|403 |AccessDenied |You are not authorized to perform this action. |没有执行操作的权限。 |
|500 |InternalError |The request has failed due to an unknown error. |内部错误。 |
