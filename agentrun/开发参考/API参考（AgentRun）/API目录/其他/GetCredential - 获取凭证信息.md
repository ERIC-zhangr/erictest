# GetCredential - 获取凭证信息

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-getcredential
- 更新时间：2026-10-16 10:43:52

获取凭证信息。

## 接口说明

根据会话 ID 获取指定内存会话的详细信息，包括会话中的事件记录、时间戳等。用于查看和管理对话历史。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/GetCredential)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/GetCredential)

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
| agentrun:GetCredential | get | \*Credential  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/credentials/{#credentialName}` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/credentials/{credentialName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| credentialName | string | 否 | credentialName | credentialName |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |

当前API无需请求参数

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [CredentialResult](../../数据结构/CredentialResult.md) | CredentialResult |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "credentialId": "cred-1234567890abcdef",
    "credentialName": "model-service-credential",
    "description": "用于演示凭证的配置",
    "credentialAuthType": "api_key",
    "credentialSourceType": "external_llm",
    "enabled": true,
    "credentialSecret": "credential-secret-****",
    "createdAt": "2025-01-10T10:30:00Z",
    "updatedAt": "2025-01-10T11:45:00Z",
    "credentialPublicConfig": {
      "headerKey": "Authorization",
      "provider": "custom",
      "authType": "static_jwks",
      "remoteConfig": {
        "uri": "https://auth.example.com/jwks.json",
        "timeout": 1,
        "ttl": 3600
      },
      "prefix": "Bearer",
      "jwks": "{\"keys\":[]}",
      "users": [
        {
          "username": "demo-user",
          "password": "password-****"
        }
      ],
      "authConfig": {
        "key": "demo-value"
      }
    },
    "relatedResources": [
      {
        "resourceId": "mod-kw1750tjqs94n9k37o5hjk",
        "resourceName": "my-agent-runtime-resource",
        "resourceType": "litellm"
      }
    ],
    "workspaceId": "ws-1234567890abcdef"
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/GetCredential#workbench-doc-change-demo)。
