# ListMemoryCollections - 列出记忆存储

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listmemorycollections
- 更新时间：2026-10-14 14:50:33

查询记忆存储列表

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListMemoryCollections)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListMemoryCollections)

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
| agentrun:ListMemoryCollections | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/memory-collections HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageNumber | integer | 否 | 页码，默认 pageNumber=1 | 1 |
| pageSize | integer | 否 | 分页大小，默认 pageSize = 20 | 20 |
| status | string | 否 | 状态 | READY |
| type | string | 否 | 类型 | mem0 |
| memoryCollectionName | string | 否 | 记忆存储名称 | my-memory-1 |
| workspaceId | string | 否 | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
| workspaceIds | string | 否 | 工作空间 ID 列表，多个值之间使用半角逗号分隔。 | ws-1234567890abcdef,ws-abcdef1234567890 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListMemoryCollectionsResult | 记忆存储列表 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "200",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "pageNumber": 1,
    "pageSize": 20,
    "total": 50,
    "items": [
      {
        "memoryCollectionName": "my-memory-1",
        "memoryCollectionId": "37ed1651-793e-4a85-9ad4-e1f3d7991510",
        "description": "记忆存储描述",
        "llmConfig": {
          "config": {
            "model": "text-embedding-v4"
          },
          "modelServiceName": "my-model-service-1"
        },
        "embedderConfig": {
          "config": {
            "model": "qwen-max"
          },
          "modelServiceName": "my-model-service-1"
        },
        "vectorStoreConfig": {
          "provider": "aliyun_tablestore",
          "config": {
            "endpoint": "https://xx.cn-hangzhou.vpc.tablestore.aliyuncs.com",
            "instanceName": "ots1",
            "vectorDimension": 1536,
            "collectionName": "mem0"
          },
          "mysqlConfig": {
            "host": "mysql.example.com",
            "dbName": "agentrun",
            "collectionName": "memory_collection",
            "user": "agentrun_user",
            "credentialName": "model-service-credential",
            "vectorDimension": 1536,
            "port": 8080
          }
        },
        "networkConfiguration": {
          "networkMode": "PRIVATE",
          "vpcId": "vpc-1234567890abcdef0",
          "securityGroupId": "sg-1234567890abcdef0",
          "vswitchIds": [
            "vsw-sg-1234567890abcdef0"
          ]
        },
        "executionRoleArn": "acs:ram::188077086902****:role/fc-test",
        "createdAt": "2026-01-12T14:38:58.62844+08:00",
        "lastUpdatedAt": "2026-01-12T14:38:59.119859+08:00",
        "enableConversationHistory": true,
        "enableConversationState": true,
        "workspaceId": "ws-1234567890abcdef"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListMemoryCollections#workbench-doc-change-demo)。
