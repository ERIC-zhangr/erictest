# ListModelServices - 列出全部模型

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listmodelservices
- 更新时间：2026-10-14 14:42:26

列出全部模型。

## 接口说明

分页列举模型服务

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListModelServices)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListModelServices)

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
| agentrun:ListModelServices | list | \*ModelService  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/model-services/*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/model-services HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| modelType | string | 是 | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | system |
| provider | string | 否 | 云厂商，目前只支持 Aliyun。 | Aliyun |
| providerType | string | 否 | 供应商类型 | providerType |
| pageNumber | integer | 否 | 页码 | 10 |
| pageSize | integer | 否 | 页面大小 | 10 |
| workspaceId | string | 否 | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
| workspaceIds | string | 否 | 工作空间 ID 列表，多个值之间使用半角逗号分隔。 | ws-1234567890abcdef,ws-abcdef1234567890 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListModelServicesResult | 模型服务列表查询结果。 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "pageNumber": 1,
    "pageSize": 10,
    "total": 100,
    "items": [
      {
        "modelServiceName": "qwen-service",
        "description": "用于演示模型服务的配置",
        "modelType": "system",
        "provider": "qwen",
        "providerSettings": {
          "baseUrl": "https://api.openai.com/v1",
          "apiKey": "sk-****",
          "modelNames": [
            "qwen-plus"
          ]
        },
        "status": "READY",
        "credentialName": "model-service-credential",
        "createdAt": "2025-01-10T10:30:00Z",
        "lastUpdatedAt": "2025-01-10T11:45:00Z",
        "networkConfiguration": {
          "networkMode": "PRIVATE",
          "vpcId": "vpc-1234567890abcdef0",
          "securityGroupId": "sg-1234567890abcdef0",
          "vswitchIds": [
            "vsw-sg-1234567890abcdef0"
          ]
        },
        "statusReason": "资源已就绪",
        "modelServiceId": "ms-1234567890abcdef",
        "modelInfoConfigs": [
          {
            "modelName": "qwen-plus",
            "modelFeatures": {
              "vision": true,
              "agentThought": true,
              "toolCall": true,
              "multiToolCall": true,
              "streamToolCall": true
            },
            "modelProperties": {
              "contextSize": 128000
            },
            "modelParameterRules": [
              {
                "name": "temperature",
                "type": "number",
                "default": "1",
                "min": 0,
                "max": 1,
                "required": true
              }
            ]
          }
        ],
        "workspaceId": "ws-1234567890abcdef"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListModelServices#workbench-doc-change-demo)。
