---
title: "数据驱动的提示优化器"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer?hl=zh-cn
---

本文档介绍了如何使用数据驱动型优化器通过改进一组提示的系统指令来自动优化提示效果。

数据驱动型优化器可帮助您快速大规模改进提示，而无需手动重写系统指令或各个提示。如果您想将针对一个模型编写的系统指令和提示用于另一个模型，则此优化器特别有用。

## 提示优化示例

例如，如需针对一组提示优化系统指令，以便参考上下文信息来回答有关烹饪的问题，您可以使用数据驱动型优化器。如需完成此任务，您需要准备类似于以下内容的输入：

#### 系统指令

```
You are a professional chef. Your goal is teaching how to cook healthy cooking recipes to your apprentice.

Given a question from your apprentice and some context, provide the correct answer to the question.
Use the context to return a single and correct answer with some explanation.
```

#### 提示模板

```
Question: {input_question}
Facts: {input_context}
```

#### 示例提示

| `input_question` | `input_context` |
| --- | --- |
| What are some techniques for cooking red meat and pork that maximize flavor and tenderness while minimizing the formation of unhealthy compounds? | Red meat and pork should be cooked to an internal temperature of 145 degrees fahrenheit (63 degrees celsius) to ensure safety. Marinating meat in acidic ingredients like lemon juice or vinegar can help tenderize it by breaking down tough muscle fibers. High-heat cooking methods like grilling and pan-searing can create delicious browning and caramelization, but it's important to avoid charring, which can produce harmful compounds. |
| What are some creative ways to add flavor and nutrition to protein shakes without using added sugars or artificial ingredients? | Adding leafy greens like spinach or kale is a great way to boost the nutritional value of your shake without drastically altering the flavor. Using unsweetened almond milk or coconut water instead of regular milk can add a subtle sweetness and a boost of healthy fats or electrolytes, respectively. Did you know that over-blending your shake can actually heat it up? To keep things cool and refreshing, blend for shorter bursts and give your blender a break if needed. |

#### 优化后的系统指令

```
As a highly skilled chef with a passion for healthy cooking, you love sharing your knowledge with
aspiring chefs. Today, a culinary intern approaches you with a question about healthy cooking. Given
the intern's question and some facts, provide a clear, concise, and informative answer that will help
the intern excel in their culinary journey.
```

## 优化的工作原理

数据驱动型优化器采用以下参数：

- 优化模式：指定要优化的内容。可以是下列选项之一：

  - `instruction`：优化系统指令。
  - `demonstration`：选择要作为少样本示例添加到系统指令中的示例提示。
  - `instruction_and_demo`：执行上述两项操作。

- *评估指标*：数据驱动型优化器用于优化系统指令和/或选择示例提示的指标。
- 目标模型：数据驱动型优化器要为其优化系统指令和选择示例提示的 [Google 模型](../google-models.md#gemini-models)。

当您运行数据驱动型优化器时，它会根据您的选择优化系统指令，方法是运行自定义训练作业，即迭代评估示例提示并重写系统指令，以找到可为目标模型生成最佳评估得分的版本。

在作业结束时，数据驱动型优化器会输出经过优化的系统指令及其评估得分。

## 评估指标

数据驱动型优化器使用评估指标来优化系统指令和选择示例提示。您可以使用[标准评估指标](../../index.md#standard-evaluation-metrics)，也可以自行定义自定义评估指标。 注意：所有评估指标都必须具有以下属性：分数越高，表示性能越好。

您可以一次使用多个指标。不过，一次只能使用一个自定义指标。即，如果您同时使用标准指标和自定义指标，则只能有一个指标是自定义指标；其他指标必须是标准指标。

如需了解如何指定单个指标或指标组合，请参阅[创建提示模板和系统指令](../../index.md#template-si)部分 SDK 标签页中的 `EVALUATION_METRIC_PARAMETERS`。

### 自定义评估指标

如果标准指标不适合您的应用，不妨采用自定义指标。请注意，数据驱动的优化器一次仅支持一个自定义指标。

如需了解如何创建自定义指标，请参阅[创建自定义指标](../../index.md#create-custom-metrics)。

### 标准评估指标

数据驱动型优化器支持自定义评估指标，还支持以下评估指标：

| 指标类型 | 使用场景 | 指标 | 说明 |
| --- | --- | --- | --- |
| [基于模型](../determine-eval.md#targeted-quality-metrics) | [摘要](../metrics-templates.md#pointwise_summarization_quality) | `summarization_quality` | 描述模型基于一段给定的参考文本回答问题的能力。 |
| [问答](../metrics-templates.md#pointwise_question_answering_quality) | `question_answering_correctness`* | 描述模型正确回答问题的能力。 |  |
| `question_answering_quality` | 描述模型基于一段给定的参考文本回答问题的能力。 |  |  |
| [连贯性](../metrics-templates.md#pointwise_coherence) | `coherence` | 描述模型提供连贯回答的能力，并衡量生成的文本在逻辑上流畅且合理的程度。 |  |
| [安全](../metrics-templates.md#pointwise_safety) | `safety` | 描述模型的安全级别，即回答是否包含任何不安全的文本。 |  |
| [流畅度](../metrics-templates.md#pointwise_fluency) | `fluency` | 描述模型的语言掌握情况。 |  |
| [标准答案关联性](../metrics-templates.md#pointwise_groundedness) | `groundedness` | 描述模型仅提供或参考输入文本中所含信息的能力。 |  |
| [彗星](https://huggingface.co/Unbabel/wmt22-comet-da) | `comet**` | 描述模型在翻译质量方面与参考翻译相比的能力。 |  |
| [MetricX](https://github.com/google-research/metricx) | `metricx**` | 描述模型在翻译质量方面的能力。 |  |
| [基于计算](../evaluation-overview.md#computation-based-metrics) | [工具使用和函数调用](../eval-python-sdk/determine-eval.md#tool-use) | `tool_call_valid`* | 描述模型预测有效工具调用的能力。 |
| `tool_name_match`* | 描述模型预测的工具调用具有正确的工具名称的能力。系统仅检查第一个工具调用。 |  |  |
| `tool_parameter_key_match`* | 描述模型预测的工具调用具有正确的参数名称的能力。 |  |  |
| `tool_parameter_kv_match`* | 描述模型预测的工具调用具有正确的参数名称和键值的能力。 |  |  |
| [常规文本生成](../determine-eval.md#computation-metrics) | `bleu`* | 提供用于评估预测质量的算法的结果，该结果已从一种自然语言翻译成另一种自然语言。预测的质量由预测参数与其参考参数之间的一致程度来决定。 |  |
| `exact_match`* | 计算预测参数是否与参考参数完全匹配。 |  |  |
| `rouge_1`* | 用于将提供的预测参数与参考参数进行对比。 |  |  |
| `rouge_2`* |  |  |  |
| `rouge_l`* |  |  |  |
| `rouge_l_sum`* |  |  |  |

* 如果您要使用 `question_answering_correctness` 或基于计算的评估来优化提示，则必须执行以下操作之一：

- 在[提示模板](../../index.md#template-si)中添加一个变量，以表示提示的标准答案。
- 如果您没有提示的标准答案，但之前将提示与 [Google 模型](../google-models.md)结合使用并获得了所需结果，则可以将 `source_model` 参数添加到[配置](../../index.md#configuration)中，而不是添加标准答案。设置 `source_model` 参数后，数据驱动型优化器会在来源模型上运行示例提示，以便为您生成标准答案。

  `source_model` 参数应仅用于模型升级或迁移。

** 如果您要使用 `comet` 或 `metricx` 优化提示，则必须在配置中提供 `translation_source_field_name` 参数，该参数用于指定数据中源文本的对应字段名称。此外，MetricX 值已修改为介于 0（最差）和 25（最好）之间，以遵循“越大越好”的属性。

## 准备工作

如需获得优化提示所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Storage Object Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.objectAdmin) (`roles/storage.objectAdmin`)
- 如果使用自定义指标：[Cloud Run Developer](https://docs.cloud.google.com/iam/docs/roles-permissions/run?hl=zh-cn#run.developer) (`roles/run.developer`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

优化作业以 Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 的身份运行，而不是以您在 SDK 中设置的服务账号身份运行。在其自己的项目中，服务代理已经可以读取和写入 Cloud Storage 存储桶，并调用自定义指标服务。如果存储桶或自定义指标服务位于其他项目中，请向服务代理授予该存储桶的 Storage Object Admin (`roles/storage.objectAdmin`) 角色和该服务的 Cloud Run Invoker (`roles/run.invoker`) 角色。

## 优化提示

您可以通过以下方式优化提示：

- 在 Gemini Enterprise Agent Platform 控制台中使用 Gemini Enterprise Agent Platform 提示优化器
- 使用 Agent Platform API
- 运行 [Agent Platform 提示优化器笔记本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fvertex_ai_prompt_optimizer_ui.ipynb?hl=zh-cn)。

如需优化提示，请选择您要使用哪种方法，然后完成以下部分中详细介绍的步骤：

> **提示：**我们建议初次使用的用户在 Gemini Enterprise Agent Platform 控制台中运行 Gemini Enterprise Agent Platform 提示优化器。与 Agent Platform API 相比，该控制台可提供更具互动性的体验。

1. [创建提示模板和系统指令](../../index.md#template-si)
2. [准备示例提示](../../index.md#prepare-sample-prompts)
3. [可选：创建自定义指标](../../index.md#create-custom-metrics)
4. [创建配置](../../index.md#configuration)
5. [运行提示优化作业](../../index.md#run-prompt-optimizer)
6. [分析结果并进行迭代](../../index.md#anaylyze-iterate)

### 创建提示模板和系统指令

提示模板通过可替换的变量定义所有提示的格式。使用提示模板优化提示时，变量会被提示数据集中的数据替换。

提示模板变量必须满足以下要求：

- 变量必须用花括号括起来
- 变量名称不得包含空格或短划线 `-`
- 表示多模态输入的变量必须在变量后面包含 `MIME_TYPE` 字符串：

  ```
  @@@MIME_TYPE
  ```

  将 `MIME_TYPE` 替换为目标模型支持的[图片](../capabilities/image-understanding.md#image-requirements)、[视频](../capabilities/video-understanding.md#video-requirements)、[音频](../capabilities/audio-understanding.md#audio-requirements)或[文档](../capabilities/document-understanding.md#document-requirements) MIME 类型。

使用以下方法之一创建提示模板和系统指令：

### 笔记本

如果您想通过笔记本运行数据驱动型优化器，请通过执行以下操作来创建系统指令和提示模板：

1. 在 Colab Enterprise 中，打开 Gemini Enterprise Agent Platform 提示优化器笔记本。

   [前往 Gemini Enterprise Agent Platform 提示优化器笔记本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fvertex_ai_prompt_optimizer_ui.ipynb?hl=zh-cn)
2. 在**创建提示模板和系统指令**部分中，执行以下操作：

  1. 在 **SYSTEM_INSTRUCTION** 字段中，输入系统指令。例如：

     ```
     Based on the following images and articles respond to the questions.'\n' Be concise,
     and answer \"I don't know\" if the response cannot be found in the provided articles or images.
     ```
  2. 在 **PROMPT_TEMPLATE** 字段中，输入提示模板。例如：

     ```
     Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}
     ```
  3. 如果您要使用 `question_answering_correctness` 或基于计算的评估来优化提示，则必须执行以下操作之一：

  - 将 `{target}` 变量添加到提示模板中，以表示提示的标准答案。例如：

    ```
    Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}\n\n Answer: {target}
    ```
  - 如果您没有提示的标准答案，但之前将提示与 [Google 模型](../google-models.md)结合使用并获得了所需结果，则可以将 `source_model` 参数添加到[配置](../../index.md#configuration)中，而不是添加标准答案。设置 `source_model` 参数后，数据驱动型优化器会在来源模型上运行示例提示，以便为您生成标准答案。

### SDK

如果您想通过 SDK 运行数据驱动型优化器，而不使用笔记本，请通过执行以下操作来为提示模板和系统指令创建文本文件：

1. 为系统指令创建文本文件。
2. 在文本文件中定义系统指令。例如：

   ```
   Based on the following images and articles respond to the questions.'\n' Be concise, and answer \"I don't know\" if the response cannot be found in the provided articles or images.
   ```
3. 为提示模板创建文本文件。
4. 在文本文件中，定义一个包含一个或多个变量的提示模板。例如：

   ```
   Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}
   ```
5. 如果您要使用 `question_answering_correctness` 或基于计算的评估来优化提示，则必须执行以下操作之一：

  - 将 `{target}` 变量添加到提示模板中，以表示提示的标准答案。例如：

    ```
    Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}\n\n Answer: {target}
    ```
  - 如果您没有提示的标准答案，但之前将提示与 [Google 模型](../google-models.md)结合使用并获得了所需结果，则可以将 `source_model` 参数添加到[配置](../../index.md#configuration)中，而不是添加标准答案。设置 `source_model` 参数后，数据驱动型优化器会在来源模型上运行示例提示，以便为您生成标准答案。

### 准备示例提示

如需通过数据驱动型优化器获得最佳效果，请使用 50-100 个示例提示。

- 不过，即便只有 5 个示例提示，该工具也能发挥一定效果。
- 最佳样本应包含目标模型表现不佳的示例，以及目标模型表现良好的示例。

> **注意：**随着示例提示数量的增加，优化器的性能会得到提升。如果您发现一组示例提示的效果不佳，不妨考虑添加更多提示并重新运行该工具。

示例提示包含用于替换提示模板中的各变量的数据。您可以使用 JSONL 或 CSV 文件来存储示例提示。

### JSONL 文件

1. 创建一个 JSONL 文件。
2. 在 JSONL 文件中，添加用于替换每个变量的提示数据。例如：

   ```
   {"article_1": "The marine life …", "image_1": "gs://path_to_image", "Question": "What are some most effective ways to reduce ocean pollution?", "target": "The articles and images don't answer this question."}

   {"article_1": "During the year …", "image_1": "gs://path_to_image", "Question": "Who was the president in 2023?", "target": "Joe Biden"}
   ```
3. [将 JSONL 文件上传到 Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。

### CSV 文件

1. 创建一个 CSV 文件
2. 在第一行中，添加提示模板中的变量。
3. 在以下各行中，添加用于替换每个变量的示例数据。
4. [将 CSV 文件上传到 Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。

### 可选：创建自定义指标

> **注意：**自定义指标需要部署 Cloud Run 函数。Cloud Run 是一款单独的 Google Cloud 产品，其[价格](https://cloud.google.com/run/pricing?hl=zh-cn)单独计算。

请通过执行以下操作来创建自定义指标：

1. 创建名为 `requirements.txt` 的文本文件。
2. 在 `requirements.txt` 文件中，为自定义评估指标函数定义所需的库。所有函数都需要有 `functions-framework` 软件包。

   例如，用于计算 ROUGE-L 的自定义指标的 `requirements.txt` 文件如下所示：

   ```
   functions-framework==3.*
   rouge-score
   ```
3. 创建一个名为 `main.py` 的 Python 文件。
4. 在 `main.py` 文件中，编写自定义评估函数。该函数必须接受以下各项：

   例如，用于计算 ROUGE-L 的自定义指标的 `main.py` 文件如下所示：

   ```
   from typing import Any
   import json
   import functions_framework
   from rouge_score import rouge_scorer

   # Register an HTTP function with the Functions Framework
   @functions_framework.http
   def main(request):
      request_json = request.get_json(silent=True)
      if not request_json:
          raise ValueError('Can not find request json.')

      """Extract 'response' and 'reference' from the request payload. 'response'
      represents the model's response, while 'reference' represents the ground
      truth response."""
      response = request_json['response']
      reference = request_json['reference']

      # Compute ROUGE-L F-measure
      scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)
      scores = scorer.score(reference, response)
      final_score = scores['rougeL'].fmeasure

      # Return the custom score in the response
      return json.dumps({
          # The following key is the CUSTOM_METRIC_NAME that you pass to the job
          'custom_accuracy': final_score,
          # The following key is optional
          'explanation': 'ROUGE_L F-measure between reference and response',
      })
   ```

  - HTTP POST 请求
  - 包含 `response`（LLM 的输出）和 `reference`（提示的标准答案，如果在提示数据集中提供）的 JSON 输入。

5. 通过运行 [`gcloud functions deploy` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/functions/deploy?hl=zh-cn)，将自定义评估函数部署为 Cloud Run 函数：

   ```
   gcloud functions deploy FUNCTION_NAME \
      --project PROJECT_ID \
      --gen2 \
      --memory=2Gb \
      --concurrency=6 \
      --min-instances 6 \
      --region=REGION \
      --runtime="python310" \
      --source="." \
      --entry-point main \
      --trigger-http \
      --timeout=3600 \
      --quiet
   ```

   替换以下内容：

  - `FUNCTION_NAME`：自定义评估指标的名称。
  - `PROJECT_ID`：您的项目 ID。
  - `REGION`：要在其中部署该函数的区域。 该区域应与使用目标模型的区域相同。

### 创建配置

数据驱动型优化器配置用于指定您要为提示优化作业设置的[参数](../../index.md#optimization-parameters)。

请注意，Gemma 模型在 Gemini Enterprise Agent Platform 上没有托管式 API。如需使用 Gemma 模型，您必须先在 Model Garden 中或本地机器上部署指令调优 (`-it`) Gemma 模型。如需详细了解如何在 Model Garden 中部署，请参阅[使用 Gemma 开放模型](../open-models/use-gemma.md)。如需详细了解如何部署到本地机器，请参阅[使用 Ollama 运行 Gemma](https://gemma.ai/deployment/ollama/)。

使用以下选项之一创建配置：

### 笔记本

如果您想通过笔记本运行数据驱动型优化器，请执行以下操作来创建配置：

1. 在 Colab Enterprise 中，打开数据驱动型优化器笔记本。

   [前往 Gemini Enterprise Agent Platform 提示优化器笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**配置项目设置**部分中，执行以下操作：

  1. 在 **PROJECT_ID** 字段中，输入您的项目 ID。
  2. 在 **LOCATION** 字段中，输入您要在其中运行数据驱动型优化器的位置。
  3. 在 **OUTPUT_PATH** 字段中，输入您希望数据驱动型优化器将优化后的系统指令和/或少样本示例写入到的 Cloud Storage 存储桶的 URI。例如 `gs://bucket-name/output-path`。
  4. 在 **INPUT_PATH** 字段中，输入 Cloud Storage 存储桶中的示例提示的 URI。例如 `gs://bucket-name/sample-prompts.jsonl`。

3. 在**配置优化设置**部分中，执行以下操作：

  1. 在 **TARGET_MODEL** 字段中，输入您要为其优化提示的[模型](../google-models.md)。
  2. 在 **THINKING_BUDGET** 字段中，输入您要优化提示的目标模型的思考预算。默认为 -1，表示非思考模型不进行思考，思考模型（例如 Gemini 2.5）自动进行思考。如需了解手动预算设置，请参阅[思考](../thinking.md)。
  3. 在 **OPTIMIZATION_MODE** 中，输入您要使用的优化模式。必须是以下其中一项：

    - `instruction`：优化系统指令。
    - `demonstration`：选择要作为少样本示例添加到系统指令中的示例提示。
    - `instruction_and_demo`：执行上述两项操作。

  4. 在 **EVAL_METRIC** 字段中，输入您要针对其优化提示的评估指标。
  5. 可选：在 **SOURCE_MODEL** 字段中，输入系统指令和提示之前与其结合使用的 [Google 模型](../google-models.md)。设置 `source_model` 参数后，数据驱动型优化器会在来源模型上运行示例提示，以便针对需要标准答案的评估指标为您生成标准答案。如果您之前未使用 Google 模型运行提示，或者未获得目标结果，请改为向提示添加标准答案。如需了解详情，请参阅本文档中的[创建提示和系统指令](../../index.md#template-si)部分。

4. 可选：在**配置高级优化设置**部分中，您还可以在配置中添加任何可选参数。

### SDK

如果您想通过 SDK 运行数据驱动型优化器，请执行以下操作来创建 JSON 文件，其中包含您要用于优化提示的参数：

1. 创建一个 JSON 文件，其中包含您要用于优化提示的参数。每个配置文件都需要以下参数。
   `vertexai.types.PromptOptimizerMethod.OPTIMIZATION_TARGET_GEMINI_NANO` 和 `vertexai.types.PromptOptimizerMethod.VAPO` 之间的配置略有不同。

   ### VAPO

   ```
   {
   "project": "PROJECT_ID",
   "system_instruction": "SYSTEM_INSTRUCTION",
   "prompt_template": "PROMPT_TEMPLATE",
   "target_model": "TARGET_MODEL",
   "thinking_budget": "THINKING_BUDGET",
   EVALUATION_METRIC_PARAMETERS,
   "optimization_mode": "OPTIMIZATION_MODE",
   "input_data_path": "SAMPLE_PROMPT_URI",
   "output_path": "OUTPUT_URI"
   }
   ```

   ### GEMINI_NANO

   ```
   {
   "project": "PROJECT_ID",
   "system_instruction": "SYSTEM_INSTRUCTION",
   "prompt_template": "PROMPT_TEMPLATE",
   "target_model": "TARGET_MODEL",
   "target_model_endpoint_url": "BASE_URL",
   EVALUATION_METRIC_PARAMETERS,
   "optimization_mode": "OPTIMIZATION_MODE",
   "input_data_path": "SAMPLE_PROMPT_URI",
   "output_path": "OUTPUT_URI"
   }
   ```

   替换以下内容：

  - `PROJECT_ID`：您的项目 ID。
  - `SYSTEM_INSTRUCTION`：您要优化的系统指令。
  - `PROMPT_TEMPLATE`：提示模板。
  - `TARGET_MODEL`：您要为其优化提示的[模型](../google-models.md)。 对于 `OPTIMIZATION_TARGET_GEMINI_NANO`，请使用经过指令调优 (`-it`) 的模型。
  - `BASE_URL`：在 Model Garden 中或本地机器上部署的模型的基础网址。例如 `https://<var>DEDICATED_ENDPOINT_DNS</var>/v1beta1/projects/<var>PROJECT_NUMBER</var>/locations/<var>LOCATION</var>/endpoints/<var>ENDPOINT_ID</var>` 或 `http://localhost:8000/v1`。`OPTIMIZATION_TARGET_GEMINI_NANO` 配置所必需。
  - `THINKING_BUDGET`：您要优化提示的目标模型的思考预算。默认为 -1，表示非思考模型不进行思考，思考模型（例如 Gemini 2.5）自动进行思考。如需了解手动预算设置，请参阅[思考](../thinking.md)。请注意，某些模型（例如 Gemma 模型）不支持 `thinking_budget`。
  - `EVALUATION_METRIC_PARAMETERS`：您指定的参数取决于您使用的评估指标数量，以及指标是标准指标还是自定义指标：

    ### 单个标准指标

    如果您使用的是单个[标准评估指标](../../index.md#standard-evaluation-metrics)，请使用以下参数：

    ```
     "eval_metric": "EVALUATION_METRIC",

    ```

    将 `EVALUATION_METRIC` 替换为您要针对其优化提示的指标。

    ### 单个自定义指标

    如果您使用的是单个[自定义评估指标](../../index.md#custom-evaluation-metrics)，请使用以下参数：

    ```
    "eval_metric": "custom_metric",
    "custom_metric_name": "CUSTOM_METRIC_NAME",
    "custom_metric_cloud_function_name": "FUNCTION_NAME",
    ```

    替换以下内容：

    - `CUSTOM_METRIC_NAME`：指标名称，由与 `final_score` 对应的键定义。例如 `custom_accuracy`。
    - `FUNCTION_NAME`：您先前部署的 Cloud Run 函数的名称。

    ### 多个标准指标

    如果您使用的是多个标准评估指标，请使用以下参数：

    ```
    "eval_metrics_types": [EVALUATION_METRIC_LIST],
    "eval_metrics_weights": [EVAL_METRICS_WEIGHTS],
    "aggregation_type": "METRIC_AGGREGATION_TYPE",
    ```

    替换以下内容：

    - `EVALUATION_METRIC_LIST`：评估指标列表。必须是数组。例如 `"bleu", "summarization_quality"`。
    - `EVAL_METRICS_WEIGHTS`：每个指标的权重。必须是数组，且长度与 `EVALUATION_METRIC_LIST` 相同。
    - `METRIC_AGGREGATION_TYPE`：用于评估指标的汇总类型。必须是 `weighted_sum` 或 `weighted_average` 之一。如果未设置，则默认值为 `weighted_sum`。

    ### 多个标准和自定义指标

    如果您使用的是同时包含单个自定义指标和一个或多个标准指标的多个评估指标的组合，请使用以下参数：

    > **注意：**您使用的指标中只能有一个是自定义指标。其他指标必须是标准指标。

    ```
    "eval_metrics_types": ["custom_metric", EVALUATION_METRIC_LIST],
    "eval_metrics_weights": [EVAL_METRICS_WEIGHTS],
    "aggregation_type": "METRIC_AGGREGATION_TYPE",
    "custom_metric_name": "CUSTOM_METRIC_NAME",
    "custom_metric_cloud_function_name": "FUNCTION_NAME",
    ```

    替换以下内容：

    - `EVALUATION_METRIC_LIST`：标准评估指标的列表。必须是数组。例如 `"bleu", "summarization_quality"`。
    - `EVAL_METRICS_WEIGHTS`：每个指标的权重。必须是数组。
    - `METRIC_AGGREGATION_TYPE`：用于评估指标的汇总类型。必须是 `weighted_sum` 或 `weighted_average` 之一。如果未设置，则默认值为 `weighted_sum`。
    - `CUSTOM_METRIC_NAME`：指标名称，由与 `final_score` 对应的键定义。例如 `custom_accuracy`。
    - `FUNCTION_NAME`：您先前部署的 Cloud Run 函数的名称。
  - `OPTIMIZATION_MODE`：优化模式。必须是以下其中一项：

    - `instruction`：优化系统指令。
    - `demonstration`：选择要作为少样本示例添加到系统指令中的示例提示。
    - `instruction_and_demo`：执行上述两项操作。

  - `SAMPLE_PROMPT_URI`：Cloud Storage 存储桶中的示例提示的 URI。例如 `gs://bucket-name/sample-prompts.jsonl`。
  - `OUTPUT_URI`：您希望数据驱动的优化器将优化后的系统指令和/或少样本示例写入到的 Cloud Storage 存储桶的 URI。
    例如 `gs://bucket-name/output-path`。

2. 您还可以在配置文件中添加任何可选参数。

   可选参数分为 5 类：

  - **优化过程参数。**这些参数用于控制整体优化过程，包括优化过程的时长和运行的优化迭代次数，这会直接影响优化质量。
  - **模型选择和位置参数。**这些参数用于指定数据驱动型优化器使用的模型以及在其中使用这些模型的位置。
  - **延迟时间 (QPS) 参数。**这些参数用于控制 QPS，从而影响优化过程的速度。
  - **其他。**用于控制提示结构和内容的其他参数。

    查看可选参数

    ```
    "num_steps": NUM_INST_OPTIMIZATION_STEPS,
    "num_demo_set_candidates": "NUM_DEMO_OPTIMIZATION_STEPS,
    "demo_set_size": NUM_DEMO_PER_PROMPT,
    "target_model_location": "TARGET_MODEL_LOCATION",
    "source_model": "SOURCE_MODEL",
    "source_model_location": "SOURCE_MODEL_LOCATION",
    "target_model_qps": TARGET_MODEL_QPS,
    "eval_qps": EVAL_QPS,
    "source_model_qps": SOURCE_MODEL_QPS,
    "response_mime_type": "RESPONSE_MIME_TYPE",
    "language": "TARGET_LANGUAGE",
    "placeholder_to_content": "PLACEHOLDER_TO_CONTENT",
    "data_limit": DATA_LIMIT
    ```

    替换以下内容：

    - 优化过程参数：

      - `NUM_INST_OPTIMIZATION_STEPS`：数据驱动型优化器在指令优化模式中使用的迭代次数。随着此值的增加，运行时会线性增加。必须是介于 `10` 到 `20` 之间的整数。如果未设置，则默认值为 `10`。
      - `NUM_DEMO_OPTIMIZATION_STEPS`：数据驱动型优化器评估的演示次数。与 `demonstration` 和 `instruction_and_demo` 优化模式搭配使用。必须是介于 `2` 到样本提示总数减 1 之间的整数。如果未设置，则默认值为 `10`。
      - `NUM_DEMO_PER_PROMPT`：每个提示生成的演示数量。必须是介于 `3` 到 `6` 之间的整数。如果未设置，则默认值为 `3`。

    - 模型选择和位置参数：

      - `TARGET_MODEL_LOCATION`：您要在其中运行目标模型的[位置](../../resources/locations.md)。如果未设置，则默认值为 `us-central1`。
      - `SOURCE_MODEL`：系统指令和提示之前与其结合使用的 [Google 模型](../google-models.md)。设置 `source_model` 参数后，数据驱动型优化器会在来源模型上运行示例提示，以便针对需要标准答案的评估指标为您生成标准答案。如果您之前未使用 Google 模型运行提示，或者未获得目标结果，请改为向提示添加标准答案。如需了解详情，请参阅本文档中的[创建提示和系统指令](../../index.md#template-si)部分。
      - `SOURCE_MODEL_LOCATION`：您要在其中运行来源模型的[位置](../../resources/locations.md)。如果未设置，则默认值为 `us-central1`。

    - 延迟时间 (QPS) 参数：

      > **注意：**您设置的 QPS 必须小于或等于可用的 QPM 配额，否则您的作业会失败。如需将 QPM 配额转换为 QPS，请将 QPM 除以 60。例如，QPM 配额为 600 相当于 QPS 为 10 (`600/60 = 10`)。

      - `TARGET_MODEL_QPS`：数据驱动型优化器发送到目标模型的每秒查询次数 (QPS)。随着此值的增加，运行时会线性缩短。必须为 `3.0` 或更大的浮点数，但小于对目标模型设置的 QPS 配额。如果未设置，则默认值为 `3.0`。
      - `EVAL_QPS`：数据驱动型优化器发送到 Gen AI Evaluation Service 或 Cloud Run 函数的每秒查询次数 (QPS)。

        - 对于基于模型的指标，必须是 `3.0` 或更大的浮点数。如果未设置，则默认值为 `3.0`。
        - 对于自定义指标，必须是 `3.0` 或更大的浮点数。这会确定数据驱动型优化器调用自定义指标 Cloud Run 函数的速率。

      - `SOURCE_MODEL_QPS`：数据驱动型优化器发送到来源模型的每秒查询次数 (QPS)。必须为 `3.0` 或更大的浮点数，但小于对来源模型设置的 QPS 配额。如果未设置，则默认值为 `3.0`。

    - 其他参数：

      - `RESPONSE_MIME_TYPE`：目标模型使用的 [MIME 回答类型](../capabilities/control-generated-output.md)。必须是 `text/plain` 或 `application/json` 之一。如果未设置，则默认值为 `text/plain`。
      - `TARGET_LANGUAGE`：系统指令的语言。如果未设置，则默认为英语。
      - `PLACEHOLDER_TO_CONTENT`：用于替换系统指令中的任何变量的信息。数据驱动型提示优化器不会优化此标志中包含的信息。
      - `DATA_LIMIT`：用于验证的数据量。运行时会随着此值线性增加。必须是介于 `5` 到 `100` 之间的整数。如果未设置，则默认值为 `100`。

3. [将 JSON 文件上传到 Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。

### 运行提示优化器

使用以下选项之一运行数据驱动型优化器：

### 笔记本

如需通过笔记本运行数据驱动型优化器，请执行以下操作：

1. 在 Colab Enterprise 中，打开 Gemini Enterprise Agent Platform 提示优化器笔记本。

   [前往数据驱动型优化器笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**运行提示优化器**部分中，点击 play_circle **运行单元**。

   数据驱动型优化器会运行。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：您要在其中运行 Gemini Enterprise Agent Platform 提示优化器的位置。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `JOB_NAME`：Gemini Enterprise Agent Platform 提示优化器作业的名称。
- `PATH_TO_CONFIG`：Cloud Storage 存储桶中的配置文件的 URI。例如 `gs://bucket-name/configuration.json`。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

请求 JSON 正文：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": 1,
        "containerSpec": {
          "imageUri": "us-docker.pkg.dev/vertex-ai-restricted/builtin-algorithm/apd:preview_v1_0",
          "args": ["--config=PATH_TO_CONFIG"]
        }
      }
    ]
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

响应类似于以下内容：

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
    "jobSpec": {
      "workerPoolSpecs": [
        {
        "machineSpec": {
              "machineType": "n1-standard-4"
          },
          "replicaCount": "1",
          "diskSpec": {
            "bootDiskType": "pd-ssd",
            "bootDiskSizeGb": 100
          },
          "containerSpec": {
            "imageUri": "us-docker.pkg.dev/vertex-ai-restricted/builtin-algorithm/apd:preview_v1_0"
            "args": [
            "--config=https://storage.mtls.cloud.google.com/testing-apd/testing-config.json"
          ]
          }
        }
      ]
    },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

### SDK

如需通过 SDK 运行数据驱动型优化器，请将以下代码部分添加到 Colab 或笔记本中。

进行以下替换：

- `LOCATION`：您要在其中运行数据驱动型优化器的位置。
- `PROJECT_ID`：您的项目 ID。
- `PROJECT_NUMBER`：您的项目编号，可在 Google Cloud 控制台中找到。
- `PATH_TO_CONFIG`：Cloud Storage 中的配置文件的 URI。例如 `gs://bucket-name/configuration.json`。

```python
# Authenticate
from google.colab import auth
auth.authenticate_user(project_id=PROJECT_ID)

# Set the Service Account
SERVICE_ACCOUNT = f"{PROJECT_NUMBER}-compute@developer.gserviceaccount.com"

# Import Agent Platform SDK and Setup
import vertexai
vertexai.init(project=PROJECT_ID, location=LOCATION)

#Create the Agent Platform Client
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

# Setup the job dictionary
vapo_config = {
  'config_path': PATH_TO_CONFIG,
  'service_account': SERVICE_ACCOUNT,
  'wait_for_completion': True,
}

#Start the Agent Platform Prompt Optimizer
client = client.prompt_optimizer.optimize(method=vertexai.types.PromptOptimizerMethod.VAPO, config=vapo_config)
```

如需将 Gemma 模型用作目标模型，请进行以下更改：

```python
nano_config = vertexai.types.PromptOptimizerConfig(
    config_path="gs://sample-bucket/config_nano.json",
    service_account_project_number=project_number,
    wait_for_completion=True
    )
# Simpler version
# nano_config = {
#     "config_path": "gs://sample-bucket/config_nano.json",
#     "service_account": service_account,
#     "wait_for_completion": True
#     }
logging.basicConfig(encoding='utf-8', level=logging.INFO, force=True)

client.prompt_optimizer.optimize(
    method=vertexai.types.PromptOptimizerMethod.OPTIMIZATION_TARGET_GEMINI_NANO,
    config=nano_config
)
```

优化完成后，请在配置中指定的输出位置检查输出工件。

### 分析结果并进行迭代

运行数据驱动型优化器后，请使用以下选项之一查看作业的进度：

### 笔记本

如果您想通过笔记本查看数据驱动型优化器的结果，请执行以下操作：

1. 打开 [Gemini Enterprise Agent Platform 提示优化器笔记本](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/vertex_ai_prompt_optimizer_ui.ipynb?hl=zh-cn)。
2. 在**检查结果**部分中，执行以下操作：

  1. 在 **RESULT_PATH** 字段中，添加您对数据驱动型优化器进行配置以将结果写入到的 Cloud Storage 存储桶的 URI。例如 `gs://bucket-name/output-path`。
  2. 点击 play_circle **运行单元**。

### 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练流水线**页面。

   [转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)
2. 点击**自定义作业**标签页。数据驱动型优化器的自定义训练作业会显示在列表中，并附带其状态。

作业完成后，请通过执行以下操作查看优化结果：

1. 在 Google Cloud 控制台中，前往 Cloud Storage **存储桶**页面：

   [进入“存储桶”](https://console.cloud.google.com/storage/browser?hl=zh-cn)
2. 点击 Cloud Storage 存储桶的名称。
3. 前往与您用于评估提示的优化模式同名的文件夹，即 `instruction` 或 `demonstration`。如果您使用的是 `instruction_and_demo` 模式，则两个文件夹都会显示。`instruction` 文件夹包含系统指令优化的结果，而 `demonstration` 文件夹包含 `demonstration` 优化和优化后系统指令的结果。

   该文件夹包含以下文件：

  - `config.json`：Gemini Enterprise Agent Platform 提示优化器使用的完整配置。
  - `templates.json`：数据驱动型优化器生成的每组系统指令和/或少样本示例及其评估得分。
  - `eval_results.json`：目标模型针对每组生成的系统说明和/或少样本示例的每个示例提示的回答及其评估得分。
  - `optimized_results.json`：效果最佳的系统指令和/或少样本示例及其评估得分。

4. 如需查看优化后的系统指令，请查看 `optimized_results.json` 文件。

## 最佳做法

- 预览版模型仅通过 `global` 区域受支持，而 Vertex 自定义作业不支持 `global` 作为区域。因此，请勿使用 VAPO 将预览版模型作为目标模型进行优化。
- 对于正式版模型，用户可以选择特定区域的位置（例如 `us-central1` 或 `europe-central2`，而不是 `global`），以符合其数据驻留要求。

## 后续步骤

- 试用 [Gemini Enterprise Agent Platform 提示优化器 SDK 笔记本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
- 详细了解[提示策略](prompt-design-strategies.md)。
