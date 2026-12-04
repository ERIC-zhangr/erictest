---
title: "AlphaGenome 1"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome?hl=zh-cn
---

> **重要提示：**AlphaGenome 1 是一种调查工具，**不**适用于临床诊断，也未获准用于临床诊断。

*视频时长：30 分钟*

[AlphaGenome 1](https://doi.org/10.1038/s41586-025-10014-0) 是由 Google DeepMind 开发的深度学习基础模型，可预测人类基因组中 DNA 序列的功能调控效应。通过以单碱基分辨率分析多达 100 万个碱基对 (1 MB) 的 DNA 序列，该模型可以预测遗传变异如何影响 11 种基因组模态的分子和生物机制：基因表达（`RNA_SEQ`、`CAGE`、`PROCAP`）、染色质可及性（`ATAC`、`DNASE`）、组蛋白修饰和转录因子结合（`CHIP_HISTONE`、`CHIP_TF`）、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、`SPLICE_JUNCTIONS`）以及 3D 染色质接触图谱 (`CONTACT_MAPS`)。

本文档简要介绍了 Gemini Enterprise Agent Platform 上的 AlphaGenome 模型系列，并展示了如何部署和查询 AlphaGenome 1（`alphagenome-004` 和 `alphagenome-003`）。

## 模型版本和服务选项

Gemini Enterprise Agent Platform 同时提供 AlphaGenome 2（预览版）和 AlphaGenome 1（正式版）：

| 模型和投放选项 | 发布阶段 | 模型 ID | 结算模式 | 文档 |
| --- | --- | --- | --- | --- |
| **AlphaGenome 2 (MaaS)** | 预览 | `publishers/google/models/alphagenome2-maas` | 无服务器，按 Science Token (`us-central1`) 计费 | [AlphaGenome 2 (MaaS)](alphagenome-2-maas.md) |
| **AlphaGenome 2（自行部署）** | 预览 | `publishers/google/models/alphagenome2` (`alphagenome2-001`) | 按 GPU 小时计费的模型许可费加上计算基础架构费用 | [AlphaGenome 2（自行部署）](alphagenome-2-self-deployed.md) |
| **AlphaGenome 1（自行部署）** | 正式版 (GA) | `alphagenome-004`（默认，统一的 gRPC 和 HTTP）和 `alphagenome-003`（旧版 HTTP） | 付费订阅和计算基础架构 | 本页中记录 |

AlphaGenome 2 引入了改进的细胞类型特异性、跨 2,799 种人类和 838 种小鼠生物学条件的模态插补、灵活的上下文窗口（16 KB、100 KB、500 KB 和 1 MB）、DNA 甲基化和单细胞输出模态，以及动态单细胞 RNA-seq 条件。本页面的其余部分介绍了如何部署和查询 AlphaGenome 1。

## 硬件和部署要求

由于 AlphaGenome 1 的深度架构和 1 MB 上下文窗口，该模型对硬件和内存有严格的要求。本部分包含以下主题：

- [支持的虚拟机和 GPU 配置](../../index.md#supported-configurations)
- [支持的加速器和机器类型](../../index.md#supported-accelerator-and-machine-types)
- [配额要求](../../index.md#quota-requirements)

### 支持的虚拟机和 GPU 配置

AlphaGenome 1 至少需要一个节点。您可以使用配备 NVIDIA A100 或 H100 加速器的机器类型将模型部署到 Agent Platform 端点。

如果您需要额外的容量来处理增加的请求量，可以在 Agent Platform 端点上配置自动扩缩，以自动添加节点。如需了解详情，请参阅[使用自动扩缩功能扩缩推理节点](../../machine-learning/predictions/autoscaling.md)。

### 支持的加速器和机器类型

从以下支持的机器类型中进行选择，这些机器类型可提供所需的 80 GB GPU 内存：

- **NVIDIA H100 (80 GB)**：`a3-highgpu-1g`、`a3-highgpu-2g`、`a3-highgpu-4g`、`a3-highgpu-8g`
- **NVIDIA A100 (80 GB)**：`a2-ultragpu-1g`、`a2-ultragpu-2g`、`a2-ultragpu-4g`、`a2-ultragpu-8g`
- **NVIDIA H100 Mega (80 GB)**：`a3-megagpu-8g`

> **注意：**不支持 40 GB A100 `a2-highgpu` 系列。

如需了解详细规范，请参阅[为推理配置计算资源](../../machine-learning/predictions/configure-compute.md#machine-types)。

### 配额要求

在部署模型之前，请确保您的 Google Cloud 项目在目标区域中具有足够的 GPU 服务配额，可满足以下指标的要求：

- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_a100_80gb_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_mega_gpus`
- `compute.googleapis.com/gpus_per_gpu_family`

## 部署 AlphaGenome 1

AlphaGenome 1 可作为 Model Garden 中的自行部署模型使用。如需详细了解如何预配端点基础架构并将模型部署到 Google Cloud 项目，请参阅[从 Model Garden 部署开放模型](deploy-model-garden.md)。

Model Garden 为 AlphaGenome 1 提供以下服务版本：

- **`alphagenome-004`（默认，统一 gRPC 和 HTTP）**：通过一个统一容器提供所有七种 `DnaModelService` 方法（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants` 和 `output_metadata`），该容器同时支持端口 `8081` 上的 HTTP/2 gRPC 流式传输和端口 `8080` 上的 HTTP 流式传输 (`streamRawPredict`)：

  - **公开（共享端点）(gRPC)**：在 Model Garden 中部署时，在**端点访问权限**下选择**公开（共享端点）**，以通过 gRPC 流式传输（`PredictionService.StreamDirectRawPredict`，使用 `dna_client_grpc.create_vertex_client`）查询模型。通过 gRPC 调用模型可直接传输压缩的二进制张量块，而无需 JSON 或 base64 序列化开销，从而减少 1 MB 轨道预测的延迟时间，并避免高并发多变体工作负载（例如计算机饱和诱变 [`score_ism_variants`]）中的 HTTP 网关超时。
  - **公开（专用端点）(HTTP)**：在 Model Garden 中部署时，请保留默认的**公开（专用端点）**选项，以便通过 HTTP 流式传输（`streamRawPredict` 使用 `dna_client_http.create_http_client`）查询模型，该选项会流式传输分块二进制 protobuf 载荷 (`proto_b64`)，不受共享端点 10 MB HTTP 响应大小限制的影响。
  - **折叠选择**：`alphagenome-004` 上的 gRPC 和 HTTP 客户端都支持使用 `model_version` 参数选择模型折叠（默认为 `ALL_FOLDS`，或单个折叠 `FOLD_0` 到 `FOLD_3`）。

- **`alphagenome-003`（旧版 HTTP）**：通过端口 `8080` 上的 HTTP/1.1 流式传输 (`streamRawPredict`) 提供预测，并保持可用，以便与现有 HTTP 客户端部署向后兼容。

## 使用 AlphaGenome 1

您可以使用 Python SDK（在共享端点上通过 gRPC，或在专用端点上通过 HTTP）以编程方式与已部署的 AlphaGenome 1 端点进行交互。

如需查看完整的 API 参考文档、参数定义和详细架构，请参阅[官方 AlphaGenome 文档](https://www.alphagenomedocs.com)。

### 前提条件和身份验证

Agent Platform 使用 Identity and Access Management (IAM) 管理对已部署端点的访问权限。确保您的执行环境（例如本地终端、虚拟机或 Colaboratory）已使用具有 Agent Platform User (`roles/aiplatform.user`) IAM 角色的服务账号或用户凭证进行身份验证。

### 使用量 (`alphagenome-004`)

以下示例展示了如何使用 Python SDK 查询已部署的 `alphagenome-004` 端点：

### Python

#### 安装 SDK

AlphaGenome 1 Cloud SDK (`alphagenome-004`) 的 wheel 文件可在 [GoogleCloudPlatform GitHub 代码库](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl)中找到。运行以下命令，下载并安装 wheel 文件：

```bash
# Download the wheel file
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl

# Install the wheel file
pip install alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl
```

#### 初始化客户端

在查询模型之前，请为已部署的 `alphagenome-004` 端点初始化客户端。gRPC 客户端 (`GrpcDnaClient`) 和 HTTP 客户端 (`HttpDnaClient`) 均实现标准 `alphagenome.models.dna_model.DnaModel` 接口。

如需通过 gRPC 流式传输连接到 `alphagenome-004` **共享（标准）端点**，请将 Agent Platform 端点资源名称传递给 `dna_client_grpc.create_vertex_client`：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_grpc

# Specify the standard (shared) endpoint resource name:
endpoint = "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID"

# Optional: Specify `service_account` for service account impersonation, or
# `model_version` to select a specific fold ("ALL_FOLDS", "FOLD_0", "FOLD_1",
# "FOLD_2", or "FOLD_3").
dna_model = dna_client_grpc.create_vertex_client(
    endpoint=endpoint,
    # service_account="SERVICE_ACCOUNT_EMAIL",
    # model_version=dna_client.ModelVersion.ALL_FOLDS,
)
```

如果您将 `alphagenome-004` 部署到**专用端点**，请使用 `dna_client_http.create_http_client`：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_http

# Create the HTTP client pointing to the dedicated endpoint streamRawPredict URL.
dna_model = dna_client_http.create_http_client(
    vertex_ai_url="https://ENDPOINT_DNS/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:streamRawPredict",
    # service_account="SERVICE_ACCOUNT_EMAIL",
    # model_version=dna_client.ModelVersion.ALL_FOLDS,
)
```

#### 预测 DNA 序列的轨迹

使用 `predict_sequence` 预测原始 DNA 字符串的基因组模态：

> **注意：**序列必须填充到支持的上下文长度（最多 1 MB）。

```python
# Pad a synthetic sequence to 1 MB using 'N' for unknown/padding bases
padded_sequence = 'GATTACA'.center(dna_client.SEQUENCE_LENGTH_1MB, 'N')

output = dna_model.predict_sequence(
    sequence=padded_sequence,
    requested_outputs=[
        dna_client.OutputType.CAGE,   # Transcription Start Sites
        dna_client.OutputType.DNASE,  # Chromatin Accessibility
    ],
    ontology_terms=[
        'UBERON:0002048',             # Lung tissue ontology term
    ],
)

# Access prediction values (shape: sequence_length, num_tracks)
dnase_signals = output.dnase.values
dnase_metadata = output.dnase.metadata
```

#### 预测参考基因组区间的轨道

使用 `predict_interval` 直接从参考基因组中的特定染色体区域预测模态：

```python
from alphagenome.data.genome import Interval

# Define a genomic interval and resize it to the 1 MB context window
interval = Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
    name='CYP2B6',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

output = dna_model.predict_interval(
    interval=interval,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114'],  # Right liver lobe
)
```

#### 预测基因组轨道上的突变效应

使用 `predict_variant` 生成一个区间内的配对参考 (`reference`) 和突变 (`alternate`) 轨道预测：

```python
from alphagenome.data import genome

interval = genome.Interval(
    chromosome='chr19',
    start=41003816,
    end=41005864,
    strand='.',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

variant = genome.Variant(
    chromosome='chr19',
    position=41004840,
    reference_bases='C',
    alternate_bases='T',
)

variant_output = dna_model.predict_variant(
    interval=interval,
    variant=variant,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114'],
)

ref_rna_values = variant_output.reference.rna_seq.values
alt_rna_values = variant_output.alternate.rna_seq.values
```

#### 对突变效应进行评分

使用 `score_variant` 总结通过将参考 (`REF`) 序列与替代 (`ALT`) 突变序列进行比较而预测的遗传变异效应：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the genetic variant
variant = genome.Variant(
    chromosome='chr22',
    position=36201698,
    reference_bases='A',
    alternate_bases='C',
)

# Select the recommended variant scoring method for RNA-Seq
variant_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['RNA_SEQ']

# Execute the scoring
variant_scores = dna_model.score_variant(
    interval=variant.reference_interval.resize(dna_client.SEQUENCE_LENGTH_1MB),
    variant=variant,
    variant_scorers=[variant_scorer],
)

# Output is returned as a list of AnnData objects containing raw and quantile scores
print("Scores shape:", variant_scores[0].X.shape)
```

#### 对基因组区间进行评分

使用 `score_interval` 计算基因掩码区间在基因组区域中的得分：

```python
from alphagenome.data import genome
from alphagenome.models import interval_scorers

interval = genome.Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

interval_scorer = interval_scorers.RECOMMENDED_INTERVAL_SCORERS['RNA_SEQ']

interval_scores = dna_model.score_interval(
    interval=interval,
    interval_scorers=[interval_scorer],
)

print("Interval scores shape:", interval_scores[0].X.shape)
```

#### 运行计算机模拟饱和诱变

使用 `score_ism_variants` 评估目标 `ism_interval` 中所有可能的单核苷酸变异：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the 1 MB sequence context interval and a target 50 bp ISM window
sequence_interval = genome.Interval(
    chromosome='chr19',
    start=41003816,
    end=41005864,
).resize(dna_client.SEQUENCE_LENGTH_1MB)

ism_interval = genome.Interval(
    chromosome='chr19',
    start=41004815,
    end=41004865,
)

dnase_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['DNASE']

ism_scores = dna_model.score_ism_variants(
    interval=sequence_interval,
    ism_interval=ism_interval,
    variant_scorers=[dnase_scorer],
)

print("Number of variants scored:", len(ism_scores))
```

### 使用量 (`alphagenome-003`)

### Python

#### 安装 SDK

AlphaGenome 1 Cloud SDK 的 Wheel 文件可在 [GoogleCloudPlatform GitHub 代码库](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl)中找到。您可以通过运行以下命令来下载 Wheel 文件：

```bash
# Download the whl file using -
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl

# Install the whl file
pip install alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl
```

#### 初始化客户端

您必须先初始化客户端，然后才能使用该模型：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_http

# Create the HTTP client pointing to the Agent Platform endpoint.
# The `service_account` parameter is optional and only required if you are
# choosing to authenticate via service account impersonation.
dna_model = dna_client_http.create_http_client(
    vertex_ai_url=vertex_ai_url,
    # service_account=service_account  # Uncomment to use service account impersonation
)
```

#### 预测 DNA 序列的轨迹

使用 `predict_sequence` 预测原始 DNA 字符串的基因组模态：

> **注意：**序列必须正好填充到 1 MB。

```python
# Pad a synthetic sequence to 1 MB using 'N' for unknown/padding bases
padded_sequence = 'GATTACA'.center(dna_client.SEQUENCE_LENGTH_1MB, 'N')

output = dna_model.predict_sequence(
    sequence=padded_sequence,
    requested_outputs=[
        dna_client.OutputType.CAGE,   # Transcription Start Sites
        dna_client.OutputType.DNASE,  # Chromatin Accessibility
    ],
    ontology_terms=[
        'UBERON:0002048',             # Lung tissue ontology term
    ]
)

# Access prediction values (shape: sequence_length, num_tracks)
dnase_signals = output.dnase.values
dnase_metadata = output.dnase.metadata
```

#### 预测参考基因组区间的轨道

使用 `predict_interval` 直接从参考基因组中的特定染色体区域预测模态：

```python
from alphagenome.data.genome import Interval

# Define a genomic interval and resize it to the 1Mb context window
interval = Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
    name='CYP2B6'
).resize(dna_client.SEQUENCE_LENGTH_1MB)

output = dna_model.predict_interval(
    interval=interval,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114']  # Right liver lobe
)
```

#### 对突变效应进行评分（计算机模拟诱变）

使用 `score_variant` 比较参考 (REF) 序列与替代 (ALT) 突变序列的预测表达：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the genetic variant
variant = genome.Variant(
    chromosome='chr22',
    position=36201698,
    reference_bases='A',
    alternate_bases='C',
)

# Select the variant scoring method for RNA-Seq
variant_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['RNA_SEQ']

# Execute the scoring
variant_scores = dna_model.score_variant(
    interval=variant.reference_interval.resize(dna_client.SEQUENCE_LENGTH_1MB),
    variant=variant,
    variant_scorers=[variant_scorer],
    fix_negative_strand=True
)

# Output is returned as an AnnData object containing raw and quantile scores
print("Scores shape:", variant_scores[0].X.shape)
```

## 价格

AlphaGenome 1 需要付费订阅。如需了解 AlphaGenome 1 的价格，请[联系 Google Cloud 销售专家](https://cloud.google.com/contact?hl=zh-cn)或与您的 Google Cloud客户支持团队合作。

您需要承担用于托管模型的基础设施的费用，包括 Agent Platform 端点和部署模型的 GPU 实例。如需了解详情，请参阅 [Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)。

## 限制

AlphaGenome 1 存在以下限制：

- **仅供研究使用**：AlphaGenome 1 是一种研究工具，不适用于临床诊断，也未获准用于临床诊断。
- **1 MB 上下文范围**：单个预测查询无法捕获距离超过 1 MB 的基因组相互作用。
- **不支持微调**：AlphaGenome 1 不支持在私有训练数据集上进行微调。该模型仅可用于推理。

## 科学参考目录

为支持科学界和开发者社区，下表列出了 AlphaGenome 1 的主要参考资料、文献和资源：

| 资源类型 | 标题和链接 | 说明 |
| --- | --- | --- |
| 经过同行评审的文章 | [利用 AlphaGenome 预测调控突变效应，*Nature*（2026 年 1 月）](https://doi.org/10.1038/s41586-025-10014-0) | 详细介绍模型架构、评估和性能基准的主要科学出版物。 |
| 预印本文章 | [AlphaGenome：利用统一的 DNA 序列模型推进调控突变效应预测，bioRxiv（2025 年 7 月）](https://www.biorxiv.org/content/10.1101/2025.06.25.661532v2) | 同行评审前的初始稿件。 |
| 通知 | [AlphaGenome：AI 助力更深入地理解基因组，Google DeepMind 博客（2025 年 6 月）](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/?hl=zh-cn) | 简要介绍该模型对基因组学影响的发布博文。 |
| API 文档 | [AlphaGenome 文档](https://www.alphagenomedocs.com) | Python SDK 和 HTTP API schema 的技术文档。 |
| 视频演示 | [AlphaGenome：AI 助力更深入地理解基因组](https://www.youtube.com/watch?v=Xbvloe13nak&hl=zh-cn) | 视频演示，概述模型功能和基本交互流程。*（视频时长：30 分钟）* |
| 快速入门笔记本 | [AlphaGenome 1 快速入门 Colab 笔记本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/cloudai_alphagenome_vai_quickstart.ipynb) | 一个笔记本，其中提供了 SDK 初始化和突变效应评分的可执行示例。 |

## 支持与反馈

您可以通过以下方式获取 AlphaGenome 1 的支持：

- **基因组学和模型输出支持**：如需讨论生物学、模型预测或可解释性，或与 Google DeepMind 互动，请加入 AlphaGenome 社区公共论坛：[alphagenomecommunity.com](https://alphagenomecommunity.com)。
- **基础架构和平台支持**：如果您对 Google Cloud配额、加速器、客户端库问题或结算有疑问，请与您的Google Cloud 客户支持团队联系，或向 Cloud Customer Care 提交支持请求。

## 后续步骤

- 使用 [AlphaGenome 2 (MaaS)](alphagenome-2-maas.md) 运行无服务器预测。
- 使用 [AlphaGenome 2（自行部署）](alphagenome-2-self-deployed.md)部署专用 GPU 端点。
