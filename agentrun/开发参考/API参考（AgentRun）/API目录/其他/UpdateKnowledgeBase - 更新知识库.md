# UpdateKnowledgeBase - 更新知识库

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateknowledgebase
- 更新时间：2026-10-16 11:49:03

更新知识库。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateKnowledgeBase)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateKnowledgeBase)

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
| agentrun:UpdateKnowledgeBase | update | \*Knowledgebase  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/knowledgebases/{#knowledgeBaseName}` | 无 | 无 |

## 请求语法

```
PUT /2025-09-10/agents/knowledgebases/{knowledgeBaseName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| knowledgeBaseName | string | 是 | 知识库名称。 | my-knowledgebase-name |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | [UpdateKnowledgeBaseInput](../../数据结构/UpdateKnowledgeBaseInput.md) | 否 | 更新知识库请求体。 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [KnowledgeBaseResult](../../数据结构/KnowledgeBaseResult.md) | 更新后的知识库返回结果。 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "55D4BE40-2811-5CFB-8482-E0E98D575B1E",
  "data": {
    "knowledgeBaseId": "95cb4f92-7c40-4ba3-9a2a-fea5b7c8190d",
    "knowledgeBaseName": "my-knowledgebase-name",
    "description": "我的知识库描述",
    "provider": "bailian",
    "credentialName": "credentialName",
    "createdAt": "2025-12-25T17:27:12.259683+08:00",
    "lastUpdatedAt": "2025-12-25T17:27:12.231272+08:00",
    "providerSettings": {
      "key": "{\n    \"baseUrl\": \"https://ragflow.example.com\", \n    \"apiKey\": \"your-api-key\", \n    \"dataset_ids\": [\"b2a62730759d11ef987d0242ac120004\"]\n}"
    },
    "retrieveSettings": {
      "key": "{\n  \"similarity_threshold\": 0.5,\n  \"vector_similarity_weight\": 0.3,\n  \"cross_languages\": [\"English\", \"Chinese\"]\n}"
    },
    "workspaceId": "ws-1234567890abcdef"
  }
}
```

## 错误码

| **HTTP status code** | **错误码** | **错误信息** | **描述** |
| --- | --- | --- | --- |
| 400 | IdempotentParameterMismatch | The request uses the same client token as a previous, but non-identical request. Do not reuse a client token with different requests, unless the requests are identical. |  |

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/UpdateKnowledgeBase#workbench-doc-change-demo)。
