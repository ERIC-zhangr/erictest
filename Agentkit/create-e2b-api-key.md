创建 E2B API Key。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateE2BAPIKey`

要执行的操作，取值：CreateE2BAPIKey。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Name** string 必选 `示例值：e2b_apikey_ef****`

E2B API Key 名称。支持大小写英文字母、数字、中划线（\-）、下划线(_)，长度限制为 4~64 个字符。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**AccountId** string `示例值：21076****`

账号 ID。

**ApiKey** string `示例值：e2b_dbcd48****`

鉴权 API Key 明文，仅创建时返回一次。

**CreatedAt** string `示例值：Mon, 19 Oct 2026 08:32:22 GMT`

创建时间。

**Id** string `示例值：6ad5d59682cd46b66****`

API Key ID。

**Name** string `示例值：e2b_apikey_ef****`

API Key 名称。

## 请求示例

```json
POST /?Action=CreateE2BAPIKey&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261126T092910Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261126/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "Name": "e2b_apikey_ef****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20261126172914160167209****",
    "Action": "CreateE2BAPIKey",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "AccountId": "21076****",
    "ApiKey": "e2b_dbcd48****",
    "CreatedAt": "Mon, 19 Oct 2026 08:32:22 GMT",
    "Id": "6ad5d59682cd46b66****",
    "Name": "e2b_apikey_ef****"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidName.Malformed |The specified Name is malformed. |指定的Name不合法。 |
|400 |InvalidParameter.UnsupportedOperation |The specified operation is not supported for this runtime provider. |当前运行时提供方不支持该操作。 |
|400 |MissingParameter.AccountId |The required parameter AccountId is not supplied. |参数账户ID不能为空。 |
|400 |MissingParameter.Name |The required parameter Name is not supplied. |名称不能为空。 |
|409 |InvalidParameter.DuplicateName |The specified name already exists. |指定的名称已存在。 |
