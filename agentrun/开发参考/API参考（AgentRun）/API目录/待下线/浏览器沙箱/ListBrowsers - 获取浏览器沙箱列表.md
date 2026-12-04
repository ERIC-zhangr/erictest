# ListBrowsers - 获取浏览器沙箱列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listbrowsers
- 更新时间：2026-08-22 18:27:49

获取浏览器沙箱列表

## 接口说明

获取当前用户的所有浏览器实例列表，支持按名称、状态等条件过滤，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListBrowsers)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListBrowsers)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
GET /2025-09-10/agents/browsers HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| browserName | string | 否 | 按浏览器名称过滤 | browser |
| pageSize | integer | 否 | 页面大小 | 1 |
| pageNumber | integer | 否 | 页码 | 10 |
| status | string | 否 | 按状态过滤 | CREATING |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListBrowsersResult](../../../数据结构/ListBrowsersResult.md) | 返回列表结构体的结果 |  |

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
        "browserId": "browser-1234567890abcdef",
        "browserName": "my-browser",
        "description": "Web automation browser for testing",
        "status": "READY",
        "statusReason": "Browser is ready for use",
        "createdAt": "2025-01-10T10:30:00Z",
        "lastUpdatedAt": "2025-01-10T11:45:00Z",
        "executionRoleArn": "acs:ram::1760720386195983:role/BrowserExecutionRole",
        "networkConfiguration": {
          "networkMode": "PRIVATE",
          "vpcId": "vpc-1234567890abcdef0",
          "securityGroupId": "sg-1234567890abcdef0",
          "vswitchIds": [
            "vsw-sg-1234567890abcdef0"
          ]
        },
        "recording": {
          "enabled": true,
          "ossLocation": {
            "bucket": "",
            "prefix": ""
          }
        },
        "memory": 2048,
        "credentialId": "cred-1234567890abcdef",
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

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListBrowsers#workbench-doc-change-demo)。
