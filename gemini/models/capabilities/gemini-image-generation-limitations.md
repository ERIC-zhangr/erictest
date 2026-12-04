---
title: "Gemini 图片生成限制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations?hl=zh-cn
---

Gemini 图片生成功能存在以下限制：

- 为了获得 Gemini 2.5 Flash Image 的最佳性能，请使用以下语言：EN、es-MX、ja-JP、zh-CN 或 hi-IN。为了获得 Gemini 3 Pro Image 的最佳性能，请使用以下语言：ar-EG、de-DE、EN、es-MX、fr-FR、hi-IN、id-ID、it-IT、ja-JP、ko-KR、pt-BR、ru-RU、ua-UA、vi-VN 和 zh-CN
- 图片生成不支持音频或视频输入。
- 模型可能不会生成您要求的确切数量的图片。
- 为获得最佳效果，请在使用 Gemini 2.5 Flash Image 时在输入中最多添加 3 张图片。为获得最佳效果，请在使用 Gemini 3 Pro Image 时在输入中最多添加 14 张图片。
- 生成包含文本的图片时，请先生成文本，然后再生成包含该文本的图片。
- 在以下情况下，图片或文本生成功能可能无法按预期工作：

  - 如果提示不明确，模型可能只会生成文本，而不会生成图片。如果您想要图片，请在请求中明确要求生成图片。例如，“在您操作过程中提供图片”。
  - 模型可能会以图片形式生成文本。如要生成文本，请明确要求输出文本。例如，“生成叙事文本及插图”。
  - 即使模型尚未完成生成，也可能会停止生成内容。如果出现这种情况，请重试或使用其他提示。
  - 如果提示可能不安全，模型可能不会处理相应请求，并会返回一条表明无法生成不安全图片的回答。在这种情况下，[`FinishReason`](../../reference/rest/v1/GenerateContentResponse.md#FinishReason) 为 `STOP`。

- 如果您将生成的图片保存到其他项目中的 Cloud Storage 存储桶，则读取这些图片的后续多轮对话请求需要调用项目的 Gemini Enterprise Agent Platform 服务代理对该 Cloud Storage 存储桶具有读取权限。如需了解详情，请参阅 [Cloud Storage 输出限制](image-generation.md#cloud-storage-output-limitations)。

## 后续步骤

如需详细了解 Gemini 图片生成功能，请参阅以下链接：

- [使用 Gemini 生成图片](image-generation.md)
- [使用 Gemini 编辑图片](gemini-edit-images.md)
- [Gemini 图片生成最佳实践](gemini-image-generation-best-practices.md)
- [Gemini 图片生成和 Responsible AI](gemini-image-responsible-ai.md)
