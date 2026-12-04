# ListCredentials - 列出全部凭证

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listcredentials
- 更新时间：2026-10-16 10:33:28

列出全部凭证。

## 接口说明

获取当前用户的所有沙箱列表，支持按模板名称过滤，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCredentials)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCredentials)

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
| agentrun:ListCredentials | list | \*Credential  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/credentials/*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/credentials HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageSize | integer | 否 | 页面大小 | 0 |
| pageNumber | integer | 否 | 页码 | 1 |
| credentialAuthType | string | 否 | 凭证类型 | credentialAuthType |
| credentialSourceType | string | 否 | 凭证来源类型 | credentialSourceType |
| credentialName | string | 否 | 凭证名称 | credentialName |
| provider | string | 否 | 第三方凭证提供商 | Aliyun |
| enabled | boolean | 否 | 是否启用 | False |
| workspaceId | string | 否 | 工作空间唯一标识 | ws-1 |
| workspaceIds | string | 否 | 多个工作空间标识 | ws-1,ws-2 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListCredentialsResult | ListCredentialsResult |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "total": "100",
    "pageSize": "10",
    "pageNumber": "1",
    "items": [
      {
        "credentialId": "cred-1234567890abcdef",
        "credentialName": "model-service-credential",
        "credentialAuthType": "api_key",
        "credentialSourceType": "external_llm",
        "enabled": true,
        "createdAt": "2025-01-10T10:30:00Z",
        "updatedAt": "2025-01-10T11:45:00Z",
        "relatedResourceCount": 2,
        "description": "用于演示凭证列表条目的配置",
        "workspaceId": "ws-1234567890abcdef"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListCredentials#workbench-doc-change-demo)。
