---
title: "Gemini Embedding 2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2?hl=zh-cn
---

Gemini Embedding 2 是 Google 的嵌入生成模型，非常适合复杂的检索和分析任务。

Gemini Embedding 2 接受多模态输入，以生成 3072 维向量。它接受图片、文本、文档、音频和视频输入，并将生成的向量在语义上映射到统一的语义空间。这样，您就可以执行各种任务，例如根据文本说明搜索图片。

Gemini Embedding 2 引入了多项功能，可优化嵌入质量和灵活性：

- **自定义任务说明：**通过指定任务说明（例如 `task:code retrieval` 或 `task:search result`），针对预期关系优化嵌入，并针对特定目标检索更准确的结果。
- **可调整的结果大小：**默认情况下，模型会生成 3072 维浮点向量。不过，您可以通过指定 `output_dimensionality` 参数来检索较小维度的输出。
- **Document OCR：**从文档输入中读取 OCR。
- **音轨提取：**从视频输入中提取音轨，并将其与视频帧交错。

如需详细了解如何使用 Gemini Embedding 2，请参阅[获取多模态嵌入](../embeddings/get-multimodal-embeddings.md)。

[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `gemini-embedding-2` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 graph_3 嵌入 仅输出 |  |
| token 数量上限 | 输入 token 数上限 | 8192 |
| 输出词元数上限 | 不适用 |  |
| 输出维度 | 最多 3,072 个（支持 MRL） |  |
| 最大序列长度 | 8,192 个词元 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 不支持 - [批量推理](../embeddings/batch-prediction-genai-embeddings.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [固定配额](../quotas.md) 不支持 |  |
| 技术规格 | **文本** description | - 输入 token 数量上限：8,192 - 每个提示的文件数量上限：1 - 每个文件的页数上限（对于 PDF）：6 - 每个文件的文件大小上限：不适用 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `text/plain`、`application/pdf` |
| **图片** photo | - 每个提示的图片数量上限：6 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：无限制 - Google Cloud Storage 中每个文件的文件大小上限：无限制 - 每个提示的输出图片数量上限：不适用 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/bmp`、`image/heic`、`image/heif`、`image/avif` |  |
| **视频** videocam | - 视频时长上限（包含音频）：80 秒 - 视频时长上限（不含音频）：120 秒 - 每个提示的视频数量上限：1 - 支持的 MIME 类型： `video/mpeg`、`video/mp4` |  |
| **音频** mic | - 每个提示的音频时长上限：180 秒 - 每个提示的音频文件数量上限：1 - 支持的 MIME 类型： `audio/mp3`、`audio/wav` |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 美国多区域：`us` - 欧洲多区域：`eu` |
| 知识截点日期 | 2025 年 11 月 |  |
| 版本 | - `gemini-embedding-2` - `gemini-embedding-2-preview` |  |
