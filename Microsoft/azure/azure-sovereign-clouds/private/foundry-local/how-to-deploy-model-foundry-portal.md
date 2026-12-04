# Deploy a model to Foundry Local on Azure Local from the Microsoft Foundry portal

来源：https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/how-to-deploy-model-foundry-portal

Deploy a model from the Microsoft Foundry model catalog to your own connected Azure Local infrastructure, and then manage the deployment from the Microsoft Foundry portal. This standard portal method uses automatically selected runtime parameters. By using Azure Local, you run inference on customer-owned, Azure Arc-enabled Kubernetes clusters instead of Microsoft-managed compute, while keeping the same portal experience for discovery and testing.

This article walks through the portal workflow for deploying an eligible Foundry Local collection model to a connected Azure Local cluster. It covers connected environments only.

For a programmatic ONNX CPU deployment, see the [`arcDeployments` REST API example](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#example-create-an-onnx-cpu-deployment). ONNX deployments don't use a custom deployment template. For a vLLM GPU deployment that requires specific runtime parameters, [deploy the model by using a custom deployment template](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/how-to-customize-deployment-template-foundry-portal) instead.

## Prerequisites

Before you begin, review [Microsoft Foundry model deployment for Foundry Local on Azure Local](concept-model-foundry-portal-deployment.md) for model eligibility, target-cluster context, deployment settings, ownership boundaries, and limitations.

- A connected Azure Local instance with at least one Azure Arc-enabled Kubernetes cluster that has Foundry Local on Azure Local extension version **2610 or later** installed and configured as a Microsoft Foundry model deployment target. The extension must expose a reachable public control-plane endpoint with valid public DNS and a publicly trusted TLS certificate, use the same Microsoft Entra tenant as the Microsoft Foundry account, and grant the Microsoft Foundry account managed identity its required roles. For configuration steps, see [Deploy Foundry Local as an Azure Arc extension](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/deploy-foundry-local-arc-extension). Review the [cluster and hardware requirements](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/concept-requirements#cluster-and-hardware-requirements) first.
- Confirmation that the extension-enabled cluster appears as an Azure Local deployment target in the Microsoft Foundry portal. If it doesn't appear, see [Microsoft Foundry can't reach the extension (ExtensionUnreachable)](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/troubleshoot#microsoft-foundry-cant-reach-the-extension-extensionunreachable).
- A Microsoft Foundry account and a Foundry project. To create one, see [Create a Foundry project](../../../foundry/how-to/create-projects.md).
- Permission to create model deployments in the Foundry project and to deploy to the target Azure Arc-enabled Kubernetes cluster.

## Find an eligible model

The **Foundry Local** collection in the Microsoft Foundry model catalog includes models for local deployment. Filter the catalog to show only models that support the Foundry Local on Azure Local deployment option.

1. Sign in to the Microsoft Foundry portal. Make sure the **New Foundry** toggle is on.
2. Select **Discover** in the upper-right navigation, and then select **Models** in the left pane.
3. Under **Collections**, select **Foundry Local**.

    ![Screenshot of the Microsoft Foundry portal Models catalog filtered by Foundry Local collection and deployment option, showing six model cards.](https://learn.microsoft.com/azure/azure-sovereign-clouds/articles/private/foundry-local/media/how-to-deploy-model-foundry-portal/foundry-portal-filtered-models.png)
4. Under **Deployment options**, select **Foundry local on Azure Local** to narrow the list to models that support Azure Local deployment.
5. Select a model card to open its details.

Not every model in the Foundry Local collection supports the Foundry Local on Azure Local deployment option. Use the **Foundry local on Azure Local** deployment-option filter to confirm eligibility. The separate **Foundry local on devices** filter shows models for local device deployment through the SDK, not portal deployment to Azure Local.

## Deploy the model to Azure Local

The selected model must support the **Foundry local on Azure Local** deployment option. Each target must be an Azure Arc-enabled Kubernetes cluster with the Foundry Local on Azure Local extension installed. From the model card, open the Azure Local deployment form and provide the cluster and model settings for your workload.

The portal submits the model's full versioned registry asset URI as `properties.model.assetId` through the `arcDeployments` ARM API. Microsoft Foundry infers the model format, name, version, runtime (ONNX or vLLM), and compute type (CPU or GPU) from that asset.

For an ONNX CPU example, select `Phi-3-mini-128k-instruct-generic-cpu`, version `3`, with asset ID `azureml://registries/azureml/models/Phi-3-mini-128k-instruct-generic-cpu/versions/3`. Microsoft Foundry resolves this asset to the `onnx-genai` runtime on CPU compute. Use a compatible AMD64 cluster with sufficient CPU and memory; no GPU allocation or vLLM settings are needed. Confirm that the model supports the **Foundry local on Azure Local** deployment option.

1. On the model card, select **Deploy** &gt; **Deploy to Azure Local**.

    ![Screenshot of Microsoft Foundry portal Deploy dropdown listing the Deploy to Azure Local option on a model details page.](https://learn.microsoft.com/azure/azure-sovereign-clouds/articles/private/foundry-local/media/how-to-deploy-model-foundry-portal/foundry-portal-deploy-to-azure-local.png)
2. In the **Deployment settings for Azure Local** pane, provide the following information.

    | Field | Value |
    | --- | --- |
    | **Deployment name** | Enter a name for the deployment, such as `phi-3-mini-onnx-cpu`. |
    | **Arc enabled K8s cluster** | Select one or more clusters to deploy on. Only clusters integrated with the Foundry Local extension appear. To view all clusters and their hardware configurations for the subscription, select the **Azure portal** link in the pane. |
    | **Model asset ID** | Specify the full versioned registry asset URI for the model to deploy, such as `azureml://registries/azureml/models/Phi-3-mini-128k-instruct-generic-cpu/versions/3`. |
    | **Replicas** | Enter the number of pods that run the model, such as `1`. Choose a count that fits the workload and available cluster capacity. |
    | **Pod resources** | Optional. Expand **Advanced options**, and then set **CPU requests**, **CPU limit**, **Memory requests**, and **Memory limit** for each pod. |
    | **Node selector** | Optional. Expand **Advanced options**, and then enter a **Node name** and **Value** to target nodes with that label. For the ONNX CPU example, use `kubernetes.io/arch` and `amd64`. |
    | **Guardrails** | Select a guardrails configuration, or continue with **Default**. |
3. Select **Deploy**.

The deployment appears under **Azure local deployments** with a **Deploying** status while the target cluster provisions the model.

## Check the deployment status

Track the deployment as it provisions on the target cluster.

1. Select **Build** in the upper-right navigation, then select **Deployments** in the left pane.
2. On the **Deployed models** tab, select **Azure local deployments**.
3. Find your deployment in the list.
4. Wait for the **Deployment status** to change from **Deploying** to **Succeeded**. A status of **Failed** indicates the deployment didn't complete on that cluster.

## Test the deployment in the playground

After the deployment reaches **Succeeded** status, test the model interactively from its details page.

1. In the Microsoft Foundry portal, select **Build** in the upper-right navigation, and then select **Deployments** in the left pane.
2. On the **Deployed models** tab, select **Azure local deployments**.
3. Select the deployment name to open its details page.
4. Select the **Playground** tab.
5. Enter a prompt and review the model's response.

## Delete a deployment

For normal ARM deletion and the `force=true` option when the extension is disconnected, see [Delete a deployment](https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/reference-foundry-arc-deployments#delete-a-deployment). Force deletion removes the Microsoft Foundry resource without deleting the cluster workload, which might require manual cleanup.