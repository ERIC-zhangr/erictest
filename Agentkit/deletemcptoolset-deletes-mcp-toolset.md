删除MCP工具集。

## 使用说明

如果某个MCP工具集已经不再被Agent、工作流或外部调用方使用，或者您准备以新的配置重新创建同类工具集，您可以删除工具集。

## 注意事项

**MCP工具集删除后无法恢复**，请谨慎操作。如果仍有Agent或调用方依赖该工具集，删除后将直接导致调用失败。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteMCPToolset`

要执行的操作，取值：DeleteMCPToolset。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**MCPToolsetId** string 必选 `示例值：mt-ye7f6gd7nktv3gi6c***`

MCP工具集ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**MCPToolsetId** string `示例值：mt-ye7f6gd7nktv3gi6c***`

MCP工具集ID。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteMCPToolset&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "MCPToolsetId":"mt-ye7d4hlbswq7oi5c****"
}

```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "DeleteMCPToolset",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "MCPToolsetId": "mt-ye7f6gd7nktv3gi6c***"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.MCPToolsetId |The required parameter MCPToolsetId is not supplied. |参数MCPToolsetId不能为空。 |
|404 |InvalidResource.NotFound |The specified resource does not exist. |指定资源不存在。 |
