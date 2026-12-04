# Get a fine tuning job | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/fine-tuning-retrieve-fine-tuning-job

Fine-tuning

# Get a fine tuning job

 `GET`  `/openai/v1/fine_tuning/jobs/{fine_tuning_job_id}` 

Retrieves a fine tuning job by its identifier.

## Path parameters

- `fine_tuning_job_id` `string` required

  The ID of the fine-tuning job.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  The object identifier, which can be referenced in the API endpoints.

- `created_at` `integer` required

  The Unix timestamp (in seconds) for when the fine-tuning job was created.

- `error` `OpenAI.FineTuningJobError | null` required

- `fine_tuned_model` `string | null` required

- `finished_at` `integer | null` required

- `hyperparameters` `OpenAI.FineTuningJobHyperparameters | null`

  The hyperparameters used for the fine-tuning job. This value will only be returned when running `supervised` jobs.

  - `batch_size` `enum | OpenAI.integer | null`

    Any of the following: 

    - `enum`

      `auto`

    - `integer`

  - `learning_rate_multiplier` `enum | OpenAI.numeric`

    One of the following: 

    - `enum`

      `auto`

    - `number`

  - `n_epochs` `enum | OpenAI.integer`

    One of the following: 

    - `enum`

      `auto`

    - `integer`

- `model` `string` required

  The base model that is being fine-tuned.

- `object` `enum` required

  The object type, which is always "fine\_tuning.job".

  `fine_tuning.job`

- `organization_id` `string` required

  The organization that owns the fine-tuning job.

- `result_files` `string[]` required

  The compiled results file ID(s) for the fine-tuning job. You can retrieve the results with the [Files API](https://developers.openai.com/api/reference/resources/files/methods/content).

- `status` `enum` required

  The current status of the fine-tuning job, which can be `validating_files`, `queued`, `running`, `pausing`, `paused`, `succeeded`, `failed`, or `cancelled`.

  `validating_files` `queued` `running` `succeeded` `failed` `cancelled` `pausing` `paused`

- `trained_tokens` `integer | null` required

- `training_file` `string` required

  The file ID used for training. You can retrieve the training data with the [Files API](https://developers.openai.com/api/reference/resources/files/methods/content).

- `validation_file` `string | null` required

- `integrations` `OpenAI.FineTuningIntegration[] | null`

- `seed` `integer | null` required

  The seed used for the fine-tuning job.

- `estimated_finish` `integer | null`

- `method` `OpenAI.FineTuneMethod | null`

  The method used for fine-tuning.

  - `type` `enum` required

    The type of method. Is either `supervised`, `dpo`, or `reinforcement`.

    `supervised` `dpo` `reinforcement`

  - `supervised` `OpenAI.FineTuneSupervisedMethod`

    Configuration for the supervised fine-tuning method.

    - `hyperparameters` `OpenAI.FineTuneSupervisedHyperparameters`

      The hyperparameters used for the fine-tuning job.

      - `batch_size` `enum | OpenAI.integer`

        Number of examples in each batch. A larger batch size means that model parameters are updated less frequently, but with lower variance.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

      - `learning_rate_multiplier` `enum | OpenAI.numeric`

        Scaling factor for the learning rate. A smaller learning rate may be useful to avoid overfitting.

         One of the following: 

        - `enum`

          `auto`

        - `number`

      - `n_epochs` `enum | OpenAI.integer`

        The number of epochs to train the model for. An epoch refers to one full cycle through the training dataset.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

  - `dpo` `OpenAI.FineTuneDPOMethod`

    Configuration for the DPO fine-tuning method.

    - `hyperparameters` `OpenAI.FineTuneDPOHyperparameters`

      The hyperparameters used for the DPO fine-tuning job.

      - `beta` `enum | OpenAI.numeric`

        The beta value for the DPO method. A higher beta value will increase the weight of the penalty between the policy and reference model.

         One of the following: 

        - `enum`

          `auto`

        - `number`

      - `batch_size` `enum | OpenAI.integer`

        Number of examples in each batch. A larger batch size means that model parameters are updated less frequently, but with lower variance.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

      - `learning_rate_multiplier` `enum | OpenAI.numeric`

        Scaling factor for the learning rate. A smaller learning rate may be useful to avoid overfitting.

         One of the following: 

        - `enum`

          `auto`

        - `number`

      - `n_epochs` `enum | OpenAI.integer`

        The number of epochs to train the model for. An epoch refers to one full cycle through the training dataset.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

  - `reinforcement` `OpenAI.FineTuneReinforcementMethod`

    Configuration for the reinforcement fine-tuning method.

    - `grader` `OpenAI.GraderStringCheck | OpenAI.GraderTextSimilarity | OpenAI.GraderPython | OpenAI.GraderScoreModel | OpenAI.GraderMulti` required

      The grader used for the fine-tuning job.

       One of the following: 

      - `type` `enum` required

        The object type, which is always `string_check`.

        `string_check`

      - `name` `string` required

        The name of the grader.

      - `input` `string` required

        The input text. This may include template strings.

      - `reference` `string` required

        The reference text. This may include template strings.

      - `operation` `enum` required

        The string check operation to perform. One of `eq`, `ne`, `like`, or `ilike`.

        `eq` `ne` `like` `ilike`

      - `type` `enum` required

        The type of grader.

        `text_similarity`

      - `name` `string` required

        The name of the grader.

      - `input` `string` required

        The text being graded.

      - `reference` `string` required

        The text being graded against.

      - `evaluation_metric` `enum` required

        The evaluation metric to use. One of `cosine`, `fuzzy_match`, `bleu`, `gleu`, `meteor`, `rouge_1`, `rouge_2`, `rouge_3`, `rouge_4`, `rouge_5`, or `rouge_l`.

        `cosine` `fuzzy_match` `bleu` `gleu` `meteor` `rouge_1` `rouge_2` `rouge_3` `rouge_4` `rouge_5` `rouge_l`

      - `type` `enum` required

        The object type, which is always `python`.

        `python`

      - `name` `string` required

        The name of the grader.

      - `source` `string` required

        The source code of the python script.

      - `image_tag` `string`

        The image tag to use for the python script.

      - `type` `enum` required

        The object type, which is always `score_model`.

        `score_model`

      - `name` `string` required

        The name of the grader.

      - `model` `string` required

        The model to use for the evaluation.

      - `sampling_params` `OpenAI.EvalGraderScoreModelSamplingParams`

        - `seed` `integer | null`

        - `top_p` `number | null`

        - `temperature` `number | null`

        - `max_completions_tokens` `integer | null`

        - `reasoning_effort` `string | enum | null`

          Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

           Any of the following: 

          - `string`

          - `enum`

            `none` `minimal` `low` `medium` `high` `xhigh` `max`

      - `input` `OpenAI.EvalItem[]` required

        The input messages evaluated by the grader. Supports text, output text, input image, and input audio content blocks, and may include template strings.

      - `range` `OpenAI.numeric[]`

        The service requires two numbers for the score range. Defaults to `[0, 1]`.

      - `type` `enum` required

        The object type, which is always `multi`.

        `multi`

      - `name` `string` required

        The name of the grader.

      - `graders` `object` required

        - `[key: string]` `OpenAI.GraderStringCheck | OpenAI.GraderTextSimilarity | OpenAI.GraderPython | OpenAI.GraderScoreModel | OpenAI.GraderLabelModel`

          Any of the following: 

          - `type` `enum` required

            The object type, which is always `string_check`.

            `string_check`

          - `name` `string` required

            The name of the grader.

          - `input` `string` required

            The input text. This may include template strings.

          - `reference` `string` required

            The reference text. This may include template strings.

          - `operation` `enum` required

            The string check operation to perform. One of `eq`, `ne`, `like`, or `ilike`.

            `eq` `ne` `like` `ilike`

          - `type` `enum` required

            The type of grader.

            `text_similarity`

          - `name` `string` required

            The name of the grader.

          - `input` `string` required

            The text being graded.

          - `reference` `string` required

            The text being graded against.

          - `evaluation_metric` `enum` required

            The evaluation metric to use. One of `cosine`, `fuzzy_match`, `bleu`, `gleu`, `meteor`, `rouge_1`, `rouge_2`, `rouge_3`, `rouge_4`, `rouge_5`, or `rouge_l`.

            `cosine` `fuzzy_match` `bleu` `gleu` `meteor` `rouge_1` `rouge_2` `rouge_3` `rouge_4` `rouge_5` `rouge_l`

          - `type` `enum` required

            The object type, which is always `python`.

            `python`

          - `name` `string` required

            The name of the grader.

          - `source` `string` required

            The source code of the python script.

          - `image_tag` `string`

            The image tag to use for the python script.

          - `type` `enum` required

            The object type, which is always `score_model`.

            `score_model`

          - `name` `string` required

            The name of the grader.

          - `model` `string` required

            The model to use for the evaluation.

          - `sampling_params` `OpenAI.EvalGraderScoreModelSamplingParams`

            - `seed` `integer | null`

            - `top_p` `number | null`

            - `temperature` `number | null`

            - `max_completions_tokens` `integer | null`

            - `reasoning_effort` `string | enum | null`

              Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

               Any of the following: 

              - `string`

              - `enum`

                `none` `minimal` `low` `medium` `high` `xhigh` `max`

          - `input` `OpenAI.EvalItem[]` required

            The input messages evaluated by the grader. Supports text, output text, input image, and input audio content blocks, and may include template strings.

          - `range` `OpenAI.numeric[]`

            The service requires two numbers for the score range. Defaults to `[0, 1]`.

          - `type` `enum` required

            The object type, which is always `label_model`.

            `label_model`

          - `name` `string` required

            The name of the grader.

          - `model` `string` required

            The model to use for the evaluation. Must support structured outputs.

          - `input` `OpenAI.EvalItem[]` required

          - `labels` `string[]` required

            The labels to assign to each item in the evaluation.

          - `passing_labels` `string[]` required

            The labels that indicate a passing result. Must be a subset of labels.

      - `calculate_output` `string` required

        A formula to calculate the output based on grader results.

    - `hyperparameters` `OpenAI.FineTuneReinforcementHyperparameters`

      The hyperparameters used for the reinforcement fine-tuning job.

      - `batch_size` `enum | OpenAI.integer`

        Number of examples in each batch. A larger batch size means that model parameters are updated less frequently, but with lower variance.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

      - `learning_rate_multiplier` `enum | OpenAI.numeric`

        Scaling factor for the learning rate. A smaller learning rate may be useful to avoid overfitting.

         One of the following: 

        - `enum`

          `auto`

        - `number`

      - `n_epochs` `enum | OpenAI.integer`

        The number of epochs to train the model for. An epoch refers to one full cycle through the training dataset.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

      - `reasoning_effort` `enum`

        Level of reasoning effort.

        `default` `low` `medium` `high`

      - `compute_multiplier` `enum | OpenAI.numeric`

        Multiplier on amount of compute used for exploring search space during training.

         One of the following: 

        - `enum`

          `auto`

        - `number`

      - `eval_interval` `enum | OpenAI.integer`

        The number of training steps between evaluation runs.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

      - `eval_samples` `enum | OpenAI.integer`

        Number of evaluation samples to generate per training step.

         One of the following: 

        - `enum`

          `auto`

        - `integer`

- `metadata` `OpenAI.Metadata | null`

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string`

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/fine_tuning/jobs/ft-AF1WoRqd3aJAHsqc9NY7iL8F \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
fine_tuning_job = client.fine_tuning.jobs.retrieve(
    "ft-AF1WoRqd3aJAHsqc9NY7iL8F",
)
print(fine_tuning_job.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const fineTune = await openai.fineTuning.jobs.retrieve("ftjob-abc123");

  console.log(fineTune);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const fineTuningJob = await client.fineTuning.jobs.retrieve('ft-AF1WoRqd3aJAHsqc9NY7iL8F');

console.log(fineTuningJob.id);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    fineTuningJob, err := client.FineTuning.Jobs.Get(context.TODO(), "ft-AF1WoRqd3aJAHsqc9NY7iL8F")
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", fineTuningJob.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.finetuning.jobs.FineTuningJob;
import com.openai.models.finetuning.jobs.JobRetrieveParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        FineTuningJob fineTuningJob = client.fineTuning().jobs().retrieve("ft-AF1WoRqd3aJAHsqc9NY7iL8F");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

fine_tuning_job = openai.fine_tuning.jobs.retrieve("ft-AF1WoRqd3aJAHsqc9NY7iL8F")

puts(fine_tuning_job)
```

## Response

```json
{
  "object": "fine_tuning.job",
  "id": "ftjob-abc123",
  "model": "davinci-002",
  "created_at": 1692661014,
  "finished_at": 1692661190,
  "fine_tuned_model": "ft:davinci-002:my-org:custom_suffix:7q8mpxmy",
  "organization_id": "org-123",
  "result_files": [
      "file-abc123"
  ],
  "status": "succeeded",
  "validation_file": null,
  "training_file": "file-abc123",
  "hyperparameters": {
      "n_epochs": 4,
      "batch_size": 1,
      "learning_rate_multiplier": 1.0
  },
  "trained_tokens": 5768,
  "integrations": [],
  "seed": 0,
  "estimated_finish": 0,
  "method": {
    "type": "supervised",
    "supervised": {
      "hyperparameters": {
        "n_epochs": 4,
        "batch_size": 1,
        "learning_rate_multiplier": 1.0
      }
    }
  }
}
```