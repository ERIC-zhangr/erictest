---
title: "Veo 模型的预配吞吐量"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/veo-models?hl=zh-cn
---

本部分介绍了预配吞吐量如何适用于 Veo 模型，包括配额强制执行行为和最低 GSU 购买增量。

对于 Veo 模型，[配额强制执行期](use-provisioned-throughput.md#pt-quota-enforcement-period)因您为该模型购买的 GSU 数量而异，并且可能会发生变化。不同规模的 GSU 的配额强制执行期如下所示：

- 1-9 个 GSU：2,000 秒
- 10-19 个 GSU：400 秒
- 20-39 个 GSU：200 秒
- 40-66 个 GSU：100 秒
- 67 个或更多 GSU：60 秒

请注意，这与请求延迟时间无关。处理您的请求所用的时间与配额强制执行期不同。

例如，如果您有一项工作负载需要在 Veo 模型上生成一段时长为 4 秒的视频，并且您购买了 1 个 GSU，那么您可以在几分钟内生成该视频。不过，由于 1 GSU 的强制执行时间窗口为 2000 秒，因此您必须等到该时间段结束后才能生成相同大小的视频。请注意，这是受到了 Gemini Enterprise Agent Platform 时钟时间的约束，与您发出请求的时间无关。我们建议您使用“预配吞吐量”页面上的估算工具来估算工作负载所需的 GSU 数量。如需详细了解如何使用估算工具，请参阅[购买预配吞吐量订单](purchase-provisioned-throughput.md#place-an-order)。
这些宽裕的强制执行时间窗口可确保您的请求在特定时间内得到处理。如果您需要更频繁地处理 Veo 模型上的输出，则必须购买足够多的 GSU 并查看相应的强制执行时间窗口。

## 后续步骤

- [购买标准预配吞吐量](purchase-provisioned-throughput.md)。
