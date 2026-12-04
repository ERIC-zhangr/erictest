# DeleteBrowser - 删除浏览器沙箱

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-deletebrowser
- 更新时间：2026-10-14 15:59:27

删除浏览器沙箱

## 接口说明

删除指定的浏览器实例，包括其所有相关资源和数据。删除操作不可逆，请谨慎操作。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteBrowser)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteBrowser)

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
| agentrun:DeleteBrowser | delete | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
DELETE /2025-09-10/agents/browsers/{browserId} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| browserId | string | 是 | 浏览器 ID | 12345678-1234-1234-1234-123456789abc |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |

当前API无需请求参数

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [DeleteBrowserResult](../../../数据结构/DeleteBrowserResult.md) | 返回删除结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "code": "SUCCESS",
  "data": {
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
        "bucket": "agentrun-demo-bucket",
        "prefix": "/recordings"
      }
    },
    "memory": 2048,
    "credentialId": "cred-1234567890abcdef",
    "cpu": 2,
    "tenantId": "tenant-1234567890abcdef"
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/DeleteBrowser#workbench-doc-change-demo)。
