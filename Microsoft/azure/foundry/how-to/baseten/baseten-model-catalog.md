# Baseten model catalog, deployment types, and regions in Microsoft Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/baseten/baseten-model-catalog

Use this reference to compare Baseten catalog models in Microsoft Foundry by deployment type, region availability, and retirement date. For deployment instructions, see [Baseten on Microsoft Foundry](enable-and-deploy-models.md).

Baseten models are offered as pay-per-token. Availability and retirement dates apply separately to each offering. For current prices, see [Foundry pricing](https://azure.microsoft.com/pricing/details/microsoft-foundry/).

## Region availability

Model availability varies by deployment type. Check the model tables below before selecting a region.

Global Standard deployments are available in all global [Azure regions](https://learn.microsoft.com/en-us/azure/reliability/regions-list?tabs=all), except Azure Government cloud environments.

Data Zone Standard deployments currently support only the US data zone. See [Deployment types](../../foundry-models/concepts/deployment-types.md#deployment-type-comparison) for additional information on processing prompts and responses for Data Zone deployments.

For quota and rate-limit information, see [Baseten quotas and rate limits](enable-and-deploy-models.md#manage-quotas-and-rate-limits). For data handling and compliance information, see [Baseten privacy and compliance FAQ](privacy-compliance-faq.md).

## Pay-per-token

The pay-per-token offering, also called pay-as-you-go, supports Global Standard and Data Zone Standard deployments. The following table lists the supported deployment types for each model and the retirement dates for pay-per-token offerings.

A check mark (✅) indicates that the deployment type is currently available; a blank cell indicates that it isn't available. Retired models have no available Standard deployment type. A dash (—) indicates that a retirement date or replacement isn't specified in this table.

Important

Baseten models on Standard (pay-per-token) inference offerings have a **30-day notice period** before model retirement. Monitor retirement notifications and migrate before the listed retirement date.

| Model name | Life cycle | Global Standard | Data Zone Standard | Retirement date | Replacement |
| --- | --- | --- | --- | --- | --- |
| B10-DeepSeek-V4.1-Flash-1017 | Preview | ✅ | ✅ | — | — |
| B10-GLM-5.3 | Preview | ✅ | ✅ | — | — |
| B10-GLM-5.3-Flash | Preview | ✅ | ✅ | — | — |
| B10-Kimi-K3 | Preview | ✅ |  | — | — |

Retirement dates in this table apply only to pay-per-token deployments.