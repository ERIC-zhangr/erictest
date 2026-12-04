---
title: "使用 Terraform 预配代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform?hl=zh-cn
---

您可以使用 Terraform 以声明方式预配和管理 Agent Runtime 实例。使用 Terraform 部署代理时，您可以使用官方 Google Cloud Terraform 提供程序（[正式版提供程序](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine)或 [Beta 版提供程序](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)）管理 [`google_vertex_ai_reasoning_engine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)。

本页面上的说明对应于[使用 Agent Runtime 部署容器化智能体](https://codelabs.developers.google.com/codelabs/agent-runtime-deploy-containerized-agent?hl=zh-cn) Codelab 中介绍的示例容器化智能体实现。

## 前提条件

在使用 Terraform 部署代理之前，请确保您已完成以下设置：

1. [安装 Terraform](https://developer.hashicorp.com/terraform/downloads)（1.5.0 或更高版本），并查看 `google_vertex_ai_reasoning_engine` 资源的官方 HashiCorp Terraform Registry 文档（[正式版提供程序](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine)和[Beta 版提供程序](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)）。
2. [设置 Google Cloud 环境](../../build/runtime/setup.md)，并启用 Agent Platform API (`aiplatform.googleapis.com`)、Artifact Registry API (`artifactregistry.googleapis.com`) 和 Cloud Build API (`cloudbuild.googleapis.com`)。
3. 使用 Google Cloud 凭据对本地环境进行身份验证：

   ```bash
   gcloud auth application-default login
   ```
4. 为了将应用代码与基础设施管理分开，请将智能体工作区整理到专用的应用和 Terraform 目录中：

   ```text only
   weather-agent-byoc/
   ├── main.py                # Python ADK agent entrypoint
   ├── requirements.txt       # Python dependencies
   ├── Dockerfile             # Container build definition
   └── terraform/             # Terraform configuration directory
       ├── main.tf            # Agent Runtime resources and specifications
       ├── variables.tf       # Project, region, and container variables
       └── outputs.tf         # Resource name outputs
   ```

  - **应用文件**（`main.py`、`requirements.txt`、`Dockerfile`）：包含智能体逻辑、Web 框架封装容器（例如 FastAPI 或 ADK 应用）、Python 依赖项和容器构建说明。
  - **Terraform 目录** (`terraform/`)：包含用于预配资源的所有 Terraform 配置文件：

    - `variables.tf`：声明输入变量，例如 `project_id`、`location`、`repository_name` 和 `image_tag`。
    - `main.tf`：声明提供方设置、局部变量、IAM 角色绑定和 `google_vertex_ai_reasoning_engine` 资源规范。
    - `outputs.tf`：在部署后导出已预配的资源属性，例如 Agent Runtime ID 和完整资源名称。

5. 根据执行部署的人员授予适当的 IAM 角色：

  - 执行 `terraform apply` 和本地构建命令的人类开发者或 CI/CD 服务账号。

    #### 点击即可查看所需权限

    - **Agent Platform User** (`roles/aiplatform.user`) 或 **Agent Platform Administrator** (`roles/aiplatform.admin`)：授权部署者执行 Agent Runtime 控制平面 RPC 操作（`CreateReasoningEngine`、`UpdateReasoningEngine`、`DeleteReasoningEngine`）。
    - **Service Account User** (`roles/iam.serviceAccountUser`)：针对附加到智能体的自定义运行时服务账号 (`google_service_account.agent_runtime_sa`) 授予。授权部署者将该服务账号身份附加到预配的 `google_vertex_ai_reasoning_engine` 资源。
    - **Storage Object Admin** (`roles/storage.objectAdmin`) 或 **Storage Object Viewer** (`roles/storage.objectViewer`)：使用 Python 软件包暂存 (`package_spec`) 在 Cloud Storage 中上传或读取序列化智能体 pickle (`agent.pkl`) 和依赖项清单时，需要此角色。
    - **Artifact Registry Writer** (`roles/artifactregistry.writer`)：预构建自定义容器映像 (`docker push`) 并将其推送到 Artifact Registry 仓库时，需要此角色。
  - 系统管理的 AI Platform Reasoning Engine Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`)。

    #### 点击即可查看所需权限

    - **Artifact Registry Reader** (`roles/artifactregistry.reader`)：授予后台 Agent Runtime 平台基础设施权限，以便在 Pod 部署和容器冷启动期间向 Artifact Registry 进行身份验证并拉取自定义容器映像。

    此服务代理在项目中未配置[代理身份](agent-identity.md)或专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)的所有代理之间共享，因此项目中任何有权部署或更新代理的主账号都可以访问授予该服务代理的资源。仅向其授予所需的最低平台角色（例如 `roles/artifactregistry.reader`），并为 Secret Manager 密钥等敏感资源使用专用的自定义服务账号或隔离的代理身份。

    > **重要提示：**在 Terraform 中，您必须明确管理服务代理的 IAM 绑定，并确保 `google_vertex_ai_reasoning_engine` 资源包含对 IAM 绑定的 `depends_on` 引用。否则，由于竞态条件，Pod 预配可能会失败，并显示 `IMAGE_PULL_BACKOFF`。

## 准备部署

Terraform 支持以下 Agent Runtime 部署路径：

- [**从预构建的容器映像部署**](../../index.md#deploy-byoc-agent)：预构建容器映像并将其推送到 Artifact Registry (`{region}-docker.pkg.dev/...`)，然后使用 `container_spec` 进行部署。如果您需要完全控制容器构建流程、自定义基础映像或更低的部署延迟时间，请使用此方法。
- [**从源文件或 Dockerfile 部署**](../../index.md#deploy-dockerfile)：直接从本地源文件或 Dockerfile 部署智能体。Agent Runtime 会自动构建和预配容器映像，无需手动管理映像。
- [**使用 Python 软件包规范进行部署**](../../index.md#deploy-package-agent)：使用 Cloud Storage 中暂存的 (`package_spec`) 进行部署。Agent Runtime 会自动构建和预配容器映像，无需手动管理映像。

### 从预构建的容器映像进行部署

如果您预先构建容器映像并将其推送到 Artifact Registry（例如，为了添加自定义系统库、优化冷启动性能或强制执行组织映像构建控制），则可以使用 `container_spec` 进行部署。如需详细了解映像要求，请参阅[从容器映像部署](deploy-an-agent.md#from-container-image)。

容器映像必须存储在 Artifact Registry (`{LOCATION}-docker.pkg.dev/{PROJECT_ID}/{REPOSITORY}/{IMAGE}:{TAG}`) 中，监听端口 `8080`（或 `container_spec` 中指定的自定义端口），并符合[运行时协定](runtime-contract.md)。

1. 在本地构建容器映像，并将其推送到 Artifact Registry 代码库：

   ```bash
   # 1. Authenticate Docker with your Artifact Registry region
   gcloud auth configure-docker us-central1-docker.pkg.dev
   ```
2. 为 Terraform 部署配置预构建的容器映像。以下配置演示了如何通过在 `terraform/` 目录中创建 `variables.tf`、`main.tf` 和 `outputs.tf` 文件来部署托管在 Artifact Registry 中的预构建容器映像：

   #### 输入变量 (`terraform/variables.tf`)

   ```hcl
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "project_number" {
     type        = string
     description = "The Google Cloud Project Number"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }

   variable "repository_name" {
     type        = string
     default     = "agents-repo"
     description = "The Artifact Registry repository name"
   }

   variable "image_tag" {
     type        = string
     default     = "latest"
     description = "The tag of the container image to deploy"
   }
   ```

   #### 资源规范 (`terraform/main.tf`)

   ```hcl
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   locals {
     class_methods = [
       { "name" = "get_session", "api_mode" = "" },
       { "name" = "list_sessions", "api_mode" = "" },
       { "name" = "create_session", "api_mode" = "" },
       { "name" = "delete_session", "api_mode" = "" },
       { "name" = "async_get_session", "api_mode" = "async" },
       { "name" = "async_list_sessions", "api_mode" = "async" },
       { "name" = "async_create_session", "api_mode" = "async" },
       { "name" = "async_delete_session", "api_mode" = "async" },
       { "name" = "async_add_session_to_memory", "api_mode" = "async" },
       { "name" = "async_search_memory", "api_mode" = "async" },
       { "name" = "stream_query", "api_mode" = "stream" },
       { "name" = "async_stream_query", "api_mode" = "async_stream" },
       { "name" = "streaming_agent_run_with_events", "api_mode" = "async_stream" }
     ]
   }

   # Grant Artifact Registry Reader permission to the Agent Runtime Service Agent
   resource "google_project_iam_member" "re_service_agent_ar_reader" {
     project = var.project_id
     role    = "roles/artifactregistry.reader"
     member  = "serviceAccount:service-${var.project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com"
   }

   # Define the Agent Runtime resource with BYOC container configuration
   resource "google_vertex_ai_reasoning_engine" "byoc_weather_agent" {
     display_name = "byoc_weather_agent_tf"
     description  = "BYOC weather agent deployed using Terraform"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"

       container_spec {
         image_uri = "${var.location}-docker.pkg.dev/${var.project_id}/${var.repository_name}/weather-agent-image:${var.image_tag}"
       }

       class_methods = jsonencode(local.class_methods)
     }

     # Ensure service agent permission exists before provisioning to prevent IMAGE_PULL_BACKOFF
     depends_on = [google_project_iam_member.re_service_agent_ar_reader]
   }
   ```

   #### 资源输出 (`terraform/outputs.tf`)

   ```hcl
   output "reasoning_engine_id" {
     value       = google_vertex_ai_reasoning_engine.byoc_weather_agent.id
     description = "The ID of the deployed Agent Runtime instance"
   }

   output "reasoning_engine_resource_name" {
     value       = google_vertex_ai_reasoning_engine.byoc_weather_agent.name
     description = "The resource name of the deployed Agent Runtime instance"
   }
   ```

### 从 Dockerfile 或源代码库部署

从 Dockerfile 部署时，请在 `source_code_spec` 中指定源代码归档，并设置一个空的 `image_spec {}` 块，以指示 Agent Runtime 使用 Dockerfile 构建容器映像。通过 Dockerfile 构建的容器必须遵循[运行时协定](runtime-contract.md)。

如需详细了解部署的工作原理，请参阅[从 Dockerfile 部署](deploy-an-agent.md#from-dockerfile)或[从源文件部署](deploy-an-agent.md#from-source-files)。

1. 将应用代码 (`main.py`)、Python 依赖项清单 (`requirements.txt`) 和容器构建说明 (`Dockerfile`) 压缩为 gzipped tar 文件归档。
2. 从应用根目录运行以下命令（该示例使用根目录 `weather-agent-byoc/` 和 tar 文件归档 `weather_agent_source.tar.gz`）：

   ```bash
   cd weather-agent-byoc
   tar -czvf terraform/weather_agent_source.tar.gz main.py requirements.txt Dockerfile
   ```

   > **注意：**`main.py`、`requirements.txt` 和 `Dockerfile` 文件必须直接位于 tar 文件归档的根级别（而不是嵌套在父级目录（如 `weather-agent-byoc/main.py`）中）。当 Agent Runtime 预配构建容器时，Cloud Build API 会将 `weather_agent_source.tar.gz` 直接解压缩到构建工作区根目录，并预期 `Dockerfile` 在编译期间位于 `./Dockerfile`。
3. 在 `terraform/` 目录中创建 `variables.tf`、`main.tf` 和 `outputs.tf` 文件：

   ##### 输入变量 (`terraform/variables.tf`)

   ```hcl
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }
   ```

   #### 资源规范 (`terraform/main.tf`)

   ```hcl
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   resource "google_vertex_ai_reasoning_engine" "dockerfile_agent" {
     display_name = "dockerfile_weather_agent_tf"
     description  = "BYOC weather agent deployed using Dockerfile"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"

       source_code_spec {
         inline_source {
           source_archive = filebase64("weather_agent_source.tar.gz")
         }

         # Empty image_spec instructs the runtime to build using the Dockerfile
         image_spec {}
       }

       class_methods = jsonencode([
         { "name" = "get_session", "api_mode" = "" },
         { "name" = "list_sessions", "api_mode" = "" },
         { "name" = "create_session", "api_mode" = "" },
         { "name" = "delete_session", "api_mode" = "" },
         { "name" = "async_get_session", "api_mode" = "async" },
         { "name" = "async_list_sessions", "api_mode" = "async" },
         { "name" = "async_create_session", "api_mode" = "async" },
         { "name" = "async_delete_session", "api_mode" = "async" },
         { "name" = "async_add_session_to_memory", "api_mode" = "async" },
         { "name" = "async_search_memory", "api_mode" = "async" },
         { "name" = "stream_query", "api_mode" = "stream" },
         { "name" = "async_stream_query", "api_mode" = "async_stream" },
         { "name" = "streaming_agent_run_with_events", "api_mode" = "async_stream" }
       ])
     }
   }
   ```

   #### 资源输出 (`terraform/outputs.tf`)

   ```hcl
   output "dockerfile_agent_id" {
     value       = google_vertex_ai_reasoning_engine.dockerfile_agent.id
     description = "Resource ID of the deployed Dockerfile agent"
   }
   ```

### 使用 Python 软件包规范进行部署

如果您的代理是使用 Python SDK 对象或 pickled 应用（例如 ADK、LangChain 或自定义 Python 代理）构建的，则可以将序列化代理 (`.pkl`) 和依赖项配置 (`requirements.txt`) 暂存在 Cloud Storage 存储桶中，并使用 `package_spec` 引用它们。

如需详细了解部署的工作原理，请参阅[从 Python 对象部署](deploy-an-agent.md#python-object)。

1. 运行以下 Python 脚本，以序列化您的代理并在 Cloud Storage 中暂存部署工件：

   ```python
   import cloudpickle
   from google.adk.agents import Agent
   from google.cloud import storage
   from vertexai.agent_engines import AdkApp
   PROJECT_ID = "PROJECT_ID"
   BUCKET_NAME = "BUCKET_NAME"
   GCS_DIR = "agents/weather_agent"

   # 1. Define agent logic
   root_agent = Agent(
       model="gemini-3.1-flash-lite",
       name="weather_agent",
       description="Agent deployed using Terraform package_spec.",
   )
   local_app = AdkApp(agent=root_agent)

   # 2. Upload pickle to Cloud Storage
   storage_client = storage.Client(project=PROJECT_ID)
   bucket = storage_client.bucket(BUCKET_NAME)

   pkl_blob = bucket.blob(f"{GCS_DIR}/agent.pkl")
   with pkl_blob.open("wb") as f:
       cloudpickle.dump(local_app, f)

   # 3. Upload requirements.txt
   requirements_content = """google-cloud-aiplatform[agent_engines,adk]>=1.144
   cloudpickle==3.0.0
   """
   req_blob = bucket.blob(f"{GCS_DIR}/requirements.txt")
   req_blob.upload_from_string(requirements_content)

   print(f"Artifacts uploaded to gs://{BUCKET_NAME}/{GCS_DIR}/")
   ```
2. 在 `terraform/` 目录中创建 `variables.tf`、`main.tf` 和 `outputs.tf` 文件，并引用暂存的 Cloud Storage URI：

   ##### 输入变量 (`terraform/variables.tf`)

   ```hcl
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }

   variable "bucket_name" {
     type        = string
     description = "Cloud Storage bucket name containing agent artifacts"
   }
   ```

   ##### 资源规范 (`terraform/main.tf`)

   ```hcl
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   resource "google_vertex_ai_reasoning_engine" "package_agent" {
     display_name = "weather_agent_package_tf"
     description  = "Agent Runtime instance deployed using package_spec"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"
       package_spec {
         python_version        = "3.11"
         pickle_object_gcs_uri = "gs://${var.bucket_name}/agents/weather_agent/agent.pkl"
         requirements_gcs_uri  = "gs://${var.bucket_name}/agents/weather_agent/requirements.txt"
       }
     }
   }
   ```

   ##### 资源输出 (`terraform/outputs.tf`)

   ```hcl
   output "package_agent_id" {
     value       = google_vertex_ai_reasoning_engine.package_agent.id
     description = "Resource ID of the deployed package agent"
   }
   ```

## 配置环境变量和 Secret

在部署之前，您可以将自定义运行时服务账号附加到代理，并传递环境变量 (`env`) 或 Secret Manager 引用 (`secret_env`)。

> **注意：**请将特定 Secret 的 `roles/secretmanager.secretAccessor` 授予专用的[自定义服务账号](../../build/runtime/setup.md#custom-service-account)（例如下面的 `agent_runtime_sa`）或隔离的[代理身份](agent-identity.md)，而不是共享的默认 AI Platform Reasoning Engine Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`)。该服务代理在项目中所有未配置代理身份或自定义服务账号的代理之间共享，因此，任何有权在项目中部署或更新代理的主账号都可以访问授予该服务代理的 Secret（即使不使用 `secret_env`，也可以直接从代理代码调用 Secret Manager）。对于包含 `secret_env` 的单步 `terraform apply` 部署，请使用专用的自定义服务账号（如下面的 `agent_runtime_sa`）；由于 `AGENT_IDENTITY` 主账号是在创建代理时预配的，因此将 `AGENT_IDENTITY` 与 `secret_env` 搭配使用需要执行两步应用（创建不含 `secret_env` 的引擎，将 Secret 访问权限绑定到其预配的 `spec[0].effective_identity` [带有 `principal://` 前缀，例如 `"principal://${google_vertex_ai_reasoning_engine.ENGINE_NAME.spec[0].effective_identity}"`]，然后应用 `secret_env`），并限制引擎的 `aiplatform.reasoningEngines.update` 权限。

以下示例配置了环境变量（`LOCATION`、`MODEL`、`MODEL_REGION`），并通过 `terraform/main.tf` 文件将 API 密钥从 Secret Manager 安全地传递给运行时服务账号：

```hcl
# 1. Dedicated Runtime Service Account
resource "google_service_account" "agent_runtime_sa" {
  account_id   = "agent-runtime-sa"
  display_name = "Agent Runtime Identity"
  project      = var.project_id
}

# 2. Secret Manager Secret for Agent Credentials
resource "google_secret_manager_secret" "api_key_secret" {
  secret_id = "agent-api-key"
  project   = var.project_id

  replication {
    auto {}
  }
}

resource "google_secret_manager_secret_version" "api_key_version" {
  secret      = google_secret_manager_secret.api_key_secret.id
  secret_data = var.api_key_value
}

# Grant Secret Accessor role to Runtime Service Account
resource "google_secret_manager_secret_iam_member" "secret_accessor" {
  secret_id = google_secret_manager_secret.api_key_secret.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${google_service_account.agent_runtime_sa.email}"
}

# Grant Artifact Registry Reader permission to the Agent Runtime Service Agent
resource "google_project_iam_member" "re_service_agent_ar_reader" {
  project = var.project_id
  role    = "roles/artifactregistry.reader"
  member  = "serviceAccount:service-${var.project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com"
}

# 3. Agent Runtime Resource with Environment Variables and Secret References
resource "google_vertex_ai_reasoning_engine" "advanced_weather_agent" {
  display_name = "byoc_weather_agent_advanced_tf"
  description  = "BYOC weather agent with custom service account and secrets"
  project      = var.project_id
  location     = var.location

  spec {
    agent_framework = "google-adk"
    service_account = google_service_account.agent_runtime_sa.email

    container_spec {
      image_uri = "${var.location}-docker.pkg.dev/${var.project_id}/${var.repository_name}/weather-agent-image:${var.image_tag}"
    }

    deployment_spec {
      env {
        name  = "LOCATION"
        value = var.location
      }
      env {
        name  = "MODEL"
        value = "gemini-3.1-flash-lite"
      }
      env {
        name  = "MODEL_REGION"
        value = "global"
      }

      secret_env {
        name = "API_KEY"
        secret_ref {
          secret  = google_secret_manager_secret.api_key_secret.secret_id
          version = "latest"
        }
      }
    }

    class_methods = jsonencode([
      { "name" = "get_session", "api_mode" = "" },
      { "name" = "create_session", "api_mode" = "" },
      { "name" = "stream_query", "api_mode" = "stream" },
      { "name" = "async_stream_query", "api_mode" = "async_stream" }
    ])
  }

  depends_on = [
    google_secret_manager_secret_iam_member.secret_accessor,
    google_project_iam_member.re_service_agent_ar_reader
  ]
}
```

## 配置 Agent Gateway

如需通过 Agent Gateway 在 Agent Runtime 与外部 API 或客户端之间路由流量，请使用 `google-beta` 提供程序在 `deployment_spec` 中配置 `agent_gateway_config` 块。

> **注意：**声明 `agent_gateway_config` 时，您必须在 `spec` 中设置 `identity_type = "AGENT_IDENTITY"`。如果部署具有 `agent_gateway_config` 的代理，但未设置 `identity_type = "AGENT_IDENTITY"`，则会导致资源验证失败。

如需查看完整的部署示例以及智能体到任意位置（出站流量）和客户端到智能体（入站流量）路由的参数详情，请参阅[通过 Agent Gateway 路由运行时流量](agent-gateway-runtime-deploy.md#route-traffic)。

#### 多项目中央网关治理

在企业多项目架构中，您可以管理一个托管 Agent Gateway、Agent Registry 和 Model Armor 的中央治理项目，同时使用 Terraform 在整个组织的单独项目文件夹中部署 Runtime 工作负载：

- **中央 Agent Gateway 和授权政策**：在中央治理项目中预配 `google_network_services_agent_gateway`、`google_network_services_authz_extension` 和 `google_network_security_authz_policy`。请参阅[设置 Agent Gateway](../../govern/gateways/set-up-agent-gateway.md#config-agent-to-anywhere)。
- **跨项目服务代理访问权限**：使用 `google_project_iam_member` 将中央网关项目中的 `ar_agw_cross_project_sa` (`google_project_iam_custom_role`) 授予每个工作负载项目的运行时服务代理。请参阅[通过 Agent Gateway 路由运行时流量](agent-gateway-runtime-deploy.md#route-traffic)。
- **中央注册表和出站流量政策**：使用 `google_agent_registry_service` 在中央项目的注册表中注册跨项目智能体和工具，并使用 `google_iap_agent_registry_*` 资源授予 `roles/iap.egressor`。请参阅[创建 IAM 代理政策](../../govern/policies/configure-iam-policies.md)。
- **Model Armor 模板和下限设置**：使用 `google_model_armor_floorsetting` 和 `google_model_armor_template` 在整个组织或文件夹中强制执行安全阈值。请参阅[将授权委托给 Model Armor](../../govern/gateways/delegate-authorization.md#configure-authz-ma)。

如需在具有集中治理的隔离项目中部署端到端多租户智能体系统，请参阅[多租户智能体 AI 系统](https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system?hl=zh-cn#deployment)参考架构，并从 GitHub 部署 [`terraform-google-multi-tenant-agentic-ai` 模块](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)。

## 执行和生命周期

执行标准 Terraform 生命周期，以规划、部署、调用和销毁代理资源。

### 应用 Terraform 配置

通过应用 Terraform 配置来部署代理：

1. 切换到 Terraform 目录（例如 `cd weather-agent-byoc/terraform`）：

   ```bash
   cd weather-agent-byoc/terraform
   ```
2. 初始化工作目录：

   ```bash
   terraform init
   ```
3. 预览部署方案：

   ```bash
   terraform plan -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
   ```
4. 应用配置以预配代理：

   ```bash
   terraform apply -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
   ```

### 向已部署的智能体发出查询请求

在 Terraform 预配 `google_vertex_ai_reasoning_engine` 资源后，向 `:streamQuery?alt=sse` 端点发送 HTTP `POST` 请求，以使用服务器发送事件 (SSE) 实时流式传输响应事件：

> **注意：**如需了解其他查询方法，请参阅[使用 ADK 智能体](use-an-adk-agent.md#stream-responses)。

```bash
LOCATION="LOCATION"
PROJECT_ID="PROJECT_ID"
REASONING_ENGINE_ID="REASONING_ENGINE_ID"
```

- **OAuth 访问令牌**：`Authorization: Bearer $(gcloud auth print-access-token)` 使用您的本地 Google Cloud 凭据生成短期有效的 OAuth 2.0 访问令牌。
- **JSON `input` 信封**：请求正文需要包含 `input` 对象的 JSON 载荷。调用显式类方法（例如 `async_stream_query`）时，请同时添加 `"class_method"` 参数和 `"input"`。
- **响应载荷**：响应会以 `data: { ... }` 服务器发送事件 (SSE) 分块的形式持续传送。

### 销毁代理资源

如需清理资源并防止产生意外结算费用，请切换到 `terraform/` 目录（例如 `cd weather-agent-byoc/terraform`），然后运行 `terraform destroy`：

```bash
cd weather-agent-byoc/terraform
terraform destroy -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
```

## 后续步骤

- [通过 Agent Gateway 路由 Runtime 流量](agent-gateway-runtime-deploy.md)
- [多租户智能体 AI 系统架构蓝图](https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system?hl=zh-cn)
- [多租户智能体 AI Terraform 模块 (GitHub)](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)
- [HashiCorp Terraform Registry - `google_vertex_ai_reasoning_engine`（正式版）](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine)
- [HashiCorp Terraform Registry — `google_vertex_ai_reasoning_engine`（Beta 版）](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)
- [Google Cloud 生成式 AI - Agent Runtime Terraform 部署教程 (GitHub)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_agent_engine_terraform_deployment.ipynb)
- [智能体开发套件 (ADK) 代码配方 (GitHub)](https://github.com/google/adk-recipes)
- [Google 开发者论坛 - 使用 Terraform 以企业级方式部署 Agent Runtime](https://discuss.google.dev/t/deploy-your-agent-engine-with-terraform-the-enterprise-way/271921?hl=zh-cn)
