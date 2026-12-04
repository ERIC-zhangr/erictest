# Evaluation in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-overview

Evaluation helps you measure the quality, safety, and reliability of models and agents throughout development and production. In Microsoft Foundry, you can evaluate existing outputs in a test dataset, generate responses from a model or agent by using test inputs, or evaluate production traces.

An evaluation applies one or more evaluators to your data or application. Evaluators produce metrics and, when supported, explanations that help you compare versions, find quality problems, and decide whether an application is ready to deploy.

## Build an evaluation workflow

Most evaluation workflows follow these steps:

1. **Choose what to evaluate.** Select an individual turn or a complete conversation, and use an existing dataset, generated responses, simulated conversations, or production traces.
2. **Select evaluators.** Choose the quality and safety metrics that matter for your application, such as task completion, relevance, groundedness, similarity, or content safety.
3. **Run the evaluation.** Run it once during development, add it to CI/CD, or configure recurring evaluation for production.
4. **Review and improve.** Analyze aggregate metrics and individual results, compare versions, and address recurring failure patterns.

## Choose where to start

Note

Before you begin, review the [permissions for evaluation workflows](../observability/how-to/evaluation-permissions.md), [supported regions and rate limits](evaluation-regions-limits-virtual-network.md), and [virtual network requirements](evaluation-virtual-network.md).

### Choose an evaluation approach

Choose the evaluation unit before you select evaluators. Turn-level evaluation scores individual responses. Conversation-level evaluation scores a complete multi-turn interaction and can measure outcomes such as task completion across multiple steps. Evaluators support specific [evaluation levels](built-in-evaluators.md#evaluation-levels).

| I want to | Start here |
| --- | --- |
| Evaluate a hosted agent for the first time | [Quickstart: Evaluate your hosted agent](../observability/quickstarts/quickstart-evaluate-hosted-agent.md) |
| Evaluate existing query-response test data | [Evaluate query-response datasets](../observability/how-to/cloud-evaluation-datasets.md) |
| Generate and evaluate responses from test inputs | [Evaluate model and agent responses](../observability/how-to/cloud-evaluation-targets.md) |
| Evaluate individual interactions captured from a deployed model or agent | [Evaluate deployed interactions](../observability/how-to/cloud-evaluation-deployed-interactions.md) |
| Evaluate a dataset of complete conversations | [Evaluate conversation datasets](../observability/how-to/cloud-evaluation-conversations.md) |
| Evaluate complete conversations captured in production traces | [Evaluate deployed conversations](../observability/how-to/cloud-evaluation-deployed-conversations.md) |
| Simulate multi-turn agent behavior before deployment | [Simulate agent conversations](../observability/how-to/cloud-evaluation-simulate-conversations.md) |
| Generate scenarios and conversations without hand-authoring test data | [Generate and evaluate synthetic conversations](../observability/how-to/cloud-evaluation-synthetic-conversations.md) |
| Run adversarial safety and security testing | [Learn about AI red teaming](ai-red-teaming-agent.md) |

### Choose how to run evaluations

| I want to | Start here |
| --- | --- |
| Run an evaluation in the Foundry portal | [Run evaluations from the Microsoft Foundry portal](../how-to/evaluate-generative-ai-app.md) |
| Run evaluations programmatically | [Introduction to cloud evaluation with the Microsoft Foundry SDK](../observability/how-to/cloud-evaluation.md) |
| Run agent evaluations from the command line | [Run agent evaluations with the azd CLI](../observability/how-to/azure-developer-cli-evaluation.md) |
| Evaluate production traffic on a recurring basis | [Monitor agents and set up continuous and scheduled evaluation](../observability/how-to/continuous-scheduled-evaluation.md) |
| Add evaluations to a deployment pipeline | [Run evaluations in GitHub Actions](../how-to/evaluation-github-action.md) or [Azure DevOps](../how-to/evaluation-azure-devops.md) |

## Find the components you need

- **Evaluators:** Start with the [built-in evaluators](built-in-evaluators.md), or create a [custom evaluator](evaluation-evaluators/custom-evaluators.md) for your own criteria.
- **Evaluation data:** Learn when to use an [evaluation dataset](../observability/how-to/evaluation-datasets.md), how to [generate synthetic data](../observability/how-to/evaluation-dataset-synthetic.md), or how to [create a dataset from production traces](../observability/how-to/traces-to-dataset.md).
- **Results:**[Review results in the Foundry portal](../how-to/evaluate-results.md), retrieve [cloud evaluation results with the SDK](../observability/how-to/cloud-evaluation-results.md), or use [cluster analysis](../observability/how-to/cluster-analysis.md) to find common failure patterns.