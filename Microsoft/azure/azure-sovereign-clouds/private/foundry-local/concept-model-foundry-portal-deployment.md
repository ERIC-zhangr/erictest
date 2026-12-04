# Microsoft Foundry model deployment for Foundry Local on Azure Local

来源：https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/concept-model-foundry-portal-deployment

Microsoft Foundry provides two ways to deploy eligible models to Foundry Local on Azure Local (preview). You can use the standard portal workflow or the `arcDeployments` REST API. With either method, the model runs on a connected Azure Arc-enabled Kubernetes cluster that you own and operate on Azure Local. For a broader overview of the platform and its requirements, see [What is Foundry Local on Azure Local?](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/overview)

After you prepare your Foundry Local on Azure Local environment, choose a Microsoft Foundry deployment method based on the runtime control that your workload requires.

This article explains when to use these deployment methods, how deployment works, what each method controls, and how responsibilities are divided.

## When to choose the Azure Local deployment from Microsoft Foundry

Use the Foundry Local on Azure Local deployment option when you want the Microsoft Foundry catalog and portal deployment experience, but need inference to run on connected Azure Local infrastructure that you own and operate. Microsoft Foundry offers other deployment options when you don't need customer-operated infrastructure.

| Deployment option | Where models run | Who owns the infrastructure | Best for |
| --- | --- | --- | --- |
| Serverless API | Microsoft-hosted endpoints | Microsoft | The broadest set of Foundry Models with the widest capabilities. |
| Managed compute (preview) | Microsoft-managed GPU capacity | Microsoft | Open-source and custom models on dedicated GPUs without operating infrastructure. |
| Foundry Local on Azure Local (preview) | Your connected Azure Local clusters | You (customer-owned) | Running eligible models on your own on-premises, connected infrastructure. |

All of these options are available from the Microsoft Foundry portal. They differ in model availability, where the model runs, and who operates the underlying infrastructure. For a full comparison, see [Deployment overview for Microsoft Foundry Models](../../../foundry/concepts/deployments-overview.md).

## Choose a Microsoft Foundry deployment method

These deployment methods create a Microsoft Foundry model deployment on a prepared Foundry Local cluster. Choose the method that provides the configuration control you need.

| Method | Interface | Runtime and compute | Configuration control | Best fit |
| --- | --- | --- | --- | --- |
| Microsoft Foundry portal | Portal deployment form | Supported combinations presented for the selected model and cluster | Microsoft Foundry automatically selects the runtime parameters. | Standard deployments, including ONNX models on CPU or GPU. |
| Standard REST deployment | `arcDeployments` REST API | Resolved from the selected model asset | Specify the model asset ID, replicas, pod resources, and optional node selector without a custom deployment template. | Programmatic deployments, including ONNX models on CPU or GPU. |
| Custom deployment template | `arcDeployments` REST API | vLLM on GPU compute | A versioned Azure Machine Learning deployment template supplies the vLLM environment variables. | Deployments that require specific throughput, context-length, or GPU-memory settings. |

For the portal method, see [Deploy a model from the Microsoft Foundry portal](how-to-deploy-model-foundry-portal.md). For a complete ONNX CPU REST request, see [Create an ONNX CPU deployment](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#example-create-an-onnx-cpu-deployment). Custom deployment templates apply only to vLLM GPU deployments; for explicit vLLM GPU settings, see [Deploy a model by using a custom deployment template](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/how-to-customize-deployment-template-foundry-portal).

## How Microsoft Foundry deploys models to Azure Local

The model must support the **Foundry local on Azure Local** deployment option. Each target must be a prepared Azure Arc-enabled Kubernetes cluster with the Foundry Local on Azure Local extension installed. A portal deployment then follows this high-level flow:

- You discover an eligible model in the Microsoft Foundry model catalog.
- You select **Foundry local on Azure Local** as the deployment option.
- From the model card, you select **Deploy** &gt; **Deploy to Azure Local**.
- You select Azure Arc-enabled Kubernetes cluster and configure the model deployment settings.
- Microsoft Foundry submits the deployment to the selected cluster. The Foundry Local extension and inference operator reconcile the model resources on the cluster.
- You track deployment status and, after deployment succeeds, test the model from Microsoft Foundry.

## The Foundry Local collection

In the Microsoft Foundry model catalog, the **Foundry Local** collection groups models that can run with Foundry Local. Select this collection under **Collections**, and then apply the **Foundry local on Azure Local** deployment-option filter to find models that support deployment to Azure Local clusters.

The **Foundry local on devices** filter identifies models for use with the Foundry Local SDK in on-device applications. Foundry Local on devices is a separate product experience. It isn't part of the Foundry Local on Azure Local model deployment workflow.

The **Foundry Local** collection and **Foundry local on Azure Local** deployment-option filter are Microsoft Foundry portal discovery surfaces. They're distinct from the catalog metadata synchronized to a Foundry Local cluster for Kubernetes-based deployments. For cluster-side catalog behavior and bring-your-own (BYO) models, see [Model catalog and sourcing in Foundry Local on Azure Local](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/concept-model-catalog).

## Deployment target and settings

The deployment target is an **Azure Arc-enabled Kubernetes cluster** running on your Azure Local infrastructure. You own the compute target and its capacity. A cluster appears as a deployment target in Microsoft Foundry only after you connect it to Azure Arc, install Foundry Local on Azure Local extension version **2610 or later**, and configure the extension for portal model deployment. The extension must expose a service-reachable external control-plane API endpoint, and the Microsoft Foundry account managed identity must have access to it. For configuration steps, see [Deploy Foundry Local as an Azure Arc extension](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/deploy-foundry-local-arc-extension). For readiness details, see [Cluster and hardware requirements](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/concept-requirements#cluster-and-hardware-requirements) and [Deploy Foundry Local as an Azure Arc extension](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/deploy-foundry-local-arc-extension).

Microsoft Foundry manages deployments through the `arcDeployments` ARM API. The model is specified by a full versioned registry asset URI in `properties.model.assetId`. Microsoft Foundry infers the model format, name, version, runtime (ONNX or vLLM), and compute type (CPU or GPU) from that asset and returns them as read-only metadata.

For the ONNX CPU example, use `azureml://registries/azureml/models/Phi-3-mini-128k-instruct-generic-cpu/versions/3`. This asset resolves to `onnx-genai` on `cpu` compute. Don't send `runtime`, `compute`, `deploymentTemplate`, or GPU limits in the create request for this model.

| Field | Description |
| --- | --- |
| **Deployment name** | Identifies the deployment in Microsoft Foundry and the corresponding workload deployed to the target cluster. |
| **Arc enabled K8s cluster** | Selects one customer-operated cluster that hosts the model. Only clusters with the Foundry Local extension appear. Cluster hardware and available capacity determine which model configurations can run successfully. |
| **Model asset ID** | The full versioned registry asset URI of the model to deploy (`properties.model.assetId`). |
| **Replicas** | Sets the number of Kubernetes pods that host the model. Choose the count based on cluster capacity, workload demand, and availability needs. For scaling guidance, see [Scaling with multiple nodes](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/concept-multi-node-deployment#scaling-with-multiple-nodes). |
| **Pod resources** | Optionally sets CPU and memory requests and limits for each model pod. Use these values to align scheduling and resource consumption with cluster capacity. For the ARM `resources` fields and GPU limits, see [Request fields](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#request-fields). |
| **Node selector** | Optionally constrains model pods to nodes with matching labels, such as AMD64 nodes for the ONNX CPU example or a specific GPU node type in a heterogeneous cluster. For the ARM `nodeSelector` field, see [Request fields](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#request-fields). |
| **Guardrails** | Selects the guardrails configuration available for the deployment. The default value uses the default configuration presented by Microsoft Foundry. |

## Deployment lifecycle for models

Before deployment, the target cluster must meet the Foundry Local on Azure Local requirements and have the extension installed. The model must also support the Foundry Local on Azure Local deployment option and a configuration compatible with the target cluster.

When you submit a deployment, Microsoft Foundry resolves its model configuration from `model.assetId` and sends the deployment to each target cluster. The cluster-side components reconcile the model resources and report deployment status back to Microsoft Foundry. Foundry Local on Azure Local deployments appear separately from other Microsoft Foundry deployment types and report a status such as *Deploying*, *Succeeded*, or *Failed*.

After deployment succeeds, you can open the deployed model to test it in the playground. For the complete workflow, see [Deploy a model to Foundry Local on Azure Local from the Microsoft Foundry portal](how-to-deploy-model-foundry-portal.md).

Normal deletion removes the Microsoft Foundry deployment and its cluster workload. If the extension is disconnected, the ARM API's optional `force=true` query parameter deletes the Microsoft Foundry resource without contacting the cluster. The workload might continue running and require manual cleanup. See [Delete a deployment](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#delete-a-deployment).

## Deploy by using a custom deployment template

For a vLLM GPU deployment, use the `arcDeployments` REST API to create the model deployment with a custom deployment template. The template is a versioned Azure Machine Learning registry asset that defines the vLLM environment variables. Microsoft Foundry resolves the template during deployment creation and passes its environment variables to the Foundry Local extension. Templates are a Microsoft Foundry input, not a Foundry Local extension setting or a control in the standard portal deployment form.

For the complete workflow, see [Deploy a model by using a custom deployment template](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/how-to-customize-deployment-template-foundry-portal). For the deployment API contract, see [Microsoft Foundry model deployment REST API reference](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments).

## Ownership and responsibility boundaries

Foundry Local on Azure Local splits responsibility between you and Microsoft differently than other Microsoft-hosted deployment options:

| Responsibility area | Microsoft and customer responsibilities |
| --- | --- |
| Model discovery and deployment experience | Microsoft Foundry provides catalog discovery, the portal deployment flow, deployment status, and post-deployment surfaces. |
| Infrastructure and capacity | You provision, operate, and maintain the Azure Local hardware, Azure Arc-enabled Kubernetes clusters, physical environment, and cluster capacity. |
| Foundry Local on Azure Local platform | You install, configure, update, and monitor the Foundry Local extension and its cluster-side components. |
| Deployment configuration | Microsoft Foundry presents the available settings. You select values that are compatible with the model, runtime, execution device, and capacity of your target cluster. |

This division is the main practical difference from Microsoft-hosted deployment options, where Microsoft operates the underlying compute and runtime. With Foundry Local on Azure Local, Microsoft Foundry initiates and surfaces the deployment while you continue to operate the infrastructure where the model runs.

## Limitations for Foundry Local on Azure Local

Foundry Local on Azure Local is in preview. Note the following before you deploy models for Foundry Local from the Microsoft Foundry portal:

- **Connected environments only.** The Foundry Local on Azure Local model deployment option in Microsoft Foundry covers connected Azure Local environments. Disconnected scenarios aren't in scope for portal deployment to Azure Local clusters.
- **Cluster prerequisites required.** Only clusters that are integrated with the Foundry Local extension can be selected as deployment targets. Preparing those clusters is a Foundry Local on Azure Local task.
- **Eligibility varies by model.** Not every model in the Foundry Local collection supports this deployment option or every cluster configuration. Confirm support on the model's detail page.