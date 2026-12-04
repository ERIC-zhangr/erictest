批量查询 E2B API Key 详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListE2BAPIKeys`

要执行的操作，取值：ListE2BAPIKeys。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 默认值：1。

* 起始值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1～100。

* 默认值：100。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Items** object[] `示例值：--`

E2B API Key 列表。

**AccountId** string `示例值：21076****`

账号 ID。

**ApiKey** string `示例值：e2b_****************2918`

鉴权 API Key 脱敏展示值。

**CreatedAt** string `示例值：Mon, 19 Oct 2026 08:32:22 GMT`

创建时间。

**Id** string `示例值：6ad5d59682cd46b66eb4a909`

API Key ID。

**Name** string `示例值：e2b_apikey_ef****`

API Key 名称。

**Total** integer `示例值：10`

E2B API Key 总数。

## 请求示例

```json
POST /?Action=ListE2BAPIKeys&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261127T092644Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261127/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "PageNumber": 1,
  "PageSize": 100
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20261127172650205082138****",
    "Action": "ListE2BAPIKeys",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Items": [],
    "Total": 10
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidParameter.UnsupportedOperation |The specified operation is not supported for this runtime provider. |当前运行时提供方不支持该操作。 |
|400 |MissingParameter.AccountId |The required parameter AccountId is not supplied. |参数账户ID不能为空。 |
