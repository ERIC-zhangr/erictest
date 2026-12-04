# Fine-tune a model with direct preference optimization in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/fine-tuning-direct-preference-optimization

Prepare preference data and create a direct preference optimization (DPO) job with Managed Training in Microsoft Foundry. For method comparisons and training concepts, see the [fine-tuning overview](../../fine-tuning/overview.md).

## Prerequisites

- A Foundry resource with a [DPO-supported model and training region](../../fine-tuning/overview.md#supported-models).
- The **Foundry User** role for training, or the **Foundry Owner** role if you also deploy the fine-tuned model.

::: zone pivot="programming-language-python"

- The client packages and credentials described in the Python procedure.

::: zone-end

::: zone pivot="rest-api"

- Your resource endpoint and credentials, and a Bash-compatible shell for the REST examples.

::: zone-end

::: zone pivot="azd"

- [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd) version 1.22.1 or later.

::: zone-end

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

## Prepare preference data

Start with the [Orca preference-pair sample dataset on GitHub](https://github.com/microsoft-foundry/fine-tuning/tree/main/Sample_Datasets/Direct_Preference_Optimization/orca_dpo_pairs), or prepare your own data.

Save separate `training.jsonl` and `validation.jsonl` files, with one example per line. Each example contains an input and exactly two outputs:

| Field | Content |
| --- | --- |
| `input` | A `messages` array with the prompt. Optional `tools` and `parallel_tool_calls` also belong here. |
| `preferred_output` | The preferred response, including at least one assistant message. |
| `non_preferred_output` | The rejected response to the same input, including at least one assistant message. |

Output messages use the `assistant` or `tool` role. Both responses must answer the same prompt, and the preference must match your intended task.

```jsonl
{"input": {"messages": [{"role": "system", "content": "You are a chatbot assistant. Given a user question with multiple choice answers, provide the correct answer."}, {"role": "user", "content": "Question: Janette conducts an investigation to see which foods make her feel more fatigued. She eats one of four different foods each day at the same time for four days and then records how she feels. She asks her friend Carmen to do the same investigation to see if she gets similar results. Which would make the investigation most difficult to replicate? Answer choices: A: measuring the amount of fatigue, B: making sure the same foods are eaten, C: recording observations in the same chart, D: making sure the foods are at the same temperature"}]}, "preferred_output": [{"role": "assistant", "content": "A: measuring the amount of fatigue"}], "non_preferred_output": [{"role": "assistant", "content": "D: making sure the foods are at the same temperature"}]}
```

Reference: [DPO dataset examples](https://github.com/microsoft-foundry/fine-tuning/tree/main/Demos/DPO_Intel_Orca).

Keep validation and final test examples out of the training set. Check [supported models](../../fine-tuning/overview.md#supported-models) before using a base model or an SFT-fine-tuned model for DPO.

## Configure hyperparameters

Start with your selected model's defaults. Compare validation results before changing the balance between learning your preferences and staying close to the starting model.

::: zone pivot="programming-language-studio"

Use the settings available in the job configuration. The available controls and accepted values depend on your selected model.

::: zone-end

::: zone pivot="programming-language-python,rest-api"

The v1 examples below omit optional hyperparameters. To override defaults, use supported settings under `method.dpo.hyperparameters` in the [v1 fine-tuning API](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/fine-tuning).

::: zone-end

::: zone pivot="azd"

Keep the default settings in your model's YAML configuration for your first job. Use the configuration sample for your selected model rather than copying settings from another model.

::: zone-end

::: zone pivot="programming-language-studio"

## Create a DPO job in the portal

Use your prepared datasets to create the job:

1. Open **Build** &gt; **Fine-tune** in the [Foundry portal](https://ai.azure.com), and select **Fine-tune**.
2. Select a supported model and **Direct Preference Optimization**.
3. Upload the training and validation datasets, and resolve any validation errors.
4. Select a supported [training type](../../fine-tuning/overview.md#training-types), and leave hyperparameters at their defaults for your first job.
5. Review the configuration and create the job. Retain its ID.

::: zone-end

::: zone pivot="programming-language-python"

## Create a DPO job with Python

Initialize the client with the Microsoft Foundry SDK for your project, or use the OpenAI SDK with a resource endpoint. Both clients use the same upload and job commands below.

# [Foundry SDK](#tab/foundry-sdk)
Install `azure-ai-projects`, `azure-identity`, and `openai`. Sign in with a credential supported by `DefaultAzureCredential`, and set `FOUNDRY_PROJECT_ENDPOINT` to your project endpoint:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()
```

Reference: [AIProjectClient](https://learn.microsoft.com/en-us/python/api/azure-ai-projects/azure.ai.projects.aiprojectclient) and [DefaultAzureCredential](https://learn.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential).

# [OpenAI SDK](#tab/oai-sdk)
Install `openai` and set `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY` for your resource:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/") + "/openai/v1/",
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)
```

Reference: [Azure OpenAI client configuration](../api-version-lifecycle.md#code-changes).

---

Set `FINE_TUNING_MODEL` to an identifier from [supported model IDs and versions](../../fine-tuning/overview.md#supported-models) that supports DPO with this API.

Set `FINE_TUNING_TRAINING_TYPE` to the API value for a supported [training type](../../fine-tuning/overview.md#training-types). For example, Global training uses `GlobalStandard`.

For DPO after SFT, use the supported fine-tuned model's identifier, not its deployment name.

Upload the files and submit the job with default hyperparameters:

```python
import os

with open("training.jsonl", "rb") as training:
    training_file = client.files.create(file=training, purpose="fine-tune")
with open("validation.jsonl", "rb") as validation:
    validation_file = client.files.create(
        file=validation, purpose="fine-tune"
    )
client.files.wait_for_processing(training_file.id)
client.files.wait_for_processing(validation_file.id)

job = client.fine_tuning.jobs.create(
    model=os.environ["FINE_TUNING_MODEL"],
    training_file=training_file.id,
    validation_file=validation_file.id,
    method={"type": "dpo"},
    extra_body={
        "trainingType": os.environ["FINE_TUNING_TRAINING_TYPE"],
    },
)
print(job.id, job.status)
```

Reference: [Fine-tuning API](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/fine-tuning).

Retain the returned job ID and continue to monitor the job.

::: zone-end

::: zone pivot="rest-api"

## Create a DPO job with REST

Set `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY` for your resource. Run these commands in a Bash-compatible shell.

Upload each dataset with `purpose=fine-tune`, and retain the distinct file IDs:

```bash
curl -X POST "$AZURE_OPENAI_ENDPOINT/openai/v1/files" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -F "purpose=fine-tune" -F "file=@training.jsonl"

curl -X POST "$AZURE_OPENAI_ENDPOINT/openai/v1/files" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -F "purpose=fine-tune" -F "file=@validation.jsonl"
```

Reference: [Files API](https://learn.microsoft.com/en-us/rest/api/azureopenai/files).

Replace `<SUPPORTED_MODEL_ID>` with an identifier from [supported model IDs and versions](../../fine-tuning/overview.md#supported-models) that supports DPO with this API. For DPO after SFT, use the supported fine-tuned model's identifier, not its deployment name.

Replace `<SUPPORTED_TRAINING_TYPE>` with the API value for a supported [training type](../../fine-tuning/overview.md#training-types). For example, Global training uses `GlobalStandard`.

Replace the file IDs and submit the job with default hyperparameters:

```bash
curl -X POST "$AZURE_OPENAI_ENDPOINT/openai/v1/fine_tuning/jobs" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  --data '{
    "model": "<SUPPORTED_MODEL_ID>",
    "training_file": "<TRAINING_FILE_ID>",
    "validation_file": "<VALIDATION_FILE_ID>",
    "trainingType": "<SUPPORTED_TRAINING_TYPE>",
    "method": {"type": "dpo"}
  }'
```

Reference: [v1 fine-tuning API](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/fine-tuning).

Retain the returned job ID and continue to monitor the job.

::: zone-end

::: zone pivot="azd"

## Use the Azure Developer CLI

Install [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd) version 1.22.1 or later, then install the fine-tuning extension and sign in:

```bash
azd ext install azure.ai.finetune
azd auth login
```

Reference: [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/).

Download the YAML configuration and its data or grader files for your method:

| Method | Configuration samples |
| --- | --- |
| SFT | [Supervised fine-tuning](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/cli/finetuning/supervised). |
| DPO | [Direct preference optimization](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/cli/finetuning/direct_preference_optimization). |
| RFT | [Reinforcement fine-tuning and graders](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/cli/finetuning/reinforcement). |

Review the model, method, data paths, and [training type](../../fine-tuning/overview.md#training-types). From the configuration directory, initialize the project, submit the job, and inspect its status:

```bash
azd ai finetuning init -e <project-endpoint>
azd ai finetuning jobs submit -f <path-to-job-yaml>
azd ai finetuning jobs show -i <job-id>
```

Use a project endpoint in the form `https://<account>.services.ai.azure.com/api/projects/<project>`. Replace `<job-id>` with the ID returned by submission.

Reference: [Fine-tuning CLI samples and commands](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/cli/finetuning/README.md).

### Pause, resume, or cancel

Run lifecycle commands only when your model, method, and job state support them. Pause and resume aren't available for every model or method.

```bash
azd ai finetuning jobs pause -i <job-id>
azd ai finetuning jobs resume -i <job-id>
azd ai finetuning jobs cancel -i <job-id>
```

Reference: [Fine-tuning CLI commands](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/cli/finetuning/README.md).

::: zone-end

## Review training results

Review the metrics reported for your DPO job using the monitoring workflow below. DPO learns from preference pairs; token-prediction accuracy isn't a measure of whether responses match your preferences.

Compare responses from candidate checkpoints on held-out preference examples. Use the same rubric as your dataset labels, and record how often each candidate meets your preferred behavior. This is a task evaluation, not a token-accuracy metric.

Don't choose a model based only on training loss. For evaluation risks, see [challenges and limitations](../../fine-tuning/overview.md#challenges-and-limitations).

## Monitor the job and select a checkpoint

Inspect training progress before choosing a model or checkpoint to deploy.

::: zone pivot="programming-language-studio"

In the portal, open the job details:

1. Check the **Status** and event logs. Jobs can queue before training starts; inspect error details if a job fails.
2. Open **Monitor** to compare training and validation metrics using the guidance above.
3. Open **Checkpoints** to inspect available model versions and their metrics. Compare candidates on held-out tasks before choosing one to deploy.

::: zone-end

::: zone pivot="programming-language-python"

### Inspect logs and checkpoints with Python

Use the Python `client` from your submission example. Replace `<JOB_ID>` with your job ID. Repeat the status check until the job finishes; don't resubmit a queued job.

Retrieve the status, event logs, available checkpoints, and result-file IDs:

```python
job = client.fine_tuning.jobs.retrieve("<JOB_ID>")
print("Status:", job.status)
print("Error:", job.error)
print("Model:", job.fine_tuned_model)
print("Result files:", job.result_files)

for event in client.fine_tuning.jobs.list_events(job.id).data:
    print(event.created_at, event.message)

checkpoints = client.fine_tuning.jobs.checkpoints.list(job.id)
print(checkpoints.model_dump_json(indent=2))
```

Reference: [Fine-tuning API](https://learn.microsoft.com/en-us/rest/api/azureopenai/fine-tuning).

After completion, if the job returns a CSV metrics file, replace `<RESULT_FILE_ID>` with its ID and download it:

```python
with open("results.csv", "wb") as result_file:
    result_file.write(client.files.content("<RESULT_FILE_ID>").read())
```

Reference: [Files API](https://learn.microsoft.com/en-us/rest/api/azureopenai/files).

::: zone-end

::: zone pivot="rest-api"

### Inspect logs and checkpoints with REST

Use the resource endpoint and key for REST. Replace `<JOB_ID>` with your job ID. Repeat the status check until the job finishes; don't resubmit a queued job.

Retrieve the job, event logs, and available checkpoints:

```bash
JOB_URL="$AZURE_OPENAI_ENDPOINT/openai/v1/fine_tuning/jobs/<JOB_ID>"
curl "$JOB_URL" -H "api-key: $AZURE_OPENAI_API_KEY"
curl "$JOB_URL/events" -H "api-key: $AZURE_OPENAI_API_KEY"
curl "$JOB_URL/checkpoints" -H "api-key: $AZURE_OPENAI_API_KEY"
```

Reference: [Fine-tuning API](https://learn.microsoft.com/en-us/rest/api/azureopenai/fine-tuning).

After completion, inspect `result_files` in the job response. If it includes a CSV metrics file, replace `<RESULT_FILE_ID>` with its ID and download it:

```bash
curl "$AZURE_OPENAI_ENDPOINT/openai/v1/files/<RESULT_FILE_ID>/content" \
  -H "api-key: $AZURE_OPENAI_API_KEY" --output results.csv
```

Reference: [Files API](https://learn.microsoft.com/en-us/rest/api/azureopenai/files).

::: zone-end

::: zone pivot="azd"

Use the Azure Developer CLI job workflow to inspect the job status.

::: zone-end

Checkpoints appear as training progresses; a queued job might have none. Inspect the returned checkpoint identifiers and metrics rather than assuming the latest version performs best.

When training succeeds, retain the trained model or your chosen checkpoint. Compare candidates on held-out tasks before selecting one for deployment.

## Deploy the model

Use the Foundry portal to deploy the model, regardless of how you submit the training job. Follow [Deploy fine-tuned models](../../fine-tuning/deploy-fine-tuned-models.md) for your model's supported serving option and inference procedure.

::: zone pivot="programming-language-studio"

After deployment, use [Run evaluations from the Foundry portal](../../how-to/evaluate-generative-ai-app.md) to compare candidates on held-out tasks.

::: zone-end

::: zone pivot="programming-language-python"

For SDK evaluation, see [Cloud evaluation with the Microsoft Foundry SDK](../../observability/how-to/cloud-evaluation.md).

::: zone-end

## Stop training and clean up

::: zone pivot="programming-language-studio"

Cancel an unneeded job from its portal view. Delete uploaded files separately through the portal when you no longer need them.

::: zone-end

::: zone pivot="programming-language-python"

Cancel an unneeded job with `client.fine_tuning.jobs.cancel("<JOB_ID>")`. Delete unused uploaded files separately with `client.files.delete("<FILE_ID>")`.

Reference: [Job cancellation](https://learn.microsoft.com/en-us/rest/api/azureopenai/fine-tuning/cancel) and [file deletion](https://learn.microsoft.com/en-us/rest/api/azureopenai/files/delete).

::: zone-end

::: zone pivot="rest-api"

Cancel an unneeded job with the [fine-tuning cancellation API](https://learn.microsoft.com/en-us/rest/api/azureopenai/fine-tuning/cancel). Delete unused uploaded files separately with the [Files API](https://learn.microsoft.com/en-us/rest/api/azureopenai/files/delete).

::: zone-end

::: zone pivot="azd"

Cancel an unneeded job with the CLI commands above. For available cleanup operations, see the [fine-tuning CLI reference](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/cli/finetuning/README.md).

::: zone-end

Delete unused deployments with the [deployment cleanup procedure](../../fine-tuning/deploy-fine-tuned-models.md#clean-up-your-deployment). Cancelling training doesn't delete deployments or stop their charges.

Retain any data and job records you need to reproduce the experiment.