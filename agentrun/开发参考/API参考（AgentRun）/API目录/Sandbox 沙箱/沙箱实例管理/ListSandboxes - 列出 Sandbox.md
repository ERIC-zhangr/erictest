# ListSandboxes - 列出 Sandbox

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listsandboxes
- 更新时间：2026-10-20 11:49:06

列出 Sandbox。

## 接口说明

分页列举沙箱

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListSandboxes)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListSandboxes)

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
| agentrun:ListSandboxes | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/sandboxes HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| templateName | string | 否 | 模板名称 | templateName |
| templateType | string | 否 | 模板类型 | TASK |
| maxResults | integer | 否 | 页码 | 1000 |
| nextToken | string | 否 | 分页游标。 说明 该字段不为空，表示有更多数据。 | dnLkmeaJc9vHgbzREh2l0J4dD+2BRJj42DLT6GrZysw= |
| status | string | 否 | 状态 | CREATING |
| sandboxId | string | 否 | 沙箱实例 Id | 01KMB33KCB3YRYE9C2AJCW5DQK |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListSandboxesResult](../../../数据结构/ListSandboxesResult.md) | 沙箱列表查询结果。 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "55D4BE40-2811-5CFB-8482-E0E98D575B1E",
  "data": {
    "nextToken": "gGa54XtFTcVg+ARXMuzQhJ4dD+2BRJj42DLT6GrZysw=",
    "items": [
      {
        "sandboxId": "01KAWBP6JQD0J3Z34BP4WMX1KG",
        "templateId": "8d409d30-cac1-445a-95d5-476c47780336.schema",
        "templateName": "my-template",
        "status": "READY",
        "createdAt": "2025-11-26T10:54:17.770719+08:00",
        "lastUpdatedAt": "2025-11-26T10:54:17.770719+08:00",
        "sandboxIdleTimeoutSeconds": 1800,
        "endedAt": "2025-11-26T10:54:17.770719+08:00",
        "sandboxArn": "acs:ram::1760720386195983:role/aliyunfcdefaultrole",
        "sandboxIdleTTLInSeconds": 0,
        "metadata": {}
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListSandboxes#workbench-doc-change-demo)。
