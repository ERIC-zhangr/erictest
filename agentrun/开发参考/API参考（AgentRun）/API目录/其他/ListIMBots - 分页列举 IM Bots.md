# ListIMBots - 分页列举 IM Bots

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listimbots
- 更新时间：2026-10-14 16:29:32

分页列举 IM Bots

## 接口说明

分页列举 IM Bots

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListIMBots)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListIMBots)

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
| agentrun:ListIMBots | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/im-bots HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageNumber | integer | 否 | 页码，默认 1，最小为 1。 | 1 |
| pageSize | integer | 否 | 每页条数，默认 20，取值范围为 1～100。 | 10 |
| botName | string | 否 | 按机器人名称筛选，子串匹配，不区分大小写。 | customer-service-bot |
| agentRuntimeId | string | 否 | 按关联的智能体运行时 ID 筛选。 | ar-1234567890abcdef |
| botBizType | string | 否 | 按机器人业务类型筛选。 | dingtalk |
| status | string | 否 | IM Bot 状态：running 或 stopped。 | running |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListIMBotsResult | IM 机器人分页查询结果。 |  |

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
        "id": "resource-1234567890abcdef",
        "tenantId": "tenant-1234567890abcdef",
        "imChannelServerResourceName": "im-channel-server-demo",
        "botBizId": "bot-biz-1234567890abcdef",
        "botName": "customer-service-bot",
        "agentRuntimeId": "ar-1234567890abcdef",
        "botBizType": "dingtalk",
        "botMode": "standard",
        "status": "running",
        "lastMessageTime": "2025-01-10T10:30:00Z",
        "currentInstances": 2,
        "description": "用于演示IMBot信息的配置",
        "metadata": {
          "agentRuntimeId": "ar-1234567890abcdef",
          "agentRuntimeEndpointId": "are-1234567890abcdef",
          "agentRuntimeEndpointUrl": "https://example.com/invoke",
          "protocolType": "HTTP",
          "role": "user",
          "customFunctionMeta": "{\"functionName\":\"demo-function\"}"
        },
        "createdAt": "2025-01-10T10:30:00Z",
        "updatedAt": "2025-01-10T11:45:00Z"
      }
    ],
    "pageNumber": 1,
    "pageSize": 10,
    "total": 100
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListIMBots#workbench-doc-change-demo)。
