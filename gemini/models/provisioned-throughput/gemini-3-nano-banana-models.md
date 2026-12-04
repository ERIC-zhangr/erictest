---
title: "Gemini Nano Banana 模型的预配吞吐量"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/gemini-3-nano-banana-models?hl=zh-cn
---

本部分介绍了预配吞吐量如何适用于 Gemini Image（也称为 Nano Banana）模型，包括配额强制执行行为和最低 GSU 购买增量。

对于 [Gemini Image 模型](../capabilities/image-generation.md)，[配额强制执行期](use-provisioned-throughput.md#pt-quota-enforcement-period)因您为该模型购买的 GSU 数量而异，并且可能会发生变化。以下部分列出了不同规模的 GSU 的配额强制执行期。

## Gemini Nano Banana 2.1

以下是 Gemini Nano Banana 2.1 不同 GSU 规模的配额强制执行期：

- 1 个 GSU：615 秒
- 2 个 GSU：310 秒
- 3 个 GSU：205 秒
- 4 个 GSU：155 秒
- 5 个 GSU：125 秒
- 6 个 GSU：105 秒
- 7-20 个 GSU：100 秒
- 21-24 个 GSU：30 秒
- 25-30 个 GSU：25 秒
- 31-40 个 GSU：20 秒
- 41-61 个 GSU：15 秒
- 62-122 个 GSU：10 秒
- 123 个或更多 GSU：5 秒

## Gemini 3.1 Flash-Lite 映像

以下是 Gemini 3.1 Flash-Lite Image 不同规模的 GSU 的配额强制执行期：

- 1 GSU：100 秒
- 2 个 GSU：50 秒
- 3 个 GSU：35 秒
- 4 个 GSU：25 秒
- 5 个 GSU：20 秒
- 6-12 个 GSU：15 秒
- 13-24 个 GSU：10 秒
- 25 个以上 GSU：5 秒

## Gemini 3 Pro Image

以下是 Gemini 3 Pro Image 不同规模 GSU 的配额强制执行期：

- 1 GSU：1,230 秒
- 2 个 GSU：615 秒
- 3 个 GSU：410 秒
- 4 个 GSU：310 秒
- 5 个 GSU：245 秒
- 6 个 GSU：205 秒
- 7-12 个 GSU：175 秒
- 13-24 个 GSU：100 秒
- 25-30 个 GSU：50 秒
- 31-40 个 GSU：40 秒
- 41-61 个 GSU：30 秒
- 62-122 个 GSU：20 秒
- 123-244 个 GSU：10 秒
- 245 个以上的 GSU：5 秒

## Gemini 3.1 Flash Image

以下是 Gemini 3.1 Flash Image 不同规模的 GSU 的配额强制执行期：

- 1 个 GSU：435 秒
- 2 个 GSU：220 秒
- 3 个 GSU：145 秒
- 4 个 GSU：110 秒
- 5-14 个 GSU：100 秒
- 15-17 个 GSU：30 秒
- 18-21 个 GSU：25 秒
- 22-28 个 GSU：20 秒
- 29-42 个 GSU：15 秒
- 43-99 GSU：10 秒
- 100 个以上 GSU：5 秒

## Gemini 2.5 Flash 图片

以下是 Gemini 2.5 Flash Image 的不同 GSU 规模的配额强制执行期：

- 1 GSU：120 秒
- 2 个 GSU：60 秒
- 3 个 GSU：40 秒
- 4-693 个 GSU：30 秒
- 694 个或更多 GSU：5 秒

所列值与请求延迟时间无关。处理您的请求所用的时间与配额强制执行期不同。

GSU 数量较少时，强制执行时间窗口会更长，以确保较小的请求能在该时间窗口内成功处理。随着模型的 GSU 数量增加，处理请求不再需要较长的窗口时间。如需使用预配的吞吐量更频繁地处理 Gemini Image 模型上的输出，请增加购买的 GSU 数量并查看相应的强制执行时间窗口。

例如，假设您购买了 1 个 GSU 的 Gemini Nano Banana 2.1，并且有一项工作负载需要生成一张分辨率为 4K 的图片。在这种情况下，您通常可以在几秒钟内生成此单个图片，并且流量会按预配吞吐量进行处理。不过，如需生成另一张相同大小的图片，您必须等到配额强制执行时间窗口结束（1 GSU 为 615 秒）。此强制执行时间窗口的时间由 Gemini Enterprise Agent Platform 时钟时间决定，而不是由发出请求的时间决定。

使用[“预配吞吐量”页面](https://console.cloud.google.com/agent-platform/provisioned-throughput/price-estimate?hl=zh-cn)上的估算工具来估算工作负载所需的 GSU 数量。如需详细了解如何使用估算工具，请参阅[购买预配吞吐量订单](purchase-provisioned-throughput.md#place-an-order)。

## 后续步骤

详情请参阅以下内容：

- [购买标准预配吞吐量](purchase-provisioned-throughput.md#place-an-order)
