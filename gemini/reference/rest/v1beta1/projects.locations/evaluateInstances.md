---
title: "Method: locations.evaluateInstances"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances?hl=zh-cn
---

**Full name**: projects.locations.evaluateInstances

Evaluates instances based on a given metric.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{location}:evaluateInstances`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`location`

`string`

Required. The resource name of the Location to evaluate the instances. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains data with the following structure:

Fields

`metrics[]`

`object (Metric)`

The metrics used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated.

`metricSources[]`

`object (MetricSource)`

Optional. The metrics (either inline or registered) used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated.

`instance`

`object (EvaluationInstance)`

The instance to be evaluated.

`autoraterConfig`

`object (AutoraterConfig)`

Optional. Autorater config used for evaluation. Not applicable for predefined metrics (PredefinedMetricSpec); the server uses its own model configuration for predefined metrics and this field is ignored.

`metric_inputs`

`Union type`

Instances and specs for evaluation The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`exactMatchInput`

`object (ExactMatchInput)`

Auto metric instances. Instances and metric spec for exact match metric.

`bleuInput`

`object (BleuInput)`

Instances and metric spec for bleu metric.

`rougeInput`

`object (RougeInput)`

Instances and metric spec for rouge metric.

`fluencyInput`

`object (FluencyInput)`

LLM-based metric instance. General text generation metrics, applicable to other categories. Input for fluency metric.

`coherenceInput`

`object (CoherenceInput)`

Input for coherence metric.

`safetyInput`

`object (SafetyInput)`

Input for safety metric.

`groundednessInput`

`object (GroundednessInput)`

Input for groundedness metric.

`fulfillmentInput`

`object (FulfillmentInput)`

Input for fulfillment metric.

`summarizationQualityInput`

`object (SummarizationQualityInput)`

Input for summarization quality metric.

`pairwiseSummarizationQualityInput`

`object (PairwiseSummarizationQualityInput)`

Input for pairwise summarization quality metric.

`summarizationHelpfulnessInput`

`object (SummarizationHelpfulnessInput)`

Input for summarization helpfulness metric.

`summarizationVerbosityInput`

`object (SummarizationVerbosityInput)`

Input for summarization verbosity metric.

`questionAnsweringQualityInput`

`object (QuestionAnsweringQualityInput)`

Input for question answering quality metric.

`pairwiseQuestionAnsweringQualityInput`

`object (PairwiseQuestionAnsweringQualityInput)`

Input for pairwise question answering quality metric.

`questionAnsweringRelevanceInput`

`object (QuestionAnsweringRelevanceInput)`

Input for question answering relevance metric.

`questionAnsweringHelpfulnessInput`

`object (QuestionAnsweringHelpfulnessInput)`

Input for question answering helpfulness metric.

`questionAnsweringCorrectnessInput`

`object (QuestionAnsweringCorrectnessInput)`

Input for question answering correctness metric.

`pointwiseMetricInput`

`object (PointwiseMetricInput)`

Input for pointwise metric.

`pairwiseMetricInput`

`object (PairwiseMetricInput)`

Input for pairwise metric.

`toolCallValidInput`

`object (ToolCallValidInput)`

Tool call metric instances. Input for tool call valid metric.

`toolNameMatchInput`

`object (ToolNameMatchInput)`

Input for tool name match metric.

`toolParameterKeyMatchInput`

`object (ToolParameterKeyMatchInput)`

Input for tool parameter key match metric.

`toolParameterKvMatchInput`

`object (ToolParameterKVMatchInput)`

Input for tool parameter key value match metric.

`cometInput`

`object (CometInput)`

Translation metrics. Input for Comet metric.

`metricxInput`

`object (MetricxInput)`

Input for Metricx metric.

`trajectoryExactMatchInput`

`object (TrajectoryExactMatchInput)`

Input for trajectory exact match metric.

`trajectoryInOrderMatchInput`

`object (TrajectoryInOrderMatchInput)`

Input for trajectory in order match metric.

`trajectoryAnyOrderMatchInput`

`object (TrajectoryAnyOrderMatchInput)`

Input for trajectory match any order metric.

`trajectoryPrecisionInput`

`object (TrajectoryPrecisionInput)`

Input for trajectory precision metric.

`trajectoryRecallInput`

`object (TrajectoryRecallInput)`

Input for trajectory recall metric.

`trajectorySingleToolUseInput`

`object (TrajectorySingleToolUseInput)`

Input for trajectory single tool use metric.

`rubricBasedInstructionFollowingInput`

`object (RubricBasedInstructionFollowingInput)`

Rubric Based Instruction Following metric.

End of mutually exclusive fields.

### Response body

Response message for EvaluationService.EvaluateInstances.

If successful, the response body contains data with the following structure:

Fields

`metricResults[]`

`object (MetricResult)`

Metric results for each instance. The order of the metric results is guaranteed to be the same as the order of the instances in the request.

`evaluation_results`

`Union type`

Evaluation results will be served in the same order as presented in EvaluationRequest.instances. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`exactMatchResults`

`object (ExactMatchResults)`

Auto metric evaluation results. Results for exact match metric.

`bleuResults`

`object (BleuResults)`

Results for bleu metric.

`rougeResults`

`object (RougeResults)`

Results for rouge metric.

`fluencyResult`

`object (FluencyResult)`

LLM-based metric evaluation result. General text generation metrics, applicable to other categories. result for fluency metric.

`coherenceResult`

`object (CoherenceResult)`

result for coherence metric.

`safetyResult`

`object (SafetyResult)`

result for safety metric.

`groundednessResult`

`object (GroundednessResult)`

result for groundedness metric.

`fulfillmentResult`

`object (FulfillmentResult)`

result for fulfillment metric.

`summarizationQualityResult`

`object (SummarizationQualityResult)`

Summarization only metrics. result for summarization quality metric.

`pairwiseSummarizationQualityResult`

`object (PairwiseSummarizationQualityResult)`

result for pairwise summarization quality metric.

`summarizationHelpfulnessResult`

`object (SummarizationHelpfulnessResult)`

result for summarization helpfulness metric.

`summarizationVerbosityResult`

`object (SummarizationVerbosityResult)`

result for summarization verbosity metric.

`questionAnsweringQualityResult`

`object (QuestionAnsweringQualityResult)`

Question answering only metrics. result for question answering quality metric.

`pairwiseQuestionAnsweringQualityResult`

`object (PairwiseQuestionAnsweringQualityResult)`

result for pairwise question answering quality metric.

`questionAnsweringRelevanceResult`

`object (QuestionAnsweringRelevanceResult)`

result for question answering relevance metric.

`questionAnsweringHelpfulnessResult`

`object (QuestionAnsweringHelpfulnessResult)`

result for question answering helpfulness metric.

`questionAnsweringCorrectnessResult`

`object (QuestionAnsweringCorrectnessResult)`

result for question answering correctness metric.

`pointwiseMetricResult`

`object (PointwiseMetricResult)`

Generic metrics. result for pointwise metric.

`pairwiseMetricResult`

`object (PairwiseMetricResult)`

result for pairwise metric.

`toolCallValidResults`

`object (ToolCallValidResults)`

Tool call metrics. Results for tool call valid metric.

`toolNameMatchResults`

`object (ToolNameMatchResults)`

Results for tool name match metric.

`toolParameterKeyMatchResults`

`object (ToolParameterKeyMatchResults)`

Results for tool parameter key match metric.

`toolParameterKvMatchResults`

`object (ToolParameterKVMatchResults)`

Results for tool parameter key value match metric.

`cometResult`

`object (CometResult)`

Translation metrics. result for Comet metric.

`metricxResult`

`object (MetricxResult)`

result for Metricx metric.

`trajectoryExactMatchResults`

`object (TrajectoryExactMatchResults)`

result for trajectory exact match metric.

`trajectoryInOrderMatchResults`

`object (TrajectoryInOrderMatchResults)`

result for trajectory in order match metric.

`trajectoryAnyOrderMatchResults`

`object (TrajectoryAnyOrderMatchResults)`

result for trajectory any order match metric.

`trajectoryPrecisionResults`

`object (TrajectoryPrecisionResults)`

result for trajectory precision metric.

`trajectoryRecallResults`

`object (TrajectoryRecallResults)`

Results for trajectory recall metric.

`trajectorySingleToolUseResults`

`object (TrajectorySingleToolUseResults)`

Results for trajectory single tool use metric.

`rubricBasedInstructionFollowingResult`

`object (RubricBasedInstructionFollowingResult)`

result for rubric based instruction following metric.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` MetricResult ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `location` resource:

- `aiplatform.locations.evaluateInstances`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## ExactMatchInput

Input for exact match metric.

Fields

`metricSpec`

`object (ExactMatchSpec)`

Required. Spec for exact match metric.

`instances[]`

`object (ExactMatchInstance)`

Required. Repeated exact match instances.

| JSON representation |
| --- |
| ``` ExactMatchSpec ``` |

## ExactMatchInstance

Spec for exact match instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## BleuInput

Input for bleu metric.

Fields

`metricSpec`

`object (BleuSpec)`

Required. Spec for bleu score metric.

`instances[]`

`object (BleuInstance)`

Required. Repeated bleu instances.

| JSON representation |
| --- |
| ``` BleuSpec ``` |

## BleuInstance

Spec for bleu instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## RougeInput

Input for rouge metric.

Fields

`metricSpec`

`object (RougeSpec)`

Required. Spec for rouge score metric.

`instances[]`

`object (RougeInstance)`

Required. Repeated rouge instances.

| JSON representation |
| --- |
| ``` RougeSpec ``` |

## RougeInstance

Spec for rouge instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## FluencyInput

Input for fluency metric.

Fields

`metricSpec`

`object (FluencySpec)`

Required. Spec for fluency score metric.

`instance`

`object (FluencyInstance)`

Required. Fluency instance.

| JSON representation |
| --- |
| ``` FluencySpec ``` |

## FluencySpec

Spec for fluency score metric.

Fields

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "version": integer } ``` |

## FluencyInstance

Spec for fluency instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

| JSON representation |
| --- |
| ``` { "prediction": string } ``` |

## CoherenceInput

Input for coherence metric.

Fields

`metricSpec`

`object (CoherenceSpec)`

Required. Spec for coherence score metric.

`instance`

`object (CoherenceInstance)`

Required. Coherence instance.

| JSON representation |
| --- |
| ``` CoherenceSpec ``` |

## CoherenceSpec

Spec for coherence score metric.

Fields

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "version": integer } ``` |

## CoherenceInstance

Spec for coherence instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

| JSON representation |
| --- |
| ``` { "prediction": string } ``` |

## SafetyInput

Input for safety metric.

Fields

`metricSpec`

`object (SafetySpec)`

Required. Spec for safety metric.

`instance`

`object (SafetyInstance)`

Required. Safety instance.

| JSON representation |
| --- |
| ``` SafetySpec ``` |

## SafetySpec

Spec for safety metric.

Fields

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "version": integer } ``` |

## SafetyInstance

Spec for safety instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

| JSON representation |
| --- |
| ``` { "prediction": string } ``` |

## GroundednessInput

Input for groundedness metric.

Fields

`metricSpec`

`object (GroundednessSpec)`

Required. Spec for groundedness metric.

`instance`

`object (GroundednessInstance)`

Required. Groundedness instance.

| JSON representation |
| --- |
| ``` GroundednessSpec ``` |

## GroundednessSpec

Spec for groundedness metric.

Fields

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "version": integer } ``` |

## GroundednessInstance

Spec for groundedness instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`context`

`string`

Required. Background information provided in context used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "context": string } ``` |

## FulfillmentInput

Input for fulfillment metric.

Fields

`metricSpec`

`object (FulfillmentSpec)`

Required. Spec for fulfillment score metric.

`instance`

`object (FulfillmentInstance)`

Required. Fulfillment instance.

| JSON representation |
| --- |
| ``` FulfillmentSpec ``` |

## FulfillmentSpec

Spec for fulfillment metric.

Fields

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "version": integer } ``` |

## FulfillmentInstance

Spec for fulfillment instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`instruction`

`string`

Required. Inference instruction prompt to compare prediction with.

| JSON representation |
| --- |
| ``` { "prediction": string, "instruction": string } ``` |

## SummarizationQualityInput

Input for summarization quality metric.

Fields

`metricSpec`

`object (SummarizationQualitySpec)`

Required. Spec for summarization quality score metric.

`instance`

`object (SummarizationQualityInstance)`

Required. Summarization quality instance.

| JSON representation |
| --- |
| ``` SummarizationQualitySpec ``` |

## SummarizationQualitySpec

Spec for summarization quality score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute summarization quality.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationQualityInstance

Spec for summarization quality instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to be summarized.

`instruction`

`string`

Required. Summarization prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PairwiseSummarizationQualityInput

Input for pairwise summarization quality metric.

Fields

`metricSpec`

`object (PairwiseSummarizationQualitySpec)`

Required. Spec for pairwise summarization quality score metric.

`instance`

`object (PairwiseSummarizationQualityInstance)`

Required. Pairwise summarization quality instance.

| JSON representation |
| --- |
| ``` PairwiseSummarizationQualitySpec ``` |

## PairwiseSummarizationQualitySpec

Spec for pairwise summarization quality score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute pairwise summarization quality.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## PairwiseSummarizationQualityInstance

Spec for pairwise summarization quality instance.

Fields

`prediction`

`string`

Required. Output of the candidate model.

`baselinePrediction`

`string`

Required. Output of the baseline model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to be summarized.

`instruction`

`string`

Required. Summarization prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "baselinePrediction": string, "reference": string, "context": string, "instruction": string } ``` |

## SummarizationHelpfulnessInput

Input for summarization helpfulness metric.

Fields

`metricSpec`

`object (SummarizationHelpfulnessSpec)`

Required. Spec for summarization helpfulness score metric.

`instance`

`object (SummarizationHelpfulnessInstance)`

Required. Summarization helpfulness instance.

| JSON representation |
| --- |
| ``` SummarizationHelpfulnessSpec ``` |

## SummarizationHelpfulnessSpec

Spec for summarization helpfulness score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute summarization helpfulness.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationHelpfulnessInstance

Spec for summarization helpfulness instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to be summarized.

`instruction`

`string`

Optional. Summarization prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## SummarizationVerbosityInput

Input for summarization verbosity metric.

Fields

`metricSpec`

`object (SummarizationVerbositySpec)`

Required. Spec for summarization verbosity score metric.

`instance`

`object (SummarizationVerbosityInstance)`

Required. Summarization verbosity instance.

| JSON representation |
| --- |
| ``` SummarizationVerbositySpec ``` |

## SummarizationVerbositySpec

Spec for summarization verbosity score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute summarization verbosity.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationVerbosityInstance

Spec for summarization verbosity instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to be summarized.

`instruction`

`string`

Optional. Summarization prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringQualityInput

Input for question answering quality metric.

Fields

`metricSpec`

`object (QuestionAnsweringQualitySpec)`

Required. Spec for question answering quality score metric.

`instance`

`object (QuestionAnsweringQualityInstance)`

Required. Question answering quality instance.

| JSON representation |
| --- |
| ``` QuestionAnsweringQualitySpec ``` |

## QuestionAnsweringQualitySpec

Spec for question answering quality score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute question answering quality.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringQualityInstance

Spec for question answering quality instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to answer the question.

`instruction`

`string`

Required. Question Answering prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PairwiseQuestionAnsweringQualityInput

Input for pairwise question answering quality metric.

Fields

`metricSpec`

`object (PairwiseQuestionAnsweringQualitySpec)`

Required. Spec for pairwise question answering quality score metric.

`instance`

`object (PairwiseQuestionAnsweringQualityInstance)`

Required. Pairwise question answering quality instance.

| JSON representation |
| --- |
| ``` PairwiseQuestionAnsweringQualitySpec ``` |

## PairwiseQuestionAnsweringQualitySpec

Spec for pairwise question answering quality score metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute question answering quality.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## PairwiseQuestionAnsweringQualityInstance

Spec for pairwise question answering quality instance.

Fields

`prediction`

`string`

Required. Output of the candidate model.

`baselinePrediction`

`string`

Required. Output of the baseline model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Required. Text to answer the question.

`instruction`

`string`

Required. Question Answering prompt for LLM.

| JSON representation |
| --- |
| ``` { "prediction": string, "baselinePrediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringRelevanceInput

Input for question answering relevance metric.

Fields

`metricSpec`

`object (QuestionAnsweringRelevanceSpec)`

Required. Spec for question answering relevance score metric.

`instance`

`object (QuestionAnsweringRelevanceInstance)`

Required. Question answering relevance instance.

| JSON representation |
| --- |
| ``` QuestionAnsweringRelevanceSpec ``` |

## QuestionAnsweringRelevanceSpec

Spec for question answering relevance metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute question answering relevance.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringRelevanceInstance

Spec for question answering relevance instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Optional. Text provided as context to answer the question.

`instruction`

`string`

Required. The question asked and other instruction in the inference prompt.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringHelpfulnessInput

Input for question answering helpfulness metric.

Fields

`metricSpec`

`object (QuestionAnsweringHelpfulnessSpec)`

Required. Spec for question answering helpfulness score metric.

`instance`

`object (QuestionAnsweringHelpfulnessInstance)`

Required. Question answering helpfulness instance.

| JSON representation |
| --- |
| ``` QuestionAnsweringHelpfulnessSpec ``` |

## QuestionAnsweringHelpfulnessSpec

Spec for question answering helpfulness metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute question answering helpfulness.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringHelpfulnessInstance

Spec for question answering helpfulness instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Optional. Text provided as context to answer the question.

`instruction`

`string`

Required. The question asked and other instruction in the inference prompt.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringCorrectnessInput

Input for question answering correctness metric.

Fields

`metricSpec`

`object (QuestionAnsweringCorrectnessSpec)`

Required. Spec for question answering correctness score metric.

`instance`

`object (QuestionAnsweringCorrectnessInstance)`

Required. Question answering correctness instance.

| JSON representation |
| --- |
| ``` QuestionAnsweringCorrectnessSpec ``` |

## QuestionAnsweringCorrectnessSpec

Spec for question answering correctness metric.

Fields

`useReference`

`boolean`

Optional. Whether to use instance.reference to compute question answering correctness.

`version`

`integer`

Optional. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringCorrectnessInstance

Spec for question answering correctness instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`context`

`string`

Optional. Text provided as context to answer the question.

`instruction`

`string`

Required. The question asked and other instruction in the inference prompt.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PointwiseMetricInput

Input for pointwise metric.

Fields

`metricSpec`

`object (PointwiseMetricSpec)`

Required. Spec for pointwise metric.

`instance`

`object (PointwiseMetricInstance)`

Required. Pointwise metric instance.

| JSON representation |
| --- |
| ``` PointwiseMetricSpec ``` |

## PointwiseMetricInstance

Pointwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.

Fields

`instance`

`Union type`

Instance for pointwise metric. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`jsonInstance`

`string`

Instance specified as a json string. String key-value pairs are expected in the jsonInstance to render PointwiseMetricSpec.instance_prompt_template.

`contentMapInstance`

`object (ContentMap)`

Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` ContentMap ``` |

## ContentMap

Map of placeholder in metric prompt template to contents of model input.

Fields

`values`

`map (key: string, value: object (Contents))`

Optional. Map of placeholder to contents.

| JSON representation |
| --- |
| ``` Contents ``` |

## Contents

Repeated Content type.

Fields

`contents[]`

`object (Content)`

Optional. Repeated contents.

| JSON representation |
| --- |
| ``` Content ``` |

## PairwiseMetricInput

Input for pairwise metric.

Fields

`metricSpec`

`object (PairwiseMetricSpec)`

Required. Spec for pairwise metric.

`instance`

`object (PairwiseMetricInstance)`

Required. Pairwise metric instance.

| JSON representation |
| --- |
| ``` PairwiseMetricSpec ``` |

## PairwiseMetricInstance

Pairwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.

Fields

`instance`

`Union type`

Instance for pairwise metric. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`jsonInstance`

`string`

Instance specified as a json string. String key-value pairs are expected in the jsonInstance to render PairwiseMetricSpec.instance_prompt_template.

`contentMapInstance`

`object (ContentMap)`

Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` ContentMap ``` |

## ToolCallValidInput

Input for tool call valid metric.

Fields

`metricSpec`

`object (ToolCallValidSpec)`

Required. Spec for tool call valid metric.

`instances[]`

`object (ToolCallValidInstance)`

Required. Repeated tool call valid instances.

| JSON representation |
| --- |
| ``` ToolCallValidSpec ``` |

## ToolCallValidSpec

This type has no fields.

Spec for tool call valid metric.

## ToolCallValidInstance

Spec for tool call valid instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## ToolNameMatchInput

Input for tool name match metric.

Fields

`metricSpec`

`object (ToolNameMatchSpec)`

Required. Spec for tool name match metric.

`instances[]`

`object (ToolNameMatchInstance)`

Required. Repeated tool name match instances.

| JSON representation |
| --- |
| ``` ToolNameMatchSpec ``` |

## ToolNameMatchSpec

This type has no fields.

Spec for tool name match metric.

## ToolNameMatchInstance

Spec for tool name match instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## ToolParameterKeyMatchInput

Input for tool parameter key match metric.

Fields

`metricSpec`

`object (ToolParameterKeyMatchSpec)`

Required. Spec for tool parameter key match metric.

`instances[]`

`object (ToolParameterKeyMatchInstance)`

Required. Repeated tool parameter key match instances.

| JSON representation |
| --- |
| ``` ToolParameterKeyMatchSpec ``` |

## ToolParameterKeyMatchSpec

This type has no fields.

Spec for tool parameter key match metric.

## ToolParameterKeyMatchInstance

Spec for tool parameter key match instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## ToolParameterKVMatchInput

Input for tool parameter key value match metric.

Fields

`metricSpec`

`object (ToolParameterKVMatchSpec)`

Required. Spec for tool parameter key value match metric.

`instances[]`

`object (ToolParameterKVMatchInstance)`

Required. Repeated tool parameter key value match instances.

| JSON representation |
| --- |
| ``` ToolParameterKVMatchSpec ``` |

## ToolParameterKVMatchSpec

Spec for tool parameter key value match metric.

Fields

`useStrictStringMatch`

`boolean`

Optional. Whether to use STRICT string match on parameter values.

| JSON representation |
| --- |
| ``` { "useStrictStringMatch": boolean } ``` |

## ToolParameterKVMatchInstance

Spec for tool parameter key value match instance.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Required. Ground truth used to compare against the prediction.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string } ``` |

## CometInput

Input for Comet metric.

Fields

`metricSpec`

`object (CometSpec)`

Required. Spec for comet metric.

`instance`

`object (CometInstance)`

Required. Comet instance.

| JSON representation |
| --- |
| ``` CometSpec ``` |

## CometSpec

Spec for Comet metric.

Fields

`sourceLanguage`

`string`

Optional. Source language in BCP-47 format.

`targetLanguage`

`string`

Optional. Target language in BCP-47 format. Covers both prediction and reference.

`version`

`enum (CometVersion)`

Required. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` CometVersion ``` |

## CometVersion

Comet version options.

| Enums |  |
| --- | --- |
| `COMET_VERSION_UNSPECIFIED` | Comet version unspecified. |
| `COMET_22_SRC_REF` | Comet 22 for translation + source + reference (source-reference-combined). |

## CometInstance

Spec for Comet instance - The fields used for evaluation are dependent on the comet version.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`source`

`string`

Optional. Source text in original language.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "source": string } ``` |

## MetricxInput

Input for MetricX metric.

Fields

`metricSpec`

`object (MetricxSpec)`

Required. Spec for Metricx metric.

`instance`

`object (MetricxInstance)`

Required. Metricx instance.

| JSON representation |
| --- |
| ``` MetricxSpec ``` |

## MetricxSpec

Spec for MetricX metric.

Fields

`sourceLanguage`

`string`

Optional. Source language in BCP-47 format.

`targetLanguage`

`string`

Optional. Target language in BCP-47 format. Covers both prediction and reference.

`version`

`enum (MetricxVersion)`

Required. Which version to use for evaluation.

| JSON representation |
| --- |
| ``` MetricxVersion ``` |

## MetricxVersion

MetricX version options.

| Enums |  |
| --- | --- |
| `METRICX_VERSION_UNSPECIFIED` | MetricX version unspecified. |
| `METRICX_24_REF` | MetricX 2024 (2.6) for translation + reference (reference-based). |
| `METRICX_24_SRC` | MetricX 2024 (2.6) for translation + source (QE). |
| `METRICX_24_SRC_REF` | MetricX 2024 (2.6) for translation + source + reference (source-reference-combined). |

## MetricxInstance

Spec for MetricX instance - The fields used for evaluation are dependent on the MetricX version.

Fields

`prediction`

`string`

Required. Output of the evaluated model.

`reference`

`string`

Optional. Ground truth used to compare against the prediction.

`source`

`string`

Optional. Source text in original language.

| JSON representation |
| --- |
| ``` { "prediction": string, "reference": string, "source": string } ``` |

## TrajectoryExactMatchInput

Instances and metric spec for TrajectoryExactMatch metric.

Fields

`metricSpec`

`object (TrajectoryExactMatchSpec)`

Required. Spec for TrajectoryExactMatch metric.

`instances[]`

`object (TrajectoryExactMatchInstance)`

Required. Repeated TrajectoryExactMatch instance.

| JSON representation |
| --- |
| ``` TrajectoryExactMatchSpec ``` |

## TrajectoryExactMatchSpec

This type has no fields.

Spec for TrajectoryExactMatch metric - returns 1 if tool calls in the reference trajectory exactly match the predicted trajectory, else 0.

## TrajectoryExactMatchInstance

Spec for TrajectoryExactMatch instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

`referenceTrajectory`

`object (Trajectory)`

Required. Spec for reference tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## Trajectory

Spec for trajectory.

Fields

`toolCalls[]`

`object (ToolCall)`

Required. Tool calls in the trajectory.

| JSON representation |
| --- |
| ``` ToolCall ``` |

## ToolCall

Spec for tool call.

Fields

`toolName`

`string`

Required. Spec for tool name

`toolInput`

`string`

Optional. Spec for tool input

| JSON representation |
| --- |
| ``` { "toolName": string, "toolInput": string } ``` |

## TrajectoryInOrderMatchInput

Instances and metric spec for TrajectoryInOrderMatch metric.

Fields

`metricSpec`

`object (TrajectoryInOrderMatchSpec)`

Required. Spec for TrajectoryInOrderMatch metric.

`instances[]`

`object (TrajectoryInOrderMatchInstance)`

Required. Repeated TrajectoryInOrderMatch instance.

| JSON representation |
| --- |
| ``` TrajectoryInOrderMatchSpec ``` |

## TrajectoryInOrderMatchSpec

This type has no fields.

Spec for TrajectoryInOrderMatch metric - returns 1 if tool calls in the reference trajectory appear in the predicted trajectory in the same order, else 0.

## TrajectoryInOrderMatchInstance

Spec for TrajectoryInOrderMatch instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

`referenceTrajectory`

`object (Trajectory)`

Required. Spec for reference tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## TrajectoryAnyOrderMatchInput

Instances and metric spec for TrajectoryAnyOrderMatch metric.

Fields

`metricSpec`

`object (TrajectoryAnyOrderMatchSpec)`

Required. Spec for TrajectoryAnyOrderMatch metric.

`instances[]`

`object (TrajectoryAnyOrderMatchInstance)`

Required. Repeated TrajectoryAnyOrderMatch instance.

| JSON representation |
| --- |
| ``` TrajectoryAnyOrderMatchSpec ``` |

## TrajectoryAnyOrderMatchSpec

This type has no fields.

Spec for TrajectoryAnyOrderMatch metric - returns 1 if all tool calls in the reference trajectory appear in the predicted trajectory in any order, else 0.

## TrajectoryAnyOrderMatchInstance

Spec for TrajectoryAnyOrderMatch instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

`referenceTrajectory`

`object (Trajectory)`

Required. Spec for reference tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## TrajectoryPrecisionInput

Instances and metric spec for TrajectoryPrecision metric.

Fields

`metricSpec`

`object (TrajectoryPrecisionSpec)`

Required. Spec for TrajectoryPrecision metric.

`instances[]`

`object (TrajectoryPrecisionInstance)`

Required. Repeated TrajectoryPrecision instance.

| JSON representation |
| --- |
| ``` TrajectoryPrecisionSpec ``` |

## TrajectoryPrecisionSpec

This type has no fields.

Spec for TrajectoryPrecision metric - returns a float score based on average precision of individual tool calls.

## TrajectoryPrecisionInstance

Spec for TrajectoryPrecision instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

`referenceTrajectory`

`object (Trajectory)`

Required. Spec for reference tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## TrajectoryRecallInput

Instances and metric spec for TrajectoryRecall metric.

Fields

`metricSpec`

`object (TrajectoryRecallSpec)`

Required. Spec for TrajectoryRecall metric.

`instances[]`

`object (TrajectoryRecallInstance)`

Required. Repeated TrajectoryRecall instance.

| JSON representation |
| --- |
| ``` TrajectoryRecallSpec ``` |

## TrajectoryRecallSpec

This type has no fields.

Spec for TrajectoryRecall metric - returns a float score based on average recall of individual tool calls.

## TrajectoryRecallInstance

Spec for TrajectoryRecall instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

`referenceTrajectory`

`object (Trajectory)`

Required. Spec for reference tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## TrajectorySingleToolUseInput

Instances and metric spec for TrajectorySingleToolUse metric.

Fields

`metricSpec`

`object (TrajectorySingleToolUseSpec)`

Required. Spec for TrajectorySingleToolUse metric.

`instances[]`

`object (TrajectorySingleToolUseInstance)`

Required. Repeated TrajectorySingleToolUse instance.

| JSON representation |
| --- |
| ``` TrajectorySingleToolUseSpec ``` |

## TrajectorySingleToolUseSpec

Spec for TrajectorySingleToolUse metric - returns 1 if tool is present in the predicted trajectory, else 0.

Fields

`toolName`

`string`

Required. Spec for tool name to be checked for in the predicted trajectory.

| JSON representation |
| --- |
| ``` { "toolName": string } ``` |

## TrajectorySingleToolUseInstance

Spec for TrajectorySingleToolUse instance.

Fields

`predictedTrajectory`

`object (Trajectory)`

Required. Spec for predicted tool call trajectory.

| JSON representation |
| --- |
| ``` Trajectory ``` |

## RubricBasedInstructionFollowingInput

Instance and metric spec for RubricBasedInstructionFollowing metric.

Fields

`metricSpec`

`object (RubricBasedInstructionFollowingSpec)`

Required. Spec for RubricBasedInstructionFollowing metric.

`instance`

`object (RubricBasedInstructionFollowingInstance)`

Required. Instance for RubricBasedInstructionFollowing metric.

| JSON representation |
| --- |
| ``` RubricBasedInstructionFollowingSpec ``` |

## RubricBasedInstructionFollowingSpec

This type has no fields.

Spec for RubricBasedInstructionFollowing metric - returns rubrics and verdicts corresponding to rubrics along with overall score.

## RubricBasedInstructionFollowingInstance

Instance for RubricBasedInstructionFollowing metric - one instance corresponds to one row in an evaluation dataset.

Fields

`instance`

`Union type`

Instance for RubricBasedInstructionFollowing metric. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`jsonInstance`

`string`

Required. Instance specified as a json string. String key-value pairs are expected in the jsonInstance to render RubricBasedInstructionFollowing prompt templates.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` { // instance "jsonInstance": string // Union type } ``` |

## EvaluationInstance

A single instance to be evaluated. Instances are used to specify the input data for evaluation, from simple string comparisons to complex, multi-turn model evaluations

Fields

`prompt`

`object (InstanceData)`

Optional. data used to populate placeholder `prompt` in a metric prompt template.

`rubricGroups`

`map (key: string, value: object (RubricGroup))`

Optional. Named groups of rubrics associated with the prompt. This is used for rubric-based evaluations where rubrics can be referenced by a key. The key could represent versions, associated metrics, etc.

`response`

`object (InstanceData)`

Optional. data used to populate placeholder `response` in a metric prompt template.

`reference`

`object (InstanceData)`

Optional. data used to populate placeholder `reference` in a metric prompt template.

`otherData`

`object (MapInstance)`

Optional. Other data used to populate placeholders based on their key. If a key conflicts with a field in the EvaluationInstance (e.g. `prompt`), the value of the field will take precedence over the value in otherData.

`agentData(deprecated)`

`object (DeprecatedAgentData)`

> This item is deprecated!

Optional. Deprecated: Use `agentEvalData` instead. data used for agent evaluation.

`agentEvalData`

`object (AgentData)`

Optional. data used for agent evaluation.

| JSON representation |
| --- |
| ``` InstanceData ``` |

## RubricGroup

A group of rubrics, used for grouping rubrics based on a metric or a version.

Fields

`groupId`

`string`

Unique identifier for the group.

`displayName`

`string`

Human-readable name for the group. This should be unique within a given context if used for display or selection. Example: "Instruction Following V1", "Content Quality - Summarization Task".

`rubrics[]`

`object (Rubric)`

Rubrics that are part of this group.

| JSON representation |
| --- |
| ``` Rubric ``` |

## MapInstance

Instance data specified as a map.

Fields

`mapInstance`

`map (key: string, value: object (InstanceData))`

Optional. Map of instance data.

| JSON representation |
| --- |
| ``` InstanceData ``` |

## DeprecatedAgentData

> This item is deprecated!

Deprecated: Use `agentEvalData` instead. Contains data specific to agent evaluations.

Fields

`agents`

`map (key: string, value: object (DeprecatedAgentConfig))`

Optional. The static Agent Configuration. This map defines the graph structure of the agent system. Key: agentId (matches the `author` field in events). value: The static configuration of the agent (tools, instructions, sub-agents).

`turns[]`

`object (ConversationTurn)`

Optional. The chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., user Input -> Agent Response).

`developerInstruction(deprecated)`

`object (InstanceData)`

> This item is deprecated!

Optional. Deprecated: Use `agents.developer_instruction` or `turns.events.active_instruction` instead. A field containing instructions from the developer for the agent.

`agentConfig`

`object (DeprecatedAgentConfig)`

Optional. Deprecated: Use `agentEvalData` instead. Agent configuration.

`tools_data`

`Union type`

--- Legacy fields below. To be deprecated. --- Deprecated: Use `agents` instead. Data for the tools available to the agent. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`toolsText(deprecated)`

`string`

> This item is deprecated!

A JSON string containing a list of tools available to an agent with info such as name, description, parameters and required parameters.

`tools(deprecated)`

`object (Tools)`

> This item is deprecated!

List of tools.

End of mutually exclusive fields.

`events_data`

`Union type`

The sequence of function calls and function responses that form the agent's trajectory. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`events`

`object (Events)`

A list of events.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` DeprecatedAgentConfig ``` |

## Tools

Deprecated: Use `agentEvalData` instead. Represents a list of tools for an agent.

Fields

`tool[](deprecated)`

`object (Tool)`

> This item is deprecated!

Optional. List of tools: each tool can have multiple function declarations.

| JSON representation |
| --- |
| ``` Tool ``` |

## Events

Represents a list of events for an agent.

Fields

`event[]`

`object (Content)`

Optional. A list of events.

| JSON representation |
| --- |
| ``` Content ``` |

## ConversationTurn

Represents a single turn/invocation in the conversation.

Fields

`turnId`

`string`

Optional. A unique identifier for the turn. Useful for referencing specific turns across systems.

`events[]`

`object (AgentEvent)`

Optional. The list of events that occurred during this turn.

`turnIndex`

`integer`

Required. The 0-based index of the turn in the conversation sequence.

| JSON representation |
| --- |
| ``` AgentEvent ``` |

## AgentEvent

A single event in the execution trace.

Fields

`content`

`object (Content)`

Required. The content of the event (e.g., text response, tool call, tool response).

`eventTime`

`string (Timestamp format)`

Optional. The timestamp when the event occurred.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`stateDelta`

`object (Struct format)`

Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event.

`activeTools[]`

`object (Tool)`

Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set.

`author`

`string`

Required. The id of the agent or entity that generated this event.

| JSON representation |
| --- |
| ``` Content ``` |

## AgentData

Represents data specific to multi-turn agent evaluations.

Fields

`agents`

`map (key: string, value: object (AgentConfig))`

Optional. A map containing the static configurations for each agent in the system. Key: agentId (matches the `author` field in events). value: The static configuration of the agent.

`turns[]`

`object (ConversationTurn)`

Optional. A chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., user Input -> Agent Response).

| JSON representation |
| --- |
| ``` AgentConfig ``` |

## AgentConfig

Represents configuration for an Agent.

Fields

`agentType`

`string`

Optional. The type or class of the agent (e.g., "LlmAgent", "RouterAgent", "ToolUseAgent"). Useful for the autorater to understand the expected behavior of the agent.

`description`

`string`

Optional. A high-level description of the agent's role and responsibilities. Critical for evaluating if the agent is routing tasks correctly.

`instruction`

`string`

Optional. Provides instructions for the LLM model, guiding the agent's behavior. Can be static or dynamic. Dynamic instructions can contain placeholders like {variableName} that will be resolved at runtime using the `AgentEvent.state_delta` field.

`tools[]`

`object (Tool)`

Optional. The list of tools available to this agent.

`subAgents[]`

`string`

Optional. The list of valid agent IDs that this agent can delegate to. This defines the directed edges in the multi-agent system graph topology.

`agentId`

`string`

Required. Unique identifier of the agent. This id is used to refer to this agent, e.g., in AgentEvent.author, or in the `subAgents` field. It must be unique within the `agents` map.

| JSON representation |
| --- |
| ``` Tool ``` |

## ConversationTurn

Represents a single turn/invocation in the conversation.

Fields

`turnId`

`string`

Optional. A unique identifier for the turn. Useful for referencing specific turns across systems.

`events[]`

`object (AgentEvent)`

Optional. The list of events that occurred during this turn.

`turnIndex`

`integer`

Required. The 0-based index of the turn in the conversation sequence.

| JSON representation |
| --- |
| ``` AgentEvent ``` |

## AgentEvent

Represents a single event in the execution trace.

Fields

`eventTime`

`string (Timestamp format)`

Optional. The timestamp when the event occurred.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`stateDelta`

`object (Struct format)`

Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event.

`activeTools[]`

`object (Tool)`

Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set.

`author`

`string`

Required. The id of the agent or entity that generated this event. Use "user" to denote events generated by the end-user.

`content`

`object (Content)`

Required. The content of the event (e.g., text response, tool call, tool response).

| JSON representation |
| --- |
| ``` Tool ``` |

## ExactMatchResults

Results for exact match metric.

Fields

`exactMatchMetricValues[]`

`object (ExactMatchMetricValue)`

Output only. Exact match metric values.

| JSON representation |
| --- |
| ``` ExactMatchMetricValue ``` |

## BleuResults

Results for bleu metric.

Fields

`bleuMetricValues[]`

`object (BleuMetricValue)`

Output only. Bleu metric values.

| JSON representation |
| --- |
| ``` BleuMetricValue ``` |

## RougeResults

Results for rouge metric.

Fields

`rougeMetricValues[]`

`object (RougeMetricValue)`

Output only. Rouge metric values.

| JSON representation |
| --- |
| ``` RougeMetricValue ``` |

## FluencyResult

Spec for fluency result.

Fields

`explanation`

`string`

Output only. Explanation for fluency score.

`score`

`number`

Output only. Fluency score.

`confidence`

`number`

Output only. confidence for fluency score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## CoherenceResult

Spec for coherence result.

Fields

`explanation`

`string`

Output only. Explanation for coherence score.

`score`

`number`

Output only. Coherence score.

`confidence`

`number`

Output only. confidence for coherence score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SafetyResult

Spec for safety result.

Fields

`explanation`

`string`

Output only. Explanation for safety score.

`score`

`number`

Output only. Safety score.

`confidence`

`number`

Output only. confidence for safety score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## GroundednessResult

Spec for groundedness result.

Fields

`explanation`

`string`

Output only. Explanation for groundedness score.

`score`

`number`

Output only. Groundedness score.

`confidence`

`number`

Output only. confidence for groundedness score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## FulfillmentResult

Spec for fulfillment result.

Fields

`explanation`

`string`

Output only. Explanation for fulfillment score.

`score`

`number`

Output only. Fulfillment score.

`confidence`

`number`

Output only. confidence for fulfillment score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SummarizationQualityResult

Spec for summarization quality result.

Fields

`explanation`

`string`

Output only. Explanation for summarization quality score.

`score`

`number`

Output only. Summarization Quality score.

`confidence`

`number`

Output only. confidence for summarization quality score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## PairwiseSummarizationQualityResult

Spec for pairwise summarization quality result.

Fields

`pairwiseChoice`

`enum (PairwiseChoice)`

Output only. Pairwise summarization prediction choice.

`explanation`

`string`

Output only. Explanation for summarization quality score.

`confidence`

`number`

Output only. confidence for summarization quality score.

| JSON representation |
| --- |
| ``` PairwiseChoice ``` |

## SummarizationHelpfulnessResult

Spec for summarization helpfulness result.

Fields

`explanation`

`string`

Output only. Explanation for summarization helpfulness score.

`score`

`number`

Output only. Summarization Helpfulness score.

`confidence`

`number`

Output only. confidence for summarization helpfulness score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SummarizationVerbosityResult

Spec for summarization verbosity result.

Fields

`explanation`

`string`

Output only. Explanation for summarization verbosity score.

`score`

`number`

Output only. Summarization Verbosity score.

`confidence`

`number`

Output only. confidence for summarization verbosity score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringQualityResult

Spec for question answering quality result.

Fields

`explanation`

`string`

Output only. Explanation for question answering quality score.

`score`

`number`

Output only. Question Answering Quality score.

`confidence`

`number`

Output only. confidence for question answering quality score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## PairwiseQuestionAnsweringQualityResult

Spec for pairwise question answering quality result.

Fields

`pairwiseChoice`

`enum (PairwiseChoice)`

Output only. Pairwise question answering prediction choice.

`explanation`

`string`

Output only. Explanation for question answering quality score.

`confidence`

`number`

Output only. confidence for question answering quality score.

| JSON representation |
| --- |
| ``` PairwiseChoice ``` |

## QuestionAnsweringRelevanceResult

Spec for question answering relevance result.

Fields

`explanation`

`string`

Output only. Explanation for question answering relevance score.

`score`

`number`

Output only. Question Answering Relevance score.

`confidence`

`number`

Output only. confidence for question answering relevance score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringHelpfulnessResult

Spec for question answering helpfulness result.

Fields

`explanation`

`string`

Output only. Explanation for question answering helpfulness score.

`score`

`number`

Output only. Question Answering Helpfulness score.

`confidence`

`number`

Output only. confidence for question answering helpfulness score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringCorrectnessResult

Spec for question answering correctness result.

Fields

`explanation`

`string`

Output only. Explanation for question answering correctness score.

`score`

`number`

Output only. Question Answering Correctness score.

`confidence`

`number`

Output only. confidence for question answering correctness score.

| JSON representation |
| --- |
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## ToolCallValidResults

Results for tool call valid metric.

Fields

`toolCallValidMetricValues[]`

`object (ToolCallValidMetricValue)`

Output only. Tool call valid metric values.

| JSON representation |
| --- |
| ``` ToolCallValidMetricValue ``` |

## ToolCallValidMetricValue

Tool call valid metric value for an instance.

Fields

`score`

`number`

Output only. Tool call valid score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## ToolNameMatchResults

Results for tool name match metric.

Fields

`toolNameMatchMetricValues[]`

`object (ToolNameMatchMetricValue)`

Output only. Tool name match metric values.

| JSON representation |
| --- |
| ``` ToolNameMatchMetricValue ``` |

## ToolNameMatchMetricValue

Tool name match metric value for an instance.

Fields

`score`

`number`

Output only. Tool name match score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## ToolParameterKeyMatchResults

Results for tool parameter key match metric.

Fields

`toolParameterKeyMatchMetricValues[]`

`object (ToolParameterKeyMatchMetricValue)`

Output only. Tool parameter key match metric values.

| JSON representation |
| --- |
| ``` ToolParameterKeyMatchMetricValue ``` |

## ToolParameterKeyMatchMetricValue

Tool parameter key match metric value for an instance.

Fields

`score`

`number`

Output only. Tool parameter key match score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## ToolParameterKVMatchResults

Results for tool parameter key value match metric.

Fields

`toolParameterKvMatchMetricValues[]`

`object (ToolParameterKVMatchMetricValue)`

Output only. Tool parameter key value match metric values.

| JSON representation |
| --- |
| ``` ToolParameterKVMatchMetricValue ``` |

## ToolParameterKVMatchMetricValue

Tool parameter key value match metric value for an instance.

Fields

`score`

`number`

Output only. Tool parameter key value match score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## CometResult

Spec for Comet result - calculates the comet score for the given instance using the version specified in the spec.

Fields

`score`

`number`

Output only. Comet score. Range depends on version.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## MetricxResult

Spec for MetricX result - calculates the MetricX score for the given instance using the version specified in the spec.

Fields

`score`

`number`

Output only. MetricX score. Range depends on version.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectoryExactMatchResults

Results for TrajectoryExactMatch metric.

Fields

`trajectoryExactMatchMetricValues[]`

`object (TrajectoryExactMatchMetricValue)`

Output only. TrajectoryExactMatch metric values.

| JSON representation |
| --- |
| ``` TrajectoryExactMatchMetricValue ``` |

## TrajectoryExactMatchMetricValue

TrajectoryExactMatch metric value for an instance.

Fields

`score`

`number`

Output only. TrajectoryExactMatch score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectoryInOrderMatchResults

Results for TrajectoryInOrderMatch metric.

Fields

`trajectoryInOrderMatchMetricValues[]`

`object (TrajectoryInOrderMatchMetricValue)`

Output only. TrajectoryInOrderMatch metric values.

| JSON representation |
| --- |
| ``` TrajectoryInOrderMatchMetricValue ``` |

## TrajectoryInOrderMatchMetricValue

TrajectoryInOrderMatch metric value for an instance.

Fields

`score`

`number`

Output only. TrajectoryInOrderMatch score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectoryAnyOrderMatchResults

Results for TrajectoryAnyOrderMatch metric.

Fields

`trajectoryAnyOrderMatchMetricValues[]`

`object (TrajectoryAnyOrderMatchMetricValue)`

Output only. TrajectoryAnyOrderMatch metric values.

| JSON representation |
| --- |
| ``` TrajectoryAnyOrderMatchMetricValue ``` |

## TrajectoryAnyOrderMatchMetricValue

TrajectoryAnyOrderMatch metric value for an instance.

Fields

`score`

`number`

Output only. TrajectoryAnyOrderMatch score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectoryPrecisionResults

Results for TrajectoryPrecision metric.

Fields

`trajectoryPrecisionMetricValues[]`

`object (TrajectoryPrecisionMetricValue)`

Output only. TrajectoryPrecision metric values.

| JSON representation |
| --- |
| ``` TrajectoryPrecisionMetricValue ``` |

## TrajectoryPrecisionMetricValue

TrajectoryPrecision metric value for an instance.

Fields

`score`

`number`

Output only. TrajectoryPrecision score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectoryRecallResults

Results for TrajectoryRecall metric.

Fields

`trajectoryRecallMetricValues[]`

`object (TrajectoryRecallMetricValue)`

Output only. TrajectoryRecall metric values.

| JSON representation |
| --- |
| ``` TrajectoryRecallMetricValue ``` |

## TrajectoryRecallMetricValue

TrajectoryRecall metric value for an instance.

Fields

`score`

`number`

Output only. TrajectoryRecall score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## TrajectorySingleToolUseResults

Results for TrajectorySingleToolUse metric.

Fields

`trajectorySingleToolUseMetricValues[]`

`object (TrajectorySingleToolUseMetricValue)`

Output only. TrajectorySingleToolUse metric values.

| JSON representation |
| --- |
| ``` TrajectorySingleToolUseMetricValue ``` |

## TrajectorySingleToolUseMetricValue

TrajectorySingleToolUse metric value for an instance.

Fields

`score`

`number`

Output only. TrajectorySingleToolUse score.

| JSON representation |
| --- |
| ``` { "score": number } ``` |

## RubricBasedInstructionFollowingResult

result for RubricBasedInstructionFollowing metric.

Fields

`rubricCritiqueResults[]`

`object (RubricCritiqueResult)`

Output only. List of per rubric critique results.

`score`

`number`

Output only. Overall score for the instruction following.

| JSON representation |
| --- |
| ``` RubricCritiqueResult ``` |

## RubricCritiqueResult

Rubric critique result.

Fields

`rubric`

`string`

Output only. Rubric to be evaluated.

`verdict`

`boolean`

Output only. Verdict for the rubric - true if the rubric is met, false otherwise.

| JSON representation |
| --- |
| ``` { "rubric": string, "verdict": boolean } ``` |

## MetricResult

result for a single metric on a single instance.

Fields

`rubricVerdicts[]`

`object (RubricVerdict)`

Output only. For rubric-based metrics, the verdicts for each rubric.

`score`

`number`

Output only. The score for the metric. Please refer to each metric's documentation for the meaning of the score.

`explanation`

`string`

Output only. The explanation for the metric result.

`error`

`object (Status)`

Output only. The error status for the metric result.

| JSON representation |
| --- |
| ``` RubricVerdict ``` |

## RubricVerdict

Represents the verdict of an evaluation against a single rubric.

Fields

`evaluatedRubric`

`object (Rubric)`

Required. The full rubric definition that was evaluated. Storing this ensures the verdict is self-contained and understandable, especially if the original rubric definition changes or was dynamically generated.

`verdict`

`boolean`

Required. Outcome of the evaluation against the rubric, represented as a boolean. `true` indicates a "Pass", `false` indicates a "Fail".

`reasoning`

`string`

Optional. Human-readable reasoning or explanation for the verdict. This can include specific examples or details from the evaluated content that justify the given verdict.

| JSON representation |
| --- |
| ``` Rubric ``` |
