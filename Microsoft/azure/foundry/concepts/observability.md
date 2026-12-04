# Observability in Generative AI - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/concepts/observability

The AI application lifecycle requires robust evaluation frameworks to ensure AI systems deliver accurate, relevant, and reliable outputs. Without rigorous assessment, AI systems risk generating responses that are inaccurate, inconsistent, poorly grounded, or potentially harmful. Observability enables teams to measure and improve both the quality and safety of AI outputs throughout the development lifecycle - from model selection through production monitoring.

## What is observability?

AI observability refers to the ability to monitor, understand, and troubleshoot AI systems throughout their lifecycle. You can trace, evaluate, integrate automated quality gates into CI/CD pipelines, and collect signals such as evaluation metrics, logs, traces, and model outputs to gain visibility into performance, quality, safety, and operational health.

## Core observability capabilities

Microsoft Foundry provides three core capabilities that work together to deliver comprehensive observability across the AI application lifecycle:

### Evaluation

Evaluation measures the quality, safety, and reliability of model and agent outputs throughout development and production. You can evaluate existing datasets, generate responses from test inputs, evaluate production traces, or simulate conversations. Microsoft Foundry provides built-in evaluators including general-purpose quality metrics (coherence, fluency), RAG-specific metrics (groundedness, relevance), safety and security (hate/unfairness, violence, protected materials), and agent-specific metrics (tool call accuracy, task completion), among others. You can also build custom evaluators tailored to your domain-specific requirements.

To choose an evaluation workflow, see [Evaluation in Microsoft Foundry](evaluation-overview.md). For a complete list of available metrics, see the [built-in evaluators reference](built-in-evaluators.md).

### Monitoring

Production monitoring ensures your deployed AI applications maintain quality and performance in real-world conditions. Integrated with Azure Monitor Application Insights, Microsoft Foundry delivers real-time dashboards tracking operational metrics, token consumption, latency, error rates, and quality scores. You can set up alerts when outputs fail quality thresholds or produce harmful content, enabling rapid issue resolution.

For details on setting up production monitoring, see [Monitor agents dashboard](../observability/how-to/how-to-monitor-agents-dashboard.md).

### Tracing

Distributed tracing captures the execution flow of AI applications, providing visibility into LLM calls, tool invocations, agent decisions, and inter-service dependencies. Built on OpenTelemetry standards and integrated with Azure Monitor Application Insights, tracing enables debugging complex agent behaviors, identifying performance bottlenecks, and understanding multi-step reasoning chains. Microsoft Foundry supports tracing for popular frameworks including LangChain, LangGraph, the OpenAI Agents SDK, and the Microsoft Agent Framework.

For guidance on implementing tracing, see [Trace agent overview](../observability/concepts/trace-agent-concept.md).

## What are evaluators?

Evaluators are scoring methods that measure specific quality, safety, and reliability characteristics in model or agent outputs. Some evaluators use deterministic calculations, while AI-assisted evaluators use a judge model to score responses and can provide explanations.

For help choosing an evaluation approach, see [Evaluation in Microsoft Foundry](evaluation-overview.md). For a complete list of built-in evaluators, see the [built-in evaluators reference](built-in-evaluators.md).

Evaluators integrate into each stage of the AI lifecycle to ensure reliability, safety, and effectiveness.

[![Diagram of AI application lifecycle, showing model selection, building an AI application, and operationalizing.](https://learn.microsoft.com/en-us/azure/foundry/media/evaluations/lifecycle.png)](https://learn.microsoft.com/en-us/azure/foundry/media/evaluations/lifecycle.png#lightbox)

## The three stages of AI application lifecycle evaluation

### Base model selection

Select the right foundation model by comparing quality, task performance, ethical considerations, and safety profiles across different models.

**Tools available**: [Microsoft Foundry benchmark](model-benchmarks.md) for comparing models on public datasets or your own data, and the Azure AI Evaluation SDK for [testing specific model endpoints](https://github.com/Azure-Samples/azureai-samples/blob/main/scenarios/evaluate/Supported_Evaluation_Targets/Evaluate_Base_Model_Endpoint/Evaluate_Base_Model_Endpoint.ipynb).

### Pre-production evaluation

Before deployment, thorough testing ensures your AI agent or application is production-ready. This stage validates performance through evaluation datasets, identifies edge cases, assesses robustness, and measures key metrics including task adherence, groundedness, relevance, and safety. For building production-ready agents with multi-turn conversations, tool calling, and state management, see [Foundry Agent Service](../agents/overview.md).

[![Diagram of Pre-production evaluation for models and applications with the six steps.](https://learn.microsoft.com/en-us/azure/foundry/media/evaluations/evaluation-models-diagram.png)](https://learn.microsoft.com/en-us/azure/foundry/media/evaluations/evaluation-models-diagram.png#lightbox)

**Evaluation tools and approaches:**

- **Bring your own data**: Evaluate AI applications using your own data with quality, safety, or [custom evaluators](evaluation-evaluators/custom-evaluators.md). Use the [Foundry portal](../how-to/evaluate-generative-ai-app.md) evaluation wizard or [Foundry SDK](../observability/how-to/cloud-evaluation.md) and [view results in the Foundry portal](../how-to/evaluate-results.md).
- **AI red teaming agent**: The [AI red teaming agent](../how-to/develop/run-ai-red-teaming-cloud.md) simulates complex attacks using Microsoft's PyRIT framework to identify safety and security vulnerabilities before deployment. Best used with human-in-the-loop processes.

### Post-production monitoring

After deployment, [continuous monitoring](../observability/how-to/how-to-monitor-agents-dashboard.md) ensures your AI application maintains quality in real-world conditions:

- **Operational metrics**: Regular measurement of key AI agent operational metrics
- **Continuous evaluation**: Quality and safety evaluation of production traffic at a sampled rate
- **Scheduled evaluation**: Scheduled quality and safety evaluation using test datasets to detect system drift
- **Scheduled red teaming**: Scheduled adversarial testing to probe for safety and security vulnerabilities
- **Azure Monitor alerts**: Notifications when outputs fail quality thresholds or produce harmful content

Integrated with Azure Monitor Application Insights, the Foundry Observability dashboard delivers real-time insights into performance, safety, and quality metrics, enabling rapid issue resolution and maintaining user trust.

## Evaluation quick reference

| Purpose | Process | Parameters, guidance, and samples |
| --- | --- | --- |
| How to set up tracing? | Configure distributed tracing | [Trace overview](../observability/concepts/trace-agent-concept.md)[Trace with Agents SDK](../observability/how-to/trace-agent-setup.md) |
| What are you evaluating for? | Identify or build relevant evaluators | [Built-in evaluators](built-in-evaluators.md)[Custom evaluators](evaluation-evaluators/custom-evaluators.md)[Python SDK samples](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/README.md)[C# SDK samples](https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/ai/Azure.AI.Projects/tests/Samples/Evaluation) |
| What data should you use? | Upload or generate relevant dataset | [Select data source](../how-to/evaluate-generative-ai-app.md#step-3-select-data-source) |
| How to run evaluations? | Choose and run an evaluation workflow | [Evaluation overview](evaluation-overview.md)[Foundry portal](../how-to/evaluate-generative-ai-app.md)[Foundry SDK](../observability/how-to/cloud-evaluation.md) |
| How did my model/AI application perform? | Analyze results | [View evaluation results](../how-to/evaluate-results.md)[Cluster analysis](../observability/how-to/cluster-analysis.md) |
| How can I improve? | Analyze results and optimize agents | Analyze evaluation failures with [cluster analysis](../observability/how-to/cluster-analysis.md).  Optimize agents and [re-evaluate](../observability/how-to/evaluate-agent.md).  Review [evaluation results](../how-to/evaluate-results.md). |

## Region support, rate limits, and virtual network support

To learn which regions support AI-assisted evaluators, the rate limits that apply to evaluation runs, and how to configure virtual network support for network isolation, see [region support, rate limits, and virtual network support for evaluation](evaluation-regions-limits-virtual-network.md).

## Pricing

Observability features such as risk and safety evaluations and evaluations in the agent playground are billed based on consumption as listed in the [Azure pricing page](https://azure.microsoft.com/pricing/details/foundryobservability/).

Important

Evaluations in the agents playground are enabled by default for all Foundry projects and are included in consumption-based billing. To turn off playground evaluations, select metrics in the upper right of the agents playground and unselect all evaluators.

[![Screenshot of the Foundry portal showing agents playground with the metrics selected.](https://learn.microsoft.com/en-us/azure/foundry/media/observability/agent-playground-evaluation-metrics.png)](https://learn.microsoft.com/en-us/azure/foundry/media/observability/agent-playground-evaluation-metrics.png#lightbox)