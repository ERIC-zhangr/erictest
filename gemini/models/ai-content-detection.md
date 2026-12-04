---
title: "检测 AI 生成的图片"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection?hl=zh-cn
---

> **预览版**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅
> [发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

如需识别 Google 和第三方模型生成的或修改过的图片，您可以使用 AI 内容检测 API。本文档介绍了该 API 的工作原理、限制以及如何请求访问权限。

## 工作原理

如需使用该 API，请使用 REST API 调用向 Gemini Enterprise Agent Platform 端点发送图片载荷。支持的图片格式包括：

- JPEG
- PNG
- WebP

### 正在处理

该 API 使用机器学习模型处理载荷，这些模型会分析像素级人工制品、噪声模式和光谱异常。响应会汇总模型中的发现结果。

> ****注意****： 不支持 C2PA 元数据检测。

### 数据保留

该 API 不会存储或保留经过处理的图片。

## 请求访问权限

AI 内容检测 API 目前为非公开预览版。如需请求访问该
端点，请填写[申请表单](https://docs.google.com/forms/d/e/1FAIpQLScj_8Im1G0A1DsJBfqT7mVN4ZaSKbP58D1PNrx3lnKr4Zt6jg/viewform?hl=zh-cn)。

## 免责声明和限制

该 API 提供的是概率估计值，不保证能够做出明确的识别。使用该服务须遵守以下条件：

- **统计错误** ：该模型可能会产生假正例（将真实图片标记为 AI 生成的图片）和假负例（将 AI 生成的图片错误分类为真实图片）。
- **建议性使用** ：API 输出应作为补充信号。不得将其作为做出关键决策（例如内容下架或用户处罚）的唯一依据。
- **责任** ：该服务“按原样”提供。对于因依赖 API 输出而造成的损害或争议，Google 概不承担任何责任。
