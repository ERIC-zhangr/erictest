# ListModelProviders - 列出全部模型供应商

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listmodelproviders
- 更新时间：2026-10-14 14:54:34

列出全部模型供应商。

## 接口说明

获取当前用户的所有沙箱列表，支持按模板名称过滤，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListModelProviders)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListModelProviders)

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
| agentrun:ListModelProviders | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/model-providers HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| modelType | string | 否 | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | pop |
| provider | string | 否 | 云厂商，目前只支持 Aliyun。 | Aliyun |
| modelName | string | 否 | 模型名称 | aa |
| pageNumber | string | 否 | 页码 | 1 |
| pageSize | string | 否 | 页面大小 | 10 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | object |  |  |
| code | string | 响应码。 | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | object | 智能体运行时版本列表输出 |  |
| items | array<object> | 记忆名称。 |  |
|  | object | 浏览器列表 |  |
| providerName | string | 提供者名称 | providerName |
| modelType | string | 模型类别   - a. 文本向量化：text\_embedding - b. 文本稀疏向量化：text\_sparse\_embedding - c. 图片向量化：image\_embedding - d. 图片内容解析：image\_analyze | native |
| baseUrl | string | baseUrl | baseUrl |
| models | array | 算法工程 ID |  |
|  | string | 模型名称 | name |
| modelInfoConfig | ModelInfoConfig | modelInfoConfig |  |
| total | integer | 总数 | 211 |
| pageSize | integer | 页面大小 | 10 |
| pageNumber | integer | 页码 | 1 |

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
        "providerName": "providerName",
        "modelType": "native",
        "baseUrl": "baseUrl",
        "models": [
          "name"
        ],
        "modelInfoConfig": {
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
      }
    ],
    "total": 211,
    "pageSize": 10,
    "pageNumber": 1
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListModelProviders#workbench-doc-change-demo)。
