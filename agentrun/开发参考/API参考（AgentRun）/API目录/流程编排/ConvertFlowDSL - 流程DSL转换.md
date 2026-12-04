# ConvertFlowDSL - 流程DSL转换

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-convertflowdsl
- 更新时间：2026-10-14 14:40:37

转换Flow DSL。

## 接口说明

将第三方工作流 DSL（如 Dify、n8n 等）转换为 AgentRun Flow 定义。支持兼容性检查、插件识别和元数据提取，返回转换后的 Flow 配置、兼容性分析报告和所需的 Toolset 安装配置。此操作为 dry-run 模式，不会创建实际的 Flow 资源。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ConvertFlowDSL)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ConvertFlowDSL)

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
| agentrun:ConvertFlowDSL | create | \*Flow  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/flows/*` | 无 | 无 |

## 请求语法

```
POST /2025-09-10/flows/action/convertDsl HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | ConvertFlowDSLInput | 是 | Flow DSL 转换请求参数 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ConvertFlowDSLResult](../../数据结构/ConvertFlowDSLResult.md) | 返回 Flow DSL 转换结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "flow": {
      "flowName": "demo-flow",
      "description": "Converted from external workflow",
      "definition": "Type: StateMachine\nName: agent-flow-pSioD\nSpecVersion: v1\nStates:\n  - Name: 开始\n    Type: Pass\n    GlobalConstructor:\n      sys.query.$: '$Input[\"sys.query\"]'\n      sys.conversation_id.$: '$Input[\"sys.conversation_id\"]'\n      sys.user_id.$: '$Input[\"sys.user_id\"]'\n    Annotations:\n      id: '1776240594140'\n      title: 开始\n    OutputConstructor:\n      sys.query.$: '$Input[\"sys.query\"]'\n      sys.conversation_id.$: '$Input[\"sys.conversation_id\"]'\n      sys.user_id.$: '$Input[\"sys.user_id\"]'\n    Next: 结束\n  - Type: Succeed\n    Name: 结束\n    Annotations:\n      id: 1776240594140-end\n      title: 结束\n    End: true\nStartAt: 开始",
      "environmentConfiguration": {
        "variables": [
          {
            "name": "MY_KEY",
            "value": "my-value",
            "description": "A configuration key"
          }
        ]
      }
    },
    "conversionPlan": {
      "summary": {
        "totalNodes": 10,
        "compatibleNodes": 7,
        "nodesNeedConfig": 2,
        "nodesNeedConversion": 0,
        "unsupportedNodes": 1
      },
      "issues": [
        {
          "nodeId": "1760514991682",
          "nodeType": "tool",
          "nodeTitle": "Google Search",
          "level": "warning",
          "issueType": "needs_config",
          "description": "Tool node requires Toolset installation",
          "suggestion": "Install Toolset 'google' before using this flow",
          "details": {
            "key": "{\n  \"convert_to\": \"tool\",\n  \"plugin_id\": \"langgenius/google\",\n  \"provider_id\": \"langgenius/google/google\",\n  \"tool_name\": \"google_search\",\n  \"toolset_name\": \"google\"\n}"
          }
        }
      ]
    },
    "toolsetInstallations": [
      {
        "name": "google",
        "description": "Google Search Plugin",
        "spec": {
          "key": "{\n  \"schema\": {\n    \"detail\": \"\",\n    \"type\": \"DifyPlugin\",\n    \"config\": {\n      \"difyPluginInstallation\": {\n        \"provider\": \"google\",\n        \"source\": {\n          \"marketplace\": {\n            \"pluginId\": \"langgenius/google\",\n            \"version\": \"0.0.9\",\n            \"uniqueIdentifier\": \"langgenius/google:0.0.9@d360bbc433f39be1b11909cb9c32e6be4a17ea06af083f9e1c7613bb802bf517\"\n          }\n        }\n      }\n    }\n  }\n}"
        }
      }
    ],
    "pluginErrors": [
      {
        "nodeId": "1760514996015",
        "providerName": "langgenius",
        "toolName": "google_search",
        "reason": "Plugin not found in marketplace"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ConvertFlowDSL#workbench-doc-change-demo)。
