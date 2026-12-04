批量查询A2A智能体版本。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListA2aAgentVersions`

要执行的操作，取值：ListA2aAgentVersions。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：a-yeh6nxnpxcy63nqw****`

A2A智能体的ID。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

A2A智能体的总数。

**Items** object[] `示例值：--`

A2A智能体的版本。

**Version** string `示例值：1.0.0`

A2A智能体的版本。

**CreateTimeStamp** string `示例值：177219****`

A2A智能体的创建时间。

**UpdateTimeStamp** string `示例值：177224****`

A2A智能体的更新时间。

**Status** string `示例值：running`

A2A智能体的状态。

* running：注册成功。

* failed：注册失败。

**ErrorMessage** string `示例值：--`

错误信息。

## 请求示例

```json
POST /?Action=ListA2aAgentVersions&Version=2025-10-30 HTTP/1.1
Host: agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20260309T123231Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20260309/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "Id": "a-yeh6nxnpxcy63nqw****",
  "PageNumber": 1,
  "PageSize": 10
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20260309203227055237193215BE****",
    "Action": "ListA2aAgentVersions",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "TotalCount": 1,
    "Items": [
      {
        "Version": "1.0.0",
        "CreateTimeStamp": "177219****",
        "UpdateTimeStamp": "177224****",
        "Status": "running",
        "ErrorMessage": "-"
      }
    ]
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|404 |ResourceNotFound |The specified resource cannot be found. |找不到对应资源。 |
|500 |InternalError |The request has failed due to an unknown error. |内部错误。 |
