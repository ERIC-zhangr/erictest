# RegistryConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-registryconfig
- 更新时间：2026-08-22 19:10:13

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 自定义容器镜像仓库的配置信息，包括认证、证书和网络配置 |  |
| authConfig | [RegistryAuthConfig](RegistryAuthConfig.md) | 镜像仓库的认证配置信息 | {} |
| certConfig | [RegistryCertConfig](RegistryCertConfig.md) | 镜像仓库的证书配置信息 | {} |
| networkConfig | RegistryNetworkConfig | 镜像仓库的网络配置信息 | {} |
