---
title: "AlphaGenome 2 (MaaS)"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas?hl=zh-cn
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

借助 **AlphaGenome 2 托管式模型即服务 (MaaS)** (`google/alphagenome2-maas`)，您可以直接在 Gemini Enterprise Agent Platform 上针对 Google 托管的无服务器端点运行在线序列、区间、变异、*计算机模拟*诱变 (ISM) 和单细胞条件预测。您无需预配 GPU 或管理端点，并且系统会按需按**科学令牌**对用量进行结算。

> **注意：**如果您需要在自己的 Google Cloud项目或 `us-central1` 之外的部署中使用专用的自行管理 GPU 容量，请参阅 [AlphaGenome 2（自行部署）](alphagenome-2-self-deployed.md)。

## 主要功能

AlphaGenome 2 MaaS 提供以下功能：

- **零基础设施无服务器推理**：通过 HTTPS (`us-central1`) 直接从您的 Google Cloud 项目调用 Google 托管的 H100 基础设施，并内置 Identity and Access Management (IAM) 身份验证和 VPC Service Controls (`restricted.googleapis.com`) 兼容性。
- **零数据保留 (ZDR)**：序列、变异和单细胞载荷会在内存中进行临时处理，以满足您的预测请求，并且不会被记录、持久化存储或用于模型训练。
- **多模态和多物种预测**：预测 14 种基因组模态的调控活性：基因表达（`RNA_SEQ`、`CAGE`）、染色质可及性（`ATAC`、`DNASE`）、组蛋白修饰和转录因子结合（`CHIP_HISTONE`、`CHIP_TF`）、DNA 甲基化 (`METHYLATION`)、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、`SPLICE_JUNCTIONS`）、3D 染色质接触图 (`CONTACT_MAPS`) 以及人类（`GRCh38`/`Organism.HOMO_SAPIENS`）和小鼠（`GRCm38`/`Organism.MUS_MUSCULUS`）的单细胞模态（`SC_ATAC`、`SC_GENE_EXPRESSION` 和 `SC_GENE_EXPRESSION_DENOISED`，需要 `cell_conditioning`）。
- **灵活的上下文窗口，最大可达 1 MB**：支持 16 KB (`16,384 bp`)、100 KB (`131,072 bp`)、500 KB (`524,288 bp`) 和 1 MB (`1,048,576 bp`) 的 DNA 序列长度。
- **单细胞条件和细胞状态编码器**：

  - 通过传递 `cell_conditioning`，在自定义单细胞 RNA-seq 计数矩阵（`anndata.AnnData`，包含原始整数 UMI 计数和 Ensembl `ENSG...` 基因 ID）上对 DNA 序列和变异预测进行条件化。
  - 使用 `dna_model.encode_cells(adata)` 提取潜在单细胞嵌入 (`CELL_EMBEDDINGS`)。

- **模型折叠选择**：查询完整的训练后集成 (`ModelVersion.ALL_FOLDS`，默认) 或交叉验证折叠 1 (`ModelVersion.FOLD_1`)。将 `ModelVersion.FOLD_1` 与 `encode_cells` 或 `cell_conditioning` 结合使用时，细胞编码器会屏蔽折叠 1 训练区间之外的基因。
- **内置 Science Token 使用情况跟踪**：`MaasDnaClient` 会通过 `dna_model.last_usage_metadata` 和 `dna_model.total_usage_metadata` 自动记录每个请求和累计会话令牌使用情况。

### 与 AlphaGenome 1 的区别

与 [AlphaGenome 1](alphagenome.md) 相比，AlphaGenome 2 引入了以下变化：

- **每次调用都需要条件**：每次预测和评分调用都需要参考条件 (`condition=`) 或人类单细胞表达条件 (`cell_conditioning=`)，每次调用评估一个条件。
- **特定细胞类型的条件和插补**：使用 `supported_conditions()` 查询 2,799 个人类 (`Organism.HOMO_SAPIENS`) 和 838 个小鼠 (`Organism.MUS_MUSCULUS`) 参考本体条件下的观测和插补轨迹。每个输出轨道都带有 `imputation_mode` 标签（`observed`、`imputed_supported` 或 `imputed_exploratory`）。
- **无需微调即可进行表达条件化**：通过 `cell_conditioning` 传递您自己的人类单细胞 RNA-seq 计数矩阵 (`anndata.AnnData`)，以预测未见细胞状态下的调控活性和突变效应，或使用 `encode_cells` 提取潜在嵌入。
- **更新了模态和变体分数**：添加了 `METHYLATION`、`SC_ATAC`、`SC_GENE_EXPRESSION` 和 `SC_GENE_EXPRESSION_DENOISED`，并移除了 `PROCAP`（使用 `CAGE` 表示转录起始位点活性）。`SPLICE_SITES` 针对特定条件，每个条件有五个通道，`CONTACT_MAPS` 值无法直接与 AlphaGenome 1 进行比较，并且变异评分器仅返回 `raw_score`（无 `quantile_score` 列）。如需了解完整的移植详情，请参阅[从 AlphaGenome 1 迁移](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。

## 服务配置、区域和配额

下表列出了 AlphaGenome 2 MaaS 的服务配置、区域可用性、IAM 要求和配额指标：

| 属性 | 值 |
| --- | --- |
| **发布商模型 ID** | `publishers/google/models/alphagenome2-maas` |
| **受支持的国家/地区** | `us-central1` |
| **API 端点** | `https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/endpoints/google/science/inference` |
| **所需 IAM 角色** | 针对使用方项目的 Agent Platform User（`roles/aiplatform.user`，用于授予 `aiplatform.endpoints.predict` 权限） |
| **速率配额指标** | `aiplatform.googleapis.com/online_prediction_requests_per_base_model`（`base_model=alphagenome2-maas`，默认每个使用方项目 100 QPM） |
| **上下文长度上限** | 序列长度上限为 1 MB (`1,048,576 bp`) |

每个 10 bp ISM 分块、批处理项和 `encode_cells` 批处理（最多 256 个单元）都会计为单独的请求，计入每个项目的 QPM 配额。Cloud SDK 会自动使用指数退避算法重试 HTTP `429` 响应。

## 开始使用

如需查询 AlphaGenome 2 MaaS，请配置身份验证、安装 Python SDK 并初始化 `MaasDnaClient`。

### 前提条件和身份验证

在查询 AlphaGenome 2 MaaS 之前，请完成以下步骤：

1. 在使用方项目中**启用 Agent Platform API** (`aiplatform.googleapis.com`)：

   ```bash
   gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID
   ```
2. **IAM 权限和应用默认凭证**：

  - 向您的用户账号或服务账号授予 `PROJECT_ID` 的 Agent Platform User (`roles/aiplatform.user`) 角色。如果您使用服务账号模拟 (`service_account=...`)，则调用方凭据还需要目标服务账号的 Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`) 角色。
  - 在本地终端、虚拟机、Gemini Enterprise Agent Platform Workbench 或 Colab Enterprise 环境中对应用默认凭证 (ADC) 进行身份验证：

    ```bash
    gcloud auth application-default login
    ```

### 安装 Python SDK

AlphaGenome 2 Cloud SDK (`v0.1.5`) 的 wheel 文件可在 [GoogleCloudPlatform GitHub 代码库](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/8a98ce8a5f3c703a5dd3488664015355ce8ce02b/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl)中找到。在 Python 3.11 或更高版本的虚拟环境中，下载、验证并安装 wheel 文件（这也会安装 `alphagenome>=2.0.0` 和所需的依赖项）：

```bash
# Install the pinned AlphaGenome 2 Cloud SDK wheel file with SHA-256 verification
pip install "https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/8a98ce8a5f3c703a5dd3488664015355ce8ce02b/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl#sha256=13d141086edef744d3463db377467c370ccff6cb9165b7b7ad40705cbf56d442"
```

### 初始化 MaaS 客户端

通过传递 Google Cloud `PROJECT_ID`和`location="us-central1"`来初始化`MaasDnaClient`。`MaasDnaClient` 实现了标准 AlphaGenome 2 `DnaModel` 接口：

```python
import alphagenomev2_cloud_sdk

# Replace PROJECT_ID with your Google Cloud project ID.
dna_model = alphagenomev2_cloud_sdk.create_maas_client(
    project="PROJECT_ID",
    location="us-central1",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `SERVICE_ACCOUNT_EMAIL`：要模拟的服务账号的可选邮箱。

## 示例和教程

由于 `dna_model` 实现了标准 AlphaGenome 2 `DnaModel` 接口（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants`、`encode_cells`、`supported_conditions` 和 `observed_metadata`），因此您可以直接针对 AlphaGenome 2 MaaS 运行[官方 Google DeepMind AlphaGenome 文档](https://www.alphagenomedocs.com)中的示例、教程和生物学工作流（`predict_interval_gradients` 在代管式 MaaS 上不可用）：

1. 按照[安装 Python SDK](../../index.md#install-the-python-sdk) 中的说明安装 `alphagenomev2_cloud_sdk-0.1.5-py3-none-any.whl`。
2. 将示例中的 `dna_client.create(...)` 客户端初始化步骤替换为 `dna_model = alphagenomev2_cloud_sdk.create_maas_client(project="PROJECT_ID", location="us-central1")`，如[初始化 MaaS 客户端](../../index.md#initialize-the-maas-client)中所示。
3. 运行所有下游预测、变异评分、计算机模拟诱变、单细胞调节 (`cell_conditioning`) 和可视化代码，无需进行任何更改。

## Science Token 计量和用量跟踪

AlphaGenome 2 MaaS 会根据 **AlphaGenome2 - Science Tokens** SKU（`CF73-DCB1-B1E7`，指标 `com.googleapis/services/aiplatform/Publisher/prediction/input_tokens`）计量用量，并向您的使用方 Google Cloud 项目计费。

### 科学代币计算

对于 DNA 预测和评分调用（`predict_sequence`、`predict_interval`、`predict_variant`、`score_interval` 和 `score_variant`），科学 token 会根据输入 DNA 上下文长度（**1 个科学 token = 1,000 个输入碱基对**，使用 `ceil(base_pairs / 1,000)` 向上取整）按请求实例计算，与请求的输出模态数量无关。由于每次调用都会评估一个条件，因此查询多个条件会单独对每个条件计费（例如，以 1 MB 的大小对 50 个条件进行评分会消耗 52,450 个 Science Token）：

| 输入序列上下文窗口 | 碱基对 | 科学代币 (`inputTokenCount`) |
| --- | --- | --- |
| `SEQUENCE_LENGTH_16KB` | `16,384 bp` | **17** |
| `SEQUENCE_LENGTH_100KB` | `131,072 bp` | **132** |
| `SEQUENCE_LENGTH_500KB` | `524,288 bp` | **525** |
| `SEQUENCE_LENGTH_1MB` | `1,048,576 bp` | **1,049** |

> **注意：**由于 `score_ism_variants` 会在客户端 (`MAX_ISM_INTERVAL_WIDTH = 10`) 上将 `ism_interval` 拆分为 10 bp 的分块，并为每个分块发送单独的请求，因此每个 10 bp 的分块都会按完整的 `interval` 上下文窗口（`ceil(base_pairs / 1,000)` 个 Science Token）计费，并计为 1 个 QPM 请求。例如，在 1 MB 上下文窗口中对 50 bp 的 `ism_interval` 进行评分会发送 5 个请求，并消耗 5 x 1,049 = 5,245 个 Science Token。

元数据和辅助操作（`supported_conditions()`、`observed_metadata()` 和 `encode_cells()`）不会消耗 DNA Science Token。

### 在 Python 中检查 token 使用情况

`MaasDnaClient` 会自动捕获 MaaS 端点在每次请求时返回的 `usageMetadata` 信封。`last_usage_metadata` 仅反映最近的 HTTP 请求；对于发出多个请求的调用（例如 `score_ism_variants` 或批量方法），请事先调用 `reset_usage_metadata()`，然后读取 `total_usage_metadata`：

```python
# Inspect token consumption from the most recent HTTP request
print("Last HTTP request token usage:", dna_model.last_usage_metadata)
# Example for 1 MB: {'inputTokenCount': 1049, 'outputTokenCount': 0}

# Inspect cumulative token consumption across the client session
print("Cumulative session token usage:", dna_model.total_usage_metadata)

# Reset cumulative session counters at any time
dna_model.reset_usage_metadata()
```

如需了解商业价格详情，请[联系 Google Cloud 销售专家](https://cloud.google.com/contact?hl=zh-cn)或与您的 Google Cloud 客户支持团队合作。

## 限制

AlphaGenome 2 MaaS 存在以下限制：

- **仅限研究用途**：AlphaGenome 2 是一款研究工具，不适用于临床诊断，也未获准用于临床诊断。
- **1 MB 上下文范围和序列字母表**：单个预测查询无法捕获跨度超过 1 MB (`1,048,576 bp`) 的长距离基因组相互作用。输入序列仅接受 `A`、`C`、`G`、`T` 和 `N` 字符。
- **单细胞条件作用范围和批次限制**：动态单细胞条件作用 (`cell_conditioning`) 和细胞编码 (`encode_cells`) 仅支持人类 (`Organism.HOMO_SAPIENS`) 数据，并且不会跨数据集执行批次效应校正。将 `cell_conditioning=adata` 传递给预测或变体评分方法会强制执行 256 个单元格 (`MAX_CONDITIONING_CELLS = 256`) 的硬性上限，并且不会自动批处理。传递超过 256 个单元格会引发 `ValueError`；使用 `alphagenome.models.v2` 中的 `gene_counts_condition.subsample(adata, n_cells=256, label_key=...)` 对较大的总体进行下采样。相比之下，`dna_model.encode_cells(adata)` 会自动将较大的 `AnnData` 输入批量处理为最多 256 个单元格的并行请求。
- **变体评分器限制**：每个 `score_variant` 调用最多接受 23 个评分器 (`MAX_VARIANT_SCORERS_PER_REQUEST = 23`)。`PolyadenylationScorer` (`RECOMMENDED_VARIANT_SCORERS["POLYADENYLATION"]`) 仅支持人类 (`Organism.HOMO_SAPIENS`)，在小鼠 (`Organism.MUS_MUSCULUS`) 上会引发 `ValueError`。
- **无微调或输入梯度**：不支持对私有训练数据集进行微调；使用 `cell_conditioning` 可在不重新训练的情况下适应未见的人体细胞状态。托管式 MaaS 不支持 `predict_interval_gradients`。
- **在线无状态推理**：AlphaGenome 2 MaaS 仅限于无状态在线推理（每个 HTTP 请求 1 个 DNA 序列、区间或变异实例，由客户端 SDK 自动并行化批量调用；无客户 Cloud Storage 存储桶 I/O）。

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

您可以通过以下方式获取 AlphaGenome 2 MaaS 的文档和支持：

- **API 参考文档和教程**：如需查看完整的 API schema、数据结构和生物学教程，请参阅[官方 AlphaGenome 文档](https://www.alphagenomedocs.com)。如需针对 AlphaGenome 2 MaaS 运行任何官方教程，请将 `dna_client` 初始化步骤替换为 `create_maas_client(project="PROJECT_ID", location="us-central1")`，如[初始化 MaaS 客户端](../../index.md#initialize-the-maas-client)中所示。
- **基因组学和模型输出支持**：加入 [AlphaGenome 社区论坛](https://www.alphagenomecommunity.com/)，提出有关生物学、模型预测和解读的问题。
- **平台和配额支持**：如果您对 QPM 速率配额 (`alphagenome2-maas`) 或 Science Token 结算有疑问，请联系您的 Google Cloud客户支持团队，或向 Cloud Customer Care 提交支持请求。

## 后续步骤

- 使用 [AlphaGenome 2（自行部署）](alphagenome-2-self-deployed.md)部署专用 GPU 端点。
- 了解 [AlphaGenome 1](alphagenome.md) 中的 GA 自行部署版本。
