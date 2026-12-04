# ListFlowVersions - 获取流程版本列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listflowversions
- 更新时间：2026-08-22 17:53:32

列出工作流版本。

## 接口说明

获取指定工作流的所有版本列表，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListFlowVersions)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListFlowVersions)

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
| agentrun:ListFlowVersions | list | \*Flow  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/flows/{#flowId}` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/flows/{flowName}/versions HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| flowName | string | 是 | 工作流 ID | flow-1234567890abcdef |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListFlowVersionsResult | 返回版本列表结构体的结果 |  |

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
        "flowId": "flow-1234567890abcdef",
        "flowVersion": "1",
        "description": "Version 1.0 - Initial release",
        "createdAt": "2025-01-10T10:30:00Z",
        "flowName": "",
        "definition": "Type: StateMachine\\nName: my-flow\\n...",
        "environmentConfiguration": {
          "variables": [
            {
              "name": "MY_KEY",
              "value": "my-value",
              "description": "A configuration key"
            }
          ]
        },
        "externalStorageLocation": "oss://bucket/path",
        "tracingConfiguration": {
          "enabled": true
        },
        "loggingConfiguration": {
          "destinations": [
            {
              "slsLogDestination": {
                "project": "my-sls-project",
                "logStore": "my-logstore"
              }
            }
          ]
        }
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListFlowVersions#workbench-doc-change-demo)。
