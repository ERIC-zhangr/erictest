---
title: "在 Gemini Enterprise Agent Platform 上的 Ray 集群上运行 Spark"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/run-spark-on-ray?hl=zh-cn
---

> 如需查看开始使用 Agent Platform 上的 Spark on Ray 的示例，请在以下任一环境中运行“Agent Platform 上的 Spark on Ray”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/spark_on_ray_on_vertex_ai.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fspark_on_ray_on_vertex_ai.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fspark_on_ray_on_vertex_ai.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/spark_on_ray_on_vertex_ai.ipynb)

> **注意：**虽然 [Managed Service for Apache Spark](https://cloud.google.com/dataproc?hl=zh-cn) 是运行 Spark 的首选服务，但如果您需要统一 ETL 和机器学习堆栈，建议使用 RayDP。RayDP 在 Ray 集群上运行 Spark，从而实现从 Spark 数据处理到 Ray ML 的无缝高效过渡，而无需在不同环境之间保存和重新加载数据。

借助 [RayDP](https://github.com/oap-project/raydp) Python 库，您可以在 Ray 集群上运行 Spark。本文档介绍了如何在 Ray on Agent Platform（Gemini Enterprise Agent Platform 上的 Ray 集群）上安装、配置和运行 RayDP。

## 安装

Ray on Agent Platform 可让用户使用开源 [Ray 框架](https://docs.ray.io/en/latest/ray-overview/index.html)运行其应用。RayDP 提供了用于运行 Spark on Ray 的 API。可用于创建 Ray on Gemini Enterprise Agent Platform Ray 集群的预构建容器映像未预安装 RayDP。这意味着，您必须为 Gemini Enterprise Agent Platform 上的 Ray 集群创建[Gemini Enterprise Agent Platform 上的自定义 Ray 集群](create-cluster.md#custom-image)映像，才能在 Gemini Enterprise Agent Platform 上的 Ray 集群上运行 RayDP 应用。下一部分介绍了如何构建 RayDP 自定义映像。

### 构建 Ray on Gemini Enterprise Agent Platform 自定义容器映像

使用此 Dockerfile 为安装了 RayDP 的 Ray on Gemini Enterprise Agent Platform 创建自定义容器映像。

```bash
FROM us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest

RUN apt-get update -y \
    && pip install --no-cache-dir raydp pyarrow==14.0
```

您可以使用最新的 Ray on Gemini Enterprise Agent Platform 集群预构建映像来创建 RayDP 自定义映像。您还可以安装您预计会在应用中使用的其他 Python 软件包。`pyarrow==14.0` 是由于 Ray 2.9.3 的依赖项限制。

### 构建并推送自定义容器映像

在构建自定义映像之前，请先在 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn) 中创建 Docker 代码库（请参阅[使用容器映像](https://docs.cloud.google.com/artifact-registry/docs/docker?hl=zh-cn)，了解如何创建和配置 Docker 代码库）。创建 Docker 代码库后，使用 Dockerfile 构建并推送自定义容器映像。

```bash
docker build . -t [LOCATION]-docker.pkg.dev/[PROJECT_ID]/[DOCKER_REPOSITORY]/[IMAGE_NAME]
docker push [LOCATION]-docker.pkg.dev/[PROJECT_ID]/[DOCKER_REPOSITORY]/[IMAGE_NAME]
```

其中：

- `LOCATION`：您在 Artifact Registry 中创建的 Cloud Storage 位置（例如 us-central1）。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `DOCKER_REPOSITORY`：您创建的 Docker 代码库的名称。
- `IMAGE_NAME`：自定义容器映像的名称。

### 在 Gemini Enterprise Agent Platform 上创建 Ray 集群

使用上一步中构建的自定义容器映像创建 Ray on Gemini Enterprise Agent Platform 集群。您可以使用 Agent Platform SDK for Python 在 Gemini Enterprise Agent Platform 上创建 Ray 集群。

如果您尚未安装所需的 Python 库，请安装。

```bash
pip install --quiet google-cloud-aiplatform \
             ray[all]==2.9.3 \
             google-cloud-aiplatform[ray]
```

配置头节点和工作器节点，并使用 Agent Platform SDK for Python 创建该集群。例如：

```bash
import logging
import ray
from google.cloud import aiplatform
from google.cloud.aiplatform import vertex_ray
from vertex_ray import Resources

head_node_type = Resources(
    machine_type="n1-standard-16",
    node_count=1,
    custom_image=[CUSTOM_CONTAINER_IMAGE_URI],
)

worker_node_types = [Resources(
    machine_type="n1-standard-8",
    node_count=2,
    custom_image=[CUSTOM_CONTAINER_IMAGE_URI],
)]

ray_cluster_resource_name = vertex_ray.create_ray_cluster(
    head_node_type=head_node_type,
    worker_node_types=worker_node_types,
    cluster_name=[CLUSTER_NAME],
)
```

其中：

- `CUSTOM_CONTAINER_IMAGE_URI`：推送到 Artifact Registry 的自定义容器映像的 URI。
- `CLUSTER_NAME`：Gemini Enterprise Agent Platform 上的 Ray 集群的名称。

## Gemini Enterprise Agent Platform 上的 Spark on Ray 集群

在运行 Spark 应用之前，请使用 RayDP API 创建 Spark 会话。您可以使用 Ray 客户端以交互方式执行此操作，也可以使用 Ray Job API。建议使用 Ray Job API，尤其是对于生产应用和长时间运行的应用。RayDP API 提供用于配置 Spark 会话的参数，并支持 [Spark 配置](https://spark.apache.org/docs/latest/configuration.html)。如需详细了解用于创建 Spark 会话的 RayDP API，请参阅 [Spark 主 Actor 节点亲和性](https://github.com/oap-project/raydp/blob/master/doc/spark_on_ray.md)。

### 使用 Ray 客户端的 RayDP

您可以使用 Ray [Task](https://docs.ray.io/en/latest/ray-core/tasks.html#ray-remote-functions) 或 [Actor](https://docs.ray.io/en/latest/ray-core/actors.html) 在 Ray 集群上的 Gemini Enterprise Agent Platform 上创建 Spark 集群和会话。Ray Task 或 Actor 是使用 [Ray 客户端](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html)在 Ray 集群 on Gemini Enterprise Agent Platform 上创建 Spark 会话所必需的。以下代码展示了如何使用 Ray Actor 通过 RayDP 在 Gemini Enterprise Agent Platform 上的 Ray 集群上创建 Spark 会话、运行 Spark 应用以及停止 Spark 集群。

如需以交互方式连接到 Gemini Enterprise Agent Platform 上的 Ray 集群，请参阅[通过 Ray 客户端连接到 Ray 集群](develop-application.md#sdk)

```bash
@ray.remote
class SparkExecutor:
  import pyspark

  spark: pyspark.sql.SparkSession = None

  def __init__(self):

    import ray
    import raydp

    self.spark = raydp.init_spark(
      app_name="RAYDP ACTOR EXAMPLE",
      num_executors=1,
      executor_cores=1,
      executor_memory="500M",
    )

  def get_data(self):
    df = self.spark.createDataFrame(
        [
            ("sue", 32),
            ("li", 3),
            ("bob", 75),
            ("heo", 13),
        ],
        ["first_name", "age"],
    )
    return df.toJSON().collect()

  def stop_spark(self):
    import raydp
    raydp.stop_spark()

s = SparkExecutor.remote()
data = ray.get(s.get_data.remote())
print(data)
ray.get(s.stop_spark.remote())
```

### 使用 Ray Job API 的 RayDP

Ray 客户端可用于需要与 Ray 集群进行交互式连接的小型实验。在 Ray 集群上运行长时间运行的作业和生产作业时，建议使用 [Ray Job API](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html#ray-jobs-api)。这也适用于在 Gemini Enterprise Agent Platform 上的 Ray 集群上运行 Spark 应用。

创建一个包含 Spark 应用代码的 Python 脚本。例如：

```bash
import pyspark
import raydp

def get_data(spark: pyspark.sql.SparkSession):
    df = spark.createDataFrame(
        [
            ("sue", 32),
            ("li", 3),
            ("bob", 75),
            ("heo", 13),
        ],
        ["first_name", "age"],
    )
    return df.toJSON().collect()

def stop_spark():
    raydp.stop_spark()

if __name__ == '__main__':
    spark = raydp.init_spark(
      app_name="RAYDP JOB EXAMPLE",
        num_executors=1,
        executor_cores=1,
        executor_memory="500M",
    )
    print(get_data(spark))
    stop_spark()
```

提交作业以使用 Ray Job API 运行该 Python 脚本。例如：

```bash
from ray.job_submission import JobSubmissionClient

client = JobSubmissionClient(RAY_ADDRESS)

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python [SCRIPT_NAME].py",
  # Path to the local directory that contains the python script file.
  runtime_env={
    "working_dir": ".",
  }
)
```

其中：

- `SCRIPT_NAME`：您创建的脚本的文件名。

## 从 Spark 应用读取 Cloud Storage 文件

常见做法是将数据文件存储在 Cloud Storage 存储桶中。您可以通过多种方式从 Gemini Enterprise Agent Platform 上的 Ray 集群上运行的 Spark 应用读取这些文件。本部分介绍了从 Gemini Enterprise Agent Platform 上的 Ray 集群上运行的 Spark 应用读取 Cloud Storage 文件的两种方法。

### 使用 Cloud Storage 连接器

您可以使用适用于 Hadoop 的 Google Cloud 连接器从 Spark 应用读取 Cloud Storage 存储桶中的文件。使用 RayDP 创建 Spark 会话后，您可以使用一些配置参数来读取文件。以下代码展示了如何从 Gemini Enterprise Agent Platform 上的 Ray 集群中的 Spark 应用读取 Cloud Storage 存储桶中存储的 CSV 文件。

```bash
import raydp

spark = raydp.init_spark(
  app_name="RayDP Cloud Storage Example 1",
  configs={
      "spark.jars": "https://storage.googleapis.com/hadoop-lib/gcs/gcs-connector-hadoop3-2.2.22.jar",
      "spark.hadoop.fs.AbstractFileSystem.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFS",
      "spark.hadoop.fs.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFileSystem",
  },
  num_executors=2,
  executor_cores=4,
  executor_memory="500M",
)

spark_df = spark.read.csv([GCS_FILE_URI], header = True, inferSchema = True)
```

其中：

- `GCS_FILE_URI`：存储在 Cloud Storage 存储桶中的文件的 URI。例如：gs://my-bucket/my-file.csv。

### 使用 Ray 数据

Google Cloud 连接器提供了一种从 Google Cloud存储桶读取文件的方法，这种方法对于大多数应用场景已经足够。如果您需要使用 Ray 的分布式处理来读取数据，或者在使用 Google Cloud 连接器读取Google Cloud 文件时遇到问题，则可能需要使用 Ray Data 从 Google Cloud 存储桶中读取文件。当使用 `spark.jars.packages` 或 `spark.jars` 将一些其他应用依赖项添加到 Spark Java 类路径时，可能会因 Java 依赖项冲突而发生这种情况。

```bash
import raydp
import ray

spark = raydp.init_spark(
  app_name="RayDP Cloud Storage Example 2",
  configs={
      "spark.jars.packages": "com.microsoft.azure:synapseml_2.12:0.11.4-spark3.3",
      "spark.jars.repositories": "https://mmlspark.azureedge.net/maven",
      "spark.jars": "https://storage.googleapis.com/hadoop-lib/gcs/gcs-connector-hadoop3-2.2.22.jar",
      "spark.hadoop.fs.AbstractFileSystem.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFS",
      "spark.hadoop.fs.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFileSystem",
  },
  num_executors=2,
  executor_cores=4,
  executor_memory="500M",
)

# This doesn't work even though the Cloud Storage connector Jar and other parameters have
been added to the Spark configuration.
#spark.read.csv([GCS_FILE_URI], header = True, inferSchema = True)

ray_dataset = ray.data.read_csv(GCS_FILE_URI)
spark_df = ray_dataset.to_spark(spark)
```

## Gemini Enterprise Agent Platform 上的 Ray 集群上的 Pyspark Pandas UDF

在 Gemini Enterprise Agent Platform 上的 Ray 集群上运行的 Spark 应用中使用 [Pyspark Pandas UDF](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.pandas_udf.html) 时，有时可能需要额外的代码。如果 Pandas UDF 使用的 Python 库在 Gemini Enterprise Agent Platform 上的 Ray 集群上不可用，额外的代码通常是必需的。您可以将运行时环境与 Ray Job API 结合使用的应用的 [Python 依赖项](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/sdk.html#dependency-management)打包。将 Ray 作业提交到集群后，Ray 会将这些依赖项安装到为运行作业而创建的 Python 虚拟环境中。不过，[Pandas UDF](https://spark.apache.org/docs/latest/api/python/user_guide/python_packaging.html) 不使用相同的虚拟环境。而是使用默认的 Python 系统环境。如果系统环境中没有该依赖项，您可能需要在 Pandas UDF 中进行安装。在以下示例中，在 UDF 中安装 `statsmodels` 库。

```bash
import pandas as pd
import pyspark
import raydp
from pyspark.sql.functions import pandas_udf
from pyspark.sql.types import StringType

def test_udf(spark: pyspark.sql.SparkSession):
    import pandas as pd

    df = spark.createDataFrame(pd.read_csv("https://www.datavis.ca/gallery/guerry/guerry.csv"))
    return df.select(func('Lottery','Literacy', 'Pop1831')).collect()

@pandas_udf(StringType())
def func(s1: pd.Series, s2: pd.Series, s3: pd.Series) -> str:
    import numpy as np
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "statsmodels"])
    import statsmodels.api as sm
    import statsmodels.formula.api as smf

    d = {'Lottery': s1,
         'Literacy': s2,
         'Pop1831': s3}
    data = pd.DataFrame(d)

    # Fit regression model (using the natural log of one of the regressors)
    results = smf.ols('Lottery ~ Literacy + np.log(Pop1831)', data=data).fit()
    return results.summary().as_csv()

if __name__ == '__main__':

    spark = raydp.init_spark(
      app_name="RayDP UDF Example",
      num_executors=2,
      executor_cores=4,
      executor_memory="1500M",
    )

    print(test_udf(spark))

    raydp.stop_spark()
```
