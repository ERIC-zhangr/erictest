---
title: "RAG 引擎支持的文档类型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

默认解析器支持以下文件类型及其文件大小限制：

| 文件类型 | 文件大小限制 |
| --- | --- |
| Google 文档 | 从 Google Workspace 导出时为 10 MB |
| Google 绘图 | 从 Google Workspace 导出时为 10 MB |
| Google 幻灯片 | 从 Google Workspace 导出时为 10 MB |
| HTML 文件 | 10 MB |
| JSON 文件 | 10 MB |
| JSONL 或 NDJSON 文件 | 10 MB |
| Markdown 文件 | 10 MB |
| Microsoft PowerPoint 幻灯片（PPTX 文件） | 10 MB |
| Microsoft Word 文档（DOCX 文件） | 50 MB |
| PDF 文件 | 50 MB |
| 文本文件 | 10 MB |

[LLM 解析器](llm-parser.md)支持其他文件类型。

可以将 RAG Engine 与其他文档类型搭配使用，但可能会生成质量不佳的回答。

## 后续步骤

- [微调 RAG 转换](fine-tune-rag-transformations.md)
