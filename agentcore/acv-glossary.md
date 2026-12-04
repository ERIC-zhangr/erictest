

# Glossary

Short definitions for the terms used across these docs.

 **Span** — a record of one action an agent takes, such as a single model call, memory lookup, or tool call. Cost is recorded on the span.

 **Trace** — the spans of one turn, grouped together.

 **Session** — the traces of one whole conversation or task, grouped together. A session’s cost is the sum of its spans.

 **Estimated cost** — the figure AgentCore Observability produces from public price-list rates applied to the usage on a span. Not an invoice, no discounts, not reconciled to the bill.

 **Unavailable (a dash)** — a figure that could not be produced, shown as a dash rather than `$0`.

 **Fleet** — all of your agents, viewed together.

 **Tenant** — a customer-defined value you pass when you invoke the agent, used to view and filter cost by tenant. The per-tenant figure is an estimate calculated from public list prices.

 **Primitive / component** — an AgentCore building block whose use is priced: Runtime, Gateway, Memory, Browser, Code Interpreter, and Evaluations (online evaluations count toward cost).

 **ADOT** — the AWS Distro for OpenTelemetry, the telemetry setup that cost attribution relies on.

 **Transaction Search** — the CloudWatch setting that stores the spans AgentCore agent cost visibility reads.

 **Model inference cost** — the cost of an agent’s model calls, priced from input, output, and cache tokens.