# ListCodeInterpreters - 获取代码解释器列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listcodeinterpreters
- 更新时间：2026-08-22 18:29:35

获取代码解释器列表

## 接口说明

获取当前用户的所有代码解释器实例列表，支持按名称等条件过滤，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCodeInterpreters)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCodeInterpreters)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
GET /2025-09-10/agents/code-interpreters HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| codeInterpreterName | string | 否 | 按代码解释器名称过滤 | code |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListCodeInterpretersResult](../../../数据结构/ListCodeInterpretersResult.md) | 返回列表结构体的结果 |  |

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
        "codeInterpreterId": "ci-1234567890abcdef",
        "codeInterpreterName": "my-code-interpreter",
        "description": "Python code interpreter for data analysis",
        "executionRoleArn": "acs:ram::1760720386195983:role/CodeInterpreterExecutionRole",
        "createdAt": "2025-01-10T10:30:00Z",
        "lastUpdatedAt": "2025-01-10T11:45:00Z",
        "status": "READY",
        "statusReason": "Code interpreter is ready for use",
        "networkConfiguration": {
          "networkMode": "PRIVATE",
          "vpcId": "vpc-1234567890abcdef0",
          "securityGroupId": "sg-1234567890abcdef0",
          "vswitchIds": [
            "vsw-sg-1234567890abcdef0"
          ]
        },
        "memory": 2048,
        "cpu": 2,
        "tenantId": "tenant-1234567890abcdef"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListCodeInterpreters#workbench-doc-change-demo)。
