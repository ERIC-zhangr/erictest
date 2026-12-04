# CredentialPublicConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-credentialpublicconfig
- 更新时间：2026-10-16 10:36:32

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 凭证公开配置。 |  |
| headerKey | string | 请求头名称。 | Authorization |
| provider | string | 提供方。 | custom |
| authType | string | 认证类型。 | static\_jwks |
| remoteConfig | object | 远程认证配置。 |  |
| uri | string | 远程认证服务地址。 | https://auth.example.com/jwks.json |
| timeout | integer | 远程 JWKS 请求的超时时间，单位为秒，取值范围为 1～30 秒。 | 1 |
| ttl | integer | 缓存有效期。 | 3600 |
| prefix | string | 认证信息的前缀。 | Bearer |
| jwks | string | JWKS 内容。 | {"keys":[]} |
| users | array | 用户认证配置列表。 |  |
|  | object |  |  |
| username | string | 用户名。 | demo-user |
| password | string | 用户密码。 | password-\*\*\*\* |
| authConfig | object | 认证配置。 |  |
|  | string | 认证配置。 | demo-value |
