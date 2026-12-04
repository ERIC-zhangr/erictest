# UpdateFlowDraftInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateflowdraftinput
- 更新时间：2026-10-14 16:26:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新工作流草稿的输入参数 |  |
| description | string | 工作流的描述信息 | test |
| definition | string | 工作流的 FDL 定义 | Type: StateMachine Name: agent-flow-pSioD SpecVersion: v1 States: - Name: 开始 Type: Pass GlobalConstructor: sys.query.$: '$Input["sys.query"]' sys.conversation\_id.$: '$Input["sys.conversation\_id"]' sys.user\_id.$: '$Input["sys.user\_id"]' Annotations: id: '1776240594140' title: 开始 OutputConstructor: sys.query.$: '$Input["sys.query"]' sys.conversation\_id.$: '$Input["sys.conversation\_id"]' sys.user\_id.$: '$Input["sys.user\_id"]' Next: 结束 - Type: Succeed Name: 结束 Annotations: id: 1776240594140-end title: 结束 End: true StartAt: 开始 |
| executionRoleArn | string | 工作流执行时使用的 RAM 角色 ARN | acs:ram::\*\*\*\*:role/aliyunfnfexecutionrole |
| environmentConfiguration | EnvironmentConfiguration | 工作流执行期间可以访问的环境变量配置，包含一组命名变量列表 |  |
| externalStorageLocation | string | 工作流执行历史的外部存储位置 | oss://my-bucket |
