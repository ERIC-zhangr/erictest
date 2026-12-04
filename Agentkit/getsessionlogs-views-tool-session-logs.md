查看工具会话日志。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSessionLogs`

要执行的操作，取值：GetSessionLogs。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Limit** integer `可选` `示例值：1000`

日志行数限制。

* 参数 \- N：表示返回最新N行日志。

* 不传入则返回所有日志。

**SessionId** string 必选 `示例值：s-3tigy72q3u3vj0x2****`

会话ID。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Logs** string `示例值：2025-11-23T17:11:12.902769436+08:00 [FaaS System] starting user function at port 8080\n2025-11-23T17:11:12.902934949+08:00 [FaaS System] run user command: ulimit -n ${BYTEFAAS_FUNC_ULIMIT:-2048} && /opt/gem/run.sh`

实例日志。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=GetSessionLogs&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "ToolId": "t-3tigy72q3u3vj0x2****",
    "SessionId": "s-3tigy72q3u3vj0x2****",
    "Limit": 1000
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202511231712426C9C75D44DC92BEC157C",
    "Action": "GetSessionLogs",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Logs": "2025-11-23T17:11:12.902769436+08:00 [FaaS System] starting user function at port 8080\n2025-11-23T17:11:12.902934949+08:00 [FaaS System] run user command: ulimit -n ${BYTEFAAS_FUNC_ULIMIT:-2048} && /opt/gem/run.sh"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.SessionId |The required parameter SessionId is not supplied. |参数SessionId不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |参数ToolId不能为空。 |
