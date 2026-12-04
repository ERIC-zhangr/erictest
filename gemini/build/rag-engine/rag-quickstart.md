---
title: "RAG 快速入门"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

> 如需查看在 Gemini Enterprise Agent Platform 上使用 RAG 引擎的示例，请在以下某个环境中运行“Gemini Enterprise Agent Platform 中的 RAG 引擎简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Fintro_rag_engine.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Fintro_rag_engine.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb)

> **重要提示：**默认情况下，RAG 语料库使用 `RagManagedDb`。如需了解详情，请参阅[部署模式](deployment-modes.md)。

本页面介绍了如何使用 Vertex AI SDK 运行 Gemini Enterprise Agent Platform 任务中的 RAG Engine。

您也可以使用此笔记本 [RAG 引擎简介](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb)进行操作。

## 所需的角色

向您的用户账号授予角色。对以下每个 IAM 角色运行以下命令一次：
 `roles/aiplatform.user`

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `USER_IDENTIFIER`：您的用户账号的标识符。 例如 `myemail@example.com`。
- `ROLE`：您向用户账号授予的 IAM 角色。

## 准备 Google Cloud 控制台

如需使用 RAG Engine，请执行以下操作：

1. [安装 Agent Platform SDK for Python](../../machine-learning/start/install-sdk.md)。
2. 在 Google Cloud 控制台中运行以下命令以设置项目。

   `gcloud config set project {project}`
3. 运行此命令以授权您的登录。

   `gcloud auth application-default login`

## 运行 RAG 引擎

将以下示例代码复制并粘贴到 Google Cloud 控制台中，以便运行 RAG 引擎。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
import agentplatform

from agentplatform import types
from google import genai
from google.genai import types as genai_types

# Create a RAG Corpus, Import Files, and Generate a response

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# MODEL_ID = "gemini-3.8-flash"
# display_name = "test_corpus"
# gcs_path = "gs://my_bucket/my_files_dir/*"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

# Configure embedding model, for example "text-embedding-005".
embedding_model_config = types.RagEmbeddingModelConfig(
    vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
        endpoint="publishers/google/models/text-embedding-005"
    ),
)

# Create RagCorpus
rag_corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        rag_vector_db_config=types.RagVectorDbConfig(
            rag_embedding_model_config=embedding_model_config
        )
    )
)

# Import Files to the RagCorpus
client.rag.import_files(
    name=rag_corpus.name,
    import_config=types.ImportRagFilesConfig(
        gcs_source=genai_types.GcsSource(uris=[gcs_path]),
        rag_file_transformation_config=types.RagFileTransformationConfig(
            rag_file_chunking_config=types.RagFileChunkingConfig(
                chunk_size=512,
                chunk_overlap=100,
            )
        ),  # optional
        max_embedding_requests_per_min=1000,  # optional
    ),
)

# Direct context retrieval
rag_retrieval_config = genai_types.RagRetrievalConfig(
    top_k=3,  # Optional
    filter=genai_types.RagRetrievalConfigFilter(
        vector_distance_threshold=0.5
    ),  # Optional
)
response = client.rag.retrieve_contexts(
    vertex_rag_store=genai_types.VertexRagStore(
        rag_resources=[
            genai_types.VertexRagStoreRagResource(
                rag_corpus=rag_corpus.name,
            )
        ],
    ),
    query=types.RagQuery(
        text="What is RAG and why it is helpful?",
        rag_retrieval_config=rag_retrieval_config,
    ),
)
print(response)

# Enhance generation
# Create a RAG retrieval tool
rag_retrieval_tool = genai_types.Tool(
    retrieval=genai_types.Retrieval(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=rag_corpus.name,
                    # Optional: supply IDs from `rag.list_files()`.
                    # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                )
            ],
            rag_retrieval_config=rag_retrieval_config,
        ),
    )
)

# Call generate_content with the tool using the GenAI SDK

# Create a GenAI SDK client
genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

response = genai_client.models.generate_content(
    model=MODEL_ID,
    contents="What is RAG and why it is helpful?",
    config=genai_types.GenerateContentConfig(
        tools=[rag_retrieval_tool]
    )
)
print(response.text)
# Example response:
#   RAG stands for Retrieval-Augmented Generation.
#   It's a technique used in AI to enhance the quality of responses
# ...
```

### curl

1. 创建 RAG 语料库。

   ```bash session
     export LOCATION=LOCATION
     export PROJECT_ID=PROJECT_ID
     export CORPUS_DISPLAY_NAME=CORPUS_DISPLAY_NAME

     // CreateRagCorpus
     // Output: CreateRagCorpusOperationMetadata
     curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora \
     -d '{
           "display_name" : "'"CORPUS_DISPLAY_NAME"'"
       }'
   ```

   如需了解详情，请参阅[创建 RAG 语料库示例](../../reference/rest/v1/projects.locations.ragCorpora/create.md)。
2. 导入 RAG 文件。

   ```bash session
     // ImportRagFiles
     // Import a single Cloud Storage file or all files in a Cloud Storage bucket.
     // Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
     export RAG_CORPUS_ID=RAG_CORPUS_ID
     export GCS_URIS=GCS_URIS
     export CHUNK_SIZE=CHUNK_SIZE
     export CHUNK_OVERLAP=CHUNK_OVERLAP
     export EMBEDDING_MODEL_QPM_RATE=EMBEDDING_MODEL_QPM_RATE

     // Output: ImportRagFilesOperationMetadataNumber
     // Use ListRagFiles, or import_result_sink to get the correct rag_file_id.
     curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
     -d '{
       "import_rag_files_config": {
         "gcs_source": {
           "uris": "GCS_URIS"
         },
         "rag_file_chunking_config": {
           "chunk_size": CHUNK_SIZE,
           "chunk_overlap": CHUNK_OVERLAP
         },
         "max_embedding_requests_per_min": EMBEDDING_MODEL_QPM_RATE
       }
     }'
   ```

   如需了解详情，请参阅[导入 RAG 文件示例](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/import.md)。
3. 运行 RAG 检索查询。

   ```bash session
     export RAG_CORPUS_RESOURCE=RAG_CORPUS_RESOURCE
     export VECTOR_DISTANCE_THRESHOLD=VECTOR_DISTANCE_THRESHOLD
     export SIMILARITY_TOP_K=SIMILARITY_TOP_K

     {
     "vertex_rag_store": {
         "rag_resources": {
           "rag_corpus": "RAG_CORPUS_RESOURCE"
         },
         "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
       },
       "query": {
       "text": TEXT
       "similarity_top_k": SIMILARITY_TOP_K
       }
     }

     curl -X POST \
         -H "Authorization: Bearer $(gcloud auth print-access-token)" \
         -H "Content-Type: application/json; charset=utf-8" \
         -d @request.json \
         "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
   ```

   如需了解详情，请参阅 [RAG Engine API](../../reference/rest/v1/projects.locations/retrieveContexts.md)。
4. 生成内容。

   ```bash session
   {
   "contents": {
     "role": "USER",
     "parts": {
       "text": "INPUT_PROMPT"
     }
   },
   "tools": {
     "retrieval": {
     "disable_attribution": false,
     "vertex_rag_store": {
       "rag_resources": {
         "rag_corpus": "RAG_CORPUS_RESOURCE"
       },
       "similarity_top_k": "SIMILARITY_TOP_K",
       "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
     }
     }
   }
   }

   curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d @request.json \
       "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
   ```

   如需了解详情，请参阅 [RAG Engine API](../../reference/rest/v1/projects.locations/retrieveContexts.md)。

## 后续步骤

- 如需详细了解 RAG API，请参阅 [RAG Engine API](../../reference/rest/v1/projects.locations.ragCorpora.md)。
- 如需详细了解 RAG 的回答，请参阅 [RAG Engine 的检索和生成输出](../../reference/models/rag-output-explained.md)。
- 如需了解 RAG Engine，请参阅 [RAG Engine 概览](rag-overview.md)。
