删除沙箱工具。删除工具的同时将自动回收关联Session，删除后，不可恢复，请谨慎操作。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteTool`

要执行的操作，取值：DeleteTool。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ClientToken** string `可选` `示例值：333456899ff****`

保证请求幂等性。由客户端自动生成一个参数值，确保不同请求间该参数值唯一，避免当调用API超时或服务器内部错误时，客户端多次重试导致重复性操作。取值：

仅支持ASCII字符，且不能超过64个字符。

**ToolId** string `可选` `示例值：t-3tigy72q3u3vj0x2****`

工具ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**ToolId** string `示例值：t-3tigy72q3u3vj0x2****`

工具ID。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteTool&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "ToolId": "t-ye6xzwchkwoaroxxxxxx"
}

```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "DeleteTool",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "ToolId": "t-ye7hr4n01soarome****"
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
