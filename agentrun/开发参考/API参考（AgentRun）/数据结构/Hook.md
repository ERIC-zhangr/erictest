# Hook

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-hook
- 更新时间：2026-10-16 13:18:38

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | Hook 信息 |  |
| url | string | 访问地址 | https://examples.com |
| description | string | 描述 | 描述 |
| apiVersion | string | API 版本。 | 2023-03-30 |
| enabled | boolean | 是否开通 | False |
| timeout | integer | 运行的超时时间 | 3800 |
| event | string | 事件 | PRE\_LIST\_TOOLS |
| headers | object | 请求头 |  |
|  | string | 请求头信息。 | X-API\_KEY |
