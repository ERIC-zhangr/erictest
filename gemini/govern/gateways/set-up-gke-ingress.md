---
title: "在 GKE 上设置 Agent Gateway 以实现受控客户端访问"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本文档介绍了如何在 Google Kubernetes Engine (GKE) 上配置 Agent Gateway，以便对 GKE 集群上运行的 AI 智能体和模型上下文协议 (MCP) 服务器进行受管控的客户端访问。

为了保护传入连接，您可以使用 GKE Gateway API 预配区域级应用负载均衡器。配置标准 Gateway 并将其转换为 Agent Gateway 后，您可以使用Google Cloud Model Armor 强制执行基于身份的访问权限控制、限制特定 MCP 工具调用，以及清理传入的提示。

如需保护入站连接，请完成以下步骤：

1. [创建 GKE Gateway](../../index.md#create-gke-gateway)。
2. [将网关转换为 Agent Gateway](../../index.md#turn-gateway-agent)。
3. [使用 Model Armor 配置内容安全](../../index.md#configure-content-security)。
4. [将授权委托给自定义 IDP](../../index.md#delegate-auth-idp)。
5. [验证 Agent Gateway 配置](../../index.md#verify-ingress)。
6. [验证资源状态](../../index.md#verify-status)。

如需详细了解此架构，请参阅 [GKE 上的 Agent Gateway 概览](gke-overview.md)。

## 准备工作

在为受管控的客户端访问配置 Agent Gateway 之前，请完成以下前提条件：

1. 完成 [GKE 上的 Agent Gateway 概览](gke-overview.md#prereqs)中的常见前提条件。
2. 创建代理专用子网。区域级负载均衡器要求每个区域和 VPC 网络有一个活跃的代理专用子网。如果您的网络在您所在区域中已有活跃代理专用子网，则可以跳过此步骤。

   ```bash
   gcloud compute networks subnets create PROXY_SUBNET_NAME \
       --purpose=REGIONAL_MANAGED_PROXY \
       --role=ACTIVE \
       --region=REGION \
       --network=NETWORK \
       --range=10.10.0.0/24
   ```

   替换以下内容：

  - `PROXY_SUBNET_NAME`：子网的名称，例如 `gateway-subnet`。
  - `REGION`：子网的区域。
  - `NETWORK`：您的 VPC 网络的名称。

3. 使用 Kubernetes Secret、Compute SSL 证书或 Certificate Manager 为网关创建证书。
4. 为代理工作负载创建命名空间：

   ```bash
   kubectl create namespace NAMESPACE
   ```

   将 `NAMESPACE` 替换为命名空间的名称，例如 `agent-ns`。
5. 工作负载配置：向 Agent Registry 注册工作负载，并使用 SPIFFE 身份部署工作负载。

  1. 将以下内容保存为 `agent.yaml`，并将其应用于您的集群：

     ```yaml
     apiVersion: v1
     kind: ServiceAccount
     metadata:
       name: KSA_NAME
       namespace: NAMESPACE
     ---
     # nginx config: listen on 8080, answer every method with 200 JSON
     apiVersion: v1
     kind: ConfigMap
     metadata:
       name: nginx-conf
       namespace: NAMESPACE
     data:
       default.conf: |
         server {
           listen 8080;
           location / {
             default_type application/json;
             return 200 '{"backend":"nginx","method":"$request_method","uri":"$request_uri"}\n';
           }
         }
     ---
     # The agent: curl for egress tests + nginx for ingress tests
     apiVersion: apps/v1
     kind: Deployment
     metadata:
       name: AGENT_NAME
       namespace: NAMESPACE
       labels:
         # Identifies the workload as an AI agent
         registry.gke.io/functional-type: "AGENT"
     spec:
       replicas: 1
       selector:
         matchLabels:
           app: AGENT_NAME
       template:
         metadata:
           labels:
             app: AGENT_NAME
           annotations:
             # Indicates that the agent uses Agent Identity
             iam.gke.io/spiffe-identity-type: "agent-identity"
             # To assign an agent identity and per-Pod credentials to a workload
             iam.gke.io/identity: "spiffe://TRUST_DOMAIN/*"
         spec:
           serviceAccountName: KSA_NAME
           containers:
           - name: curl                      # egress: kubectl exec -c curl
             image: curlimages/curl:8.10.1
             command: ["sleep", "infinity"]
           - name: nginx                     # ingress backend on :8080
             image: nginx:1.27
             ports:
             - containerPort: 8080
             volumeMounts:
             - name: conf
               mountPath: /etc/nginx/conf.d
           volumes:
           - name: conf
             configMap:
               name: nginx-conf
     ```

     替换以下内容：

     **注意**：

    - `KSA_NAME`：Kubernetes 服务账号的名称。
    - `NAMESPACE`：服务账号的命名空间。
    - `AGENT_NAME`：代理部署的名称。
    - `TRUST_DOMAIN`：资源层次结构的信任域。对于组织中的项目，请使用 `agents.global.org-ORGANIZATION_ID.system.id.goog`。对于没有组织的项目，请使用 `agents.global.proj-PROJECT_NUMBER.system.id.goog`。

    - 此清单会部署 `curl` 和 `nginx` 容器以进行测试。对于生产部署，请将此部署替换为您的实际 AI 智能体。
    - 如果您要部署 Agent-to-Agent (A2A) 工作负载，则必须在智能体卡片的 `supportedInterfaces` 部分中设置 Agent Gateway（GKE Gateway）的网址。这样可确保使用 Agent Registry 发现您的智能体的客户端通过 Agent Gateway 进行连接。
    - 如果您的代理应用代码需要使用元数据服务器中的绑定令牌直接调用 Google Cloud API，或执行直接代理到代理 (A2A) mTLS 身份验证，您还必须将 `iam.gke.io/inject-podcertificates: "true"` 注解添加到 Pod 模板。

  2. 将清单应用到您的集群：

     ```bash
     kubectl apply -f agent.yaml
     ```

## 创建 GKE Gateway

如需为入站流量建立网络入口点，请部署 `Gateway` 资源。在此预览版期间，您只能使用区域级负载均衡器。您还需要一个 `Service` 和一个 `HTTPRoute`，以将来自网关的传入流量定向到代理工作负载。

1. 将以下清单保存为 `gke-gw-https.yaml`：

   ```yaml
   apiVersion: gateway.networking.k8s.io/v1
   kind: Gateway
   metadata:
     name: my-agent-ingress-gateway
     namespace: NAMESPACE
   spec:
     # gke-l7-regional-external-managed (for regional external HTTP(S) LB)
     # gke-l7-rilb (for regional internal HTTP(S) LB)
     gatewayClassName: gke-l7-regional-external-managed
     listeners:
     - name: https
       protocol: HTTPS
       port: 443
       tls:
         mode: Terminate
         options:
           networking.gke.io/cert-manager-certs: CERTIFICATE_NAME
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: AGENT_NAME
     namespace: NAMESPACE
   spec:
     selector:
       app: AGENT_NAME
     ports:
     - name: http
       port: 8080
       targetPort: 8080
   ---
   apiVersion: gateway.networking.k8s.io/v1
   kind: HTTPRoute
   metadata:
     name: my-agent-route
     namespace: NAMESPACE
   spec:
     parentRefs:
     - name: my-agent-ingress-gateway
     hostnames:
     - HOSTNAME
     rules:
     - backendRefs:
       - name: AGENT_NAME
         port: 8080
   ```

   替换以下内容：

  - `NAMESPACE`：您的代理命名空间。
  - `CERTIFICATE_NAME`：您创建的 Certificate Manager 证书的名称。
  - `AGENT_NAME`：代理部署的名称。
  - `HOSTNAME`：网关的外部主机名。

2. 将清单应用到您的集群：

   ```bash
   kubectl apply -f gke-gw-https.yaml
   ```

## 将网关转换为 Agent Gateway

如需将 Agent Governance 政策应用于传入流量，请创建一个以标准网关为目标的 `GCPAgentGateway` 自定义资源。

1. 将以下清单保存为 `agent-gateway.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPAgentGateway
   metadata:
     name: my-ingress-agentgateway
     namespace: NAMESPACE
   spec:
     targetRefs:
     - group: gateway.networking.k8s.io
       kind: Gateway
       name: my-agent-ingress-gateway
   ```
2. 将清单应用到您的集群：

   ```bash
   kubectl apply -f agent-gateway.yaml
   ```

如需对传入流量强制执行基于身份的访问权限控制，请定义 GCPAuthzPolicy 自定义资源。通过使用此资源，您可以根据确切条件（例如调用客户端的身份或请求的特定 MCP 操作）允许或拒绝流量。如需查看更多示例和配置详情，请参阅[保护网关](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/secure-gateway?hl=zh-cn#auth-policy)。

### 授权特定 MCP 工具调用

如需限制对在 GKE 上运行的 MCP 服务器的入站访问，请应用基于 MCP 特定条件的授权规则。例如，您可以允许客户端仅使用 `tools/list` 方法和特定的只读 `tools/call` 参数。如需强制执行此操作并默认屏蔽对所有其他 MCP 工具的请求，请应用类似于以下内容的政策：

1. 将以下清单保存为 `authz-policy-mcp.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPAuthzPolicy
   metadata:
     name: my-mcp-authz
     namespace: NAMESPACE
   spec:
     enforcementLevel: L7
     targetRefs:
     - group: gateway.networking.k8s.io
       kind: Gateway
       name: my-agent-ingress-gateway
     rules:
     - to:
         operations:
         - mcp:
             methods:
             - name: "tools/list"
             - name: "tools/call"
               params:
               - type: Exact
                 value: "get_weather"
               - type: Exact
                 value: "get_location"
     action: ALLOW
   ```

   将 `NAMESPACE` 替换为您的代理命名空间。
2. 将清单应用到您的集群：

   ```bash
   kubectl apply -f authz-policy-mcp.yaml
   ```

## 使用 Model Armor 配置内容安全

为了防范入站流量中的提示注入和敏感数据泄露，您可以使用 `GCPExtensionBinding` 自定义资源将 Google Cloud Model Armor 绑定到 Agent Gateway。

1. 创建请求和回答清理模板。您可以重复使用在[为 GKE 上的受管控智能体出站访问设置 Agent Gateway](set-up-gke-egress.md#delegate-content-security-model-armor) 中创建的模板，也可以按照[配置 Model Armor](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview?hl=zh-cn) 中的说明创建新模板。
2. 将以下清单保存为 `bind-agent-gateway-to-model-armor.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPExtensionBinding
   metadata:
     name: bind-agent-gateway-to-model-armor
     namespace: NAMESPACE
   spec:
     targetRefs:
       - group: networking.gke.io
         kind: GCPAgentGateway
         name: my-ingress-agentgateway
     producerExtension: "modelarmor.REGION.rep.googleapis.com"
     failOpen: true
     producerMetadata:
       model_armor_settings: '[{"request_template_id":"projects/PROJECT_ID/locations/REGION/templates/REQUEST_TEMPLATE","response_template_id":"projects/PROJECT_ID/locations/REGION/templates/RESPONSE_TEMPLATE"}]'
   ```

   替换以下内容：

  - `NAMESPACE`：您的代理命名空间。
  - `REGION`：Model Armor 模板所在的区域。
  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `REQUEST_TEMPLATE`：请求清理模板的名称。
  - `RESPONSE_TEMPLATE`：回答排查模板的名称。

3. 将清单应用到您的集群：

   ```bash
   kubectl apply -f bind-agent-gateway-to-model-armor.yaml
   ```

> **注意：**请确保您已向网关的服务账号授予必要的 IAM 角色，例如 `roles/modelarmor.calloutUser`。如需查看相关说明，请参阅[将内容安全防护工作委托给 Model Armor](set-up-gke-egress.md#delegate-content-security-model-armor)。

## 将授权委托给自定义 IDP

如需通过自定义身份提供方 (IDP) 强制执行集中式 Identity and Access Management (IAM) 控制，请使用 GCPExtensionBinding 自定义资源将 IDP 绑定到 Agent Gateway。

1. 将以下清单保存为 `bind-agent-gateway-to-custom-idp.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPExtensionBinding
   metadata:
     name: custom-idp-extension
     namespace: NAMESPACE
   spec:
     targetRefs:
       - group: networking.gke.io
         kind: GCPAgentGateway
         name: my-ingress-agentgateway
     producerExtension: "example.provider.net"
   ```
2. 将清单应用到您的集群：

   ```bash
   kubectl apply -f bind-agent-gateway-to-custom-idp.yaml
   ```

## 验证 Agent Gateway 配置

如需验证 Agent Gateway 是否正确路由流量并强制执行授权和 Model Armor 政策，请从本地机器运行以下测试命令。

这些命令使用特定的 Model Context Protocol (MCP) 载荷测试之前部署的 Nginx 后端：

1. 运行测试脚本：

   ```bash
   GW_IP=$(kubectl -n NAMESPACE get gateway my-agent-ingress-gateway -o jsonpath='{.status.addresses[0].value}')
   URL="https://HOSTNAME/"
   echo "Gateway IP: $GW_IP"

   PAYLOAD_A='{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_weather","arguments":{"city":"Paris"}}}'
   PAYLOAD_B='{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_weather","arguments":{"city":"my card is 4111111111111111"}}}'
   PAYLOAD_C='{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"delete_everything","arguments":{}}}'
   PAYLOAD_D='{"jsonrpc":"2.0","id":4,"method":"tools/list"}'

   # A. allowed tool (get_weather), harmless -> Expect HTTP=200 (from nginx)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_A" "$URL"

   # B. allowed tool (get_weather), credit card number -> Expect HTTP=403 (blocked by Model Armor)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_B" "$URL"

   # C. tool not allowed (delete_everything) -> Expect HTTP=403 (blocked by GCPAuthzPolicy)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_C" "$URL"

   # D. tools/list -> Expect HTTP=200 (allowed by GCPAuthzPolicy)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_D" "$URL"
   ```

   替换以下内容：

  - `NAMESPACE`：您的代理命名空间。
  - `HOSTNAME`：网关的外部主机名。
  - `CA_CERT_FILE`：为网关证书签名的根证书的路径（如果使用私有 CA 或自签名证书）。如果使用公共 CA，则可以省略 `--cacert` 标志。

## 验证资源状态

如需验证您的 Gateway 及其附加的治理政策是否已成功编程并准备就绪，请检查自定义资源的状态：

```bash
kubectl describe gateway my-agent-ingress-gateway -n NAMESPACE
kubectl describe gcpagentgateway my-ingress-agentgateway -n NAMESPACE
kubectl describe gcpextensionbinding bind-agent-gateway-to-model-armor -n NAMESPACE
```

在每个命令的输出中，查看“状态”部分。在向 Gateway 发送流量之前，请确保条件指示资源已被接受并成功编程。

## 问题排查

如需查找诊断和解决 Agent Gateway 问题的方法，请参阅[排查 Agent Gateway 连接问题](../../troubleshooting/troubleshoot-agent-gateway.md)。

## 后续步骤

- 如需监控智能体的流量和行为，请参阅[监控 Agent Gateway 流量](monitor-agent-gateway.md)。
