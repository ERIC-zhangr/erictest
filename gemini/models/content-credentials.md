---
title: "Content Credentials"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials?hl=zh-cn
---

Content Credentials 可让您透明地了解媒体文件（例如图片、视频文件、音频文件和文档）的来源和历史记录。

[内容来源和真实性联盟 (C2PA)](https://www.c2pa.org/) 是一个开放标准组织，它为 Content Credentials 开发了一项名为“C2PA 元数据”的技术规范。该技术利用经过加密签名的元数据，提供媒体文件来源及其所经任何更改的安全且可验证的记录。由于经过加密签名，此信息可防止篡改，有助于您验证媒体素材资源的真实性。

Content Credentials 包含有关媒体文件创建过程、所用工具和所做修改的信息。例如，如果您使用 AI 工具生成图片，Content Credentials 会指明该图片是由 AI 生成的。

## 如何使用 Content Credentials

如果您使用受支持的 Google 模型生成媒体文件（例如图片），系统会自动添加 Content Credentials 并由 Google LLC 签名。

另一方面，如果您在兼容 C2PA 的应用中查看带有 Content Credentials 的文件，您可以查看该文件的历史记录，例如用于创建和修改该文件的设备、应用或服务。

请注意，C2PA 不会将媒体分类为“真”或“假”。它侧重于验证信息的来源，并确保内容未被篡改。即使是 AI 生成的图片，如果它具有描述其创建或修改方式的有效 Content Credentials，也会被视为是“真实的”。

此外，C2PA 不保证 Content Credentials 中声明的真实性。媒体文件的使用者负责决定文件的来源或所有者是否值得信赖。

## 验证 Content Credentials

如需验证媒体文件的 Content Credentials，请前往 [Content Credentials 网站](https://verify.contentauthenticity.org/)。如果媒体文件仅使用支持 C2PA 的工具进行创建、修改和发布，则 Content Credentials 是可验证的。使用非 C2PA 工具对符合 C2PA 标准的媒体文件进行的任何修改都被视为篡改，会导致验证失败。

## 支持的模型

以下模型支持 Content Credentials。使用所列模型创建或修改的所有图片或视频都会自动由 Google LLC 进行数字签名。“Google 媒体处理服务”在 Content Credentials 中被指定为所用应用或设备。

- [`gemini-omni-1.2-flash`](gemini/omni-1-2-flash.md)
- [`gemini-omni-1.1-flash-preview`](gemini/omni-1-1-flash.md)
- [`gemini-omni-flash-preview`](gemini/omni-flash-preview.md)
- [`gemini-3.1-flash-lite-image`](gemini/3-1-flash-lite-image.md)
- [`gemini-3-pro-image`](gemini/3-pro-image.md)
- [`gemini-nano-banana-2.1`](gemini/nano-banana-2-1.md)
- [`gemini-3.1-flash-image`](gemini/3-1-flash-image.md)
- [`gemini-2.5-flash-image`](gemini/2-5-flash-image.md)
- [`virtual-try-on-001`](vto/virtual-try-on-001.md)
- [`veo-2.0-generate-001`](veo/2-0-generate.md#2.0-generate-001)
- [`veo-2.0-generate-exp`](veo/2-0-generate.md#2.0-generate-exp)
- [`veo-2.0-generate-preview`](veo/2-0-generate.md#2.0-generate-preview)
- [`veo-3.0-generate-preview`](veo/3-0-generate.md#3.0-generate-preview)
- [`veo-3.0-fast-generate-preview`](veo/3-0-generate.md#3.0-fast-generate-preview)
- [`veo-3.0-generate-001`](veo/3-0-generate.md#3.0-generate-001)
- [`veo-3.0-fast-generate-001`](veo/3-0-generate.md#3.0-fast-generate-001)
- [`veo-3.1-generate-preview`](veo/3-1-generate.md#3.1-generate-preview)
- [`veo-3.1-fast-generate-preview`](veo/3-1-generate.md#3.1-fast-generate-preview)
- [`veo-3.1-generate-001`](veo/3-1-generate.md#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](veo/3-1-generate.md#3.1-fast-generate-001)
- [`veo-3.1-lite-generate-001`](veo/3-1-generate.md#3.1-lite-generate-001-preview)
- [`lyria-3-clip-preview`](lyria/lyria-3.md#lyria-3-clip-preview)
- [`lyria-3-pro-preview`](lyria/lyria-3.md#lyria-3-pro-preview)

## 后续步骤

        指南

### [使用 Gemini 生成和编辑图片](capabilities/image-generation.md)

使用 Gemini 的图片生成模型（Nano Banana 和 Nano Banana Pro）生成和编辑图片。
