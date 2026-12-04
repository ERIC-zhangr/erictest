创建A2A智能体空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateA2aSpace`

要执行的操作，取值：CreateA2aSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Name** string 必选 `示例值：space`

A2A智能体空间的名称。

**IntentEnabled** boolean `可选` `示例值：false`

A2A智能体空间是否开启语义检索，默认不开启。开启后，智能体调用A2A智能体空间时，可以解析调用意图，返回A2A智能体空间内匹配度最高的智能体。

* true：开启。

* false：不开启。

**Tags** object[] `可选` `示例值：--`

A2A智能体的标签。

**Key** string 必选 `示例值：Key1`

A2A智能体标签的键。

**Value** string 必选 `示例值：Value1`

A2A智能体标签的值。

**ProjectName** string `可选` `示例值：default`

所属项目名称。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Id** string `示例值：as-yeglyhjytc3srhse****`

A2A智能体空间的ID。

**Tags** object[] `示例值：--`

A2A智能体的标签。

**Key** string `示例值：Key1`

A2A智能体标签的键。

**Value** string `示例值：Value1`

A2A智能体标签的值。

## 请求示例

```json
POST /?Action=CreateA2aSpace&Version=2025-10-30 HTTP/1.1
Host: agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20260309T120634Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20260309/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "Name": "space",
  "IntentEnabled": true,
  "Tags": [
    {
      "Key": "Key1",
      "Value": "Value1"
    }
  ],
  "ProjectName": "default"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202603091945422371672520079C****",
    "Action": "CreateA2aSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Id": "as-yeglyhjytc3srhse****",
    "Tags": [
      {
        "Key": "Key1",
        "Value": "Value1"
      }
    ]
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidParameter |The specified parameter %s is invalid. |请求参数值不合法。请检查参数值的正确性后重试。 |
|403 |AccessDenied |You are not authorized to perform this action. |没有执行操作的权限。 |
|500 |InternalError |The request has failed due to an unknown error. |内部错误。 |
