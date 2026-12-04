

# Model pricing caveats

When a model cost looks wrong or missing, you want the rules behind it, so you can tell a real gap from a priced estimate. These caveats apply to the Observability estimate.

## Not priced (no cost on the span)
<a name="_not_priced_no_cost_on_the_span"></a>

A span in these cases gets no model cost and shows a dash:
+  **Amazon Nova models.** Nova prices differ by input modality, and the span does not record which modality was used, so Nova model calls are out of scope for pricing.
+  **Models with no public price line.** If the public price list has no token price for a model in a Region, its calls are not priced. This also covers any new model until its price is published.
+  **Models whose price cannot be matched to a model id.** Retired or legacy models, and some new models whose price-list name does not match the model catalog, are not priced.
+  **Non-commercial partitions.** AWS GovCloud (US), the isolated partitions, and the AWS European Sovereign Cloud are not priced. In the China Regions, AgentCore usage is priced (in CNY), but model calls are not, because the China price list has no model prices. The currency of every figure is on the span (`aws.cost.currency`), and cost metrics are split by a `Currency` dimension, so figures in different currencies (for example, USD and CNY) are never added together.

## Priced, but as an estimate
<a name="_priced_but_as_an_estimate"></a>

These are priced, with a known approximation:
+  **Long-context calls** are priced at standard rates; the price list does not publish the token cutoff for a long-context rate.
+  **Cache writes** are priced at the shortest time-to-live rate the model publishes. When a longer time-to-live was actually used, the cache-write cost can be undercounted.
+  **Cache tokens need a recent ADOT.** Cache read and write cost is included in a model call’s total only when the telemetry comes from the AWS Distro for OpenTelemetry (ADOT) 0.22.0 or later. The span then carries cache read and cache write tokens, and their cost folds into `aws.cost.total` (there is no separate cache-cost field). With an earlier ADOT, a model call records only input and output tokens, so its cache tokens get no cost.
+  **Priority and flex tiers** are priced at standard rates.
+  **No discounts.** Private pricing, savings plans, and credits are not reflected, so the estimate will not match the bill exactly.
+  **Hourly price refresh.** Prices refresh from the public price list about once an hour (the list has no refresh guarantee), so a price change can take up to about an hour to appear in new figures.

## Related
<a name="_related"></a>
+  [How cost estimates are calculated](acv-how-agent-cost-is-calculated.md) 
+  [A cost shows a dash instead of a figure](acv-cost-shows-a-dash.md) 