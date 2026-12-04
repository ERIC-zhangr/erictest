---
title: "使用 TPU 加速器进行训练"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-with-tpu-vm?hl=zh-cn
---

Agent Platform 支持使用 TPU 虚拟机通过各种框架和库进行训练。配置计算资源时，您可以指定 [TPU v2](https://docs.cloud.google.com/tpu/docs/v2?hl=zh-cn)、[TPU v3](https://docs.cloud.google.com/tpu/docs/v3?hl=zh-cn) 或 [TPU v5e](https://docs.cloud.google.com/tpu/docs/v5e?hl=zh-cn) 虚拟机。TPU v5e 支持 JAX 0.4.6+、TensorFlow 2.15+ 和 PyTorch 2.1+。TPU v6e 支持 Python 3.10+、JAX 0.4.37+ 和使用 PJRT 作为默认运行时的 PyTorch 2.1+。

如需详细了解如何为无服务器训练配置 TPU 虚拟机，请参阅[为无服务器训练配置计算资源](configure-compute.md#tpu)。

## TensorFlow 训练

> **注意：**从 TPU v6e 开始，Agent Platform 不支持使用 TensorFlow 进行训练。如需直接在 TPU v6e 虚拟机上使用 TensorFlow，请参阅 [Cloud TPU 运行时](https://docs.cloud.google.com/tpu/docs/runtimes?hl=zh-cn#training-v5p-v5e)。

### 预构建容器

使用支持 TPU 的[预构建训练容器](pre-built-containers.md)，并创建一个 [Python 训练应用](create-python-pre-built-container.md)。

> **注意**：不提供适用于 TPU v5e 的预构建容器。

### 自定义容器

使用[自定义容器](create-custom-container.md)，该容器应安装了专为 TPU 虚拟机构建的 `tensorflow` 和 `libtpu` 版本。这些库由 Cloud TPU 服务维护，并在[支持的 TPU 配置](https://docs.cloud.google.com/tpu/docs/supported-tpu-versions?hl=zh-cn#tensorflow)文档中列出。

> **注意：**对于自定义容器，Agent Platform 仅支持 TensorFlow 2.11 及更高版本；对于预构建的训练容器，Agent Platform 仅支持 TensorFlow 2.12 及更高版本。

选择所需的 `tensorflow` 版本及其对应的 `libtpu` 库。接下来，在构建容器时，在 Docker 容器映像中安装这些组件。

例如，如果您要使用 TensorFlow 2.15，请在 Dockerfile 中添加以下说明：

```bash
  # Download and install `tensorflow`.
  RUN pip install https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/tensorflow/tf-2.15.0/tensorflow-2.15.0-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl

  # Download and install `libtpu`.
  # You must save `libtpu.so` in the '/lib' directory of the container image.
  RUN curl -L https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/libtpu/1.9.0/libtpu.so -o /lib/libtpu.so

  # TensorFlow training on TPU v5e requires the PJRT runtime. To enable the PJRT
  # runtime, configure the following environment variables in your Dockerfile.
  # For details, see https://cloud.google.com/tpu/docs/runtimes#tf-pjrt-support.
  # ENV NEXT_PLUGGABLE_DEVICE_USE_C_API=true
  # ENV TF_PLUGGABLE_DEVICE_LIBRARY_PATH=/lib/libtpu.so
```

> **注意**：这不是完整的 Dockerfile。如果您要使用这些说明，请将其添加到[无服务器训练容器的 Dockerfile](create-custom-container.md#create_a_dockerfile) 中。您还可以从 [Cloud TPU 配置页面](https://docs.cloud.google.com/tpu/docs/supported-tpu-configurations?hl=zh-cn#tpu_vm_with_tpu_v4)找到 TensorFlow 版本的相应 libtpu 版本。

#### TPU Pod

如需在 `TPU Pod` 上进行 `tensorflow` 训练，您需要在训练容器中进行一些额外的设置。Agent Platform 会维护一个用于处理初始设置的基础 Docker 映像。

| 映像 URI | Python 版本 |
| --- | --- |
| - `us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` - `europe-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` - `asia-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` | Python 3.8 |
| - `us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` - `europe-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` - `asia-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` | Python 3.10 |

以下是构建自定义容器的步骤：

1. 为您选择的 Python 版本选择基础映像。适用于 TensorFlow 2.12 及更低版本的 TPU TensorFlow 轮子支持 Python 3.8。TensorFlow 2.13 及更高版本支持 Python 3.10 或更高版本。如需了解具体的 TensorFlow 轮子，请参阅 [Cloud TPU 配置](https://docs.cloud.google.com/tpu/docs/supported-tpu-configurations?hl=zh-cn#tpu_vm_with_tpu_v4)。
2. 使用训练程序代码和启动命令扩展映像。

```bash
# Specifies base image and tag
FROM us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest
WORKDIR /root

# Download and install `tensorflow`.
RUN pip install https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/tensorflow/tf-2.15.0/tensorflow-2.15.0-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl

# Download and install `libtpu`.
# You must save `libtpu.so` in the '/lib' directory of the container image.
RUN curl -L https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/libtpu/1.9.0/libtpu.so -o /lib/libtpu.so

# Copies the trainer code to the docker image.
COPY your-path-to/model.py /root/model.py
COPY your-path-to/trainer.py /root/trainer.py

# The base image is setup so that it runs the CMD that you provide.
# You can provide CMD inside the Dockerfile like as follows.
# Use CMD, not ENTRYPOINT, to avoid accidentally overriding the pod base image's ENTRYPOINT.
# Alternatively, you can pass it as an `args` value in ContainerSpec:
# (https://cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#containerspec)
CMD ["python3", "trainer.py"]
```

> 如需查看如何在 Pipelines 中使用 TPU 训练自定义 TensorFlow 模型的示例，请在以下任一环境中运行“ Pipelines：使用 google-cloud-pipeline-components 训练、上传和部署 TPU 模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fgoogle_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fgoogle_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb)

## PyTorch 训练

使用 TPU 进行训练时，您可以使用预构建或自定义容器。

### 预构建容器

使用支持 TPU 的[预构建训练容器](pre-built-containers.md)，并创建一个 [Python 训练应用](create-python-pre-built-container.md)。

### 自定义容器

使用在其中安装了 `PyTorch` 库的[自定义容器](create-custom-container.md)。

例如，您的 Dockerfile 可能如下所示：

```bash
FROM python:3.10

# v5e, v6e specific requirement - enable PJRT runtime
ENV PJRT_DEVICE=TPU

# install pytorch and torch_xla
RUN pip3 install torch~=2.1.0 torchvision torch_xla[tpu]~=2.1.0
 -f https://storage.googleapis.com/libtpu-releases/index.html

# Add your artifacts here
COPY trainer.py .

# Run the trainer code
CMD ["python3", "trainer.py"]
```

#### TPU Pod

训练会在 TPU Pod 的所有主机上运行（请参阅[在 TPU Pod 切片上运行 PyTorch 代码](https://docs.cloud.google.com/tpu/docs/pytorch-pods?hl=zh-cn)）。

Agent Platform 会等待所有主机的响应以确定作业的完成情况。

## JAX 训练

如需在 Agent Platform 上执行 JAX 训练，您需要提供包含 JAX 环境的容器映像。

### 预构建容器

JAX 没有预构建容器。

### 自定义容器

使用在其中安装了 `JAX` 库的[自定义容器](create-custom-container.md)。

例如，您的 Dockerfile 可能如下所示：

```bash
# Install JAX.
RUN pip install 'jax[tpu]>=0.4.6' -f https://storage.googleapis.com/jax-releases/libtpu_releases.html

# Add your artifacts here
COPY trainer.py trainer.py

# Set an entrypoint.
ENTRYPOINT ["python3", "trainer.py"]
```

#### TPU Pod

训练会在 TPU Pod 的所有主机上运行（请参阅[在 TPU Pod 切片上运行 JAX 代码](https://docs.cloud.google.com/tpu/docs/jax-pods?hl=zh-cn)）。

Agent Platform 会监控 TPU Pod 的第一个主机以确定作业的完成情况。您可以使用以下代码段来确保所有主机同时退出：

```python
# Your training logic
...

if jax.process_count() > 1:
  # Make sure all hosts stay up until the end of main.
  x = jnp.ones([jax.local_device_count()])
  x = jax.device_get(jax.pmap(lambda x: jax.lax.psum(x, 'i'), 'i')(x))
  assert x[0] == jax.device_count()
```

## 环境变量

下表详细介绍了可在容器中使用的环境变量：

| 名称 | 值 |
| --- | --- |
| TPU_NODE_NAME | my-first-tpu-node |
| TPU_CONFIG | {"project": "tenant-project-xyz", "zone": "us-central1-b", "tpu_node_name": "my-first-tpu-node"} |

## 自定义服务账号

自定义服务账号可用于 TPU 训练。如需了解如何使用自定义服务账号，请参阅[如何使用自定义服务账号](../general/custom-service-account.md)页面。

## 用于训练的专用 IP（VPC 网络对等互连）

专用 IP 可用于 TPU 训练。请参阅有关[如何使用专用 IP 进行无服务器训练](using-private-ip.md)的页面。

## VPC Service Controls

启用了 VPC Service Controls 的项目可以提交 TPU 训练作业。

## 限制

使用 TPU 虚拟机进行训练时存在以下限制：

- [TPU 仅在部分 Agent Platform 区域提供](../general/locations.md#accelerators)。

## TPU 类型

如需详细了解 TPU 加速器（例如内存限制），请参阅 [TPU 类型](https://docs.cloud.google.com/tpu/docs/types-zones?hl=zh-cn)。
