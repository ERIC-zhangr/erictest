# ListAgentRuntimeVersions - 获取智能体运行时版本

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listagentruntimeversions
- 更新时间：2026-08-22 18:01:52

获取智能体运行时版本

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimeVersions)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimeVersions)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
GET /2025-09-10/agents/runtimes/{agentRuntimeId}/versions HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| agentRuntimeId | string | 是 | 智能体运行时 ID | 12345678-1234-1234-1234-123456789abc |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListAgentRuntimeVersionsResult](../../数据结构/ListAgentRuntimeVersionsResult.md) | 返回列表结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "items": [
      {
        "agentRuntimeArn": "acs:agentrun:cn-hangzhou:1760720386195983:runtimes/7a1b6d39-9f8f-4ce2-b9c9-6db1b0b9e169",
        "agentRuntimeId": "ar-1234567890abcdef",
        "agentRuntimeName": "my-agent-runtime",
        "agentRuntimeVersion": "LATEST",
        "description": "Initial release with basic functionality",
        "lastUpdatedAt": "2025-01-10T10:30:00Z"
      }
    ],
    "pageNumber": 0,
    "pageSize": 0,
    "total": 0
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListAgentRuntimeVersions#workbench-doc-change-demo)。
