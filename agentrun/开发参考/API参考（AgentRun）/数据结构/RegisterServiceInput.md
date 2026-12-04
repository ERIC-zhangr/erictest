# RegisterServiceInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-registerserviceinput
- 更新时间：2026-08-22 19:09:10

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 注册外部服务所需的输入参数 |  |
| tenantId | string | 租户 ID，用于多租户隔离 | 1234567890123456 |
| serviceName | string | 服务名称，在租户内唯一 | my-service |
| serviceType | string | 服务类型 | FC |
| protocol | string | 服务的协议类型 | HTTP |
| serviceBackendEndpoint | string | 转发的下游服务端点 URL，必须是有效的 HTTP/HTTPS 地址（这里是 FC trigger endpoint） | https://123456789.cn-hangzhou.fc.aliyuncs.com/2016-08-15/proxy/my-service/my-function/ |
| resourceName | string | 关联的资源名称 | my-resource |
| credentialName | string | 关联的凭证 ID，用于服务认证 | my-credential |
