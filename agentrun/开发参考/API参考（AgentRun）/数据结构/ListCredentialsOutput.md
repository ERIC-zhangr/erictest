# ListCredentialsOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listcredentialsoutput
- 更新时间：2026-10-16 10:43:40

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 凭证列表数据。 |  |
| total | string | 符合查询条件的记录总数。 | 100 |
| pageSize | string | 页面大小 | 10 |
| pageNumber | string | 页码 | 1 |
| items | array | 列表凭证输出中的条目列表。 |  |
|  | [CredentialListItem](CredentialListItem.md) | 列表凭证输出中的单个条目。 |  |
