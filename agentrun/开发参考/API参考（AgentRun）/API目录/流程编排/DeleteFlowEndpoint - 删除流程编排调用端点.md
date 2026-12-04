# DeleteFlowEndpoint - 删除流程编排调用端点

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-deleteflowendpoint
- 更新时间：2026-10-14 19:26:21

删除工作流端点

## 接口说明

删除指定的工作流端点。删除操作不可逆，请谨慎操作。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteFlowEndpoint)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteFlowEndpoint)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
DELETE /2025-09-10/flows/{flowName}/endpoints/{flowEndpointName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| flowName | string | 是 | 工作流 ID | demo-flow |
| flowEndpointName | string | 是 | 工作流端点 ID | prod |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |

当前API无需请求参数

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [CommonResult](../../数据结构/CommonResult.md) | 返回删除结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": "success"
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/DeleteFlowEndpoint#workbench-doc-change-demo)。
