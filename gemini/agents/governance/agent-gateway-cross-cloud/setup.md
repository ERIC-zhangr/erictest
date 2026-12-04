---
title: "为跨云设置 Agent Gateway"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **申请访问权限：**
> Agent Gateway for 跨云 现已推出有限预览版。如需使用此功能，请填写[访问权限申请表单](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。

本指南介绍了如何在标准 Kubernetes 集群上部署 Agent Gateway for 跨云，以便将 Gemini Enterprise Agent Platform 治理功能扩展到您的环境。如需简要了解三平面架构，请参阅[跨云 Agent Gateway 概览](overview.md)。

## 准备工作

在开始之前，请确保您具备以下各项：

- 符合 Cloud Native Computing Foundation (CNCF) 要求的 Kubernetes 集群。
- 集群中配置的现有服务网格或网络栈。
- 通过 HTTPS（TCP 端口 `443`）从集群到 Google Cloud API 的出站网络连接。
- 已安装 Google Cloud CLI 591.0.0 版或更高版本。如需更新到最新版本，请运行 `gcloud components update`。
- 您需要在 Google Cloud 项目中拥有 Identity and Access Management (IAM) 角色，才能启用 API、创建工作负载身份池和提供方，以及授予 IAM 角色。

## 启用 API 并注册集群

启用必需的 Google Cloud API，然后注册外部集群。

### 启用所需的 API

如需启用 Agent Gateway for 跨云 所需的 API，请运行以下命令：

```
gcloud services enable \
    agentregistry.googleapis.com \
    apphubendpoint.googleapis.com \
    cloudresourcemanager.googleapis.com \
    cloudtrace.googleapis.com \
    iam.googleapis.com \
    iamcredentials.googleapis.com \
    iap.googleapis.com \
    logging.googleapis.com \
    modelarmor.googleapis.com \
    monitoring.googleapis.com \
    networkservices.googleapis.com \
    serviceextensions.googleapis.com \
    sts.googleapis.com \
    telemetry.googleapis.com \
    trafficdirector.googleapis.com \
    --project=PROJECT_ID
```

将 `PROJECT_ID` 替换为您的Google Cloud 项目的 ID。

### 提取 Kubernetes API 服务器公钥

如需注册集群，您需要集群用于对服务账号令牌进行签名的公钥。如需提取公钥，请执行以下操作：

1. 将当前的 `kubectl` 上下文设置为要注册的集群。
2. 检索集群的 JSON Web 密钥集 (JWKS)，然后将第一个 RSA 密钥转换为名为 `pubkey.pem` 的公钥文件：

   ```
   kubectl get --raw /openid/v1/jwks > cluster-jwks.json

   N_HEX=$(jq -r '[.keys[] | select((.kty // "" | ascii_upcase) == "RSA" and (.n // "") != "" and (.e // "") != "")][0].n | gsub("-";"+") | gsub("_";"/") | . + ("==="[:(4 - length % 4) % 4])' cluster-jwks.json | base64 -d | od -An -tx1 | tr -d ' \n')
   E_HEX=$(jq -r '[.keys[] | select((.kty // "" | ascii_upcase) == "RSA" and (.n // "") != "" and (.e // "") != "")][0].e | gsub("-";"+") | gsub("_";"/") | . + ("==="[:(4 - length % 4) % 4])' cluster-jwks.json | base64 -d | od -An -tx1 | tr -d ' \n')

   openssl asn1parse -genconf <(printf "asn1=SEQUENCE:rsa_key\n[rsa_key]\nmodulus=INTEGER:0x%s\nexponent=INTEGER:0x%s\n" "$N_HEX" "$E_HEX") -noout -out /dev/stdout \
     | openssl rsa -RSAPublicKey_in -inform DER -pubout -out pubkey.pem
   ```

   这些命令需要 Bash shell 以及 `jq` 和 `openssl` 实用程序。

### 注册集群

如需注册集群，请执行以下操作：

1. 检索集群的 OpenID Connect (OIDC) 颁发者网址：

   ```
   kubectl get --raw /.well-known/openid-configuration | jq -r '.issuer'
   ```

   输出是集群的 Kubernetes API 服务器的 `--service-account-issuer` 标志的值。此值可能与 Kubernetes API 服务器的外部网址不同。完整复制输出内容。请勿添加或移除尾部斜杠。
2. 注册集群：

   ```
   gcloud alpha network-services registered-clusters create CLUSTER_NAME \
       --project=PROJECT_ID \
       --location=LOCATION \
       --oidc-issuer-url=OIDC_ISSUER_URL \
       --api-server-public-key="$(cat pubkey.pem)"
   ```

   替换以下内容：

  - `CLUSTER_NAME`：已注册集群的名称。
  - `PROJECT_ID`：您的 Google Cloud项目的 ID。
  - `LOCATION`：已注册集群的 Google Cloud 区域，例如 `us-central1`。
  - `OIDC_ISSUER_URL`：您在上一步中检索到的确切颁发者网址。网址必须以 `https://` 开头。

### 防止意外删除资源

在跨云工作负载处于活跃状态时删除 Google Cloud 项目或取消注册已注册的集群，会断开集群内控制器的连接并中断政策强制执行。为防止 Google Cloud 资源被意外删除，请采取以下保护措施：

- **使用安全锁保护 Google Cloud 项目**：对托管已注册集群、[Agent Registry](../../../govern/agent-registry.md) 和联合身份池的Google Cloud 项目应用[项目安全锁](https://docs.cloud.google.com/resource-manager/docs/project-liens?hl=zh-cn)，以防止项目被意外删除，直到所有跨云集群都已停用。
- **限制破坏性 IAM 权限**：将可删除已注册集群或网关资源（例如 `networkservices.registeredClusters.delete` 和 `networkservices.agentGateways.delete`）的权限限制为专用平台管理员角色。
- **保留 Kubernetes 资源终结器**：请勿移除由 `agent-governance-cross-cloud-controller` 控制器管理的集群内自定义资源上的终结器。终结器可确保在移除本地集群资源之前，干净地取消预配相应的 Google Cloud 控制平面注册。
- **在移除控制器之前删除自定义资源**：在卸载 `agent-governance-cross-cloud` Helm 图表或删除 Kubernetes 集群之前，请删除所有 `GCPExtensionBinding` 和 `GCPAgentGateway` 自定义资源，并等待删除完成。如果您先移除控制器，则相应的 Agent Gateway 资源会在 Network Services 中保持孤立状态。孤立的网关会阻止删除智能体连接模板和已注册的集群。

## 配置工作负载身份联合

Agent Gateway for 跨云 的集群内组件（`agent-governance-cross-cloud-controller` 控制器、遥测收集器和代理）使用工作负载身份联合向Google Cloud API 进行身份验证。每个组件都会将其 Kubernetes 服务账号 (KSA) 令牌交换为联合访问令牌。您可以直接向这些联合身份授予 IAM 角色，因此无需在集群中创建Google Cloud 服务账号或存储服务账号密钥。

与每个代理一起运行的 Agent Identity Runtime (AIR) 边车使用工作负载身份池为代理工作负载提供 SPIFFE 身份。这些身份是代理的[代理身份](../../../govern/agent-identity-overview.md)。Model Armor 和 IAP 政策通过代理的代理身份（而非集群内组件的联合身份）来识别代理。如需了解主账号格式，请参阅[识别智能体主体](enforce-policies.md#identify-agent-principal)。

> **重要提示：**请勿向工作负载身份池中的代理工作负载命名空间或代理 Kubernetes 服务账号授予 Google Cloud项目 IAM 角色。只有专用控制平面命名空间 (`geap-system`) 和专用网关命名空间会收到 Google Cloud IAM 角色绑定。请勿在这些命名空间中运行任何其他工作负载。智能体工作负载仅将其 Kubernetes 服务账号令牌交换为受 IAP 和 Model Armor 政策约束的有范围限制的智能体身份。

### 创建工作负载身份池和提供商

如需为集群创建工作负载身份池和 OIDC 提供方，请执行以下操作：

1. 如果集群的 OIDC 颁发者网址无法公开访问，请将集群的 JSON Web 密钥集 (JWKS) 保存到文件中：

   ```
   kubectl get --raw /openid/v1/jwks > cluster-jwks.json
   ```

   当您向提供方提供 JWKS 时， Google Cloud 可以验证 KSA 令牌，而无需连接到集群的 OIDC 颁发者。
2. 创建工作负载身份池：

   ```
   gcloud iam workload-identity-pools create POOL_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="POOL_DISPLAY_NAME"
   ```
3. 在池中创建 OIDC 提供方：

   ```
   gcloud iam workload-identity-pools providers create-oidc PROVIDER_ID \
       --project=PROJECT_ID \
       --location=global \
       --workload-identity-pool=POOL_ID \
       --issuer-uri=OIDC_ISSUER_URL \
       --jwk-json-path=cluster-jwks.json \
       --attribute-mapping="google.subject=assertion.sub,attribute.namespace=assertion['kubernetes.io']['namespace'],attribute.service_account=assertion['kubernetes.io']['serviceaccount']['name']"
   ```

   > **注意：**如果集群的 OIDC 颁发者网址无法公开访问，则必须指定 `--jwk-json-path` 标志。如果颁发者可公开访问，您可以省略该标志， Google Cloud 会从颁发者处检索 JWKS。

   请勿指定 `--allowed-audiences` 标志。跨云组件会为默认受众群体（即提供方的完整资源名称：`//iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID`）请求令牌。

替换以下内容：

- `POOL_ID`：工作负载身份池的 ID。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `POOL_DISPLAY_NAME`：池的显示名称。
- `PROVIDER_ID`：OIDC 提供方的 ID。
- `OIDC_ISSUER_URL`：您在[注册集群](../../../index.md#register-cluster)时检索到的确切 OIDC 颁发者网址。此值必须与您传递给 `--oidc-issuer-url` 的值匹配，包括它是否以尾部斜杠结尾。

## 部署控制平面

使用提供的 Helm 图表在 `geap-system` 命名空间中部署集群内控制器 `agent-governance-cross-cloud-controller` 和遥测收集器。

### 确保控制器连接正常

确保您的集群防火墙、代理、出站流量规则和网络政策允许以下连接性：

- **Google Cloud API**：`agent-governance-cross-cloud-controller` 控制器 Pod 和遥测收集器必须在 TCP 端口 `443` 上具有到 `*.googleapis.com` 的出站 HTTPS 和 gRPC 连接。
- **Kubernetes API 服务器**：控制器 Pod 必须能够访问 Kubernetes API 服务器，以监控 Kubernetes 服务、工作负载和自定义资源。
- **所有命名空间中的智能体工作负载**：控制器 Pod 必须能够调用集群中任何命名空间中的智能体和 MCP 服务器 Pod。控制器会从每个智能体工作负载中提取智能体卡片，以便在 Agent Registry 中注册智能体。

### 向控制器和遥测收集器授予 IAM 角色

向在 `geap-system` 命名空间中运行的 `agent-governance-cross-cloud-controller` 控制器和遥测收集器的联合身份授予 IAM 角色：

- 卫星运营商 (`roles/networkservices.satelliteOperator`)
- Cloud Telemetry Writer (`roles/telemetry.writer`)

> **注意：**`geap-system` 命名空间中的每个 Kubernetes 服务账号都会收到这些 IAM 角色。您必须专门为 Agent Gateway for 跨云 的控制平面和遥测组件预留 `geap-system`：
>
>
> - 请勿在 `geap-system` 中部署智能体工作负载、MCP 服务器或其他应用 Pod。
> - 将 Kubernetes RBAC 权限限制为在 `geap-system` 中创建或修改 Pod、Deployment、服务账号和 Secret，仅限受信任的集群管理员。
> - 在 `geap-system` 中的 `default` 服务账号上设置 `automountServiceAccountToken: false`。

如需授予这些角色，请运行以下命令：

```
for ROLE in \
    roles/networkservices.satelliteOperator \
    roles/telemetry.writer; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --role="${ROLE}" \
      --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.namespace/geap-system"
done
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `PROJECT_NUMBER`：您的 Google Cloud 项目编号。
- `POOL_ID`：[工作负载身份池](../../../index.md#create-pool-provider)的 ID。

### 安装控制平面 Helm 图表

如需安装控制平面，请执行以下操作：

1. 在 `geap-system` 命名空间中安装 `agent-governance-cross-cloud` Helm 图表：

   > **重要提示：**您必须在 `geap-system` 命名空间中安装控制平面。控制平面不支持其他命名空间，并且您在上一部分中授予的 IAM 角色绑定仅适用于 `geap-system`。请勿更改 `--namespace` 标志的值。

   ```
   helm upgrade --install agent-governance-cross-cloud \
       oci://gcr.io/gke-release/agent-governance-cross-cloud \
       --version 0.1.1-preview \
       --namespace geap-system \
       --create-namespace \
       --set gcp.projectId=PROJECT_ID \
       --set-string gcp.projectNumber=PROJECT_NUMBER \
       --set-string gcp.orgId=ORGANIZATION_ID \
       --set gcp.location=LOCATION \
       --set gcp.registeredCluster=CLUSTER_NAME \
       --set gcp.workloadIdentityPool=POOL_ID \
       --set gcp.identityProvider=PROVIDER_ID
   ```

   替换以下内容：

   如果集群的节点有污点（例如，大多数云服务提供商 [包括 Google Cloud、AWS 和 Azure] 上的 arm64 节点），请在 `k8s.tolerations` Helm 值中设置 Pod 容忍度。容忍度适用于控制器、OpenTelemetry (OTel) 收集器以及控制器创建的网关部署。例如，将以下内容保存为 `tolerations-values.yaml`，然后将 `--values tolerations-values.yaml` 添加到前面的命令中：

   ```
   k8s:
     tolerations:
     - key: "kubernetes.io/arch"
       operator: "Equal"
       value: "arm64"
       effect: "NoSchedule"
   ```

   > **注意：**请先设置容忍度，然后再创建 `GCPAgentGateway` 资源。运行 `helm upgrade` 会更新控制器和 OTel 收集器部署，但控制器不会更新现有网关部署。如果您在创建网关后添加容忍度，请参阅[向现有网关添加容忍度](../../../index.md#add-tolerations)。

  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `PROJECT_NUMBER`：您的 Google Cloud 项目编号。
  - `ORGANIZATION_ID`：您的Google Cloud 组织的 ID。如果您的项目未与组织关联，请省略 `--set-string gcp.orgId` 标志。
  - `LOCATION`：您[注册集群](../../../index.md#register-cluster)的区域，例如 `us-central1`。
  - `CLUSTER_NAME`：已注册集群的名称。
  - `POOL_ID`：[工作负载身份池](../../../index.md#create-pool-provider)的 ID。
  - `PROVIDER_ID`：[工作负载身份池提供方](../../../index.md#create-pool-provider)的 ID。

2. 等待控制器部署准备就绪：

   ```
   kubectl rollout status deployment/agent-governance-cross-cloud-controller \
       --namespace geap-system --timeout=180s
   ```

## 部署数据平面

通过创建 `GCPAgentGateway` 自定义资源，为跨云代理（Envoy 代理）部署 Agent Gateway。代理会检查流量，并为其管理的工作负载强制执行政策。每个代理都与一个 Agent Identity Runtime (AIR) 边车一起运行，该边车为代理代理 Workload Identity、Secret Discovery Service (SDS) 证书和本地令牌交换。

您必须在不包含智能体工作负载、MCP 服务器或其他应用 Pod 的专用命名空间（例如 `agent-gateway-system`）中部署 Agent Gateway for 跨云。此专用命名空间中的单个网关可以管理整个集群中代理工作负载的出站流量。

### 向网关授予 IAM 角色

向 Agent Gateway 的联合身份授予 IAM 角色，以实现跨云代理。该绑定适用于网关命名空间中的所有 KSA，因此请为每个网关命名空间授予以下角色：

- Traffic Director Client (`roles/trafficdirector.client`)
- App Hub Endpoint Viewer (`roles/apphubendpoint.viewer`)
- Agent Registry Viewer (`roles/agentregistry.viewer`)
- Service Extensions Editor (`roles/serviceextensions.editor`)，可让代理调用 Service Extensions 政策标注

> **注意：**`GATEWAY_NAMESPACE` 中的每个 Kubernetes 服务账号都会收到这些 IAM 角色，并且该命名空间中的 Pod 可以装载网关的 TLS 检查 CA `Secret`。对 `GATEWAY_NAMESPACE` 强制执行以下控制措施：
>
>
> - 请勿在 `GATEWAY_NAMESPACE` 中部署智能体工作负载、MCP 服务器或任何其他非网关 Pod。
> - 限制 Kubernetes RBAC 权限，以便在 `GATEWAY_NAMESPACE` 中创建或修改 Pod、工作负载控制器、服务账号和 Secret，仅限受信任的集群管理员和 `agent-governance-cross-cloud-controller` 服务账号。
> - 在 `GATEWAY_NAMESPACE` 中的 `default` 服务账号上设置 `automountServiceAccountToken: false`。

如需授予这些角色，请运行以下命令：

```
for ROLE in \
    roles/trafficdirector.client \
    roles/apphubendpoint.viewer \
    roles/agentregistry.viewer \
    roles/serviceextensions.editor; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --role="${ROLE}" \
      --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.namespace/GATEWAY_NAMESPACE"
done
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `PROJECT_NUMBER`：您的 Google Cloud 项目编号。
- `POOL_ID`：[工作负载身份池](../../../index.md#create-pool-provider)的 ID。
- `GATEWAY_NAMESPACE`：网关的专用命名空间。此命名空间不得包含代理工作负载。

> **注意：**如果您希望将绑定范围限定为单个网关服务账号，而不是专用网关命名空间，请将 `--member` 设置为 `principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/system:serviceaccount:GATEWAY_NAMESPACE:GATEWAY_NAME`，其中 `GATEWAY_NAME` 是您计划在[创建网关](../../../index.md#create-gateway)时为网关指定的名称。

### 创建代理连接模板

每个网关都引用一个代理连接模板，该模板是引用[已注册集群](../../../index.md#register-cluster)的Google Cloud 资源。您无需为每个网关创建单独的模板：您可以将多个网关映射到单个模板。您还可以为同一集群创建多个模板。

如果您已经有要使用的集群代理连接模板，请跳到[创建网关](../../../index.md#create-gateway)。

如需创建代理连接模板，请执行以下操作：

1. 将以下模板定义保存为 `act.yaml`：

   ```
   description: "Agent connectivity template for CLUSTER_NAME"
   agentCompute: K8S
   registeredCluster: "projects/PROJECT_ID/locations/LOCATION/registeredClusters/CLUSTER_NAME"
   ```
2. 导入模板：

   ```
   gcloud alpha network-services agent-connectivity-templates import ACT_NAME \
       --project=PROJECT_ID \
       --location=LOCATION \
       --source=act.yaml
   ```

替换以下内容：

- `CLUSTER_NAME`：[已注册集群](../../../index.md#register-cluster)的名称。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：您[注册集群](../../../index.md#register-cluster)的区域。
- `ACT_NAME`：代理连接模板的名称。

### 创建网关

如需创建网关，请执行以下操作：

1. 如果网关命名空间尚不存在，请创建该命名空间：

   ```
   kubectl create namespace GATEWAY_NAMESPACE
   ```

   将 `GATEWAY_NAMESPACE` 替换为您在[向网关授予角色](../../../index.md#grant-gateway-roles)时使用的网关专用命名空间。
2. 将以下清单保存为 `agent-gateway.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPAgentGateway
   metadata:
     name: GATEWAY_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     agentConnectivityTemplateUri: "projects/PROJECT_ID/locations/LOCATION/agentConnectivityTemplates/ACT_NAME"
   ```

   替换以下内容：

  - `GATEWAY_NAME`：网关的名称。
  - `GATEWAY_NAMESPACE`：您在[向网关授予角色](../../../index.md#grant-gateway-roles)时使用的网关专用命名空间。
  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `LOCATION`：代理连接模板的区域。此区域必须与您[注册集群](../../../index.md#register-cluster)的区域一致。
  - `ACT_NAME`：[代理连接模板](../../../index.md#create-act)的名称。

3. 应用清单：

   ```
   kubectl apply -f agent-gateway.yaml
   ```
4. 等待网关部署完毕并准备就绪：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpagentgateway/GATEWAY_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

   网关准备就绪后，该命令会返回 `gcpagentgateway.networkservices.googleapis.com/GATEWAY_NAME condition met`。

   > **注意：**在网关开始接受端口 `8443` 上的连接之前，`Reconciled` 条件最多可能需要两分钟才能变为 `True`。在此期间，对网关的请求会失败并显示连接错误。请等待一段时间，然后再发送流量或重试失败的请求。
5. 配置服务网格，以通过网关转发智能体出站流量，例如大语言模型 (LLM)、Model Context Protocol (MCP) 和 Agent-to-Agent (A2A) 请求。

### 向现有网关添加容忍度

如果您在创建 `GCPAgentGateway` 资源后添加 `k8s.tolerations` Helm 值，请执行以下操作，以便控制器使用新的容忍度重新创建网关部署：

1. 使用 `--values tolerations-values.yaml` 运行[安装控制平面 Helm 图表](../../../index.md#install-control-plane)中的 `helm upgrade --install` 命令。
2. 删除现有网关部署：

   ```
   kubectl delete deployment GATEWAY_NAME \
       --namespace GATEWAY_NAMESPACE
   ```

   对集群中的每个网关重复此步骤。
3. 重启控制器，以便其重新创建网关部署：

   ```
   kubectl rollout restart deployment/agent-governance-cross-cloud-controller \
       --namespace geap-system
   ```

此过程不会影响 Google Cloud `AgentGateway` 资源或任何附加的 `GCPExtensionBinding` 资源。通过网关的出站流量会中断，直到控制器重新创建网关部署。

### 允许与 Google API 建立出站连接

确保跨云代理 Pod 的 Agent Gateway 具有通过 TCP 端口 `443` 到 `*.googleapis.com` 的出站 HTTPS 和 gRPC 连接。

## 配置 TLS 检查

配置传输层安全协议 (TLS) 检查，以确保 Agent Gateway for cross-cloud 可以检查和管理出站流量。

### 保护 TLS 检查 CA 密钥

Agent Gateway for cross-cloud 使用根证书授权机构 (CA) 颁发其在检查出站 TLS 流量时提供的证书。控制器在启动时会创建此 CA。CA 及其私钥存储在两个命名空间的 Kubernetes `Secret` 资源中：控制器命名空间 (`geap-system`) 和网关命名空间，其中部署了用于跨云代理和 AIR 边车的 Agent Gateway。任何可以读取这些 `Secret` 资源的人都可以模拟代理工作负载的外部端点。为保护 CA，请采取以下防护措施：

- **限制对 `Secret` 的 RBAC 访问权限**：将 `geap-system` 和网关命名空间中 `Secret` 资源的 `get`、`list` 和 `watch` 权限限制为仅授予 Agent Gateway for 跨云服务账号和专用平台管理员。`list` 和 `watch` 权限还会公开 `Secret` 内容。
- **隔离控制器和网关命名空间**：可以在命名空间中创建 Pod 的用户可以装载该命名空间中的任何 `Secret`。仅在 `geap-system` 命名空间和网关命名空间中运行 Agent Gateway for 跨云组件。请勿在这些命名空间中部署代理工作负载或其他 Pod。限制在这些命名空间中创建或修改 Pod、Deployment 和其他工作负载资源的权限，仅允许受信任的管理员执行这些操作。
- **加密 `Secret` 静态数据**：为集群的 etcd 数据存储区中的 `Secret` 资源启用[静态加密](https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/)。尽可能使用 [KMS 提供方](https://kubernetes.io/docs/tasks/administer-cluster/kms-provider/)来管理加密密钥。
- **审核对 `Secret` 的访问权限**：启用 [Kubernetes 审计日志记录](https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/)，并监控对 CA `Secret` 的读取访问权限。

## 后续步骤

- [部署和注册跨云代理](deploy-agents.md)
- [强制执行跨云治理政策](enforce-policies.md)
- [配置跨云代理可观测性](observability.md)
