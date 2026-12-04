---
title: "部署和注册跨云代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents?hl=zh-cn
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

本指南介绍了如何将智能体工作负载和 Model Context Protocol (MCP) 工具部署到受治理的命名空间中，并在 Gemini Enterprise Agent Platform 的 [Agent Registry](../../../govern/agent-registry.md) 中注册它们。在部署代理之前，请确保您已在集群上[为跨云设置 Agent Gateway](setup.md)。

## 为工作负载添加标签以进行自动注册

`agent-governance-cross-cloud-controller` 控制器会自动在 Agent Registry 中注册智能体和 MCP 服务器。如需注册工作负载，请将 `apphub.cloud.google.com/functional-type` 标签添加到其 `Deployment` 清单的 `metadata.labels` 字段中：

- 对于代理，请将标签设置为 `AGENT`。
- 对于 MCP 服务器，请将标签设置为 `MCP_SERVER`。

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "AGENT"
```

> **注意：**Agent Registry 要求每个智能体和 MCP 服务器网址（例如智能体卡片中的网址）在注册到同一 Google Cloud 项目的所有集群中都是唯一的。集群内网址（例如 `SERVICE.NAMESPACE.svc.cluster.local`）在集群之间并非唯一，因此，如果同一项目中的两个集群运行具有相同名称和命名空间的服务，则第二个服务的注册会失败，并显示 `Interface URL ... is already in use by another service` 错误。如果未移除已删除集群中的注册表条目，也会发生相同的错误。在集群中使用唯一的服务名称或命名空间，并在停用集群时删除其代理注册表条目。

### 指定 Agent Card 位置

控制器注册智能体时，会提取智能体的智能体卡片，以填充智能体的注册表条目。如需指定控制器提取代理卡的位置，请向部署添加 `a2a-protocol.org/agent-card` 注解。如果缺少注解，控制器将使用以下默认值：

- 协议：`HTTP`
- 端口：`8080`
- 端点：`/.well-known/agent-card.json`

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "AGENT"
  annotations:
    a2a-protocol.org/agent-card: |
      card:
        endpoint: /.well-known/agent-card.json
        protocol: HTTP
        port: 8080
```

> **注意：**如果您的智能体工作负载要求对发送到其智能体卡片的请求进行身份验证，则智能体卡片检索会失败。该智能体仍会在 Agent Registry 中注册，但其注册表条目不包含智能体卡片中的详细信息。

### 描述 MCP 服务器功能

对于 MCP 服务器，控制器会从 Deployment 上的 `modelcontextprotocol.info/urls` 和 `modelcontextprotocol.info/capabilities` 注解中提取服务器的功能。

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "MCP_SERVER"
  annotations:
    modelcontextprotocol.info/urls: |
      - http://my-mcp-server.default.svc.cluster.local:8080/mcp
    modelcontextprotocol.info/capabilities: |
      card:
        endpoint: "/mcp"
        protocol: "HTTP"
        port: 8080
```

在 `modelcontextprotocol.info/urls` 注解中，列出控制器可以访问 MCP 服务器的端点网址。

如果您仅指定 `modelcontextprotocol.info/urls` 注解，则控制器会为 MCP 服务器功能使用以下默认值：

- 协议：`HTTP`
- 端口：`8080`
- 端点：`/mcp`

> **注意：**如果缺少 `modelcontextprotocol.info/urls` 注解，或者您的 MCP 服务器需要对请求进行身份验证，则 MCP 服务器功能检索会失败。MCP 服务器仍会在 Agent Registry 中注册，但其注册表条目不包含 MCP 服务器功能中的详细信息。

### 查找已注册的服务资源

当控制器注册工作负载时，它会将 `agentregistry.cloud.google.com/service-uri` 注解添加到工作负载的部署中。此注解包含在 Agent Registry 中注册的服务资源的 URI。如需获取 URI，请运行以下命令：

```
SERVICE_URI=$(kubectl get deployment DEPLOYMENT_NAME \
    --namespace=NAMESPACE \
    -o jsonpath='{.metadata.annotations.agentregistry\.cloud\.google\.com/service-uri}')
echo $SERVICE_URI
```

替换以下内容：

- `DEPLOYMENT_NAME`：代理或 MCP 服务器部署的名称。
- `NAMESPACE`：部署的命名空间。

如果该命令未返回任何输出，则表示控制器尚未注册工作负载。

## 附加投影的 KSA OIDC 令牌

您的智能体工作负载必须使用投影的 Kubernetes 服务账号 (KSA) OpenID Connect (OIDC) 令牌向 Agent Gateway for 跨云进行身份验证，该令牌通过工作负载身份联合进行交换。令牌的受众群体必须是您的工作负载身份池提供方。

如需附加令牌，请执行以下操作：

1. 在代理容器中装载投影的 KSA 令牌：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           volumeMounts:
           - name: ksa-token-vol
             mountPath: /var/run/secrets/tokens
             readOnly: true
         volumes:
         - name: ksa-token-vol
           projected:
             sources:
             - serviceAccountToken:
                 path: ksa-token
                 expirationSeconds: 3600
                 audience: "//iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID"
   ```

   替换以下内容：

  - `AGENT_CONTAINER_NAME`：代理容器的名称。
  - `PROJECT_NUMBER`：您的 Google Cloud 项目编号。
  - `POOL_ID`：您[在设置期间创建](setup.md#create-pool-provider)的工作负载身份池的 ID。
  - `PROVIDER_ID`：您[在设置期间创建](setup.md#create-pool-provider)的工作负载身份池提供方的 ID。

2. 在工作负载发送到 Agent Gateway 的每个请求中包含该令牌，以便通过跨云代理处理端口 `80`、`443` 和 `8443` 上的 HTTP 和 HTTPS 流量。从 `/var/run/secrets/tokens/ksa-token` 中读取令牌，并将其作为不记名令牌在 `Proxy-Authorization` 标头中传递：

   ```
   Proxy-Authorization: Bearer KSA_TOKEN
   ```

   将 `KSA_TOKEN` 替换为 `/var/run/secrets/tokens/ksa-token` 的内容。kubelet 会在令牌过期之前刷新令牌，因此请在每次请求时从文件中读取令牌，而不是缓存令牌。

## 通过 Agent Gateway 路由智能体流量，实现跨云连接

用于跨云代理的 Agent Gateway 可管控出站智能体流量，例如大语言模型 (LLM)、Model Context Protocol (MCP) 和 Agent-to-Agent (A2A) 请求。网关支持以下模式：

- **正向代理**：您将代理工作负载配置为通过 HTTP 或 HTTPS `CONNECT` 将流量发送到网关，网关会将流量转发到目的地。对于 HTTPS 请求，网关会执行 [TLS 检查](setup.md#configure-tls-inspection)，以便检查和管理请求。
- **透明代理**：出站流量无需 HTTP `CONNECT` 隧道即可重定向到网关，例如，通过使用 `iptables` 重定向规则或 `curl --connect-to` 选项。

网关仅在端口 `8443` 上接受正向代理 (HTTP `CONNECT`) 流量，仅在端口 `443` 上接受 HTTPS 透明代理流量，仅在端口 `80` 上接受 HTTP 透明代理流量。即使您更改网关的 Kubernetes 资源（例如其 `Service` 或 `Deployment`）的规范，其他端口也无法正常工作。

本部分介绍了如何配置正向代理模式。

> **注意：**流量拦截不属于 Agent Gateway for 跨云 的功能。如需使用透明代理模式，请配置现有服务网格或网络栈，以将出站代理流量重定向到网关。

如需通过网关路由流量，请将智能体工作负载中的 HTTP 客户端配置为使用 Agent Gateway for cross-cloud Kubernetes service 作为其正向代理。许多 HTTP 客户端库都会读取标准代理环境变量。例如，您可以在部署清单中设置以下变量：

```
spec:
  template:
    spec:
      containers:
      - name: AGENT_CONTAINER_NAME
        env:
        - name: HTTPS_PROXY
          value: "https://GATEWAY_NAME.GATEWAY_NAMESPACE.svc:8443"
        - name: HTTP_PROXY
          value: "http://GATEWAY_NAME.GATEWAY_NAMESPACE.svc:8443"
        - name: NO_PROXY
          value: "NO_PROXY_HOSTS"
```

替换以下内容：

- `AGENT_CONTAINER_NAME`：代理容器的名称。
- `GATEWAY_NAME`：您[在设置期间创建](setup.md#create-gateway)的 `GCPAgentGateway` 资源的名称。网关的 Kubernetes Service 与 `GCPAgentGateway` 资源同名。
- `GATEWAY_NAMESPACE`：`GCPAgentGateway` 资源的命名空间。
- `NO_PROXY_HOSTS`：应绕过网关的主机的英文逗号分隔列表，例如 Kubernetes API 服务器和集群内服务，例如 `.cluster.local,.svc,10.0.0.0/8`。

跨云服务的 Agent Gateway 在端口 `8443` 上接受代理流量。对 `HTTP_PROXY` 使用 `http://` 方案，对 `HTTPS_PROXY` 使用 `https://` 方案。如果您的 HTTP 客户端库不读取这些环境变量，请直接在客户端中配置代理地址。

在正向代理模式下，`Proxy-Authorization` 标头会向网关验证您的工作负载。网关会在转发请求之前移除 `Proxy-Authorization` 标头，因此目标位置永远不会收到您的 KSA 令牌。如需向目标进行身份验证，请在标准 `Authorization` 标头中传递目标的凭据，网关会原封不动地转发该标头：

```
Authorization: Bearer DESTINATION_TOKEN
```

将 `DESTINATION_TOKEN` 替换为目标接受的令牌。

### 信任 TLS 检查根 CA

由于网关会检查 TLS 流量，因此您的代理工作负载必须信任 Agent Gateway for cross-cloud 用于颁发证书的根 CA 证书。`agent-governance-cross-cloud-controller` 控制器启动时，会创建此 CA，并在 `geap-system` 命名空间中名为 `air-root-ca` 的 `ConfigMap` 中发布公共根 CA 证书。

如需将代理工作负载配置为信任根 CA，请执行以下操作：

1. 将公共根 CA 证书复制到运行代理的每个命名空间中的 `ConfigMap`：

   ```
   CA_DATA="$(kubectl get configmap air-root-ca --namespace=geap-system \
       -o jsonpath='{.data.ca\.crt}')"
   kubectl create configmap air-root-ca \
       --namespace=AGENT_NAMESPACE \
       --from-literal=ca.crt="${CA_DATA}" \
       --dry-run=client -o yaml | kubectl apply -f -
   ```

   将 `AGENT_NAMESPACE` 替换为代理工作负载的命名空间。

   > **注意：**请仅复制公共证书。
   > 切勿将包含私钥的 CA `Secret` 复制到代理命名空间中。
2. 在代理容器中装载 `ConfigMap`：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           volumeMounts:
           - name: agent-gateway-ca
             mountPath: /etc/agent-gateway-ca
             readOnly: true
         volumes:
         - name: agent-gateway-ca
           configMap:
             name: air-root-ca
   ```
3. 将工作负载配置为信任 `/etc/agent-gateway-ca/ca.crt`。具体的操作方法取决于您的语言运行时和 HTTP 客户端库。许多运行时和库都会读取以下环境变量：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           env:
           - name: SSL_CERT_FILE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: REQUESTS_CA_BUNDLE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: CURL_CA_BUNDLE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: NODE_EXTRA_CA_CERTS
             value: "/etc/agent-gateway-ca/ca.crt"
   ```

   > **警告：**`SSL_CERT_FILE`、`REQUESTS_CA_BUNDLE` 和 `CURL_CA_BUNDLE` 变量会替换默认受信任证书存储区，而不是向其添加内容。只有 `NODE_EXTRA_CA_CERTS` 会将证书添加到默认受信任证书存储区。`NO_PROXY_HOSTS` 中的主机绕过网关并提供自己的证书，因此，如果您的工作负载连接到这些主机，请将这些变量指向同时包含根 CA 和默认 CA 证书的软件包。

### 信任目标私有 CA

当网关通过 TLS 将请求转发到目的地时，它会验证目的地的证书。默认情况下，网关仅信任公共 CA。如果目标位置使用由私有或自签名 CA 颁发的证书，请通过修改网关的 `Deployment` 将该 CA 添加到网关的信任包中。`Deployment` 与 `GCPAgentGateway` 资源同名。

> **注意：**`agent-governance-cross-cloud-controller` 控制器不会还原您对网关的 `Deployment` 所做的更改。应用更改会重启网关。

如需将私有 CA 添加到网关的信任包，请执行以下操作：

1. 在网关的命名空间中创建一个包含 CA 证书的 `ConfigMap`：

   ```
   kubectl create configmap DESTINATION_CA_CONFIGMAP \
       --namespace=GATEWAY_NAMESPACE \
       --from-file=ca.crt=CA_CERT_FILE
   ```

   替换以下内容：

   如果目标使用由 Kubernetes 集群的 CA 颁发的证书，请跳过此步骤，并使用 Kubernetes 在每个命名空间中创建的 `kube-root-ca.crt` `ConfigMap`。

  - `DESTINATION_CA_CONFIGMAP`：`ConfigMap` 的名称。
  - `GATEWAY_NAMESPACE`：`GCPAgentGateway` 资源的命名空间。
  - `CA_CERT_FILE`：PEM 编码的 CA 证书的路径。

2. 获取网关容器的映像：

   ```
   kubectl get deployment GATEWAY_NAME \
       --namespace=GATEWAY_NAMESPACE \
       -o jsonpath='{.spec.template.spec.containers[?(@.name=="agent-gateway")].image}'
   ```

   将 `GATEWAY_NAME` 替换为 `GCPAgentGateway` 资源的名称。
3. 修改网关的 `Deployment`，以添加一个初始化容器，该容器将默认 CA 软件包与您的 CA 组合在一起，并将组合后的软件包装载到网关容器中。初始化容器使用网关映像，以便组合软件包仅包含网关的默认 CA 和您的 CA：

   ```
   spec:
     template:
       spec:
         initContainers:
         - name: init-ca-bundle
           image: GATEWAY_IMAGE
           command: ["/bin/sh", "-c"]
           args:
           - cat /etc/ssl/certs/ca-certificates.crt /etc/custom-ca/ca.crt > /var/run/envoy-certs/ca-certificates.crt
           volumeMounts:
           - name: custom-private-ca-vol
             mountPath: /etc/custom-ca
             readOnly: true
           - name: envoy-ca-bundle-vol
             mountPath: /var/run/envoy-certs
         containers:
         - name: agent-gateway
           volumeMounts:
           - name: envoy-ca-bundle-vol
             mountPath: /etc/ssl/certs/ca-certificates.crt
             subPath: ca-certificates.crt
             readOnly: true
         volumes:
         - name: custom-private-ca-vol
           configMap:
             name: DESTINATION_CA_CONFIGMAP
         - name: envoy-ca-bundle-vol
           emptyDir: {}
   ```

   替换以下内容：

  - `GATEWAY_IMAGE`：上一步中的映像。
  - `DESTINATION_CA_CONFIGMAP`：第一步中的 `ConfigMap` 或 `kube-root-ca.crt`。

## 后续步骤

- [强制执行跨云治理政策](enforce-policies.md)
- [配置跨云代理可观测性](observability.md)
- [详细了解智能体注册表](../../../govern/agent-registry.md)
