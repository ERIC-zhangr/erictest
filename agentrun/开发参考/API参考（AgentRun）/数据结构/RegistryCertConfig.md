# RegistryCertConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-registrycertconfig
- 更新时间：2026-08-22 19:09:51

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 自定义容器镜像仓库的证书配置信息 |  |
| insecure | boolean | 是否跳过 TLS 证书验证，设置为 true 时将不验证镜像仓库的证书 | false |
| rootCaCertBase64 | string | 镜像仓库的根 CA 证书 Base64 编码，用于自签名证书的验证 | cm9vdF9jYV9jZXJ0X2Jhc2U2NA== |
