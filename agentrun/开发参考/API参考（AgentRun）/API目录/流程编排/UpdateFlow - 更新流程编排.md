# UpdateFlow - 更新流程编排

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateflow
- 更新时间：2026-08-22 17:55:03

更新工作流。

## 接口说明

更新指定工作流的配置信息，包括定义、执行模式、环境变量等。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateFlow)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateFlow)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
PUT /2025-09-10/flows/{flowName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| flowName | string | 是 | 工作流 ID | flow-1234567890abcdef |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | [UpdateFlowInput](../../数据结构/UpdateFlowInput.md) | 是 | 更新工作流输入参数 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | FlowResult | 返回更新结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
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
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/UpdateFlow#workbench-doc-change-demo)。
