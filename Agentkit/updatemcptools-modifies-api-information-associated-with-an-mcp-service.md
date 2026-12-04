修改MCP服务关联的API信息。

## 使用说明

仅当MCP服务的访问方式为“HTTP转MCP”时，支持修改API信息。您可以调用[GetMCPService](https://www.volcengine.com/docs/86681/1913814)接口查询访问方式，即返回参数ProtocolType。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：UpdateMCPTools`

要执行的操作，取值：UpdateMCPTools。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**MCPServiceId** string 必选 `示例值：m-ye7f6gd7nktv3gi6c***`

MCP服务ID。

**MCPToolsetId** string 必选 `示例值：mt-ye7f6gd7nktv3gi6c\*\*\*`

MCP工具集ID。

**Tools** string 必选 `示例值：--`

添加Swagger格式的API信息。[如何上传正确的Swagger文件？](https://docs.volcengine.com/docs/86681/2227893)

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**MCPServiceId** string `示例值：m-ye7f4f7gu8q7oi5cu***`

MCP服务ID。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=UpdateMCPTools&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "MCPServiceId": "m-xasxa***",
    "Tools": ""
}

```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "UpdateMCPTools",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.MCPServiceId |The required parameter MCPServiceId is not supplied. |参数MCPServiceId不能为空。 |
|400 |MissingParameter.MCPToolsetId |The required parameter MCPToolsetId is not supplied. |参数MCPToolsetId不能为空。 |
|400 |MissingParameter.Tools |The required parameter Tools is not supplied. |参数Tools不能为空。 |
