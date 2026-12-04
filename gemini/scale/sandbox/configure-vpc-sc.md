---
title: "配置具有沙盒的 VPC Service Controls 和 Private Service Connect"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc?hl=zh-cn
---

使用 [Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn) (PSC-E / PSC-I) 控制 Agent Platform 沙盒的私有入站流量和互联网出站流量。这些控制措施使沙盒在边界内或无边界的情况下符合 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn) 的要求。

> **注意：**如需了解 VPC Service Controls 如何应用于更广泛的 Agent Runtime 和其他 Agent Platform 服务，请参阅[将 VPC Service Controls 与 Agent Platform 搭配使用](../../machine-learning/general/vpc-service-controls.md)。

## 概览

借助 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn)，您可以定义服务边界来隔离 Google Cloud 资源，从而降低数据渗漏风险。Gemini Enterprise Agent Platform 沙盒为您的智能体提供了一个安全、隔离的计算环境，用于运行不受信任的代码、驱动网络浏览器（计算机使用）或执行自定义容器映像。沙盒会公开一个交互式数据平面并发出出站调用，因此它受两个 Private Service Connect 控制措施的约束：专用入站流量 (PSC-E) 和出站流量控制 (PSC-I)。

在边界内运行沙盒时，以下内容会在边界内受到保护：

- 智能体在沙盒会话期间读取或写入的数据（沙盒磁盘上的文件、内存中的状态）。
- 沙盒[快照](manage-snapshots.md)，用于捕获磁盘和内存中状态，并自动存储在 Cloud Storage 存储桶中。
- 与沙盒数据平面交换的请求和响应（例如，计算机使用命令和屏幕截图）。
- 从 Artifact Registry 中拉取的自定义容器映像。
- 沙盒对 Google API（例如 Cloud Storage 或 Agent Platform）发出的调用。

您也可以在不设置 VPC Service Controls 边界的情况下设置入站和出站流量控制，因为 PSC-E（专用入站流量）和 PSC-I（出站流量）可使沙盒符合 VPC Service Controls 的要求。如需在不使用 VPC Service Controls 边界的情况下设置入站和出站流量，请跳至[使用 Private Service Connect 接口 (PSC-I) 控制沙盒出站流量](../../index.md#control-egress)。

## 限制和注意事项

为沙盒配置 VPC Service Controls 和 Private Service Connect 时，请注意以下限制和安全边界：

- **没有内置沙盒网域许可清单**：沙盒和 `SandboxEnvironmentTemplate` 资源没有内置网域许可清单字段。在没有 `network_attachment` 的情况下，在 `egress_control_config` 上启用 `internet_access: True` 会授予对公共 IP 地址（`0.0.0.0/0`，不包括专用 RFC 1918 范围和 `169.254.0.0/16` 元数据范围）的不受限出站访问权限。如需按域名 (FQDN)、网址或 IP 地址限制出站连接，您必须使用 Private Service Connect 接口 (`network_attachment`) 将沙盒出站流量桥接到 VPC，并使用 Cloud Next Generation Firewall (Cloud NGFW) 或 Secure Web Proxy (Secure Web Proxy) 在 VPC 中强制执行过滤。
- **单个使用方项目用于专用入站流量**：最多可为一个使用方项目启用专用入站流量 (PSC-E)，该项目必须与沙盒运行所在的用户项目相同。
- **DNS 解析和反隧道**：当出站流量桥接到 VPC 时，仅支持通过 Cloud DNS 对等互连 (`dns_peering_configs`) 进行专用域名解析；公共 DNS 转发会被停用，以防止 DNS 隧道渗漏。
- **Cloud Audit Logs 和网络威胁检查**：Cloud Audit Logs 会记录控制平面生命周期调用和数据平面执行 RPC（`ExecuteSandboxEnvironment`、`BidiExecuteSandboxEnvironment` 和 `AuthorizeSandboxEnvironmentAccess`），而对于受 VPC Service Controls 保护的资源，请求和响应载荷日志记录不可用。容器内的各个子进程和网络套接字不会记录在 Cloud Audit Logs 中；如需检查出站连接并检测网络威胁，请在 VPC 中启用 VPC 流日志、Cloud NGFW 规则日志记录、Cloud DNS 查询日志记录和 Secure Web Proxy 日志。
- **沙盒内隔离身份**：沙盒内的代码在无特权的租户身份下运行，该身份在您的项目中没有任何 Identity and Access Management (IAM) 角色，不继承父级智能体的[智能体身份](../runtime/agent-identity.md)或服务账号，也无法向 Compute Engine 元数据服务器 (`169.254.169.254:80`) 查询凭据。如需了解详情，请参阅[执行身份和凭证边界](../sandbox.md#execution-identity)。
- **边界访问权限级别**：除非调用方与边界上的访问权限级别匹配，否则系统会拒绝来自边界外的程序化访问和控制台访问。

## 准备工作

在为沙盒配置 VPC Service Controls 或 Private Service Connect 之前，请先完成以下前提条件：

- 创建或确定包含您的项目的 VPC Service Controls [服务边界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters?hl=zh-cn)。为了让沙盒受到 VPC Service Controls 边界的保护，您的 Google Cloud 项目必须在创建沙盒之前位于边界内。
- 在项目中启用 Agent Platform API (`aiplatform.googleapis.com`)。
- 在运行沙盒的区域中有一个 VPC 网络。
- 确认您拥有所需的角色：

  - 边界的 [Access Context Manager Admin](https://docs.cloud.google.com/vpc-service-controls/docs/access-control?hl=zh-cn#required_roles) 角色
  - 拥有网络连接的项目中的 Compute Network Admin (`roles/compute.networkAdmin`) 角色。

## 将 Agent Platform 添加到服务边界

将 Agent Platform API 添加到 VPC Service Controls 边界中的受限服务列表。这可以保护 Agent Platform（包括沙盒控制平面），并阻止通过公共互联网访问 API，除非调用方具有[访问权限级别](https://docs.cloud.google.com/vpc-service-controls/docs/use-access-levels?hl=zh-cn)。

1. 在 Google Cloud 控制台中打开 **VPC Service Controls**，然后修改边界。
2. 在**受限服务**下，添加 **Agent Platform API** (`aiplatform.googleapis.com`)。
3. 确保沙盒使用的依赖项位于同一边界内，通常为 **Cloud Storage** (`storage.googleapis.com`) 和 **Artifact Registry**（`artifactregistry.googleapis.com`，用于自定义容器映像）。系统会自动为您处理快照存储。
4. 如需恢复边界外受信任用户（例如公司网络中的用户）的访问权限，请为边界附加访问权限级别。

## 可选：配置对 Google API 的专用访问权限

在 VPC Service Controls 边界内，沙盒通过受限虚拟 IP 地址 (VIP) 以私密方式访问 Google API。从您自己的 VPC 和本地网络，也使用受限 VIP，这样请求就不会通过公共互联网传输：

- 将 `*.googleapis.com` 路由到受限 VIP `199.36.153.4/30`，并在调用 Google API 的子网上启用[专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/private-google-access?hl=zh-cn)。
- 为 `googleapis.com`（如果您拉取映像，则为 `pkg.dev`/`gcr.io`）创建 Cloud DNS 专用区域，这些区域会解析为受限 VIP。

> **注意：**如果您使用 Google API 的 Private Service Connect，则可以定义自定义端点 IP 和 DNS 名称。请参阅[配置适用于 Google API 的 Private Service Connect](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis?hl=zh-cn)。

## 使用 Private Service Connect 接口 (PSC-I) 控制沙盒出站流量

由于沙盒不包含内置网域许可清单设置，因此每当您需要将出站网域 (FQDN) 列入许可清单、过滤网址或让沙盒访问专用服务时，请使用 Private Service Connect 接口 (PSC-I)。PSC-I 会将所有沙盒出站流量桥接到您的 VPC 中，以便您可以使用自己的 VPC 安全控制措施来管理和记录这些流量，无论您的项目是否位于 VPC Service Controls 边界内。

此步骤中的每个资源都是在拥有沙盒的用户项目或其共享 VPC 宿主项目中创建的。出站流量会定向到您在模板中设置的单个 VPC 网络和网络连接。

### 创建网络连接

为沙盒创建网络连接：

```bash
# A dedicated subnet for the PSC interface (minimum /28)
gcloud compute networks subnets create sandbox-psc-subnet \
    --network=YOUR_VPC \
    --range=10.0.0.0/28 \
    --region=REGION

# The network attachment the sandbox connects into
gcloud compute networks network-attachments create sandbox-egress-na \
    --region=REGION \
    --connection-preference=ACCEPT_AUTOMATIC \
    --subnets=sandbox-psc-subnet
```

### 从沙盒模板中引用附件

在 `SandboxEnvironmentTemplate` 上设置出站流量字段，以便沙盒通过 VPC 路由出站流量：

```python
from vertexai import Client

client = Client(project="PROJECT_ID", location="REGION",
                http_options={"api_version": "v1beta1"})

templates = client.agent_engines.sandboxes.templates
op = templates.create(
    name=agent_instance_name,
    display_name="cu-vpcsc-template",
    config={
        "custom_container_environment": {
            "custom_container_spec": {"image_uri": "IMAGE_URI"},
            "ports": [{"port": 8080, "protocol": "TCP"}],
        },
        "egress_control_config": {
            "internet_access": True, # Enables outbound access from the sandbox. With VPC-SC, that traffic is bridged into your VPC.
            "customer_vpc_network":
                "projects/PROJECT_ID/global/networks/YOUR_VPC", # The VPC network in your project that egress is bridged into. Checked by VPC-SC at creation time.
            "network_attachment":
                "projects/PROJECT_ID/regions/REGION/networkAttachments/sandbox-egress-na", # The network attachment that accepts the sandbox's PSC interface.
        },
    },
)
```

PSC 接口会构建通往 VPC 的专用路径，并且在启用 `internet_access` 后，平台会自动将沙盒的出站流量引导至该路径。

如需设置和管理 VPC 的出站路径，请确定您需要互联网出站流量还是仅限专用出站流量：

- [**互联网出站流量：**](../../index.md#set-up-internet-egress)对于互联网出站流量，需要使用 Cloud NAT，并使用 Cloud Next Generation Firewall (Cloud NGFW) 规则或 Secure Web Proxy 进行目标控制。
- [**仅限私有出站流量**](../../index.md#setup-private-egress)（访问 VPC 或本地网络中的服务，不访问互联网）：不需要 Cloud NAT。您只需要路由、防火墙规则和 DNS 对等互连。

#### 设置互联网出站流量并管理目标位置

沙盒通过内部 (RFC 1918) 地址进入您的 VPC，因此需要 [Cloud NAT](https://docs.cloud.google.com/nat/docs/overview?hl=zh-cn) 才能访问互联网。如果您的目标位置按来源 IP 地址列入许可名单，请预留静态出站 IP 地址。

```bash
# Reserve a static egress IP (optional, for destination-side allow-listing)
gcloud compute addresses create sandbox-egress-ip --region=REGION

# Cloud Router + NAT for the region, scoped to the PSC subnet
gcloud compute routers create sandbox-egress-router \
    --network=YOUR_VPC --region=REGION

gcloud compute routers nats create sandbox-egress-nat \
    --router=sandbox-egress-router --region=REGION \
    --nat-external-ip-pool=sandbox-egress-ip \
    --nat-custom-subnet-ip-ranges=sandbox-psc-subnet
```

如需限制沙盒在流量通过 VPC 时可以访问的目的地，请选择所需的控制级别：

- [**Cloud NGFW**](https://docs.cloud.google.com/firewall/docs/about-firewalls?hl=zh-cn)（网络级）：包含允许规则（支持 FQDN 对象）的全球网络防火墙政策，以及针对其他所有流量的默认拒绝规则：

  ```bash
  gcloud compute network-firewall-policies create sandbox-egress-policy --global

  # Allow only the destinations your agent needs (by FQDN)
  gcloud compute network-firewall-policies rules create 1000 \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --direction=EGRESS --action=allow --layer4-configs=tcp:443 \
      --dest-fqdns=api.partner.example.com

  # Default-deny the rest of egress
  gcloud compute network-firewall-policies rules create 65000 \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --direction=EGRESS --action=deny --layer4-configs=all \
      --dest-ip-ranges=0.0.0.0/0

  gcloud compute network-firewall-policies associations create \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --network=YOUR_VPC
  ```
- [**Secure Web Proxy**](https://docs.cloud.google.com/secure-web-proxy/docs/overview?hl=zh-cn)（应用/L7）：在 VPC 中部署 Secure Web Proxy 作为出站流量检查点，以实现感知 TLS 的每网址政策，并通过它路由 PSC 子网的出站流量。

> **注意：**如需监控出站连接并检测沙盒内部的潜在威胁或数据渗漏尝试，请在允许和拒绝规则上启用[防火墙规则日志记录](https://docs.cloud.google.com/firewall/docs/using-firewall-rules-logging?hl=zh-cn) (`--enable-logging`)，在 `sandbox-psc-subnet` 上启用 [VPC 流日志](https://docs.cloud.google.com/vpc/docs/flow-logs?hl=zh-cn)，并在 Secure Web Proxy 中启用访问日志记录。

#### 设置为仅限私有出站流量

如果沙盒只需要 VPC 或本地中的专用服务，请确保您的 VPC 有一条通往目的地的路由，使用来自 PSC 子网 (`10.0.0.0/28`) 的出站流量防火墙规则允许该路由，并[通过 DNS 对等互连解析服务名称](https://docs.cloud.google.com/dns/docs/zones/zones-overview?hl=zh-cn#peering_zones)。

### 设置 DNS 对等互连

通过 VPC 而非公共解析器为沙盒提供域名解析（这也会阻止 DNS 隧道渗漏）。在 VPC 中创建一个 Cloud DNS 专用区域，其中包含沙盒所需的记录，然后配置 [DNS 对等互连](https://docs.cloud.google.com/dns/docs/zones/zones-overview?hl=zh-cn#peering_zones)，以便沙盒解析该区域中的名称。

### 向服务代理授予访问权限（共享 VPC）

如果网络连接所在的项目（项目 A）与运行沙盒的项目（项目 B）不同，请向项目 B 的 Agent Platform 服务代理授予项目 A 的 Compute Network User 角色：

```bash
# Agent Platform service agent of the project that runs the sandbox
service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com

# On the project that owns the network attachment
gcloud projects add-iam-policy-binding NETWORK_PROJECT_ID \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkUser"
```

替换以下内容：

- `PROJECT_NUMBER`：运行沙盒的项目的项目编号。
- `NETWORK_PROJECT_ID`：拥有网络连接的项目的 ID。

## 使用 Private Service Connect (PSC-E) 启用专用入站流量

交互式工作负载会公开客户端必须连接到的数据平面。通过 VPC 中的专用 Private Service Connect 端点 (PSC-E) 而不是通过公共互联网访问该数据平面。

### 声明允许的使用方项目

在模板上设置入站流量配置，并允许使用方项目进行连接。只有运行沙盒的同一用户项目才能通过专用入站流量访问沙盒 VPC。

从同一项目中的 VPC 连接到沙盒：

```python
config = {
    # ...custom_container_environment, egress_control_config...
    "ingress_control_config": {
        "private_service_connect_config": {
            # Must be the same project the sandbox runs in.
            "enable_private_service_connect": True,
        }
    },
}
```

### 在 VPC 中创建 PSC 端点

创建沙盒后，从其连接信息中读取服务连接：

```python
# The sandbox returns a service attachment to connect to
service_attachment = sandbox.connection_info.service_attachment
```

然后，在 VPC 中预留一个内部 IP 地址，并创建一条指向服务连接的转发规则（PSC 端点）：

```bash
# Reserve an internal IP and create the PSC endpoint
gcloud compute addresses create sandbox-ingress-ip \
    --region=REGION --subnet=YOUR_SUBNET

gcloud compute forwarding-rules create sandbox-ingress-ep \
    --region=REGION \
    --network=YOUR_VPC \
    --address=sandbox-ingress-ip \
    --target-service-attachment=SERVICE_ATTACHMENT_URI
```

该项目 VPC 中的客户端（或可通过该 VPC 访问的客户端）现在可以通过端点的专用 IP 连接到沙盒（例如，通过沙盒 WebSocket 或 CDP 端口连接的客户端）。

## 后续步骤

如需继续配置和保护沙盒，请参阅以下资源：

- 阅读[沙盒概览](../sandbox.md)和[自定义容器 (BYOC)](custom-containers.md)。
- 了解 [Private Service Connect 接口如何与 Agent Runtime 搭配使用](../runtime/private-service-connect-interface.md)。
- 查看 [VPC Service Controls 问题排查](https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting?hl=zh-cn)。
- 如需了解端到端出站流量，请参阅 [Agent Engine PSC 接口 Codelab](https://codelabs.developers.google.com/agent-engine-psc-interface-private?hl=zh-cn)。
