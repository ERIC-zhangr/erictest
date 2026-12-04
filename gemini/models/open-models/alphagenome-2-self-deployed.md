---
title: "AlphaGenome 2（自行部署）"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。
>
>  您可以按照[云端数据处理附录](https://docs.cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明针对此产品处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。非正式版产品“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **重要提示：**AlphaGenome 2 是一种调查工具，**不**适用于临床诊断，也未获准用于临床诊断。

[AlphaGenome 2](https://doi.org/10.64898/2026.11.11.765857) 是 Google DeepMind 的新一代深度学习基础模型，用于以单碱基分辨率预测 DNA 序列的功能调控效应。AlphaGenome 2 在 [AlphaGenome 1](https://doi.org/10.1038/s41586-025-10014-0) 的基础上，提高了细胞类型特异性，实现了跨 2,799 种人类和 838 种小鼠生物学条件的模态插补，并可泛化到自定义单细胞 RNA-seq 数据集。

本指南介绍了在 Gemini Enterprise Agent Platform 上的 Google Cloud项目中自行部署和查询 **AlphaGenome 2**（`google/alphagenome2`，版本 `alphagenome2-001`）所需的硬件要求、部署选项和 Python SDK 工作流。

> **注意：**如需了解按 Science Token 计费的无服务器、零基础架构推理，请参阅 [AlphaGenome 2 (MaaS)](alphagenome-2-maas.md)。

## 主要功能

在 Gemini Enterprise Agent Platform 上自行部署 AlphaGenome 2 可提供以下功能：

- **多模态和多物种预测**：预测 14 种基因组模态的调控活性：基因表达（`RNA_SEQ`、`CAGE`）、染色质可及性（`ATAC`、`DNASE`）、组蛋白修饰和转录因子结合（`CHIP_HISTONE`、`CHIP_TF`）、DNA 甲基化 (`METHYLATION`)、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、`SPLICE_JUNCTIONS`）、3D 染色质接触图 (`CONTACT_MAPS`) 以及人类（`GRCh38`/`Organism.HOMO_SAPIENS`）和小鼠（`GRCm38`/`Organism.MUS_MUSCULUS`）的单细胞模态（`SC_ATAC`、`SC_GENE_EXPRESSION` 和 `SC_GENE_EXPRESSION_DENOISED`，需要 `cell_conditioning`）。
- **灵活的上下文窗口，最大可达 1 MB**：支持 16 KB (`16,384 bp`)、100 KB (`131,072 bp`)、500 KB (`524,288 bp`) 和 1 MB (`1,048,576 bp`) 的 DNA 序列长度。
- **多物种参考本体条件和模态插补**：查询 2,799 个人类 (`Organism.HOMO_SAPIENS`) 和 838 个小鼠 (`Organism.MUS_MUSCULUS`) 组织和细胞类型本体条件（`UBERON`、`CL`、`EFO`、`CLO` 和 `NTR`）中观察到的和插补的轨迹。
- **单细胞条件和细胞状态编码器**：

  - 通过传递 `cell_conditioning`，在自定义单细胞 RNA-seq 计数矩阵（`anndata.AnnData`，包含原始整数 UMI 计数和 Ensembl `ENSG...` 基因 ID）上对 DNA 序列和变异预测进行条件化。
  - 使用 `dna_model.encode_cells(adata)` 提取潜在单细胞嵌入 (`CELL_EMBEDDINGS`)（自动并行批处理）。

- **模型折叠选择**：查询完整的训练后集成 (`ModelVersion.ALL_FOLDS`，默认) 或交叉验证折叠 1 (`ModelVersion.FOLD_1`)。将 `ModelVersion.FOLD_1` 与 `encode_cells` 或 `cell_conditioning` 结合使用时，细胞编码器会屏蔽折叠 1 训练区间之外的基因。
- **统一的 gRPC 和 HTTP 流式传输容器**：大型多模态 1 MB 轨迹预测会自动以压缩的 6 MB 以下二进制 protobuf 块的形式进行流式传输，并由客户端 SDK 通过 gRPC 和 HTTP 透明地重新组装。

### 与 AlphaGenome 1 的区别

与 [AlphaGenome 1](alphagenome.md) 相比，AlphaGenome 2 引入了以下变化：

- **每次调用都需要条件**：每次预测和评分调用都需要参考条件 (`condition=`) 或人类单细胞表达条件 (`cell_conditioning=`)，每次调用评估一个条件。
- **特定细胞类型的条件和插补**：使用 `supported_conditions()` 查询 2,799 个人类 (`Organism.HOMO_SAPIENS`) 和 838 个小鼠 (`Organism.MUS_MUSCULUS`) 参考本体条件下的观测和插补轨迹。每个输出轨道都带有 `imputation_mode` 标签（`observed`、`imputed_supported` 或 `imputed_exploratory`）。
- **无需微调即可进行表达条件化**：通过 `cell_conditioning` 传递您自己的人类单细胞 RNA-seq 计数矩阵 (`anndata.AnnData`)，以预测未见细胞状态下的调控活性和突变效应，或使用 `encode_cells` 提取潜在嵌入。
- **更新了模态和变体分数**：添加了 `METHYLATION`、`SC_ATAC`、`SC_GENE_EXPRESSION` 和 `SC_GENE_EXPRESSION_DENOISED`，并移除了 `PROCAP`（使用 `CAGE` 表示转录起始位点活性）。`SPLICE_SITES` 针对特定条件，每个条件有五个通道，`CONTACT_MAPS` 值无法直接与 AlphaGenome 1 进行比较，并且变异评分器仅返回 `raw_score`（无 `quantile_score` 列）。如需了解完整的移植详情，请参阅[从 AlphaGenome 1 迁移](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。

## 硬件和部署要求

由于 AlphaGenome 2 的架构和高达 1 MB 的序列上下文窗口，每个模型副本都需要一个 80 GB 的 NVIDIA A100 或 H100 加速器。

### 支持的虚拟机和 GPU 配置

AlphaGenome 2 至少需要一个节点。从以下支持的机器类型中进行选择，这些机器类型可为每个加速器提供 80 GB 的 GPU 内存：

| 加速器系列 | 支持的机器类型 | 每个副本的 GPU 数量 |
| --- | --- | --- |
| **NVIDIA H100 (80 GB)** | `a3-highgpu-1g`、`a3-highgpu-2g`、`a3-highgpu-4g`、`a3-highgpu-8g` | 1、2、4 或 8 |
| **NVIDIA H100 Mega (80 GB)** | `a3-megagpu-8g` | 8 |
| **NVIDIA A100 (80 GB)** | `a2-ultragpu-1g`、`a2-ultragpu-2g`、`a2-ultragpu-4g`、`a2-ultragpu-8g` | 1、2、4 或 8 |

> **注意：**不支持 40 GB NVIDIA A100 `a2-highgpu` 机器系列。如需动态扩缩容量以提高请求并发性，请[在 Agent Platform 端点上配置自动扩缩](../../machine-learning/predictions/autoscaling.md)。如需了解详细的机器规格，请参阅[为推理配置计算资源](../../machine-learning/predictions/configure-compute.md#machine-types)。

### 配额要求

在部署 AlphaGenome 2 之前，请验证您的 Google Cloud 项目在目标区域（例如 `us-central1`）中是否有足够的加速器系列服务配额：

- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_mega_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_a100_80gb_gpus`
- `compute.googleapis.com/gpus_per_gpu_family`

## 部署 AlphaGenome 2

通过 [AlphaGenome 2 Model Garden 模型卡片](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/alphagenome2?hl=zh-cn)将 AlphaGenome 2（`publishers/google/models/alphagenome2`，版本 `alphagenome2-001`）部署到您的 Google Cloud 项目中。如需了解从 Model Garden 部署自托管模型的一般分步说明，请参阅[从 Model Garden 部署开放模型](deploy-model-garden.md)。初始端点部署最多可能需要 60 分钟，因为容器权重需要加载并通过健康检查。

`alphagenome2-001` 容器在端口 `8081` 上运行 HTTP/2 gRPC 服务器，并在端口 `8080` 上运行 HTTP 流式传输服务器 (`:streamRawPredict`)。您使用的客户端传输取决于您在 Model Garden 中部署时选择的**端点访问权限**设置：

| Model Garden 端点访问选项 | 协议和 API | Python SDK 工厂 | 主要用途 |
| --- | --- | --- | --- |
| **公开（共享端点）** | **gRPC**（`PredictionService.StreamDirectRawPredict`，端口 `8081`） | `create_grpc_client()` | **延迟时间最短，吞吐量最高。**通过原生 HTTP/2 gRPC 流式传输二进制 protobuf 块，没有 JSON 或 base64 帧开销；适用于 1 MB 多模态预测和高并发工作负载，例如*计算机模拟*饱和诱变 (`score_ism_variants`)。 |
| **公开（专用端点）***（界面默认设置）* | **HTTP**（`:streamRawPredict`，端口 `8080`） | `create_http_client()` | **仅支持 HTTPS 的环境。**通过 HTTPS 将分块的 `proto_b64` 载荷流式传输到专用端点 DNS (`ENDPOINT_ID.LOCATION-PROJECT_NUMBER.prediction.vertexai.goog`)，适用于企业防火墙或代理限制出站 gRPC 的网络。 |

> **注意**：除非您的网络路由将 gRPC 定向到专用端点，否则请勿将专用端点 DNS (`*.prediction.vertexai.goog`) 传递给 `create_grpc_client()`。将 `create_grpc_client()` 与标准共享端点搭配使用，将 `create_http_client()` 与专用端点搭配使用。

## 使用 AlphaGenome 2

您可以使用 Python SDK，通过共享端点上的 gRPC 或专用端点上的 HTTP，以编程方式与已部署的 AlphaGenome 2 端点进行交互。

### 前提条件和身份验证

在查询已部署的 AlphaGenome 2 端点之前，请完成以下步骤：

1. **Identity and Access Management (IAM) 权限**：确保您的执行环境（本地工作站、Compute Engine 虚拟机、Gemini Enterprise Agent Platform Workbench 或 Colab Enterprise）已使用在托管端点的项目上被授予 Agent Platform User (`roles/aiplatform.user`) 角色的用户或服务账号凭证进行身份验证。如果您使用服务账号模拟 (`service_account=...`)，则调用方凭据还需要目标服务账号的 Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`) 角色。
2. **对应用默认凭证 (ADC) 进行身份验证**：

   ```bash
   gcloud auth application-default login
   ```

### 安装 Python SDK

AlphaGenome 2 Cloud SDK (`v0.1.5`) 的 wheel 文件可在 [GoogleCloudPlatform GitHub 代码库](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/8a98ce8a5f3c703a5dd3488664015355ce8ce02b/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl)中找到。在 Python 3.11 或更高版本的虚拟环境中，下载、验证并安装 wheel 文件（这也会安装 `alphagenome>=2.0.0` 和所需的依赖项）：

```bash
# Install the pinned AlphaGenome 2 Cloud SDK wheel file with SHA-256 verification
pip install "https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/8a98ce8a5f3c703a5dd3488664015355ce8ce02b/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl#sha256=13d141086edef744d3463db377467c370ccff6cb9165b7b7ad40705cbf56d442"
```

### 初始化客户端

`GrpcDnaClient` (`create_grpc_client`) 和 `HttpDnaClient` (`create_http_client`) 均实现了标准 AlphaGenome 2 `DnaModel` 接口。无论您初始化哪种传输，所有下游预测、评分和可视化代码都是相同的。

#### 通过 gRPC 访问的共享（标准）端点

使用 `create_grpc_client` 通过 gRPC 连接到共享（标准）端点：

```python
import alphagenomev2_cloud_sdk

# Replace PROJECT_ID, LOCATION (for example, "us-central1"), and ENDPOINT_ID
# with your deployed shared endpoint details.
dna_model = alphagenomev2_cloud_sdk.create_grpc_client(
    endpoint="projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

#### 通过 HTTP 访问的专用端点

使用 `create_http_client` 通过 HTTP 连接到专用端点：

```python
import alphagenomev2_cloud_sdk

# Replace ENDPOINT_DNS (for example,
# "1234567890.us-central1-123456789012.prediction.vertexai.goog"),
# PROJECT_ID, and LOCATION with your deployed dedicated endpoint details.
dna_model = alphagenomev2_cloud_sdk.create_http_client(
    endpoint="ENDPOINT_DNS",
    project="PROJECT_ID",
    location="LOCATION",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：端点部署到的区域（例如 `us-central1`）。
- `ENDPOINT_ID`：已部署的 Agent Platform 端点的数字 ID。
- `ENDPOINT_DNS`：专用端点域名 (`ENDPOINT_ID.LOCATION-PROJECT_NUMBER.prediction.vertexai.goog`)，可在 Google Cloud 控制台中的端点详情页面或 `gcloud ai endpoints describe` 的 `dedicatedEndpointDns` 字段中找到。
- `SERVICE_ACCOUNT_EMAIL`：要模拟的服务账号的可选邮箱。

## 示例和教程

由于 `dna_model` 实现了标准 AlphaGenome 2 `DnaModel` 接口（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants`、`encode_cells`、`supported_conditions` 和 `observed_metadata`），因此您可以直接针对已部署的 Google Cloud 端点运行[官方 Google DeepMind AlphaGenome 文档](https://www.alphagenomedocs.com)中的示例、教程和生物学工作流：

1. 按照[安装 Python SDK](../../index.md#install-the-python-sdk) 中的说明安装 `alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl`。
2. 将示例中的 `dna_client.create(...)` 客户端初始化步骤替换为 `dna_model = alphagenomev2_cloud_sdk.create_grpc_client(...)` 或 `dna_model = alphagenomev2_cloud_sdk.create_http_client(...)`，如[初始化客户端](../../index.md#initialize-the-client)中所示。
3. 运行所有下游预测、变异评分、计算机模拟诱变、单细胞调节 (`cell_conditioning`) 和可视化代码，无需进行任何更改。

## 价格

AlphaGenome 2 自行部署的端点采用基于用量的定价模式，除了标准 GPU 基础架构费用外，还会按小时收取每 GPU 模型许可费（高级），计费时长为端点具有活跃服务副本的小时数：

- **每个 GPU 小时的模型许可费（高级版）**：按每个活跃服务小时 (`gpu_count_per_replica * active_replicas * active_hours`) 的每个挂接 GPU 收费，在自动伸缩期间随副本数量自动伸缩，并在模型取消部署或端点删除时立即停止。
- **基础设施计算费用**：需支付标准 Gemini Enterprise Agent Platform 端点 GPU 和主机虚拟机费用。如果您在预留容量上进行部署，计算费用将由您现有的 Compute Engine GPU 预留涵盖，并且仍需支付每 GPU 小时的 AlphaGenome 2 许可费。

如需了解 AlphaGenome 2 的每 GPU 小时溢价费率，请查看 [AlphaGenome 2 Model Garden 模型卡片](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/alphagenome2?hl=zh-cn)上的**价格**详情，或[与 Google Cloud 销售专家联系](https://cloud.google.com/contact?hl=zh-cn)。
如需了解底层计算基础架构的价格，请参阅 [Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)。

## 限制

AlphaGenome 2 自行部署的端点存在以下限制：

- **仅限研究用途**：AlphaGenome 2 是一款研究工具，不适用于临床诊断，也未获准用于临床诊断。
- **1 MB 上下文范围和序列字母表**：单个预测查询无法捕获跨度超过 1 MB (`1,048,576 bp`) 的长距离基因组相互作用。输入序列仅接受 `A`、`C`、`G`、`T` 和 `N` 字符。
- **单细胞条件作用范围和批次限制**：动态单细胞条件作用 (`cell_conditioning`) 和细胞编码 (`encode_cells`) 仅支持人类 (`Organism.HOMO_SAPIENS`) 数据，并且不会跨数据集执行批次效应校正。将 `cell_conditioning=adata` 传递给预测或变体评分方法会强制执行 256 个单元格 (`MAX_CONDITIONING_CELLS = 256`) 的硬性上限，并且不会自动批处理。传递超过 256 个单元格会引发 `ValueError`；使用 `alphagenome.models.v2` 中的 `gene_counts_condition.subsample(adata, n_cells=256, label_key=...)` 对较大的总体进行下采样。相比之下，`dna_model.encode_cells(adata)` 会自动将较大的 `AnnData` 输入批量处理为最多 256 个单元格的并行请求。
- **变体评分器限制**：每个 `score_variant` 调用最多接受 23 个评分器 (`MAX_VARIANT_SCORERS_PER_REQUEST = 23`)。`PolyadenylationScorer` (`RECOMMENDED_VARIANT_SCORERS["POLYADENYLATION"]`) 仅支持人类 (`Organism.HOMO_SAPIENS`)，在小鼠 (`Organism.MUS_MUSCULUS`) 上会引发 `ValueError`。
- **无微调**：此版本不支持对私有训练数据集进行微调；使用 `cell_conditioning` 可在不重新训练的情况下适应未知的人类细胞状态。
- **输入梯度 (`predict_interval_gradients`)**：在自行部署的端点上默认处于停用状态，以缩短启动时间并减少内存用量。通过设置容器环境变量 `ENABLE_INPUT_GRADIENTS=true`，在部署时启用输入梯度。

## 科学参考目录

下表列出了 AlphaGenome 2 的主要参考资料、文献和资源：

| 资源类型 | 标题和链接 | 说明 |
| --- | --- | --- |
| 预印本文章 | [AlphaGenome 2 预测跨细胞状态的调控活性和突变效应，bioRxiv（2026 年 11 月）](https://doi.org/10.64898/2026.11.11.765857) | 详细介绍 AlphaGenome 2 条件架构、表达条件、插补和基准的科学论文。 |
| 通知 | [AlphaGenome 2：破译细胞如何读取 DNA，以更好地了解疾病，Google DeepMind 博客（2026 年 11 月）](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/?hl=zh-cn) | 发布博文，概述了细胞类型特异性变异预测和单细胞条件化功能。 |
| 概览中心 | [AlphaGenome，Google DeepMind](https://deepmind.google/science/alphagenome/?hl=zh-cn) | AlphaGenome 2、AlphaGenome Atlas、案例研究和调查工具概览。 |
| API 文档 | [AlphaGenome 文档](https://www.alphagenomedocs.com) | 技术文档、Python SDK 参考文档、教程和 [AlphaGenome 1 迁移指南](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。 |
| AlphaGenome 1 论文 | [利用 AlphaGenome 预测调控突变效应，*Nature*（2026 年 1 月）](https://doi.org/10.1038/s41586-025-10014-0) | AlphaGenome 1 模型的同行评审出版物。 |
| AlphaGenome Atlas 预印本 | [AlphaGenome Atlas: in silico mutagenesis of the entire human genome improves prioritization and interpretation of non-coding variants, medRxiv（2026 年 9 月）](https://doi.org/10.64898/2026.09.16.26363192) | 该手稿描述了针对 90 亿个人类变异的全基因组计算机模拟诱变，以及 AlphaGenome 变异影响 (AVI) 评分。 |

## 支持与反馈

您可以通过以下方式获取 AlphaGenome 2 的文档和支持：

- **API 参考文档和教程**：如需查看完整的 API schema、数据结构和生物学教程，请参阅[官方 AlphaGenome 文档](https://www.alphagenomedocs.com)。如需针对 Google Cloud 端点运行任何官方教程，请将`dna_client`初始化步骤替换为`create_grpc_client(...)`或`create_http_client(...)`，如[初始化客户端](../../index.md#initialize-the-client)中所示。
- **基因组学和模型输出支持**：加入 [AlphaGenome 社区论坛](https://www.alphagenomecommunity.com/)，提出有关生物学、模型预测和解读的问题。
- **基础架构和部署支持**：如果您对 GPU 配额、端点部署或结算有疑问，请联系您的 Google Cloud 客户支持团队或向 Cloud Customer Care 提交支持请求。

## 后续步骤

- 使用 [AlphaGenome 2 (MaaS)](alphagenome-2-maas.md) 运行无服务器预测，无需管理 GPU。
- 了解 [AlphaGenome 1](alphagenome.md) 中的 GA 自行部署版本。
