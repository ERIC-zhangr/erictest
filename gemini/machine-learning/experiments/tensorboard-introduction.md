---
title: "Vertex AI TensorBoard 简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction?hl=zh-cn
---

Vertex AI TensorBoard 是[开源 TensorBoard](https://www.tensorflow.org/tensorboard/get_started?hl=zh-cn) (TB) 的企业级托管版本，它是用于机器学习实验可视化的 Google 开源项目。

借助 Vertex AI TensorBoard，您可以跟踪、直观呈现和比较机器学习实验，然后分享给您的团队。

![TensorBoard 视图出现](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-view-appears.png?hl=zh-cn)

Vertex AI TensorBoard 提供了各种详细的直观呈现内容，其中包括：

- 跟踪并直观呈现一段时间的损失和准确率等指标，
- 直观呈现模型计算图（操作和层），
- 查看权重、偏差或其他张量随时间变化的直方图，
- 将嵌入投影到较低的维度空间，
- 显示图片、文本和音频示例。

除了 TensorBoard 中强大的直观呈现功能之外，Vertex AI TensorBoard 还提供以下功能：

- 指向您的实验的 Vertex AI TensorBoard 实验的永久性共享链接，
- 与 Gemini Enterprise Agent Platform 服务紧密集成以进行模型训练，
- 企业级安全、隐私保护和合规性。

与 Gemini Enterprise Agent Platform Experiments 的集成可让您：

- 使用项目中所有实验的可搜索比较列表，
- 在 Google Cloud 控制台中查看时序指标，
- 跨实验和实验运行作业比较标量，
- 直接访问 Vertex AI TensorBoard。

## Vertex AI TensorBoard 和 Google Cloud 控制台

Google Cloud 控制台用于：

- 创建或删除 Vertex AI TensorBoard 实例，
- 创建 [Vertex AI Experiments](create-experiment.md#google-cloud-console)，
- 查看 Vertex AI TensorBoard 实例存储空间大小 → 关联的费用，
- 查看关联的 [Vertex AI Experiments、自定义作业和流水线运行作业](compare-analyze-runs.md)，
- 直观呈现一些[时序指标](tensorboard-view.md#visualize_metrics_console)。

## 后续步骤

- [设置 Vertex AI TensorBoard](tensorboard-setup.md)
- 查看 [TensorBoard API 文档](https://www.tensorflow.org/tensorboard/get_started?hl=zh-cn)。
