# ListAgentRuntimeEndpoints - 获取智能体运行时访问端点列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listagentruntimeendpoints
- 更新时间：2026-08-22 18:00:00

获取智能体运行时访问端点列表

## 接口说明

获取指定智能体运行时的所有端点列表，支持按名称过滤和分页查询。端点用于外部系统访问智能体运行时服务。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimeEndpoints)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimeEndpoints)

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
| agentrun:ListAgentRuntimeEndpoints | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/runtimes/{agentRuntimeId}/endpoints HTTP/1.1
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
| endpointName | string | 否 | 按端点名称过滤 | my-endpoint |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |
| searchMode | string | 否 | 查询模式 | fuzzy |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListAgentRuntimeEndpointsResult](../../数据结构/ListAgentRuntimeEndpointsResult.md) | 返回列表结构体的结果 |  |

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
    ],
    "pageNumber": 1,
    "pageSize": 20,
    "total": 45
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListAgentRuntimeEndpoints#workbench-doc-change-demo)。
