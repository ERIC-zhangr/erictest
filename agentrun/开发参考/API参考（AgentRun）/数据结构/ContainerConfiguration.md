# ContainerConfiguration

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-containerconfiguration
- 更新时间：2026-09-02 11:52:06

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 自定义容器配置 |  |
| image | string | 容器镜像地址 | registry.cn-hangzhou.aliyuncs.com/my-namespace/agent-runtime:latest |
| imageRegistryType | string | 容器镜像的来源类型，支持 ACR（阿里云容器镜像服务）、ACREE（阿里云容器镜像服务企业版）、CUSTOM（自定义镜像仓库） | ACR |
| acrInstanceId | string | 阿里云容器镜像服务（ACR）的实例 ID 或名称 | cri-xxxxx |
| command | array | 沙箱入口点命令（例如：['python3', 'app.py']） | python3,app.py |
|  | string | 入口点命令 | /usr/local/bin/entrypoint.sh |
| registryConfig | [RegistryConfig](RegistryConfig.md) | 自定义镜像仓库的配置信息，当 imageRegistryType 为 CUSTOM 时使用 | {} |
| port | integer | 沙箱运行时监听的端口号 | 5000 |
