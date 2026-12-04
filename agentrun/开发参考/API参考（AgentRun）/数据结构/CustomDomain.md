# CustomDomain

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-customdomain
- 更新时间：2026-10-14 16:29:14

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 自定义域名信息。 |  |
| domainName | string | 域名。填写已在阿里云备案或接入备案的自定义域名名称。 | example.com |
| description | string | 描述 | 用于演示自定义域名的配置 |
| protocol | string | 域名支持的协议类型：● HTTP：仅支持 HTTP 协议。● HTTPS：仅支持 HTTPS 协议。● HTTP,HTTPS：支持 HTTP 及 HTTPS 协议。 | HTTP |
| routeConfig | [RouteConfig](RouteConfig.md) | 路由表：自定义域名访问时的 PATH 到 资源 的映射。 | {} |
| certConfig | [CertConfig](CertConfig.md) | HTTPS 证书的信息。 | {} |
| tlsConfig | [TLSConfig](TLSConfig.md) | TLS 配置信息。 | {} |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| updatedAt | string | 更新时间 | 2025-01-10T11:45:00Z |
| domainType | string | 域名类型。 | STANDARD |
