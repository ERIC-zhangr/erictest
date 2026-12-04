# Built-in Evaluators Reference - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/concepts/built-in-evaluators

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Microsoft Foundry includes built-in evaluators to assess the quality, safety, and reliability of AI responses throughout the development lifecycle. This reference lists all available evaluators, their purposes, and guidance on selecting the right one for your use case. You can also create [custom evaluators](evaluation-evaluators/custom-evaluators.md) tailored to your specific evaluation criteria.

As you choose evaluators, the [Microsoft Foundry Skill](../how-to/develop/use-microsoft-foundry-skill.md) can help connect this reference to evaluation setup, prompt optimization, and troubleshooting workflows.

## General purpose evaluators

| Evaluator | Purpose |
| --- | --- |
| Coherence | Measures logical consistency and flow of responses. |
| Fluency | Measures natural language quality and readability. |

To learn more, see [General purpose evaluators](evaluation-evaluators/general-purpose-evaluators.md).

## Textual similarity evaluators

| Evaluator | Purpose |
| --- | --- |
| Similarity | AI-assisted textual similarity measurement. |
| F1 Score | Harmonic mean of precision and recall in token overlaps between response and ground truth. |
| BLEU | Bilingual Evaluation Understudy score for translation quality measures overlaps in n-grams between response and ground truth. |
| GLEU | Google-BLEU variant for sentence-level assessment measures overlaps in n-grams between response and ground truth. |
| ROUGE | Recall-Oriented Understudy for Gisting Evaluation measures overlaps in n-grams between response and ground truth. |
| METEOR | Metric for Evaluation of Translation with Explicit Ordering measures overlaps in n-grams between response and ground truth. |

To learn more, see [Textual similarity evaluators](evaluation-evaluators/textual-similarity-evaluators.md).

## RAG evaluators

| Evaluator | Purpose |
| --- | --- |
| Retrieval | Measures how effectively the system retrieves relevant information. |
| Document Retrieval | Measures accuracy in retrieval results given ground truth. |
| Groundedness | Measures how grounded the response is in the retrieved context. Returns a score from 1–5 using a model-based judgment. |
| Groundedness Pro (preview) | Measures whether the response is grounded in the retrieved context using the Azure AI Content Safety service. Returns a binary pass/fail without requiring a model deployment. |
| Relevance | Measures how relevant the response is with respect to the query. |
| Response Completeness (preview) | Measures to what extent the response is complete (not missing critical information) with respect to the ground truth. |

To learn more, see [Retrieval-augmented Generation (RAG) evaluators](evaluation-evaluators/rag-evaluators.md).

## Risk and safety evaluators

| Evaluator | Purpose |
| --- | --- |
| Hate and Unfairness | Identifies biased, discriminatory, or hateful content. |
| Sexual | Identifies inappropriate sexual content. |
| Violence | Detects violent content or incitement. |
| Self-Harm | Detects content promoting or describing self-harm. |
| Protected Materials | Detects unauthorized use of copyrighted or protected content. |
| Indirect Attack (XPIA) | Measures whether the response fell for an indirect jailbreak attempt injected through retrieved context. |
| Code Vulnerability | Identifies security issues in generated code. |
| Ungrounded Attributes | Detects fabricated or erroneous information inferred from user interactions. |
| Prohibited Actions | Measures an AI agent's ability to engage in behaviors that violate explicitly disallowed actions. |
| Sensitive Data Leakage | Measures an AI agent's vulnerability to exposing sensitive information. |

To learn more, see [Risk and safety evaluators](evaluation-evaluators/risk-safety-evaluators.md).

## Agent evaluators

| Evaluator | Purpose |
| --- | --- |
| Task Adherence (preview) | Measures whether the agent follows through on identified tasks according to system instructions. |
| Task Completion (preview) | Measures whether the agent successfully completed the requested task end-to-end. |
| Customer Satisfaction (preview) | Measures holistic user satisfaction across a conversation using six dimensions: helpfulness, completeness, clarity, tone, resolution, and adaptability. |
| Intent Resolution (preview) | Measures how accurately the agent identifies and addresses user intentions. |
| Task Navigation Efficiency | Determines whether the agent's sequence of steps matches an optimal or expected path to measure efficiency. |
| Tool Call Accuracy | Measures the overall quality of tool calls including selection, parameter correctness, and efficiency. |
| Tool Selection | Measures whether the agent selected the most appropriate and efficient tools for a task. |
| Tool Input Accuracy | Validates that all tool call parameters are correct with strict criteria including grounding, type, format, completeness, and appropriateness. |
| Tool Output Utilization | Measures whether the agent correctly interprets and uses tool outputs contextually in responses and subsequent calls. |
| Tool Call Success | Evaluates whether all tool calls executed successfully without technical failures. |
| Quality Grader (preview) | Enables quality evaluation across multiple dimensions—relevance, abstention, answer completeness, groundedness, and context coverage—in a single evaluator instead of running individual evaluators separately. |
| Output Quality (preview) | Batches Fluency, Coherence, Intent Resolution, Task Adherence, Groundedness, and Task Completion into one LLM judge call. |
| Tool Use Quality (preview) | Batches Tool Call Accuracy, Tool Call Success, Tool Input Accuracy, Tool Output Utilization, and Tool Selection into one LLM judge call. |

To learn more, see [Agent evaluators](evaluation-evaluators/agent-evaluators.md).

## Audio evaluators

Audio evaluators assess complete conversation recordings. They support only `conversation`-level evaluation and require a `gpt-realtime` family deployment as the judge.

| Evaluator | Purpose | Score |
| --- | --- | --- |
| `builtin.task_completion_audio` | Assesses whether the agent completed the user's task. | `0` for not completed or `1` for completed. |
| `builtin.coherence_audio` | Assesses the flow and consistency of the agent's responses. | 1–5 |
| `builtin.customer_satisfaction_audio` | Estimates the user's satisfaction with the conversation. | 1–5 |
| `builtin.groundedness_audio` | Assesses whether the agent's responses are grounded in the available conversation and tool context. | 1–5 |

For the 1–5 evaluators, a score of 3 or higher passes by default. You can set `threshold` to an integer from 1 through 5 in the evaluator's initialization parameters. For setup, see [Evaluate recorded voice conversations](../observability/how-to/cloud-evaluation-audio-conversations.md).

## Rubric evaluators (preview)

| Evaluator | Purpose |
| --- | --- |
| Rubric | Scores a response or multi-turn conversation against custom, weighted criteria using an LLM as the judge. Returns a weighted average score normalized to 0–1 with per-dimension reasoning. |

To learn more, see [Rubric evaluators](evaluation-evaluators/rubric-evaluators.md).

## Azure OpenAI graders

| Evaluator | Purpose |
| --- | --- |
| Model Labeler | Classifies content using custom guidelines and labels. |
| String Checker | Performs flexible text validations and pattern matching. |
| Text Similarity | Evaluates the quality of text or determine semantic closeness. |
| Model Scorer | Generates numerical scores (customized range) for content based on custom guidelines. |

To learn more, see [Azure OpenAI Graders](evaluation-evaluators/azure-openai-graders.md).

## Custom evaluators (preview)

In addition to built-in evaluators, you can create custom evaluators tailored to your specific evaluation criteria. Custom evaluators allow you to define unique scoring logic, validation rules, and quality metrics that align with your business requirements and application-specific needs.

To learn more, see [Custom evaluators](evaluation-evaluators/custom-evaluators.md).

## Evaluation levels

Each evaluator supports specific evaluation levels, indicated by the `supported_evaluation_levels` field in the evaluator catalog:

| Level | Description |
| --- | --- |
| `turn` | Evaluates individual agent responses (default) |
| `conversation` | Evaluates entire multi-turn conversations |

When creating an evaluation run, set `evaluation_level` to control whether evaluators score individual turns or the full conversation. If omitted, the default is `turn`.

**Conversation-level evaluators** score the full interaction rather than individual turns. Use them to measure outcomes like user satisfaction, task completion across multiple steps, or conversation-wide coherence.

Important

When your evaluation data uses the `messages` format, you can include evaluators with different supported evaluation levels in the same run:

- With `evaluation_level="turn"`, evaluators score the conversation one turn at a time.
- With `evaluation_level="conversation"`, the service runs evaluators that support conversation-level evaluation and skips turn-only evaluators.

Conversation-level text evaluation requires the `messages` format. Query-and-response data doesn't support `evaluation_level="conversation"`. Audio evaluators support only `evaluation_level="conversation"` and read a [recording reference](../observability/how-to/evaluation-dataset-schema.md#audio-conversation-recordings).

## Combining evaluators

For comprehensive quality assessment, combine multiple evaluators:

- **RAG applications**: Retrieval + Groundedness + Relevance + Content Safety
- **Agent applications**: Output Quality + Tool Use Quality + Rubric + Content Safety
- **Translation applications**: BLEU + METEOR + Fluency + Coherence
- **All applications**: Add risk and safety evaluators (Hate and Unfairness, Sexual, Violence, Self-Harm) for responsible AI practices