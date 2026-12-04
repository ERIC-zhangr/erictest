# AccessDeniedDetail

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-accessdenieddetail
- 更新时间：2026-10-15 10:12:23

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | RAM 明确拒绝时返回，结构与现网 403 无权限响应 accessDeniedDetail 对齐 |  |
| authAction | string | 被拒绝的 RAM action，如 agentrun:ListTemplates | agentrun:ListTemplates |
| authPrincipalType | string | 鉴权主体类型，如 SubUser、AssumedRoleUser | SubUser |
| authPrincipalOwnerId | string | 鉴权主体所属账号 ID | 1234567890123456 |
| authPrincipalDisplayName | string | 鉴权主体展示名 | demo-user |
| encodedDiagnosticInfo | string | Base64 编码的诊断信息，可用于 RAM 控制台自诊断 | ZXhhbXBsZS1kaWFnbm9zdGljLWluZm8= |
| noPermissionType | string | 无权限类型：ImplicitDeny 或 ExplicitDeny | ImplicitDeny |
| policyType | string | 策略类型，如 ResourceBasedPolicy、IdentityBasedPolicy | IdentityBasedPolicy |
