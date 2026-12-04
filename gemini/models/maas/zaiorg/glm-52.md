---
title: "GLM 5.2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg/glm-52?hl=zh-cn
---

GLM 5.2 是 GLM 的一款模型，专为长跨度智能体和编码任务而构建，具有 100 万 token 的上下文窗口。

`glm-5.2-maas` 端点至少在 2026 年 11 月 30 日之前可用。我们可能会根据使用情况和需求扩大适用范围。如需了解详情，请参阅[预览版模型的最低可用性](../../deprecations/open-models.md#minimum-availability)。

[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)

| 模型 ID | `glm-5.2-maas` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 hide_image 图片 不支持 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| 功能 | - [函数调用](../../tools/function-calling.md) 支持 - [结构化输出](../../capabilities/control-generated-output.md) 支持 - [思考型](../capabilities/thinking.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../../provisioned-throughput.md) 不支持 - [批量推理](../../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../../deferred-tier.md) 不支持 - [固定配额](../../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../../resources/locations.md)** | - 全球：`global` |
| **[机器学习处理](../../../resources/data-residency.md)** | - 全球：`global` |  |
| 配额 | - **`global`**：输出上限为 64,000，上下文长度为 1,000,000 |  |
| 版本 | - `glm-5.2-maas` |  |
