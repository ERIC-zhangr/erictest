删除一个运行时。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteRuntime`

要执行的操作，取值：DeleteRuntime。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ClientToken** string `可选` `示例值：23fa21A8823nfasd7f****`

保证请求幂等性。由客户端自动生成一个参数值，确保不同请求间该参数值唯一，避免当调用API超时或服务器内部错误时，客户端多次重试导致重复性操作。

取值：仅支持ASCII字符，且不能超过64个字符。

**RuntimeId** string 必选 `示例值：r-ye7agye1a8cr38iu****`

运行时ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**RuntimeId** string `示例值：r-ye7agye1a8cr38iu****`

运行时ID。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteRuntime&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "RuntimeId": "r-ye6hflyl1c598vs****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "DeleteRuntime",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "RuntimeId": " r-3thhlu***"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.RuntimeId |The required parameter RuntimeId is not supplied. |参数RuntimeId不能为空。 |
