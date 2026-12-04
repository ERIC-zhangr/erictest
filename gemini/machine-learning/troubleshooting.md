---
title: "排查机器学习服务方面的问题"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/troubleshooting?hl=zh-cn
---

本页面介绍了在 Gemini Enterprise Agent Platform 上使用机器学习服务时遇到问题时可能有助于进行问题排查的步骤。

若要过滤此页面的内容，请点击一个主题：

## 使用 Cloud Assist Investigations 进行问题排查

将 Agent Platform 与其他 Google Cloud 产品相关联时，您可能会发现 [Cloud Assist Investigations](https://docs.cloud.google.com/cloud-assist/investigations?hl=zh-cn) 有助于排查复杂的集成问题。

- 启用并配置 Cloud Assist Investigations API。
- 确定工作负载名称所依赖的产品是否显示在[支持的产品](https://docs.cloud.google.com/cloud-assist/investigations?hl=zh-cn#products)列表中
- 创建调查，并详细描述症状。请务必提及流水线所依赖的任何资源。
- 在您输入内容时，系统会显示一个对话框，建议您向调查添加资源。请查看此列表，并在运行调查之前添加任何相关资源。

## AutoML 模型

本部分介绍了在您遇到 AutoML 问题时可能会有帮助的问题排查步骤。

### 测试集、验证集或训练集中缺失标签

**问题**

当您在训练 AutoML 分类模型时使用默认数据拆分时，Agent Platform 可能向某个特定集合（测试、验证或训练）分配的某个类别的实例过少，导致训练时发生错误。如果类别不平衡或只有少量训练数据，就会发生此问题。

**解决方案**

要解决此问题，请添加更多训练数据、手动拆分数据以向每个集合分配足够的类别，或从数据集中移除不常出现的标签。如需了解详情，请参阅 [AutoML 模型的数据拆分简介](general/ml-use.md)。

## Gemini Enterprise Agent Platform 上的 Agent Studio

使用 Agent Studio 时，您可能会收到以下错误：

### 尝试调整模型返回 `Internal error encountered`

**问题**

您在尝试对模型进行调优时遇到 `Internal error encountered` 错误。

**解决方案**

运行以下 curl 命令，创建一个空的 Gemini Enterprise Agent Platform 数据集。请确保在命令中配置您的项目 ID。

```json
PROJECT_ID=PROJECT_ID

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://europe-west4-aiplatform.googleapis.com/ui/projects/$PROJECT_ID/locations/europe-west4/datasets \
-d '{
    "display_name": "test-name1",
    "metadata_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/metadata/image_1.0.0.yaml",
    "saved_queries": [{"display_name": "saved_query_name", "problem_type": "IMAGE_CLASSIFICATION_MULTI_LABEL"}]
}'
```

命令完成后，等待五分钟，然后再次尝试调整模型。

### 错误代码：429

**问题**

您遇到以下错误：

```
429: The online prediction request quota is exceeded for
PUBLIC_BASE_MODEL_NAME.
```

**解决方案**

请稍后使用退避算法重试。如果您仍然遇到错误，请与 Gemini Enterprise Agent Platform 支持团队联系。

### 错误代码：410

**问题**

您遇到以下错误：

```
410: The request is missing the required authentication credential. Expected
OAuth 2.0 access token, login cookie, or other valid authentication credential.
```

**解决方案**

如需了解详情，请参阅[身份验证概览](https://developers.google.com/identity/gsi/web/guides/overview?hl=zh-cn)。

### 错误代码：403

**问题**

您遇到以下错误：

```
403: Permission denied.
```

**解决方案**

确保访问 API 的账号拥有适当的权限。

## Agent Platform 流水线

本部分介绍了在您遇到 Agent Platform Pipelines 问题时可能会有帮助的问题排查步骤。

### 您无权充当服务账号

**问题**

运行 Gemini Enterprise Agent Platform 流水线工作流时，您可能会遇到以下出错提示：

```
You do not have permission to act as service account: SERVICE_ACCOUNT. (or it may not exist).
```

**解决方案**

此错误意味着运行工作流的服务账号无权访问其需要使用的资源。

如需解决此问题，请为用户授予该服务账号的 `iam.serviceAccounts.actAs` 权限。

### 错误：Gemini Enterprise Agent Platform Pipelines 组件中的 Python 软件包哈希不匹配

**问题**

运行 Gemini Enterprise Agent Platform 流水线工作流时，您可能会遇到以下错误：

`ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.`

这是因为 Gemini Enterprise Agent Platform Pipelines 组件的基础映像中的 Python 库与流水线尝试安装的 Python 库之间存在版本冲突。

**解决方案**

将此消息中列出的所有依赖项构建到 Gemini Enterprise Agent Platform Pipelines 组件使用的映像中。

### 错误“`Internal error happened`”

**问题**

如果流水线失败并显示 `Internal error happened` 消息，请检查 Logs Explorer 并搜索流水线的名称。您可能会看到类似于以下内容的错误：

```
java.lang.IllegalStateException: Failed to validate vpc
network projects/PROJECT_ID/global/networks/VPC_NETWORK.

APPLICATION_ERROR;google.cloud.servicenetworking.v1/ServicePeeringManagerV1.GetConsumerConfig;Reserved
range: 'RANGE_NAME' not found for consumer project:
'PROJECT_ID' network: 'VPC_NETWORK'.
com.google.api.tenant.error.TenantManagerException: Reserved range:
'RANGE_NAME' not found for consumer project
```

这意味着 Agent Platform 的 VPC 对等互连包含已删除的 IP 范围。

**解决方案**

要解决此问题，请使用[更新命令](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/update?hl=zh-cn)更新 VPC 对等互连，并添加有效的 IP 范围。

### 提供的 OAuth 范围或 ID 令牌目标设备无效

**问题**

运行 Gemini Enterprise Agent Platform 流水线工作流时，您遇到以下出错提示：

```python
google.auth.exceptions.RefreshError: ('invalid_scope: Invalid OAuth scope
or ID token audience provided.', {'error': 'invalid_scope',
'error_description': 'Invalid OAuth scope or ID token audience provided.'})
```

**解决方案**

这意味着您未在流水线的其中一个组件中提供凭据，或者未使用 `ai_platform.init()` 设置凭据。

要解决此问题，请为相关流水线组件设置凭据，或设置环境凭据并在代码开头使用 `ai_platform.init()`。

```python
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = PATH_TO_JSON_KEY
```

### Agent Platform Pipelines 组件需要的磁盘可用空间超过 100 GB

**问题**

分配给 Agent Platform Pipelines 组件的默认磁盘可用空间为 100 GB，不支持增加磁盘可用空间。请参阅[公开问题跟踪器](https://issuetracker.google.com/issues/232875719?hl=zh-cn)以了解此问题。

**解决方案**

要让组件使用超过 100 GB 的磁盘可用空间，请使用[组件方法](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-0.2.0/google_cloud_pipeline_components.experimental.custom_job.html#module-google_cloud_pipeline_components.experimental.custom_job.utils)将组件转换为自定义作业。借助此运算符，您可以分配组件使用的机器类型和磁盘大小。

有关如何使用此运算符的示例，请参阅**将组件转换为 Agent Platform 自定义作业**部分中的 [Agent Platform Pipelines：使用预构建的 Google Cloud 流水线组件进行自定义训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)。

## Agent Platform 网络问题

本部分介绍了在您遇到 Agent Platform 网络问题时可能会有帮助的问题排查步骤。

> **注意：** 为对等互连启用 VPC Service Controls 会更改与您的 VPC 对等互连的 Agent Platform 提供方项目中的转发行为。请务必阅读有关为 Agent Platform [创建服务边界](general/vpc-service-controls.md#service-perimeter-creation)的讨论，并通过运行以下命令确认配置：

```
gcloud services vpc-peerings get-vpc-service-controls \
  --network YOUR_NETWORK
```

### 如果为 Gemini Enterprise Agent Platform 使用以非公开方式使用的公共 IP 范围，工作负载将无法访问 VPC 网络中的端点

**问题**

系统默认不会导入以非公开方式使用的公共 IP 范围。

**解决方案**

如需使用以非公开方式使用的公共 IP 范围，您必须[启用以非公开方式使用的公共 IP 范围的导入功能](https://docs.cloud.google.com/vpc/docs/configure-private-services-access?hl=zh-cn#import-export-pub)

### `com.google.api.tenant.error.TenantManagerException: Reserved range: nnn not found for consumer project`

**问题**

运行工作负载或部署端点时，您会收到 `com.google.api.tenant.error.TenantManagerException: Reserved range: nnn not found for consumer project` 形式的错误。

当您更改工作负载的[专用服务访问通道](https://docs.cloud.google.com/vpc/docs/configure-private-services-access?hl=zh-cn)预留时，就会发生这种情况。任何已删除的范围可能未向 Agent Platform API 注册。

**解决方案**

更新专用服务访问通道分配后，为 `servicenetworking` 运行 [`gcloud services vpc-peerings update`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/update?hl=zh-cn)。

### 流水线或作业无法访问对等互连 VPC 网络中的端点

**问题**

您的 Gemini Enterprise Agent Platform 流水线在尝试连接到 VPC 网络中的资源时超时。

**解决方案**

请尝试执行以下操作来解决此问题：

- 确保您已完成[设置 VPC 网络对等互连](general/vpc-peering.md)中的所有步骤。
- 查看对等互连 VPC 网络的配置。确保您的网络在作业运行时从正确的服务网络范围导入路由。

  [前往 VPC 网络对等互连](https://console.cloud.google.com/networking/vpc-connectivity/peering?hl=zh-cn)
- 确保有一条防火墙规则允许从此范围连接到网络中的目标。
- 如果对等互连连接在作业运行时未导入任何路由，则表示未使用服务网络配置。这可能是因为您通过默认网络以外的网络完成对等互连配置。如果是这种情况，请确保在启动作业时指定您的网络。请使用以下格式的完全限定网络名称：`projects/$PROJECT_ID/global/networks/$NETWORK_NAME`。

  如需了解详情，请参阅[路由概览](https://docs.cloud.google.com/vpc/docs/routes?hl=zh-cn)。

### 流水线或作业无法访问您的网络外其他网络中的端点

**问题**

您的流水线或作业无法访问您的网络以外的网络中的端点。

**解决方案**

默认情况下，对等互连配置仅将路由导出到您的 VPC 中的本地子网。

此外，系统不支持[传递性对等互连](https://docs.cloud.google.com/vpc/docs/vpc-peering?hl=zh-cn#specifications)，只有直接对等互连的网络才能进行通信。

- 如需允许 Gemini Enterprise Agent Platform 通过您的网络进行连接并访问其他网络中的端点，您必须将网络路由导出到对等互连连接。修改对等互连 VPC 网络的配置并启用 [`Export custom routes`](https://docs.cloud.google.com/vpc/docs/using-vpc-peering?hl=zh-cn#creating_a_peering_configuration)。

[前往 VPC 网络对等互连](https://console.cloud.google.com/networking/vpc-connectivity/peering?hl=zh-cn)

由于不支持传递性对等互连，因此即使启用了 `Export Custom Routes`，Gemini Enterprise Agent Platform 也不会获知其他对等互连网络和服务的路由。如需了解解决方法，请参阅[扩展 Agent Platform Pipelines 的网络可达性](https://cloud.google.com/blog/products/ai-machine-learning/extending-network-reachability-of-vertex-pipelines?hl=zh-cn)。

### `No route to host`， Google Cloud 控制台中没有路由冲突

**问题**

您在 Google Cloud 控制台中只能看到自己的 VPC 已知的路由以及在完成 [VPC 网络对等互连](general/vpc-peering.md)配置时预留的范围。

在极少数情况下，Gemini Enterprise Agent Platform 作业可能会在尝试访问您的 VPC 要向 Gemini Enterprise Agent Platform 网络导出的 IP 地址时抛出 `no route to host` 投诉。

这可能是因为 Gemini Enterprise Agent Platform 作业在 IP 范围与目标 IP 冲突的受管 GKE 集群的网络命名空间中运行。如需了解详情，请参阅 [GKE 网络基础知识](https://github.com/GoogleCloudPlatform/community/blob/master/archived/gke-networking-fundamentals/index.md)。

> **注意**：这些工作负载的出站连接的源 IP 地址仍会转换为您配置的对等互联范围。

在这些情况下，工作负载会尝试连接到其自身网络命名空间中的 IP 地址，如果无法连接，则会抛出错误。

**解决方案**

构建工作负载以返回其本地命名空间 IP 地址，并确认这不会与您通过对等连接导出的任何路由冲突。
如果存在冲突，请在作业参数中传递 [`reservedIpRanges[]`](../reference/rest/Shared.Types/CustomJobSpec.md) 的列表，该列表不得与 VPC 网络中的任何范围重叠。作业会将这些范围用于工作负载的内部 IP 地址。

### `RANGES_EXHAUSTED`、`RANGES_NOT_RESERVED`

**问题**

格式为 `RANGES_EXHAUSTED`、`RANGES_NOT_RESERVED` 和 `RANGES_DELETED_LATER` 的错误表示底层 [VPC 网络对等互连](general/vpc-peering.md)配置存在问题。这些是网络连接错误，而不是 Agent Platform 服务本身的错误。

> **注意**：如果您在同一 VPC 中创建了多个范围，则这些 IP 范围应连续。Gemini Enterprise Agent Platform 不会使用同一区域内不连续范围中的 IP 地址。

**解决方案**

遇到 `RANGES_EXHAUSTED` 错误时，您应首先考虑此投诉是否有效。

- 请参阅[子网建议](general/private-services-access.md#subnet-recommendations)表，确保为专用服务访问通道预留的 IP 范围足够大，能够容纳您的工作负载。
- 访问 Google Cloud 控制台中的[网络分析器](https://docs.cloud.google.com/network-intelligence-center/docs/network-analyzer/insight-groups-types?hl=zh-cn)，并在 VPC 网络中查找“IP 地址分配摘要”形式的数据分析。如果这些指标表明分配比例达到或接近 100%，您可以执行以下任一操作：

  - 向预留[添加新范围](https://docs.cloud.google.com/vpc/docs/configure-private-services-access?hl=zh-cn#modify-ip-range)或扩展现有范围。请注意，所有范围都必须是连续的。
  - 如果您有已分配但*未*使用的非连续 IP 范围，请在其他区域中启动新的 Gemini Enterprise Agent Platform 工作负载。

- 此外，还要考虑使用给定大小的预留可以运行的[并行作业数上限](training/using-private-ip.md#reserving-ip-ranges)。

如需了解详情，请参阅 [Service Infrastructure 验证错误](https://docs.cloud.google.com/service-infrastructure/docs/service-networking/reference/rest/v1/services/validate?hl=zh-cn#validationerror)

如果此错误仍然存在，[请与支持团队联系](support/getting-support.md)。

### `Router status is temporarily unavailable`

**问题**

启动 Agent Platform Pipelines 时，您会收到类似以下内容的出错提示：

```
Router status is temporarily unavailable. Please try again later
```

**解决方案**

错误消息表明这只是暂时性情况。尝试再次启动 Agent Platform Pipelines。

如果此错误仍然存在，[请与支持团队联系](support/getting-support.md)。

### 工作负载无法解析 VPC 中 DNS 网域的主机名

**问题**

Gemini Enterprise Agent Platform 工作负载无法连接到 VPC 中配置的主机名。
您已确认这些主机名可从 VPC 内的客户端访问。

这是因为工作负载在 Google 管理的项目中运行。此代管式环境中的 VPC 必须与您的 VPC 对等互连，才能使用您的任何网络资源。除此之外，这些工作负载需要访问的所有 DNS 区域都必须专门与 Google 管理的 VPC 共享。

**解决方案**

- 确保您已在 VPC 网络中为 Gemini Enterprise Agent Platform [设置 VPC 网络对等互连](general/vpc-peering.md)。
- 完成相关步骤，以与 Gemini Enterprise Agent Platform 提供方网络共享专用 DNS 区域。请注意，此过程取决于您的应用场景：

  - [将 DNS 与专用 Google 访问通道对等互连](https://docs.cloud.google.com/vpc/docs/configure-private-services-access?hl=zh-cn#dns-peering)
  - [将 DNS 与 Private Service Connect 对等互连](pipelines/configure-private-service-connect.md#create-pipeline-run-2)

- 确保在启动 Gemini Enterprise Agent Platform 工作负载时，使用 `--network` 标志指定 VPC 网络。这样，它们就可以在 Google 管理的网络中运行，并访问您共享的 DNS 区域。
- 在 DNS 服务器政策中启用 [DNS 日志记录](https://docs.cloud.google.com/dns/docs/monitoring?hl=zh-cn)，重现问题，然后运行其他测试。如果工作负载的 DNS 响应成功，则 `resource.type="dns_query"` 的 Cloud Logging 过滤条件将显示以下形式的条目：

  ```json
  "resource": {
    "type": "dns_query",
    "labels": {
      "location": REGION,
      "project_id": PROJECT_ID,
      "source_type": "peering-zone",
      "target_name": "QUERY_TARGET,
      "target_type": "forwarding-zone"
    }
  }
  ```
- 确认来自*同一*子网中实例的 DNS 查询可以使用您的 DNS 服务器解析主机名。
- 如果 DNS 服务器不在 Google Cloud中，请确保远程防火墙规则允许来自 [`35.199.192.0/19`](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones?hl=zh-cn#firewall-rules) 的连接。
- 从测试实例运行[连接测试](https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/how-to/running-connectivity-tests?hl=zh-cn)，并测试 DNS 服务器 IP 地址上的端口 `53/UDP`。例如，如果路径指向[转发规则](https://docs.cloud.google.com/load-balancing/docs/forwarding-rule-concepts?hl=zh-cn)，请确保满足以下条件：

  - 如果是区域级转发规则，则必须与客户端位于同一区域。
  - 它接受 `53/UDP` 上的连接，并将其转发到正确的 DNS 服务器。

### 客户端行为导致的连接问题

如果您在尝试使用 Google CloudAPI 时遇到连接问题，则根本原因可能在客户端。本部分建议了一些可能有助于改善体验的客户端解决方案。

#### 连接重置和丢弃的数据包

**问题**

当您尝试使用 Google Cloud API 时，会遇到连接重置和丢包问题。

**解决方案**

如需帮助解决此问题，请考虑以下事项：

- 对于需要低延迟的高事务量流量，请考虑本地客户端的线卡是否存在任何已知问题，这些问题可能会导致重置 TCP 连接或丢弃数据包。
- 考虑请求路径中的任何客户端服务是否使用 [iptables](https://en.wikipedia.org/wiki/Iptable)。这些设备可能包括 Kubernetes 集群或一些有状态防火墙和 NAT 设备。默认情况下，Linux 连接跟踪 (conntrack) 子系统将严格遵循 TCP 协议规范，例如丢弃乱序 TCP 数据包。如需关闭此行为，请开启 Linux 内核参数 [`net.netfilter.nf_conntrack_tcp_be_liberal`](https://docs.kernel.org/networking/nf_conntrack-sysctl.html) 或其等效参数。

#### 连接不完整

**问题**

当您尝试使用 Google Cloud API 时，会遇到连接不完整的情况。

**解决方案**

如需帮助解决此问题，请考虑以下事项：

- 当正向路径有多条返回客户端的路由时，请确保您了解[反向路径转发](https://en.wikipedia.org/wiki/Reverse-path_forwarding)的概念。如果您怀疑此行为会阻止连接，请将其关闭。
- 对于负载均衡连接，请考虑您的入站防火墙规则是否允许响应数据包到达两个负载均衡器。

#### 其他非 API 连接问题

为帮助解决非 API 连接问题，请考虑以下事项：

- 如果请求路径中存在任何代理，请考虑它们是否会引入您遇到的任何问题。请查看相关文档，并确保在遇到无法解释的延迟、连接中断、DNS 覆盖、跨域屏蔽和其他类似问题时，对代理进行问题排查。
- 尤其是在处理来自 Google Cloud API 的 [`429` 响应](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes#429)时，立即重试连接的客户端逻辑可能会使问题变得更糟。在实现重试时，务必了解并实现[指数退避算法](https://en.wikipedia.org/wiki/Exponential_backoff)。

## Agent Platform 推理

本部分介绍了在您遇到 Agent Platform 推理问题时可能会有帮助的问题排查步骤。

### “超出批次配额”错误

**问题**

您在运行批量推理作业时收到如下错误。

```
Quota exhausted. Please reach out to ai-platform-unified-feedback@google.com for
batch prediction quota increase.
```

Gemini Enterprise Agent Platform 批量预测作业会使用批量预测租户项目的配额。如需详细了解如何申请增加配额，请参阅 [Gemini Enterprise Agent Platform 配额和限制](quotas.md#quota_increases)。

### “已超出重试次数”错误

**问题**

您在运行批量推理作业时收到如下错误，表明运行自定义模型的机器可能无法在时间限制内完成推理。

```
('Post request fails. Cannot get predictions. Error: Exceeded retries: Non-OK
result 504 (upstream request timeout) from server, retry=3, elapsed=600.04s.', 16)
```

当 Agent Platform 推理服务向 [Google Front End 服务](https://docs.cloud.google.com/docs/security/infrastructure/design?hl=zh-cn#google-frontend-service)注册时，可能会发生这种情况，该服务会代理从客户端到 Agent Platform Inference API 的连接。

如果 Google Front End 服务在 10 分钟内未收到 API 的响应，则会超时并向客户端返回 500 HTTP 响应代码。

**解决方案**

如需解决此问题，请尝试以下任一操作：

- 增加计算节点或更改机器类型。
- 制作推理容器以发送周期性 102 HTTP 响应代码。这会重置 Google Front End 服务上的 10 分钟计时器。

### 项目已链接到 VPC

**问题**

部署端点时，您可能会看到如下出错提示，这表示 Agent Platform 端点之前使用过虚拟私有云网络，并且资源未正确清理。

```
Currently only one VPC network per user project is supported. Your project is
already linked to
"projects/YOUR_SHARED_VPC_HOST_PROJECT/global/networks/YOUR_SHARED_VPC_NETWORK".
To change the VPC network, please undeploy all Agent Platform deployment
resources, delete all endpoint resources, and then retry creating resources in
30 mins.
```

**解决方案**

要解决此问题，请尝试在 Cloud Shell 中运行此命令。

```
gcloud services vpc-peerings delete \
    --service=servicenetworking.googleapis.com \
    --network=YOUR_SHARED_VPC_NETWORK \
    --project=YOUR_SHARED_VPC_HOST_PROJECT
```

这会手动将您的旧 VPC 网络与 Service Networking VPC 断开连接。

### 意外部署失败或端点删除

**问题**

模型部署意外失败、端点被删除，或之前部署的模型已取消部署。

您的结算账号可能无效。如果您的结算账号长时间处于无效状态，与您的账号关联的项目中的部分资源可能会被移除。例如，您的端点和模型可能会被删除。资源一旦移除，便无法再恢复。

**解决方案**

如需解决此问题，您可以尝试以下操作：

- [验证项目的结算状态](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled?hl=zh-cn)。
- [联系 Cloud Billing 支持团队](https://docs.cloud.google.com/support/billing?hl=zh-cn)，请求有关结算问题的帮助。

如需了解详情，请参阅[结算问题](support/billing-questions.md)。

## Agent Platform 自定义服务账号问题

本部分介绍了在您遇到服务账号问题时可能会有帮助的问题排查步骤。

### 模型部署因服务账号 `serviceAccountAdmin` 错误而失败

**问题**

模型部署失败，并显示如下错误：

`Failed to deploy model MODEL_NAME to endpoint ENDPOINT_NAME due to the error: Failed to add IAM policy binding. Please grant SERVICE_ACC_NAME@gcp-sa-aiplatform.iam.gserviceaccount.com the iam.serviceAccountAdmin role on service account vertex-prediction-role@PROJECT_INFO.iam.gserviceaccount.com`

**解决方案**

此错误意味着您的自定义服务账号可能未正确配置。如需创建具有正确 IAM 权限的自定义服务账号，请参阅[使用自定义服务账号](general/custom-service-account.md#configure)。

### 使用自定义服务账号时无法提取身份令牌

**问题**

使用自定义服务账号时，在单个副本上运行的训练作业无法访问检索令牌所需的 Compute Engine 元数据服务。

您将看到类似于以下内容的错误：

```
Failed to refresh jwt, retry number 0: ("Failed to retrieve http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=...&format=full
from the Google Compute Engine Metadata service. Status: 404 Response:
\nb'Not Found\n'", <google.auth.transport.requests._Response object at
0x7fb19f058c50>)
```

**解决方案**

如需使用自定义服务账号提取身份令牌，您必须使用 [iamcredentials.googleapis.com](https://docs.cloud.google.com/iam/docs/reference/credentials/rest/v1/projects.serviceAccounts/generateIdToken?hl=zh-cn)。

## 自定义训练模型

本部分介绍了您在遇到自定义训练模型问题时可能会有帮助的问题排查步骤。

### 自定义训练问题

自定义训练期间可能会发生以下问题。这些问题适用于 [`CustomJob` 和 `HyperparameterTuningJob` 资源，包括 `TrainingPipeline` 资源创建的资源](training/custom-training-methods.md)。

#### 错误代码：400

**问题**

您遇到以下错误：

```
400 Machine type MACHINE_TYPE is not supported.
```

如果所选机器类型不支持 Gemini Enterprise Agent Platform 训练，或者所选区域没有特定资源，您可能会看到此出错提示。

**解决方案**

仅在适当的[区域](general/locations.md#accelerators)使用[可用的机器类型](training/configure-compute.md#machine-types)。

#### 副本退出并显示非零状态代码

**问题**

在[分布式训练](training/distributed-training.md)期间，任何工作器的错误都会导致训练失败。

**解决方案**

如需检查工作器的堆栈轨迹，请[在Google Cloud 控制台中查看自定义训练日志](training/create-training-pipeline.md#monitor)。

查看其他问题排查主题以修复常见错误，然后创建新的 `CustomJob`、`HyperparameterTuningJob` 或 `TrainingPipeline` 资源。在许多情况下，错误代码是由训练代码（而不是 Agent Platform 服务）中的问题引发的。要确定是否是这种情况，您可以在本地机器或 [Compute Engine](https://docs.cloud.google.com/compute/docs?hl=zh-cn) 上运行训练代码。

#### 副本内存不足

**问题**

训练虚拟机实例在训练期间内存不足时可能会发生错误。

**解决方案**

您可以在 Google Cloud 控制台中查看训练虚拟机的内存用量。

发生此错误时您可能会发现虚拟机上的内存用量不是 100%，这是因为除了训练应用以外，在虚拟机上运行的其他服务也会消耗资源。对于内存较少的[机器类型](training/configure-compute.md#specifying_machine_types)，其他服务可能会占用相对较大比例的内存。例如，在 `n1-standard-4` 虚拟机上，服务最多可能占用 40% 的内存。

您可以优化训练应用的内存消耗量，也可以选择具有更多内存的更大机器类型。

#### 某个区域的资源不足

**问题**

您在某个区域遇到资源短缺问题。

**解决方案**

Agent Platform 使用 Compute Engine 资源训练模型。如果 Compute Engine 在某个区域中的特定 CPU 或 GPU 已满负荷，智能体平台将无法调度工作负载。此问题与您的项目配额无关。

达到 Compute Engine 容量上限时，智能体平台会自动重试 `CustomJob` 或 `HyperparameterTuningJob` 最多三次。如果所有重试均失败，则作业将失败。

缺货通常会在使用 GPU 时出现。如果您在使用 GPU 时遇到此错误，请尝试切换到其他 [GPU 类型](training/configure-compute.md#specifying_gpus)。如果您可以使用另一个区域，请尝试在其他区域进行训练。

#### 访问其他 Google Cloud 服务时的权限错误

如果您在从训练代码访问其他 Google Cloud服务时遇到权限错误（例如 `google.api_core.exceptions.PermissionDenied: 403`），则可能存在以下问题之一：

- **问题**

  运行您的代码的服务代理或服务账号（您的项目的 Gemini Enterprise Agent Platform Custom Code Service Agent 或[自定义服务账号](general/custom-service-account.md)）没有所需的权限。

  **解决方案**

  了解如何[授予 Gemini Enterprise Agent Platform Custom Code Service Agent 权限](general/access-control.md#grant_service_agents_access_to_other_resources)或[配置具有必要权限的自定义服务账号](general/custom-service-account.md#configure)。
- **问题**

  运行代码的服务代理或服务账号具有所需的权限，但您的代码尝试访问错误项目中的资源。如果错误消息引用以 `-tp` 结尾的项目 ID，则可能会出现此问题。

  **解决方案**

  由于 Agent Platform 运行训练代码的方式，如果您没有在代码中明确指定项目 ID 或项目编号，则可能会意外出现此问题。

  了解如何通过[指定项目 ID 或项目编号](training/code-requirements.md#other-services)来解决此问题。
- **问题**

  您的 Vertex AI Training 作业使用本地数据成功运行，但无法使用 Cloud Storage 中的数据运行。

  **解决方案**

  为项目的 Vertex AI Custom Code Service Agent 角色添加 `storage.buckets.create` 权限。

  了解如何通过[向 Agent Platform 的服务代理添加特定角色](general/access-control.md#grant_service_agents_access_to_other_resources)来解决此问题。

#### 使用 Cloud Storage FUSE 时出现性能问题

**问题**

[Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse?hl=zh-cn) 作业运行缓慢。

**解决方案**

请参阅[将 Cloud Storage 用作已装载的文件系统](training/cloud-storage-file-system.md#perf-guidelines)中的“性能优化指南”。

#### 将 KFP 与 VPC Service Controls 搭配使用时，`pip install` 失败

**问题**

您会看到以下错误：

```
ModuleNotFoundError: No module named MODULE_NAME. WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'ConnectTimeoutError(<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f70250bac10>, 'Connection to pypi.org timed out. (connect timeout=15)')': /simple/nltk/
```

**解决方案**

VPC Service Controls 服务边界会阻止 Agent Platform 访问互联网上的第三方 API 和服务。如需安装软件包，请使用 [packageUris](../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec.FIELDS.package_uris) 从 Cloud Storage 存储桶安装依赖项。
如需大致了解如何使用此方法，请参阅[将 VPC Service Controls 与 Agent Platform 搭配使用](general/vpc-service-controls.md#use-custom-containers)中的“使用自定义容器”。

#### 内部错误

**问题**

您的训练由于系统错误而失败。

**解决方案**

这个问题可能是暂时性的；尝试重新提交 `CustomJob`、`HyperparameterTuningJob` 或 `TrainingPipeline`。如果此错误仍然存在，请[与支持团队联系](support/getting-support.md)。

#### 使用自定义容器映像时返回错误代码 500

**问题**

您在日志中看到 500 错误。

**解决方案**

此类型错误可能是自定义容器映像的问题，而不是 Agent Platform 错误。

#### 部署到端点时，服务账号无法访问 Cloud Storage 存储桶

**问题**

如果您尝试将模型部署到端点，并且您的服务账号对相关 Cloud Storage 存储桶没有 [`storage.objects.list`](https://docs.cloud.google.com/storage/docs/access-control/iam-permissions?hl=zh-cn#object_permissions) 访问权限，则可能会看到以下错误：

```
custom-online-prediction@TENANT_PROJECT_ID.iam.gserviceaccount.com
does not have storage.objects.list access to the Cloud Storage bucket.
```

默认情况下，部署模型的自定义容器使用的服务账号是无权访问 Cloud Storage 存储桶的。

**解决方案**

要解决此问题，请尝试以下方法之一：

- 上传模型时，将您尝试从容器访问的文件复制到[模型工件](predictions/custom-container-requirements.md#artifacts)中。Gemini Enterprise Agent Platform 会将其复制到默认服务账号有权访问的位置，该位置类似于所有其他模型工件。
- 在容器构建过程中，将文件复制到容器中。
- 指定[自定义服务账号](general/custom-service-account.md)。

## Agent Platform 神经架构搜索

### 已知问题

- 取消 NAS 作业后，主作业（父级）停止，但某些子级试验继续显示**正在运行**状态。在这种情况下，请忽略显示**正在运行**的子级试验状态。试验已停止，但界面继续显示**正在运行**状态。只要主作业停止，您将无需额外付费。
- 在训练程序中报告奖励后，等待（休眠）10 分钟，试验作业才会退出。
- 使用 Cloud Shell 运行 `TensorBoard` 时，生成的输出链接可能不起作用。在这种情况下，请记下端口号，使用**网页预览**工具，然后选择正确的端口号以显示图表。

  访问 `Web Preview` 工具：

  ![一次骑行的预测时长的特征归因图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/web_preview.png?hl=zh-cn)
- 如果您在训练程序日志中看到如下所示的错误消息：

  ```
  gcsfuse errors: fuse: writeMessage: no such file or directory [16 0 0 0 218 255 255 255 242 25 111 1 0 0 0 0]
  ```

  由于一个 OOM 条件导致了此错误，因此，请使用一个可提供较大 RAM 的机器。
- 如果您的自定义训练程序找不到作业目录 `job-dir` 标志，请导入带有下划线而不是连字符的 `job_dir`。本教程 1 中的备注说明了这一点。
- *训练期间出现 NAN 错误。*训练作业中可能存在 NaN 错误，例如 `NaN : Tensor had NaN values`。对于推荐的架构，学习速率可能过快。如需了解详情，请参阅[内存不足 (OOM) 和学习速率相关错误](training/neural-architecture-search/proxy-task-design.md#oom_error)。
- *训练期间出现 OOM 错误。*训练作业中可能存在 OOM（内存不足）错误。
  批次大小对于加速器内存而言可能过大。如需了解详情，请参阅[内存不足 (OOM) 和学习速率相关错误](training/neural-architecture-search/proxy-task-design.md#oom_error)。
- *代理任务模型选择控制器作业崩溃。*在罕见情况下，代理任务模型选择控制器作业会崩溃，您可以按照[这些步骤](training/neural-architecture-search/proxy-task-design.md#resume_model_selection)来恢复作业。
- *代理任务搜索控制器作业崩溃。*在罕见情况下，代理任务搜索控制器作业会崩溃，您可以按照[这些步骤](training/neural-architecture-search/proxy-task-design.md#resume_proxy_task_search)来恢复作业。
- 服务账号无权访问 Artifact Registry 或存储桶。如果出现 `Agent Platform Service Agent service-123456789@gcp-sa-aiplatform-cc.iam.gserviceaccount.com does not have permission to access Artifact Registry repository projects/my-project/locations/my-region/repositories/nas` 之类的错误或类似的存储桶访问权限错误，请为此服务账号授予项目中的存储编辑者角色。

## Agent Platform Feature Store

本部分介绍了您在遇到 [Gemini Enterprise Agent Platform 上的 Feature Store](featurestore/latest/overview.md) 问题时可能会有帮助的问题排查步骤。

### 发送流式注入或在线传送请求时发生 `Resource not found` 错误

**问题**

在设置特征存储区、实体类型或特征资源之后，这些资源要经过一段时间的延迟才能传播到 `FeaturestoreOnlineServingService`。有时，如果您在创建资源后立即提交流流式注入或在线传送请求，这种传播延迟可能会导致 `resource not found` 错误。

**解决方案**

如果您收到此错误，请等待几分钟，然后再次尝试发出请求。

### 新建特征的批量注入成功，但在线传送请求返回空值

**问题**

仅有新创建的特征在传播到 `FeaturestoreOnlineServingService` 之前会有延迟。特征和值存在，但需要一段时间进行传播。这可能会导致您的在线传送请求返回空值。

**解决方案**

如果您注意到这样的不一致性，请等待几分钟，然后再次尝试发送在线传送请求。

### 在线传送节点的 CPU 利用率较高

**问题**

在线传送节点的 CPU 利用率较高。

**解决方案**

为了缓解此问题，您可以通过手动增加节点数或启用自动扩缩来增加在线传送节点的数量。请注意，即使启用了自动伸缩功能，在添加或移除节点时，Agent Platform Feature Store 也需要时间来重新均衡数据。如需了解如何查看一段时间内的特征值分布指标，请参阅[查看特征值指标](featurestore/latest/monitor-features.md#view-statistics)。

### 最热的在线传送节点的 CPU 利用率较高

**问题**

如果最热节点的 CPU 利用率较高，您可以增加服务节点的数量，或将实体访问模式更改为伪随机模式。

**解决方案**

将实体访问模式设置为伪随机模式可以降低经常访问特征存储区中彼此靠近的实体导致的高 CPU 利用率。如果这两种解决方案都无效，请实现客户端缓存，以避免反复访问相同的实体。

### 当 QPS 较低时在线传送延迟时间较长

**问题**

QPS 较低的非活动或活动量较低的时间段可能会导致某些服务器端缓存过期。这可能导致在流向在线传送节点的流量以普通或较高 QPS 恢复时出现高延迟。

**解决方案**

为了缓解此问题，您需要向特征存储区发送至少 5 QPS 的人工流量，以使连接保持活跃。

### 批量注入作业在六小时后失败

**问题**

批量注入作业可能会因读取会话在六小时后过期而失败。

**解决方案**

为避免超时，请增加工作器数量以在六小时的时间限制内完成注入作业。

### 导出特征值时发生 `Resource exceeded` 错误

**问题**

如果导出作业超出内部配额，则导出大量数据可能会因超出资源错误而失败。

**解决方案**

为避免此错误，您可以配置时间范围参数 `start_time` 和 `end_time`，以便一次处理较少的数据。如需了解如何传送历史特征数据，请参阅[传送历史特征值](featurestore/latest/serve-historical-features.md)。

## Agent Platform Vizier

使用 Agent Platform Vizier 时，您可能会遇到以下问题。

#### 内部错误

**问题**

发生系统错误时，就会发生内部错误。

**解决方案**

这可能是暂时性的。 尝试重新发送请求；如果错误仍然存在，请[联系支持](support/getting-support.md)。

### 将服务账号角色与 Agent Platform 搭配使用时出现权限错误

**问题**

将服务账号角色与 Agent Platform 搭配使用时，收到一般性权限错误。

这些错误可能会显示在 Cloud Logging 中的产品组件日志或审核日志中。它们也可能会出现在以任意形式组合的各个受影响项目中。

这些问题可能由以下一个或两个原因引起：

- 本应使用 `Service Account User` 角色的情况下使用了 `Service Account Token Creator` 角色，反之亦然。这两个角色会授予对服务账号的不同权限，因此不能互换。如需了解 `Service Account Token Creator` 和 `Service Account User` 角色之间的区别，请参阅[服务账号角色](https://docs.cloud.google.com/iam/docs/service-account-permissions?hl=zh-cn#roles)。
- 您向某个服务账号授予了跨多个项目的权限，而默认情况下这是不允许的。

**解决方案**

如需解决此问题，请尝试以下一项或多项操作：

- 确定是需要 `Service Account Token Creator` 角色还是 `Service Account User` 角色。如需了解详情，请参阅您在使用的 Agent Platform 服务以及任何其他产品集成的 IAM 文档。
- 如果您向某个服务账号授予了跨多个项目的权限，请确保 [`iam.disableCrossProjectServiceAccountUsage`](https://docs.cloud.google.com/iam/docs/attach-service-accounts?hl=zh-cn#enabling-cross-project) 未强制执行，以允许跨项目关联服务账号。。为确保 `iam.disableCrossProjectServiceAccountUsage` 未强制执行，请运行以下命令：

  ```
  gcloud resource-manager org-policies disable-enforce \
    iam.disableCrossProjectServiceAccountUsage \
    --project=PROJECT_ID
  ```
