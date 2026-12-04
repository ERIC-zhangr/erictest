当运行时的网络配置方式为“私网访问”（即运行时可被访问的网络类型为私网）时，您可以在详情页查看该运行时关联的 VPC 和子网 ID 信息，并跳转至子网详情页获取子网网段（IPv4 CIDR）等网络参数，用于在数据库等目标服务中配置访问白名单，以便放行来自该私网环境的访问请求。

## 前提条件

已创建运行时，并在创建时配置为“私网访问”，操作详情参见[创建运行时（控制台）](https://docs.volcengine.com/docs/86681/1844831)。

## 操作步骤

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标运行时名称，进入详情页。

4. 在详情页的“基本信息”页签，查看子网 ID 信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_de6fc4cda046a0f6fe8aa09d9a5479f3.png)

5. 单击目标子网，跳转至对应子网详情页获取更详细的子网信息（例如 IPv4 CIDR）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a8125ab0dfcf3bdc38455d0876b7b6db.png)
