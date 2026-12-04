# Deploy fine-tuned models in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/fine-tuning/deploy-fine-tuned-models

Deploy your fine-tuned model in the Microsoft Foundry portal with Serverless or Managed Compute. Start with a fine-tuned model that's ready for deployment.

For deployment comparisons, model compatibility, and artifact requirements, see the [fine-tuning overview](overview.md#deployment-types) and its [supported models table](overview.md#supported-models).

## Prerequisites

- A fine-tuned model available in Foundry, with its model identifier and version.
- A [Foundry project](../how-to/create-projects.md) that supports the selected deployment option.
- The **Foundry Owner** role or a role with `Microsoft.CognitiveServices/accounts/deployments/write` on the target resource. Complete any additional provider setup listed in the example.
- Sufficient deployment quota or accelerator capacity in a supported region. Check [model availability](overview.md#supported-models).

## Deploy with Serverless

Deploy a compatible fine-tuned model with Serverless. Check the [fine-tuning overview](overview.md#supported-models) for the deployment types your model supports.

1. Open the [Foundry portal](https://ai.azure.com) and select your project.
2. Open the details view for your completed fine-tuning job, then select **Deploy**.
3. Choose **Serverless**.
4. Enter a name for your deployment.
5. Choose an available [deployment type](overview.md#deployment-options) based on your requirements, and configure capacity within your available quota.
6. Create the deployment, then monitor its progress on the **Models** page.

When deployment completes, open the Foundry playground and test your model.

## Deploy with Managed Compute adapters (preview)

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Deploy a compatible fine-tuned model with Managed Compute. For compatibility and deployment options, see the [fine-tuning overview](overview.md#deployment-options).

### Before you begin

- Have a fine-tuned adapter that matches the base model and version.
- Have a base deployment that uses a LoRA-enabled deployment template. If you need to create one, follow [Deploy open-source models with Managed Compute](../how-to/deploy-models-managed.md#deploy-the-model).
- Complete the [Managed Compute permissions and quota setup](../how-to/deploy-models-managed.md#prerequisites).

### Deploy in the portal

1. Open your project in the [Foundry portal](https://ai.azure.com).
2. Open the details view for your completed fine-tuning job, then select **Deploy**.
3. Choose **Managed Compute**.
4. Enter a name for your deployment.
5. Select the compatible base deployment.
6. Review the configuration and select **Deploy**.
7. Wait for deployment to complete.

When deployment completes, open the [Foundry playground](#use-your-deployed-fine-tuned-model) and test your model.

## Use your deployed fine-tuned model

Test the deployment in the Foundry playground with a prompt representative of your task.

1. Open the **Playground** in your Foundry project.
2. Select the fine-tuned deployment you created, not the base-model deployment.
3. Send a test prompt and confirm that the model returns a response.

For repeatable evaluation, see [Run evaluations from the Foundry portal](../how-to/evaluate-generative-ai-app.md) or [Cloud evaluation with the Microsoft Foundry SDK](../observability/how-to/cloud-evaluation.md). To compare candidates, see [View evaluation results](../how-to/evaluate-results.md).

## Clean up your deployment

Remove the serving deployment when you no longer need it.

1. Open the **Models** page in the Foundry portal to find your deployment.
2. Select the deployment you created.
3. Select **Delete** and confirm the deletion.

Delete only the serving resources you created for this example.