# UpdateCustomDomainInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatecustomdomaininput
- 更新时间：2026-10-19 11:45:10

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新自定义域名所需的输入参数 |  |
| description | string | 描述 | 用于演示更新自定义域名输入的配置 |
| protocol | string | 域名支持的协议类型：● HTTP：仅支持 HTTP 协议。● HTTPS：仅支持 HTTPS 协议。● HTTP,HTTPS：支持 HTTP 及 HTTPS 协议。 | HTTP |
| routeConfig | [RouteConfig](RouteConfig.md) | 路由表：自定义域名访问时的 PATH 到 资源 的映射。 | {} |
| certConfig | [CertConfig](CertConfig.md) | HTTPS 证书的信息。 | {} |
| tlsConfig | [TLSConfig](TLSConfig.md) | TLS 配置信息。 | {} |
