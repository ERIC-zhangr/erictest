更新A2A智能体空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：UpdateA2aSpace`

要执行的操作，取值：UpdateA2aSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：as-yeglyhjytc3srhs****`

A2A智能体空间的ID。

**Name** string `可选` `示例值：space`

A2A智能体空间的名称。

**IntentEnabled** boolean `可选` `示例值：false`

A2A智能体是否开启语义检索。开启后，智能体调用A2A智能体空间时，可以解析调用意图，返回A2A智能体空间内匹配度最高的智能体。

* true：开启。

* false：不开启。

**Tags** object[] `可选` `示例值：--`

A2A智能体的标签。

**Key** string 必选 `示例值：Key1`

A2A智能体的键。

**Value** string 必选 `示例值：Value1`

A2A智能体的值。

## 返回参数

本接口无特有的返回参数。更多信息请见[返回结构](https://www.volcengine.com/docs/6369/80336)。

## 请求示例

```json
POST /?Action=UpdateA2aSpace&Version=2025-10-30 HTTP/1.1
Host: agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20260309T120808Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20260309/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "Id": "as-yeglyhjytc3srhs****",
  "Name": "space",
  "IntentEnabled": true,
  "Tags": [
    {
      "Key": "Key1",
      "Value": "Value1"
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202603092008161662111252542C****",
    "Action": "UpdateA2aSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {}
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|403 |AccessDenied |You are not authorized to perform this action. |没有执行操作的权限。 |
|404 |ResourceNotFound |The specified resource cannot be found. |找不到对应资源。 |
|500 |InternalError |The request has failed due to an unknown error. |内部错误。 |
