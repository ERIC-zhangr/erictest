# ListFlows - 获取流程编排列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listflows
- 更新时间：2026-08-22 17:53:07

列出工作流

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListFlows)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListFlows)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
GET /2025-09-10/flows HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| flowName | string | 否 | 按工作流名称过滤 | my-flow |
| workspaceId | string | 否 | 工作空间 ID | ws-1234567890abcdef |
| workspaceIds | string | 否 | 工作空间 ID 列表 | ws-1234567890abcdef,ws-1234567890bcdefg |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListFlowsResult | 返回列表结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "pageNumber": 0,
    "pageSize": 0,
    "total": 0,
    "items": [
      {
        "flowId": "flow-1234567890abcdef",
        "flowArn": "acs:agentrun:cn-hangzhou:1760720386195983:workspaces/ws-xxx/flows/flow-xxx",
        "flowName": "my-flow",
        "description": "Customer service automation flow",
        "definition": "{}",
        "executionRoleArn": "acs:ram::1760720386195983:role/FlowExecutionRole",
        "environmentConfiguration": {
          "variables": [
            {
              "name": "MY_KEY",
              "value": "my-value",
              "description": "A configuration key"
            }
          ]
        },
        "externalStorageLocation": "oss://bucket/path",
        "resourceGroupId": "rg-acfmxsn4m4a4b4a",
        "tracingConfiguration": {
          "enabled": true
        },
        "loggingConfiguration": {
          "destinations": [
            {
              "slsLogDestination": {
                "project": "my-sls-project",
                "logStore": "my-logstore"
              }
            }
          ]
        },
        "workspaceId": "ws-1234567890abcdef",
        "createdAt": "2025-01-10T10:30:00Z",
        "lastUpdatedAt": "2025-01-10T11:45:00Z",
        "disablePublicNetworkAccess": true
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListFlows#workbench-doc-change-demo)。
