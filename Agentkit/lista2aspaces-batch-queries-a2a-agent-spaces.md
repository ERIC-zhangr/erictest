批量查询A2A智能体空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListA2aSpaces`

要执行的操作，取值：ListA2aSpaces。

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

**ProjectName** string `可选` `示例值：default`

所属项目名称。

**TagFilters** object[] `可选` `示例值：--`

标签过滤器。

**Key** string 必选 `示例值：Key1`

A2A智能体标签的键。

**Values** string[] 必选 `示例值：-`

A2A智能体标签的值。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

符合条件的A2A智能体空间总个数。

**Items** object[] `示例值：--`

A2A智能体空间。

**Id** string `示例值：as-yeglyhjytc3srhse****`

A2A智能体空间的ID。

**Name** string `示例值：space`

A2A智能体空间的名称。

**IntentEnabled** boolean `示例值：false`

A2A智能体空间是否开启语义检索。开启后，可基于调用意图的自然语言，返回空间内匹配度最高的智能体。

* true ：开启。

* false：不开启。

**ProjectName** string `示例值：default`

A2A智能体空间所属项目的名称。

**Tags** object[] `示例值：--`

A2A智能体空间的标签。

**Key** string `示例值：Key1`

A2A智能体标签的键。

**Value** string `示例值：Value1`

A2A智能体标签的值。

**IsDefault** boolean `示例值：false`

是否设定为默认A2A智能体空间。注册A2A智能体时，如果不指定具体的A2A智能体空间，则默认注册至默认A2A智能体空间。

* true：设定为默认空间。

* false：不设定为默认空间。

## 请求示例

```json
POST /?Action=ListA2aSpaces&Version=2025-10-30 HTTP/1.1
Host: agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20260309T121141Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20260309/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "PageNumber": 1,
  "PageSize": 10,
  "ProjectName": "default",
  "TagFilters": [
    {
      "Key": "Key1",
      "Values": [
        "-"
      ]
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026030920115504608518910986****",
    "Action": "ListA2aSpaces",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "TotalCount": 1,
    "Items": [
      {
        "Id": "as-yeglyhjytc3srhse****",
        "Name": "space",
        "IntentEnabled": true,
        "ProjectName": "default",
        "Tags": [
          {
            "Key": "Key1",
            "Value": "Value1"
          }
        ],
        "IsDefault": true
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
