# UpdateFlowEndpoint - 更新变成编排调用端点

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateflowendpoint
- 更新时间：2026-10-14 15:20:38

更新工作流端点

## 接口说明

更新指定工作流端点的配置信息，包括目标版本、路由配置等。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateFlowEndpoint)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateFlowEndpoint)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
PUT /2025-09-10/flows/{flowName}/endpoints/{flowEndpointName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| flowName | string | 是 | 工作流 ID | flow-1234567890abcdef |
| flowEndpointName | string | 是 | 工作流端点 ID | fe-1234567890abcdef |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | [UpdateFlowEndpointInput](../../数据结构/UpdateFlowEndpointInput.md) | 是 | 更新工作流端点输入参数 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [FlowEndpointResult](../../数据结构/FlowEndpointResult.md) | 返回更新结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "flowId": "flow-1234567890abcdef",
    "flowEndpointId": "fe-1234567890abcdef",
    "flowEndpointArn": "acs:agentrun:cn-hangzhou: 123456789012:workspaces/ws-xxx/flows/flow-xxx/endpoints/fe-xxx",
    "flowEndpointName": "my-flow-endpoint",
    "description": "Production endpoint for flow",
    "targetVersion": "1",
    "createdAt": "2025-01-10T10:30:00Z",
    "lastUpdatedAt": "2025-01-10T11:45:00Z",
    "routingConfiguration": [
      {
        "version": "1",
        "weight": 100
      }
    ],
    "disablePublicNetworkAccess": true
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/UpdateFlowEndpoint#workbench-doc-change-demo)。
