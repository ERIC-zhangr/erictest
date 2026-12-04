# Determine PTU sizing for a workload - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/provisioned-throughput-sizing

**Currently viewing:**![](https://learn.microsoft.com/en-us/azure/foundry/media/yes-icon.svg)**New Foundry portal version** - [Switch to version for the classic Foundry portal](https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/provisioned-throughput-sizing)

Before creating a provisioned deployment, estimate how many provisioned throughput units (PTUs) your workload needs. This article provides the per-model throughput parameters you need and shows how to calculate PTU requirements using sizing formulas or the Foundry capacity calculator.

If you're new to provisioned throughput, start with [What is provisioned throughput for Foundry Models?](../concepts/provisioned-throughput.md) When you're ready to create your deployment, see [Quickstart: Create a provisioned throughput deployment](../provisioned-quickstart.md).

## Prerequisites

- Familiarity with the concepts in [What is provisioned throughput for Foundry Models?](../concepts/provisioned-throughput.md)
- An estimate of your workload characteristics: expected peak requests per minute (RPM), average prompt size in tokens, and average response size in tokens.

## Estimate PTUs for text-only model

For a text model, the workload always includes *text output tokens.* Input can consist of *text input tokens*, *image input tokens*, or a combination of both. This section covers how to estimate the number of PTUs required for a workload when you use a text model. For how to estimate the number of PTUs for an image model, see Estimate PTUs for image model.

Two approaches are available for estimating the PTUs required for a workload:

- Use the sizing formulas for full control over the calculation
- Use the Foundry capacity calculator for a guided estimate.

Both approaches use per-model values from the deployment parameters tables to generate estimates. For the most accurate results, benchmark a deployment against representative traffic rather than relying solely on estimated inputs.

Note

For older models (before GPT-4o), the [request/call shape distribution](../concepts/provisioned-throughput.md#ptu-sizing) affects capacity consumption: a small number of large calls can consume significantly more capacity than many small calls with the same average token count. For GPT-4o and later models, TPM per PTU is set for input and output tokens separately, so this tiering effect doesn't apply.

### Estimate manually

You can estimate the PTUs your workload requires by using the model-specific values from the deployment parameters tables and information about your expected traffic as follows:

For GPT-6 and newer models, use the normalized-token sizing method instead of the formulas in this section. That method accounts for cached input, cache writes, and context-specific token weights.

| Input | Description |
| --- | --- |
| **Model** | The model you plan to deploy, such as `gpt-5.2`. This value determines which *Input TPM per PTU* and *output-to-input ratio* values to use from the deployment parameters tables. |
| **Deployment type** | The provisioned deployment type: Global Provisioned, Data Zone Provisioned, or Regional Provisioned. |
| **Peak RPM** | The expected peak number of calls per minute sent to the model. |
| **Average prompt size** | The average number of input tokens per request. |
| **Average response size** | The average number of output tokens per request. |
| **Cache rate** | The percentage of input tokens served from the prompt cache. Use `0` if caching isn't used. Cached tokens are deducted 100% from the utilization calculation and don't consume PTU capacity. |

#### Normalized TPM

The manual calculation of PTUs converts your expected token volume into a single number called the *normalized TPM*. The number of PTUs required is then determined by dividing the *normalized TPM* by the model's **Input TPM per PTU** value.

**Formulas:**

- Input TPM = Peak RPM × average prompt size
- Output TPM = Peak RPM × average response size
- Normalized TPM = (input TPM × (1 − cache rate)) + (output-to-input ratio × output TPM)
- PTUs required = normalized TPM ÷ Input TPM per PTU

**Worked example:**

Suppose your application sends requests at a peak rate of 1,000 RPM, with an average prompt size of 200 tokens and an average response size of 20 tokens, using the gpt-5.2 model with Data Zone provisioned throughput deployment. From the table, gpt-5.2 has an Input TPM per PTU of 3,400 and an output-to-input ratio of 8.

- Input TPM = 1,000 × 200 = 200,000
- Output TPM = 1,000 × 20 = 20,000
- Normalized TPM (no cache) = 200,000 + (8 × 20,000) = 360,000
- PTUs required = 360,000 ÷ 3,400 = 105.88 (**110 PTUs** rounded up to the nearest 5 PTUs, matching the Data Zone Provisioned scale increment for gpt-5.2.)

If 50% of input tokens are served from the prompt cache:

- Effective input TPM = 200,000 × (1 − 0.50) = 100,000
- Normalized TPM = 100,000 + (8 × 20,000) = 260,000
- PTUs required = 260,000 ÷ 3,400 = 76.47 (**80 PTUs** rounded up to the nearest 5 PTUs, matching the Data Zone Provisioned scale increment for gpt-5.2.)

In summary, the PTUs needed for this example call shape with and without caching are as follows:

| Peak calls per minute (RPM) | Prompt size (tokens) | Response size (tokens) | Cache rate | Input TPM | Output TPM | Normalized TPM | Estimated PTUs | PTUs (rounded up)^1^ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,000 | 200 | 20 | 0% | 200,000 | 20,000 | 360,000 | 105.88 | 110 |
| 1,000 | 200 | 20 | 50% | 100,000 | 20,000 | 260,000 | 76.47 | 80 |

^1^ Rounded up to the nearest 5 PTUs, matching the Data Zone Provisioned scale increment for gpt-5.2.

### Use the capacity calculator

Use the [capacity calculator](https://ai.azure.com/nextgen/goto/build/models/ptu-calculator) in the Foundry portal to size specific workload shapes. Find the calculator on the **Quota** page and enter the following parameters based on your workload:

| Input | Description |
| --- | --- |
| **Model** | The model you plan to use. |
| **Version** | The version of the model you plan to use. |
| **Peak calls per min** | The number of calls per minute you expect to send to the model. |
| **Tokens in prompt call** | The number of tokens in the prompt for each call to the model. Calls with larger prompts consume more PTU capacity. The calculator assumes a single prompt value. For workloads with wide variance in prompt size, benchmark a deployment against your actual traffic for a more accurate estimate. |
| **Tokens in model response** | The number of tokens generated per call, also called generation size. Calls with larger generation sizes consume more PTU capacity. As with prompt tokens, the calculator assumes a single value. |
| **Cache rate** | Percentage of input tokens served from the prompt cache. |

After you fill in the required details, select **Calculate**. The output shows:

- The estimated PTU count required for the workload. This value is rounded up to the nearest PTU scale increment for the selected deployment type, or to the deployment type's minimum PTU count, depending on which one is larger.
- The raw (unrounded) estimated PTU count.

## How input and output tokens affect throughput

The throughput that a deployment gets per PTU depends on the model and the mix of input and output tokens in a given minute. Throughput is measured as tokens per minute, or TPM. Generating output tokens requires more processing capacity than consuming input tokens.

For GPT-4.1 models and later, the system determines an *output-to-input ratio* to match the global standard price ratio between input and output tokens, with exceptions for some models. For example,

- For gpt-5, one output token counts as eight input tokens toward your utilization limit, matching the model's [global standard price](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/) ratio.
- For gpt-4.1, one output token counts as four input tokens.
- Older models use different ratios.

For models that don't use normalized token accounting, cached tokens are deducted 100% from the utilization calculation. GPT-6 and newer models consume PTU capacity for cached tokens at their model-specific weights. See [Prompt caching](prompt-caching.md) for more information.

### Models with a non-standard output-to-input ratio

Some models use an output-to-input ratio that differs from their global standard price ratio. For example, with Llama-3.3-70B-Instruct, one output token counts as four input tokens toward your utilization limit, which differs from that model's standard price ratio. See [pricing for Llama models](https://azure.microsoft.com/pricing/details/ai-foundry-models/llama/) for the full input and output pricing breakdown.

## Deployment parameters and throughput values by model

The tables in this section list the throughput and deployment parameters for each supported model. To understand what the parameters in each row mean, see Understand deployment parameters.

### Latest Azure OpenAI models

Note

Long-context requests that exceed 128K prompt tokens aren't supported for `gpt-5.4`, `gpt-4.1`, `gpt-4.1-mini`, and `gpt-4.1-nano`. The system routes these requests to [spillover deployments](spillover-traffic-management.md), if available. Otherwise, the requests return an error.

| Topic | **gpt-6.2-sol**,**2026-11-17** | **gpt-6.2-astra**,**2026-11-17** | **gpt-6.1-sol**,**2026-09-29** | **gpt-6-sol**,**2026-09-22** | **gpt-6-luna**,**2026-09-22** | **gpt-6-astra**,**2026-09-03** | **gpt-5.6-luna**,**2026-07-09** | **gpt-5.6-terra**,**2026-07-09** | **gpt-5.6-sol**,**2026-07-09** | **gpt-5.5**,**2026-04-24** | **gpt-image-2.5-flare**,**2026-09-08** | **gpt-image-2**,**2026-04-21** | **gpt-5.4**,**2026-03-05** | **gpt-5.4-mini**,**2026-03-17** | **gpt-5.3-codex**,**2026-02-24** | **gpt-5.2**,**2025-12-11** | **gpt-5.2-codex**,**2026-01-14** | **gpt-5.1**,**2025-11-13** | **gpt-5.1-codex**,**2025-11-13** | **gpt-5**,**2025-08-07** | **gpt-5-mini**,**2025-08-07** | **gpt-4.1**,**2025-04-14** | **gpt-4.1-mini**,**2025-04-14** | **gpt-4.1-nano**,**2025-04-14** | **o3**,**2025-04-16** | **o4-mini**,**2025-04-16** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Global & data zone provisioned minimum deployment | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 100 | 100 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| Global & data zone provisioned scale increment | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 100 | 100 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Regional provisioned minimum deployment | 25 | 25 | 25 | 15 | 15 | 25 | 15 | 15 | 15 | 50 | 100 | 100 | 50 | 25 | 50 | 50 | 50 | 50 | 50 | 50 | 25 | 50 | 25 | 25 | 50 | 25 |
| Regional provisioned scale increment | 25 | 25 | 25 | 5 | 5 | 25 | 5 | 5 | 5 | 50 | 100 | 100 | 50 | 25 | 50 | 50 | 50 | 50 | 50 | 50 | 25 | 50 | 25 | 25 | 50 | 25 |
| Input TPM per PTU | 2,950 | 750 | 3,000 | 3,000 | 59,400 | 600 | 30,000 | 3,000 | 1,200 | 1,200 | 1,200 | 1,200 | 2,400 | 7,900 | 3,400 | 3,400 | 3,400 | 4,750 | 4,750 | 4,750 | 23,750 | 3,000 | 14,900 | 59,400 | 3,000 | 5,400 |
| Output-to-input ratio | See newer model sizing | See newer model sizing | See newer model sizing | See newer model sizing | See newer model sizing | See newer model sizing | 6 | 6 | 6 | 6 | See GPT-image-2.5-flare sizing guidance | See GPT-image-2 sizing guidance | 6 | 6 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 4 | 4 | 4 |
| Latency target value^1^ | 99% &gt; 50 TPS | 99% &gt; 40 TPS | 99% &gt; 50 TPS | 99% &gt; 80 TPS | 99% &gt; 100 TPS | 99% &gt; 40 TPS | 99% &gt; 100 TPS | 99% &gt; 70 TPS | 99% &gt; 80 TPS | 99% &gt; 50 TPS | N/A^2^ | N/A^2^ | 99% &gt; 50 TPS | 99% &gt; 100 TPS | 99% &gt; 50 TPS | 99% &gt; 50 TPS | 99% &gt; 50 TPS | 99% &gt; 50 TPS | 99% &gt; 50 TPS | 99% &gt; 50 TPS | 99% &gt; 80 TPS | 99% &gt; 80 TPS | 99% &gt; 90 TPS | 99% &gt; 100 TPS | 99% &gt; 80 TPS | 99% &gt; 90 TPS |

^1^ Calculated as p50 request latency on a per 5-minute basis. TPS = tokens per second.

^2^ Latency SLA not defined.

#### Normalized token pricing for GPT-6 Astra and newer models

GPT-6 and newer Azure OpenAI models use normalized tokens to align PTU capacity consumption with Global Standard pay-as-you-go token pricing. This method accounts for input, cached input, cache writes, and output, including different weights for short- and long-context requests.

These models support [prompt cache breakpoints](prompt-caching.md#configure-prompt-cache-breakpoints) for explicit control over prompt caching, including both 30-minute and 12-hour cache TTL options. For more information, see [Prompt cache retention](prompt-caching.md#prompt-cache-retention). Cache reads and writes are included in normalized-token accounting.

Note

One short-context input token is one normalized token. Calculate other token weights by dividing their prices by the same model's short-context input price.

Cached input and cache writes consume PTU capacity at their respective weights. The older sizing rule that deducts cached input entirely doesn't apply to models using this accounting method.

##### Normalized token weights

The following table lists normalized token costs, not prices in USD.

| Token type | GPT-6 Astra / GPT-6 Sol / GPT-6 Luna normalized token cost | GPT-6.1 Sol / GPT-6.2 Sol / GPT-6.2 Astra normalized token cost |
| --- | --- | --- |
| Short-context input | 1.0 | 1.0 |
| Short-context cached input | 0.1 | 0.05 |
| Short-context 30-minute cache write | 1.25 | 1.25 |
| Short-context 12-hour cache write | 2.5 | 2.5 |
| Short-context output | 5.0 | 5.0 |
| Long-context input | 2.0 | 2.0 |
| Long-context cached input | 0.2 | 0.1 |
| Long-context 30-minute cache write | 2.5 | 2.5 |
| Long-context 12-hour cache write | 5.0 | 5.0 |
| Long-context output | 7.5 | 7.5 |

`Normalized token cost = token-type price ÷ the model's short-context input price`

Use the same pricing unit in the numerator and denominator.

##### GPT-6 Sol pay-as-you-go pricing example

The following GPT-6 Sol Global Standard prices illustrate how to calculate normalized token weights. Prices are in USD per 1 million tokens.

| Token type | GPT-6 Sol Global Standard price |
| --- | --- |
| Short-context input | $2.00 |
| Short-context cached input | $0.20 |
| Short-context 30-minute cache write | $2.50 |
| Short-context 12-hour cache write | $5.00 |
| Short-context output | $10.00 |
| Long-context input | $4.00 |
| Long-context cached input | $0.40 |
| Long-context 30-minute cache write | $5.00 |
| Long-context 12-hour cache write | $10.00 |
| Long-context output | $15.00 |

Divide each price by GPT-6 Sol's short-context input price of $2.00. For example, long-context output has a weight of `$15.00 ÷ $2.00 = 7.5`.

##### Convert normalized tokens to PTUs

Each PTU supplies a model-specific normalized-token budget per minute. Because short-context input has a weight of 1, that budget equals the model's Input TPM per PTU value.

| Model | Version | Short-context input TPM per PTU | Normalized TPM per PTU |
| --- | --- | --- | --- |
| gpt-6-astra | 2026-09-03 | 600 | 600 |
| gpt-6-sol | 2026-09-22 | 3,000 | 3,000 |
| gpt-6-luna | 2026-09-22 | 59,400 | 59,400 |
| gpt-6.1-sol | 2026-09-29 | 3,000 | 3,000 |
| gpt-6.2-sol | 2026-11-17 | 2,950 | 2,950 |
| gpt-6.2-astra | 2026-11-17 | 750 | 750 |

- Normalized TPM = Sum of (tokens per minute in each token category × that category's normalized token cost).
- Raw PTUs required = Normalized TPM ÷ the model's normalized TPM per PTU.

Assign each token to its applicable category once; don't count a cached or cache-write token again as ordinary input, or a 12-hour cache write again as a 30-minute cache write. Round the raw PTU requirement up to a supported deployment size, using the minimum and scale increment in the deployment table.

##### PTU and pay-as-you-go comparison

This GPT-6 Sol illustration assumes **one PTU at $260.00 per month**, 100% sustained utilization for 30 days, no discounts, and the example token prices above. It's a capacity comparison, not a quote for a deployable configuration; deployment minimums still apply.

| Metric | GPT-6 Sol PTU | GPT-6 Sol pay-as-you-go |
| --- | --- | --- |
| Monthly normalized-token volume | **129.60M** (`3,000 × 60 × 24 × 30`) | **129.60M** |
| Monthly cost for that volume | **$260.00** (example assumption) | **$259.20** (`129.60M × $2.00/M`) |
| Effective cost per 1M normalized tokens | **~$2.01** (`$260.00 ÷ 129.60`) | **$2.00** (`$259.20 ÷ 129.60`) |

Under these assumptions, PTU and pay-as-you-go costs are approximately equal at full utilization. Using the same token weights makes this a token-mix-independent comparison of normalized-token capacity, not a guarantee of realized workload throughput or cost. Lower utilization increases the effective PTU cost per token.

For current Azure prices and purchase terms, see [Azure OpenAI pricing](https://azure.microsoft.com/pricing/details/azure-openai/).

### Previous Azure OpenAI models

| Topic | **gpt-4o** | **gpt-4o-mini** | **o3-mini** | **o1** |
| --- | --- | --- | --- | --- |
| Global and data zone provisioned minimum deployment | 15 | 15 | 15 | 15 |
| Global and data zone provisioned scale increment | 5 | 5 | 5 | 5 |
| Regional provisioned minimum deployment | 50 | 25 | 25 | 25 |
| Regional provisioned scale increment | 50 | 25 | 25 | 50 |
| Input TPM per PTU | 2,500 | 37,000 | 2,500 | 230 |
| Output-to-input ratio | 4 | 4 | 4 | 4 |
| Latency target value^1^ | 99% &gt; 25 TPS | 99% &gt; 33 TPS | 99% &gt; 66 TPS | 99% &gt; 25 TPS |

^1^ Calculated as the average request latency on a per-minute basis across the month. TPS = tokens per second.

### Foundry Models sold by Azure

This section lists other Foundry models sold by Azure, not including the Azure OpenAI in Foundry Models listed in the previous tables.

| Topic | **Llama-3.3-70B-Instruct** |
| --- | --- |
| Global and data zone provisioned minimum deployment | 100 |
| Global and data zone provisioned scale increment | 100 |
| Regional provisioned minimum deployment | NA |
| Regional provisioned scale increment | NA |
| Input TPM per PTU | 8,450 |
| Output-to-input ratio | 4^1^ |
| Latency target value^2^ | 99% &gt; 50 TPS |

^1^ For Llama-3.3-70B-Instruct, one output token counts as four input tokens toward your utilization limit. This ratio differs from the global standard price ratio between input and output tokens. See Models with a non-standard output-to-input ratio and [Llama model pricing](https://azure.microsoft.com/pricing/details/ai-foundry-models/llama/).

^2^ Calculated as the average request latency on a per-minute basis across the month. TPS = tokens per second.

### Fireworks on Microsoft Foundry models

For supported Fireworks models, see [Fireworks model catalog: Provisioned throughput units (PTU)](../../how-to/fireworks/fireworks-model-catalog.md#provisioned-throughput-units-ptu) for information about minimum deployment sizes, scale increments, input TPM per PTU, and latency targets. Use those model-specific parameters with the workload sizing guidance in this article.

## Understand deployment parameters

Each row in the tables corresponds to one of the following parameters:

| Parameter | Description |
| --- | --- |
| **Global & data zone provisioned minimum deployment** | The smallest number of PTUs you can deploy for Global Provisioned or Data Zone Provisioned deployment types. For example, gpt-5.2 requires a minimum deployment of 15 PTUs. |
| **Global & data zone provisioned scale increment** | The PTU increment in which you can increase or decrease a Global Provisioned or Data Zone Provisioned deployment. Continuing with the gpt-5.2 example, an increment of 5 means deployments can be sized at 15, 20, 25, and so on. |
| **Regional provisioned minimum deployment** | The smallest number of PTUs you can deploy for a Regional Provisioned deployment. For example, gpt-5.2 requires a minimum regional provisioned deployment of 50 PTUs. |
| **Regional provisioned scale increment** | The PTU increment for Regional Provisioned deployments. Continuing with the gpt-5.2 example, an increment of 50 means deployments can be sized at 50, 100, 150, and so on. |
| **Input TPM per PTU** | The maximum input tokens per minute (TPM) that one PTU supports. Use this value when estimating PTUs. |
| **Output-to-input ratio** | The weight applied to output tokens when estimating PTU requirements. This value reflects the model's global standard price ratio between output and input tokens, with exceptions for some models. For example, a ratio of 8 means one output token counts as eight input tokens toward the model's TPM limit. See [Azure OpenAI pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/), [Llama model pricing](https://azure.microsoft.com/pricing/details/ai-foundry-models/llama/), and [DeepSeek model pricing](https://azure.microsoft.com/pricing/details/ai-foundry-models/deepseek/) for current pricing. |
| **Latency target value** | The expected request latency at the stated PTU utilization level. Expressed as a percentile threshold—for example, "99% &gt; 50 TPS" means 99% of requests are processed at more than 50 tokens per second. |

## Estimate PTUs for image model

`gpt-image-2.5-flare` (version `2026-09-08`) uses the same PTU sizing parameters as `gpt-image-2`. The throughput values, formulas, and worked example in this section apply to both models.

Image models extend the PTU sizing methodology used with text-only models because a workload for an image model contains *image output tokens* in addition to *text input tokens* and *image input tokens*. Each of these token types consumes PTU capacity differently.

To size a deployment, you must first convert all token types into a common unit called **normalized tokens**, which represent the equivalent number of text input tokens before estimating PTU requirements.

Note

Before using Azure Monitor to monitor a deployed image model, review [Limitations and known issues for image model metrics](provisioned-get-started.md#limitations-and-known-issues-for-image-model-metrics).

### Estimate PTUs manually

Estimate the PTUs your workload requires by using the throughput values for your image model and information about your expected traffic as follows:

#### Traffic information

| Input | Description |
| --- | --- |
| **Peak RPM** | The expected peak number of requests per minute sent to the model. |
| **Text input tokens** | The average number of text input tokens per request. |
| **Image input tokens**^1^ | The average number of image input tokens per request. |
| **Image output tokens**^2^ | The average number of image output tokens per request. |

^1^ To estimate **image input tokens** per request, refer to the OpenAI documentation: [Image input cost calculator](https://developers.openai.com/api/docs/guides/images-vision?api-mode=responses#image-input-cost-calculator).

^2^ To estimate **image output tokens** per request, refer to the OpenAI documentation: [Image output token calculator](https://developers.openai.com/api/docs/guides/image-generation#gpt-image-25-and-gpt-image-2-output-tokens).

#### Throughput values for image model

Both models use the following throughput values:

| Parameter | Value |
| --- | --- |
| Text input tokens per minute per PTU | 1,200 |
| Image input tokens per minute per PTU | 750 |
| Image-to-text conversion factor^1^ | 1.6 |
| Image output-to-image-input token cost ratio^2^ | 3.75 |

^1^ The image-to-text conversion factor is `Text input tokens per minute per PTU` ÷ `Image input tokens per minute per PTU`. This factor means that one image token uses the same PTU capacity as about `1.6` text input tokens.

^2^ Image output tokens have a higher weight than image input tokens because image generation needs extra processing. The image output weighting happens before converting to text-token equivalents.

#### Normalized TPM

The manual calculation converts image input and output tokens to equivalent text input tokens. The resulting *normalized TPM* determines the number of PTUs required.

- Normalized tokens per request = Text input tokens + (image input tokens × 1.6) + (image output tokens × 3.75 × 1.6)
- Normalized TPM = Normalized tokens per request × Peak RPM
- PTUs required = Normalized TPM ÷ 1,200

Round the raw PTU requirement up to the nearest deployment increment or to the minimum deployment size, whichever is larger.

**Worked example:**

Suppose your application sends 10 requests per minute, with 2,000 text input tokens, 1,229 image input tokens, and 7,024 image output tokens per request. Both models have an image-to-text conversion factor of 1.6, an image output-to-input ratio of 3.75, and 1,200 normalized TPM per PTU.

- Normalized tokens per request = 2,000 + (1,229 × 1.6) + (7,024 × 3.75 × 1.6) = 46,110.4
- Normalized TPM = 46,110.4 × 10 = 461,104
- PTUs required = 461,104 ÷ 1,200 = 384.25 (**400 PTUs** rounded up to the nearest 100 PTUs, matching the scale increment for both models.)

In summary, the PTUs needed for this example workload are as follows:

| Peak RPM | Text input tokens | Image input tokens | Image output tokens | Normalized TPM | Estimated PTUs | Deployment PTUs^1^ |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 2,000 | 1,229 | 7,024 | 461,104 | 384.25 | 400 |

^1^ Rounded up to the 100-PTU scale increment for both models.