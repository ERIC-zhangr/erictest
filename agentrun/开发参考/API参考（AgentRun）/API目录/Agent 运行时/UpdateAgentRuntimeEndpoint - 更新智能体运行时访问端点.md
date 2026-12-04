# UpdateAgentRuntimeEndpoint - 更新智能体运行时访问端点

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateagentruntimeendpoint
- 更新时间：2026-08-22 18:00:46

更新智能体运行时访问端点

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateAgentRuntimeEndpoint)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateAgentRuntimeEndpoint)

## **授权信息**

下表是API对应的授权信息，可以在RAM权限策略语句的`Action`元素中使用，用来给RAM用户或RAM角色授予调用此API的权限。具体说明如下：

- 操作：是指具体的权限点。
- 访问级别：是指每个操作的访问级别，取值为写入（Write）、读取（Read）或列出（List）。
- 资源类型：是指操作中支持授权的资源类型。具体说明如下：

  - 对于必选的资源类型，用前面加 \* 表示。
  - 对于不支持资源级授权的操作，用`全部资源`表示。
- 条件关键字：是指云产品自身定义的条件关键字。
- 关联操作：是指成功执行操作所需要的其他权限。操作者必须同时具备关联操作的权限，操作才能成功。

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **操作** | **访问级别** | **资源类型** | **条件关键字** | **关联操作** |
| agentrun:UpdateAgentRuntimeEndpoint | update | \*Endpoint  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/runtimes/{#runtimeName}/runtime-endpoints/{#endpointName}` | 无 | 无 |

## 请求语法

```
PUT /2025-09-10/agents/runtimes/{agentRuntimeId}/endpoints/{agentRuntimeEndpointId} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| agentRuntimeId | string | 是 | 智能体运行时 ID | 12345678-1234-1234-1234-123456789abc |
| agentRuntimeEndpointId | string | 是 | 智能体运行时端点 ID | 87654321-4321-4321-4321-210987654321 |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | [UpdateAgentRuntimeEndpointInput](../../数据结构/UpdateAgentRuntimeEndpointInput.md) | 是 | 更新智能体运行时端点输入 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [AgentRuntimeEndpointResult](../../数据结构/AgentRuntimeEndpointResult.md) | 返回更新结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "019FC809-xxxx-xxxx-xxxx-84F56F21F83B\"",
  "data": {
    "agentRuntimeId": "ar-1234567890abcdef",
    "agentRuntimeEndpointId": "are-1234567890abcdef",
    "agentRuntimeEndpointArn": "acs:agentrun:cn-hangzhou:1760720386195983:runtime-endpoints/e56d483c-db80-4116-9ec4-25f16f5facfd",
    "agentRuntimeEndpointName": "production-endpoint",
    "description": "Production endpoint for customer service agent",
    "status": "ACTIVE",
    "statusReason": "Endpoint is active and ready",
    "targetVersion": "LATEST",
    "routingConfiguration": {
      "versionWeights": [
        {
          "version": "2",
          "weight": 1
        }
      ]
    },
    "endpointPublicUrl": "https://ar-1234567890abcdef.cn-hangzhou.agentrun.aliyuncs.com",
    "disablePublicNetworkAccess": true,
    "scalingStatus": {
      "minInstances": 1,
      "targetInstances": 2,
      "currentInstances": 2,
      "currentError": "error",
      "scheduledPolicies": [
        {
          "name": "scale-up-morning",
          "startTime": "2024-01-01T08:00:00",
          "endTime": "2024-01-01T08:00:00",
          "scheduleExpression": "cron(0 8 * * ? *)",
          "timeZone": "Asia/Shanghai",
          "target": 20
        }
      ]
    }
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/UpdateAgentRuntimeEndpoint#workbench-doc-change-demo)。
