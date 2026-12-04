---
title: "安装并配置 CLI"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

CodeMender 是一款自主 AI 代码安全智能体，可扫描、验证和修补代码库中的深层网络安全漏洞。在运行 CodeMender 之前，请下载 CLI 并初始化工作区选项。

## 架构和安全模型

CodeMender 采用**本地优先执行模型**：

- **托管式推理引擎**：智能体推理、威胁建模和编排逻辑在 Gemini Enterprise Agent Platform 上安全运行。 Google Cloud
- **本地执行 CLI**：源代码绝不会批量离开您的工作站或 CI/CD 容器。本地 `cm` CLI 工具会在本地沙盒中执行文件读取、本地构建检查和概念验证 (PoC) 漏洞利用验证，仅通过 Gemini Enterprise Agent Platform 上的 Interactions API 将关键代码段和工具执行结果发送到云端后端。

## 环境设置

如需开始使用 CodeMender，请设置 Google Cloud 项目，下载并安装 CLI，配置凭据和目标项目，然后初始化工作区。

### 项目设置和 IAM 权限

在下载 CLI 和配置凭据之前，请确保已使用所需的 API 和权限正确设置目标 Google Cloud 项目。

#### 必需的 API

确保您的项目中已启用以下 Google Cloud API：

1. **Agent Platform API** (`aiplatform.googleapis.com`) - 支持活跃会话的流式传输和管理。
2. **Cloud Resource Manager API** (`cloudresourcemanager.googleapis.com`) - 验证用户身份验证状态和项目元数据。

#### 建议的预定义 IAM 角色

如需运行 CLI 命令，应为用户分配以下 IAM 角色：

- **Agent Platform User** (`roles/aiplatform.user`) - 允许用户创建、流式传输和管理活跃会话。
- **[Service Usage Consumer](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageConsumer)** (`roles/serviceusage.serviceUsageConsumer`) - 允许 CLI 获取项目的功能更新和当前模型列表。如果没有此角色，CLI 会使用其内置设置和模型列表，并且 `cm health` 会显示用于授予该角色的命令。Owner 和 Editor 角色已包含所需权限。

### 下载并安装 CodeMender CLI

CodeMender CLI 二进制文件托管在 Artifact Registry 中。选择与您的操作系统对应的标签页，下载并安装 CLI。

> **注意：**CodeMender 目前仅面向部分客户提供公开预览版。请与您的销售团队联系以获取访问权限。

### Linux x86_64

如需下载并安装适用于 Linux (x86_64) 的 CodeMender CLI，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**运行以下命令：

    ```bash
    gcloud artifacts generic download \
      --project=cmoc-prod \
      --location=us \
      --repository=codemender-cli-production \
      --package=cm \
      --version=stable \
      --name=cm-linux-amd64.zip \
      --destination=./
    ```
  - **curl：**运行以下命令：

    ```bash
    curl -L -o cm-linux-amd64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-amd64.zip:download?alt=media"
    ```

2. 安装 CLI：

   ```bash
   unzip cm-linux-amd64.zip
   chmod +x cm
   sudo mv cm /usr/local/bin/cm
   ```

### Linux ARM64

如需下载并安装适用于 Linux (ARM64) 的 CodeMender CLI，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**运行以下命令：

    ```bash
    gcloud artifacts generic download \
      --project=cmoc-prod \
      --location=us \
      --repository=codemender-cli-production \
      --package=cm \
      --version=stable \
      --name=cm-linux-arm64.zip \
      --destination=./
    ```
  - **curl：**运行以下命令：

    ```bash
    curl -L -o cm-linux-arm64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-arm64.zip:download?alt=media"
    ```

2. 安装 CLI：

   ```bash
   unzip cm-linux-arm64.zip
   chmod +x cm
   sudo mv cm /usr/local/bin/cm
   ```

### macOS Intel

如需下载并安装适用于 macOS (Intel) 的 CodeMender CLI，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**运行以下命令：

    ```bash
    gcloud artifacts generic download \
      --project=cmoc-prod \
      --location=us \
      --repository=codemender-cli-production \
      --package=cm \
      --version=stable \
      --name=cm-darwin-amd64.zip \
      --destination=./
    ```
  - **curl：**运行以下命令：

    ```bash
    curl -L -o cm-darwin-amd64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-darwin-amd64.zip:download?alt=media"
    ```

2. 安装 CLI：

   ```bash
   unzip cm-darwin-amd64.zip
   chmod +x cm
   mv cm /usr/local/bin/cm
   ```

### macOS Apple silicon

如需下载并安装适用于 macOS（Apple 芯片）的 CodeMender CLI，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**运行以下命令：

    ```bash
    gcloud artifacts generic download \
      --project=cmoc-prod \
      --location=us \
      --repository=codemender-cli-production \
      --package=cm \
      --version=stable \
      --name=cm-darwin-arm64.zip \
      --destination=./
    ```
  - **curl：**运行以下命令：

    ```bash
    curl -L -o cm-darwin-arm64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-darwin-arm64.zip:download?alt=media"
    ```

2. 安装 CLI：

   ```bash
   unzip cm-darwin-arm64.zip
   chmod +x cm
   mv cm /usr/local/bin/cm
   ```

### Windows x86_64

如需下载并安装适用于 Windows (x86_64) 的 CodeMender CLI，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**在 PowerShell 中运行以下命令：

    ```bash
    gcloud artifacts generic download `
      --project=cmoc-prod `
      --location=us `
      --repository=codemender-cli-production `
      --package=cm `
      --version=stable `
      --name=cm-windows-amd64.zip `
      --destination=./
    ```
  - **PowerShell：**运行以下命令：

    ```bash
    Invoke-WebRequest -Uri "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-windows-amd64.zip:download?alt=media" -OutFile cm-windows-amd64.zip
    ```

2. 安装 CLI：

   ```bash
   Expand-Archive -Path cm-windows-amd64.zip -DestinationPath ./
   # Move cm.exe to a permanent folder and add it to your system PATH (e.g. Environmental Variables)
   ```

### Windows ARM64

如需下载并安装 CodeMender CLI for Windows (ARM64)，请执行以下操作：

1. 使用以下任一方法下载软件包：

  - **gcloud CLI：**在 PowerShell 中运行以下命令：

    ```bash
    gcloud artifacts generic download `
      --project=cmoc-prod `
      --location=us `
      --repository=codemender-cli-production `
      --package=cm `
      --version=stable `
      --name=cm-windows-arm64.zip `
      --destination=./
    ```
  - **PowerShell：**运行以下命令：

    ```bash
    Invoke-WebRequest -Uri "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-windows-arm64.zip:download?alt=media" -OutFile cm-windows-arm64.zip
    ```

2. 安装 CLI：

   ```bash
   Expand-Archive -Path cm-windows-arm64.zip -DestinationPath ./
   # Move cm.exe to a permanent folder and add it to your system PATH (e.g. Environmental Variables)
   ```

### 配置 Google Cloud 凭证和项目

由于 CodeMender CLI 通过 Interactions API 与云托管的推理引擎进行交互，因此您必须配置 Google Cloud 应用默认凭证 (ADC)，并在环境中指定目标项目。

1. 如需进行身份验证，请运行以下命令并按照登录提示操作：

   ```bash
   gcloud auth application-default login
   ```
2. 将 `GOOGLE_CLOUD_PROJECT` 环境变量设置为您的 Google Cloud 项目 ID：

   ```bash
   export GOOGLE_CLOUD_PROJECT="PROJECT_ID"
   ```

   或者，配置活跃的 gcloud CLI 项目：

   ```bash
   gcloud config set project PROJECT_ID
   ```

   请将 `PROJECT_ID` 替换为您的 Google Cloud 项目 ID。

## 初始化工作区

配置凭证和目标项目后，下一步是在本地环境中初始化 CodeMender。初始化 CodeMender 会创建状态跟踪文件并建立与云托管推理引擎的连接设置，从而准备好本地工作区。

从代码库的根目录运行 `cm init`，以创建本地状态跟踪文件并在 `~/.codemender/config.yaml` 中建立基准配置：

```bash
cm init
```

如需在[项目根目录](../../index.md#project-root)中创建代码库范围的 `.codemender/config.yaml` 文件，以便提交到版本控制系统并与团队共享，请运行 `cm init --project`：

```bash
cm init --project
```

使用 `--verify` 标志测试与云托管推理引擎的连接性，并验证工作区和项目配置设置：

```bash
cm init --verify
```

> **注意：**如果您看到消息 `Resource setup has just started. Please try again shortly.`，则表示初始资源预配正在进行中，通常会在几分钟内完成。

### 检查服务连接性和权限

如需在不启动扫描或修改工作区的情况下验证凭据、配置、网络可达性和 IAM 权限，请运行 `cm health`：

```bash
cm health
```

`cm health` 命令会运行四项依序检查，并在遇到第一个失败层时停止。您可以在任何目录中运行 `cm health`，甚至可以在运行 `cm init` 之前运行。它不会写入磁盘，也不会消耗模型配额。

对于自动化 CI/CD 预检检查或预定的合成监控，请使用 `--strict` 在跳过项目级 IAM 检查时失败，并使用 `--json` 输出机器可读的 JSON 报告：

```bash
cm health --strict --json
```

下表介绍了 `cm health` 退出代码：

| 退出代码 | 图层 | 说明 |
| --- | --- | --- |
| `0` | — | 所有健康检查均已通过。 |
| `10` | `credentials` | CLI 无法获取有效的 OAuth 或应用默认凭据令牌，或者服务器拒绝了该令牌 (`401 Unauthorized`)。 |
| `20` | `config` | 本地 `config.yaml` 文件、`--team-id` 标志或 `CM_TEAM_ID` 环境变量无效。 |
| `30` | `reachability` | CLI 无法访问 Agent Platform API 端点（例如，由于 DNS、TLS、代理或 VPC Service Controls 限制）。 |
| `40` | `authorization` | 已连接到服务器，但调用方或项目无权运行 CodeMender 扫描（例如，缺少 `roles/aiplatform.user` 权限）。 |
| `50` | — | 健康检查超出了 `--timeout` 时长（默认值为 `30s`）。 |

`cm health` 支持以下标志：

| 标志 | 默认 | 说明 |
| --- | --- | --- |
| `--json` | `false` | 向标准输出输出单个 JSON 对象，包括 `status`、`exit_code`、`backend`、`endpoint`、`location`、`project_id`、`agent_id`、`duration_ms`、`layers`，以及（如果存在）`warnings` 和 `error`。 |
| `--strict` | `false` | 将健康检查警告（例如未经验证或跳过的项目级 IAM 权限检查）视为退出代码 `40` 失败。 |
| `--timeout` | `30s` | 设置健康检查探测的总体超时时间。 |

## 配置参数 (`config.yaml`)

`config.yaml` 的主要目标是**使 CodeMender 智能体的行为与本地系统的安全性、环境限制和性能需求保持一致**。

由于托管式 AI 智能体会使用您的本地守护程序客户端执行本地命令（例如构建代码、运行测试或编辑文件），因此该配置文件可作为边界，定义智能体可以执行和不能执行的操作。

### 用法

- **位置：**默认情况下，CLI 会从 `~/.codemender/config.yaml` 读取用户级配置。您可以通过设置 `CM_HOME` 环境变量（例如 `CM_HOME=/path/to/custom/dir`，其值为 `/path/to/custom/dir/config.yaml`）来替换工作区和配置目录。此外，如果您在项目根目录下包含 `.codemender/config.yaml` 文件的代码库中运行 CodeMender，CLI 会使用定向安全合并规则将该[项目级配置](../../index.md#project-configuration)叠加到您的用户配置中。
- **执行：**当您运行 `cm find`、`cm verify` 或 `cm fix` 等命令时，本地客户端会读取这些文件，以设置安全参数、应用系统绕过，并指定要忽略的文件或目录。如需在运行期间忽略 `.codemender/config.yaml`，请传递 `--no-project-config` 或设置 `CM_IGNORE_PROJECT_CONFIG=true`。

### 核心默认设置

以下是核心默认参数的含义：

- **`tools.confirm_commands: true`**

  - **含义：**默认情况下，CodeMender 会在终端中提示您输入 `[Y/n]` 进行确认，然后再执行 shell 命令 (`run_command`)。当 `cm find` 在启用操作系统级沙盒 (`sandbox.enabled: true`) 和默认网络隔离 (`permissive-closed`) 的情况下运行时，工作区会以只读方式装载，并且系统会自动跳过命令确认提示。
  - **为什么这是默认设置：**CodeMender 可能会在验证和修补期间运行构建命令、测试套件或漏洞利用脚本。在工作区可写或未沙盒化时要求确认，有助于防止在本地环境中意外执行命令。
  - **绕过：**对于单次运行，传递 `-y`（或 `--yes`）；对于非交互式 CI/CD 流水线，在 `config.yaml` 中设置 `tools.confirm_commands: false`。

- **`tools.confirm_writes: true`**

  - **含义：**在 CodeMender 智能体向磁盘写入文件或修改磁盘上的文件（`write_to_file` 和 `search_and_replace`）之前，在终端中提示您进行 `[Y/n]` 确认。
  - **为什么这是默认设置：**要求手动确认可防止代理在 `cm fix` 或 `cm verify` 期间对源文件进行推测性或意外修改。仅在隔离的一次性环境或自动化 CI/CD 流水线中运行时，才应将此项设置为 `false`（或传递 `-y` / `--yes`）。

- **`execution.interactive_mode: true`**

  - **含义：**在工具执行期间启用交互式终端提示。在未连接终端的无头 CI/CD 环境中，请将此设置为 `false`（或传递 `-y` / `--yes`）。

- **`execution.duration: ""`**

  - **含义：**为 `cm find`、`cm verify`、`cm fix` 和 `cm session resume` 设置每次命令调用的默认最长挂钟时长（例如 `"15m"` 或 `"1h"`）。将此字段留空或设置为 `"0"`，即表示不设时间限制。您可以使用 `CM_DURATION` 环境变量或 `--duration`（或 `--timeout`）标志替换此设置。当命令在时长限制处停止时，如果 `cm find --diff` 扫描与 `--fail-on` 匹配，则会保存所有已完成的结果并以状态 `1` 退出，否则以状态 `50` 退出。

- **`execution.stall_detection: false`**

  - **含义：**如果设置为 `true`（或 `CM_STALL_DETECTION=on`），则会停止在连续的工具轮次中没有取得任何进展的智能体对话。单会话命令（单次 `cm find --quick`、`cm verify`、`cm fix` 和 `cm session resume`）会以状态 `50` 退出；在多会话 `--deep`、`--diff` 和 `--parallel` 扫描中，停滞的会话会被记录为失败，扫描会继续。

- **`scan.extensions.include: [".py", ".java", ".go", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".inl", ".ipp", ".cs", ".rs", ".kt", ".kts", ".rb", ".php", ".sol", ".tf", ".hcl"]`**

  - **含义：**定义 CodeMender 在扫描工作区时有权注入和分析的文件扩展名的明确列表。CodeMender 会自动跳过代码库中扩展名未在此列表中指定的所有文件。
  - **为什么这是默认设置：**此列表默认包含主要编程语言，以最大限度地提高扫描效率，并防止智能体在无关的文本文件、构建工件或二进制文件上浪费时间和 token。不过，由于现代应用经常在部署配置或自动化工具中嵌入漏洞，因此您可以在 `config.yaml` 中手动扩展此默认列表，以包含配置文件、脚本格式和 IaC 文件（例如 shell 脚本、XML、YAML、属性和 JSON 文件），这样 CodeMender 就不会默默忽略它们。

- **`scan.exclude_dirs: ["node_modules", "vendor", "dist", "/target", "/obj", "/build", ".gradle"]`**

  - **含义：**CodeMender 在工作区扫描和代码分析期间会跳过这些目录。以 `/` 开头的条目（例如 `/target`、`/obj` 和 `/build`）仅在扫描根目录中匹配，因此不会跳过具有这些名称的嵌套源代码包。
  - **默认设置的原因：**大型依赖项或 build 文件夹会触发严重的延迟和 token 惩罚。默认情况下，这些内容会被排除，以确保高性能和快速响应。您可以在 `config.yaml` 中自定义此列表，以根据项目结构包含或排除特定目录。

- **`project_paths: []`**

  - **含义：**CodeMender 在执行工具期间可以访问（读取/写入）的目录路径列表。
  - **为什么这是默认设置：**默认情况下，此字段为空，这会将代理限制在封闭的项目根目录（或扫描目标目录）中。如果您的构建或测试流程需要访问项目根目录之外的文件，请在此处添加这些路径，或为单次运行传递 `--allow-all-paths`。系统始终会阻止对 `.git`、`.hg`和 `.codemender`的写入操作。
  - **制品目录：**智能体还可以写入每个会话的制品目录（`~/.codemender/artifacts/<session_id>/`，或 `$CM_HOME` 下的等效目录）。
  - **临时文件：**启用沙盒后，主机 `/tmp` 目录始终会被屏蔽，即使您将 `/tmp` 添加到 `project_paths` 也是如此。遵循 `TMPDIR` 的工具会改为使用制品目录中的临时目录。

- **`sandbox`**：

  - **含义：**进程级沙盒环境的配置块。
  - **子参数：**

    - **`enabled: true`**：（布尔值）启用或停用沙盒。如果您将其设置为 `true`（默认），智能体将在本地沙盒中运行工具。如果将其设置为 `false`（或传递 `--sandbox=false`），智能体将直接在主机系统上运行工具，而无需操作系统级隔离。
    - **`mounts`**：（对象）

      - **`target_dir: "."`**：（字符串）要在沙盒内装载为活动工作区的目录。CLI 会根据工作区根目录解析相对路径。

    - **`network`**：（对象）

      - **`profile: "permissive-closed"`**：（字符串）沙盒内的出站网络访问配置文件。目前尚不支持对特定网域或网址格式进行精细许可名单设置。支持的配置文件：

        - `permissive-closed`（默认）：完全网络隔离；沙盒会阻止所有出站连接。
        - `permissive-open`：允许完整的出站网络访问。

- **`security`**：

  - **含义：**安全政策的配置块。
  - **子参数：**

    - **`protected_files: []`**：（字符串列表）主机系统上您希望在沙盒内以**只读**方式装载的其他文件或目录，以防止它们被修改。支持路径扩展 (`~`) 和通配符 (`*`)。即使 `protected_files` 为空，沙盒也始终会将 `.git/hooks`、`.git/config`、`.hg/hgrc` 和 `.codemender` 保护为只读，并排除常见凭据目录（`~/.ssh`、`~/.gnupg`、`~/.aws`、`~/.config/gcloud`、`~/.config/gh`、`~/.kube`、`~/.docker`）。

- **模型**：`config.yaml` 不会设置模型。如需选择模型，请将 `--model` 传递给 `cm find`、`cm verify` 或 `cm fix`。如需了解支持的模型和默认模型，请参阅[指定模型](../codemender.md#specifying-the-model)。
- **`vcs: { type: "git" }`**

  - **含义：**通过 `vcs` 键定义项目使用的版本控制系统类型。如果您未配置此设置，该工具会尝试自动识别 Git 或 Mercurial 代码库。如果您将 `vcs` 设置为 `none`，CLI 会输出警告，但会继续执行，而不会使用 VCS 功能。CodeMender 依赖此设置来管理推测性安全修复、跟踪代码库修改以及与本地代码库集成。
  - **为什么这是默认设置：**CodeMender 支持 Git、Mercurial 或自定义 VCS 配置。Git 是默认选项，因为它是版本控制跟踪的业界标准，可确保无缝的差异集成和回滚安全性。

- **`build: { command: "make build && make test" }`**

  - **含义：**定义 CodeMender 执行的确切 shell 命令，用于编译和构建项目，以及运行单元测试和回归测试。
  - **为什么这是默认设置：**设置构建和测试命令对于验证工作流至关重要。这样，CodeMender 就可以在隔离的沙盒环境中编译您的项目并运行现有测试套件，以验证生成的安全补丁是否成功缓解了漏洞，同时不破坏现有的应用逻辑。

### 确认提示

CodeMender 会在运行 shell 命令 (`tools.confirm_commands`) 和写入文件 (`tools.confirm_writes`) 之前请求确认。这两项设置相互独立，默认值均为 `true`。以下设置会关闭这些提示（按优先顺序排列）：

1. **`-y` 或 `--yes`**：批准一次运行中的所有命令和文件写入提示，无论 `config.yaml` 如何提示。
2. **`execution.interactive_mode: false`**（在 `config.yaml` 中）：在每次运行时关闭命令和文件写入提示。
3. `config.yaml` 中的 **`tools.confirm_commands: false`** 或 **`tools.confirm_writes: false`**：关闭每次运行的命令提示符或文件写入提示，彼此独立。

如果这些设置都不适用，并且没有人可以回答提示（例如在没有终端的 CI/CD 作业中），CodeMender 将不会运行命令或写入文件。

> **注意：**关闭确认提示后，CodeMender 会在未经任何人审核的情况下运行命令和更改文件。智能体的操作来自 AI 模型。它们可能会出错，并且代理读取的代码中不受信任的文本（例如隐藏在注释或文件中的指令）可能会引导它们。在最坏的情况下：
>
>
>
>
> - **在沙盒内**，智能体可以删除、覆盖或损坏工作区中的文件，包括源代码和未提交的更改。
> - **如果不使用沙盒**，智能体的命令将使用您账号的访问权限运行。它们可以删除或更改工作区之外的文件、运行破坏性命令，以及使用您的凭据（例如修改或删除云资源）。
> - **具有网络访问权限**（沙盒已关闭或 `permissive-open` 网络配置文件），智能体可以将源代码或其他数据发送到外部目标。
>
>
>
>
> 仅在具有最小权限凭据的隔离、一次性环境中关闭确认提示，尽可能保留沙盒，并在合并之前检查每项更改。

除了这些提示之外，CLI 还会警告您，代理可以修改文件并在系统上运行命令，并要求您确认该警告。`-y` 不会跳过此警告。如需跳过此步骤，请传递 `--bypass-warning`。在没有 `--bypass-warning` 的非交互式环境中，`cm` 会失败并显示 `warning not acknowledged`。`cm find` 会在沙盒使用默认 `permissive-closed` 网络性能分析器 配置文件启用时跳过警告。

### CodeMender 如何查找项目根目录

CodeMender 会从目标路径（或当前目录）开始，向上遍历到您的主目录。它会使用以下列表中的第一个匹配项：

1. 包含 `.git`、`.hg`、`.svn`、`MODULE.bazel`、`WORKSPACE.bazel` 或 `WORKSPACE` 的最近目录。
2. 如果没有此类标记，则为包含 build 文件（例如 `go.mod`、`package.json`、`pom.xml`、`Makefile` 或 `.gitignore`）的最高级目录。
3. 如果两者都不存在，则为包含 `.cm_project`、`.codemender/config.yaml` 或 `.codemender/command_policy.yaml` 的最近目录。
4. 如果没有任何匹配项，则为目标目录。

如果 `~/.codemender/config.yaml` 中的 `project_paths` 中的路径包含目标，CodeMender 会改用该路径。

在 Git 或 Mercurial 代码库中，项目根目录始终是代码库根目录。

### 项目级配置 (`.codemender/config.yaml`)

如需在团队中共享特定于代码库的扫描规则、构建命令和更严格的安全设置，而不覆盖每个开发者的 `~/.codemender/config.yaml` 文件，您可以将 `.codemender/config.yaml` 文件签入代码库根目录。

在封闭的[项目根目录](../../index.md#project-root)中生成一个 `.codemender/config.yaml` 模板：

```bash
cm init --project
```

当您运行 `cm find`、`cm verify`、`cm fix`、`cm build`、`cm session resume`、`cm report` 或 `cm vcs` 子命令时，CodeMender 会解析[项目根目录](../../index.md#project-root)。如果该项目根目录包含 `.codemender/config.yaml`，CodeMender 会在应用环境变量和 CLI 标志之前将其叠加到 `~/.codemender/config.yaml` 文件中。

由于 `.codemender/config.yaml` 位于克隆的代码库中，CodeMender 会强制执行定向合并规则，以便代码库配置文件可以收紧安全边界或自定义扫描范围，但无法削弱本地沙盒或确认设置。下表介绍了 CodeMender 如何将项目 `.codemender/config.yaml` 文件中的每个字段与用户 `~/.codemender/config.yaml` 文件合并：

| 合并规则 | 配置字段 | 行为 |
| --- | --- | --- |
| **替换 (`replace`)** | `output.format`、`output.plain`、`vcs.type`、`tools.cleanup_candidate_branches`、`scan.incremental` | 设置后，会将用户配置值替换为项目值。`vcs.type` 仅允许 `"git"` 或 `"mercurial"`（`"custom"` 会被屏蔽并显示警告，任何其他未知的 `output.format` 或 `vcs.type` 值都会导致命令失败）。 |
| **默认 (`default`)** | `team_id` | 仅当未在 `~/.codemender/config.yaml`、环境变量或 CLI 标志中明确设置 `team_id` 时，才会应用项目值。`team_id` 无效会导致命令失败。 |
| **加法并集 (`union`)** | `scan.extensions.include`、`scan.extensions.exclude`、`scan.exclude_dirs`、`security.protected_files` | 将 `.codemender/config.yaml` 中的唯一条目附加到用户列表。`scan.extensions.include` 会屏蔽敏感的密钥扩展程序（`.env`、`.pem`、`.key`、`.p12`、`.pfx`、`.crt` 和 `.credentials`）。`security.protected_files` 仅接受项目根目录中的相对路径；其他条目会被忽略并显示警告。 |
| **收紧布尔值 (`tighten_bool`)** | `tools.confirm_commands`、`tools.confirm_writes`、`execution.interactive_mode`、`execution.stall_detection`、`sandbox.enabled`、`sandbox.read_only_workspace`、`scan.include_hidden` | 允许项目文件开启安全设置 (`true`)，但如果设置为 `false`，则会屏蔽并记录警告。`scan.include_hidden` 只能设置为 `false`（如果已全局停用，则无法启用隐藏扫描）。项目收紧会设置配置默认值；您的 CLI 标志和环境变量（例如 `--yes` 和 `CM_STALL_DETECTION`）仍具有优先权。 |
| **收紧上限 (`tighten_max`)** | `execution.duration`，`scan.max_file_size_kb` | 在用户值未设置或为 `0` 时设置限制，或降低现有用户限制 (`min(user, project)`)。高于正用户限制的值会被忽略，并显示警告。超出范围的值（`execution.duration` `<= 0` 或 `> 24h`，或 `scan.max_file_size_kb` `<= 0`）会导致命令失败。`--duration` 标志和 `CM_DURATION` 环境变量仍会替换 `execution.duration`。 |
| **互动式意见征求 (`consent`)** | `build.command` | 在主机操作系统上执行项目提供的非沙盒化 `build.command` 之前，需要进行确认。停用沙盒后，CodeMender 会在交互式终端中提示确认（`--yes` 和 `--force` 不会跳过此提示），并在 `execution.interactive_mode` 为 `false` 时拒绝执行。包含控制字符或换行符的命令会被拒绝。 |
| **已屏蔽 (`block`)** | `vcs.commands`、`server.endpoint`、`location`、`kms_key`、`project_paths`、`sandbox.mounts.target_dir`、`sandbox.network.profile` | 忽略 `.codemender/config.yaml` 中的这些字段（以及任何未知键），并在 `stderr` 上记录警告。代码库文件无法为 VCS 操作提供任意 shell 命令、重定向端点、装载主机路径或更改沙盒网络隔离。 |

如需检查哪些项目替换处于活跃状态，以及 `.codemender/config.yaml` 中的任何字段是否被屏蔽，请运行 `cm init --verify`：

```bash
cm init --verify
```

在项目中运行 `cm support-bundle` 时，它还会收集 `.codemender/config.yaml`、`.codemender/command_policy.yaml` 和 `project/overrides.json` 的经过隐去处理的副本。

如需在单个命令调用中忽略 `.codemender/config.yaml`，请传递 `--no-project-config` 或设置 `CM_IGNORE_PROJECT_CONFIG=true` 环境变量：

```bash
cm --no-project-config find .
```

### 命令政策 (`command_policy.yaml`)

除了操作系统级沙盒之外，您还可以在 `~/.codemender/command_policy.yaml`（全局）和[项目根目录](../../index.md#project-root)中的 `<project>/.codemender/command_policy.yaml` 中定义命令拒绝清单。如果两个文件都存在，CodeMender 会合并它们的规则。

首次运行时，CodeMender 会在 `~/.codemender/command_policy.yaml` 处创建一个注释掉的模板。您可以在两个键下取消注释或添加规则：

- **`block`**：要在所有 shell 管道、子 shell 和命令替换中屏蔽的二进制文件名称列表（例如 `curl`、`wget`、`ssh`、`sudo`、`rm`）。
- **`block_patterns`**：与每个命令段匹配的正则表达式列表（例如 `'\bgit\s+(push|commit|rebase|reset\s+--hard|clean)\b'`）。

如需在单个命令调用中绕过 `command_policy.yaml` 强制执行，请传递 `--allow-all-commands` 标志。

- **`output: { plain: false }`**

  - **含义：**控制 CodeMender CLI 是否在 CLI 输出和格式化报告中将表情符号、Unicode 符号和终端颜色替换为 ASCII 文本。
  - **为什么这是默认设置：**丰富的终端样式和状态图标使交互式扫描和导出的报告更易于浏览。对于 CI/CD 日志、屏幕阅读器或极简终端，请将 `plain` 设置为 `true`。如需了解优先级规则和标志替换，请参阅[配置纯文本输出](../../index.md#plain-text-output)。

> **摘要：**将 `config.yaml` 和 `command_policy.yaml` 视为您的代理政策文档。在本地开发中，请保持内置沙盒处于启用状态（`sandbox.enabled: true` 或 `--sandbox` 标志），并保留 `tools.confirm_commands: true` 和 `tools.confirm_writes: true`，以保护您的环境。仅在隔离的一次性虚拟机或 CI/CD 流水线中运行时，才停用这些保护措施。

## 执行沙盒

为防止工作站发生意外的文件修改或工具副作用，CodeMender CLI 默认在操作系统级沙盒中运行。您可以在[配置](../../index.md#sandbox-configuration)中永久停用沙盒，也可以使用 CLI 标志在每个命令中绕过沙盒。

Google 提供了 CodeMender 沙盒作为推荐的安全功能。根据[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 20(j) 条，在沙盒环境之外运行 CodeMender 的风险由客户自行承担。

虽然这种沙盒机制在工作站上提供了初始防御层，但与在完全隔离的虚拟机 (VM) 中运行代理相比，其安全保护能力较弱：

- **Linux**：使用内核命名空间（`CLONE_NEWNS`、`CLONE_NEWUSER` 等）和 `seccomp` 过滤器来隔离装载点并限制系统调用。
- **macOS**：使用内置的 `sandbox-exec`（安全带）机制。
- **Windows（实验性）**：使用 `AppContainer` 隔离和访问控制列表 (ACL)。Windows 上的沙盒功能尚处于实验阶段，可能需要管理员权限，或与某些系统配置不兼容。

### 沙盒行为

沙盒处于活跃状态时：

1. **文件系统隔离**：代理只能访问允许的目录中的文件。在 `cm find` 期间，工作区和允许的根目录会以**只读**方式装载，因此命令只能写入每个会话的工件目录。在所有命令（包括 `cm verify` 和 `cm fix`）中，`.git/hooks`、`.git/config`、`.hg/hgrc` 和 `.codemender` 均以只读方式装载，因此沙盒化命令无法安装 Git 或 Mercurial 钩子，也无法修改 CodeMender 配置。
2. **网络隔离**：默认情况下，沙盒会阻止出站网络访问 (`sandbox.network.profile: "permissive-closed"`)。这可防止智能体（或其调用的构建工具）建立意外的外部连接或在工作区之外传输数据。
3. **凭证和密钥隔离**：沙盒会排除常见的主机凭证目录（`~/.ssh`、`~/.gnupg`、`~/.aws`、`~/.config/gcloud`、`~/.config/gh`、`~/.kube`、`~/.docker` 等），并在执行命令之前剥离与密钥模式（`*_TOKEN`、`*_SECRET`、`*_KEY`、`*_PASSWORD`、`*_CREDENTIALS` 和类似后缀）匹配的环境变量。

### 构建和验证期间的网络访问

由于沙盒默认启用网络隔离（`sandbox.network.profile` 默认为 `permissive-closed`），因此代理在执行工具期间**无法访问互联网**。

这会给需要在构建或验证步骤中提取外部依赖项的项目带来限制（例如，在 `build.command` 过程中运行 `npm install`、`pip install` 或 `go get`）。如果您的构建流程尝试访问外部 Web 服务，则会失败。

#### 处理网络依赖项

如果您的项目需要网络访问权限才能进行构建或测试，您有以下选择：

- **预取依赖项**：在运行 `cm` 命令之前，在主机系统上安装所有必需的依赖项，这样构建命令就不需要网络访问权限。
- **在沙盒中启用网络访问权限**：更改 `config.yaml` 中的网络配置文件，以允许出站连接：

  ```yaml
  sandbox:
    network:
      profile: "permissive-open"
  ```

  > **注意：**目前尚不支持对特定网域或网址格式进行精细许可名单设置（例如仅将 `npmjs.org` 列入许可名单）；`permissive-open` 会向沙盒授予完整的出站访问权限。
- **为某次运行停用沙盒**：运行带有 `--sandbox=false` 标志的命令，为该次执行停用操作系统级沙盒（包括网络隔离）。

### 沙盒配置

您可以使用以下选项配置和控制沙盒和安全边界：

- **永久性配置（`config.yaml` 和 `command_policy.yaml`）**：在 `config.yaml` 和 `command_policy.yaml` 中自定义沙盒行为、文件系统装载、网络访问和命令拒绝清单。如需了解详情，请参阅[配置参数](../../index.md#configuration-file)和[命令政策](../../index.md#command-policy)。
- **控制操作系统级沙盒 (`--sandbox`)**：通过将 `--sandbox=true` 或 `--sandbox=false` 传递给 `cm find`、`cm verify`、`cm fix` 或 `cm session resume`，为单次运行显式启用或停用操作系统级沙盒。
- **绕过路径边界 (`--allow-all-paths`)**：针对单次运行停用工作区路径边界检查，以便代理工具可以访问项目根目录和配置的 `project_paths` 之外的路径（与 `--sandbox=false` 结合使用可访问未装载到沙盒中的主机路径）。
- **绕过命令政策 (`--allow-all-commands`)**：在单次运行中停用 `command_policy.yaml` 屏蔽名单强制执行。

### 选择隔离级别

您可以根据自己的安全要求和开发环境，选择适当的隔离级别来运行 CodeMender CLI。

| 方法 | 说明 | 优点 | 缺点 |
| --- | --- | --- | --- |
| **内置沙盒**（操作系统级） | 默认处于启用状态；您可以在 `config.yaml` 文件中停用它，也可以使用 CLI 标志绕过它。使用内置操作系统功能（命名空间/seccomp、`sandbox-exec`、`AppContainer` [实验性]）来隔离执行。 | **轻量级**；零启动开销；直接访问本地工作区工具，并进行精细控制。建议用于日常本地开发。 | 安全性依赖于操作系统内核功能；隔离性不如完整虚拟机；Windows 支持处于实验阶段，可能需要管理员权限或与某些配置不兼容。 |
| **容器** | 在容器（例如 Docker）中运行代理。 | 隔离性好；环境标准化。 | 需要容器运行时；可能较重；不允许直接与本地机器上的工具交互。 |
| **完整虚拟机** | 在专用虚拟机中运行代理。 | 最高安全性；完全隔离。 | 资源开销高；启动缓慢；不允许与本地机器上的工具直接交互。 |

## 配置纯文本输出

默认情况下，CodeMender CLI 会在交互式输出和格式化报告中使用表情符号、Unicode 符号和终端颜色。如需在 CI/CD 日志、屏幕阅读器或极简终端中使用仅限 ASCII 的输出，请启用纯文本模式。CodeMender CLI 会按照从高到低的优先级顺序检查这些设置：

1. 将 `--plain` 标志传递给任何 `cm` 命令以运行一次，或传递 `--plain=false` 以替换环境和配置设置：

   ```bash
   cm --plain find .
   ```
2. 将 `CM_PLAIN` 环境变量设置为 `true` 或 `1`，以在各个命令中启用纯文本输出，或设置为 `false` 或 `0` 以将其关闭：

   ```bash
   export CM_PLAIN=true
   ```
3. 在 `~/.codemender/config.yaml` 文件中将 `output.plain` 设置为 `true`：

   ```yaml
   output:
     plain: true
   ```
4. 在终端中运行交互式会话，其中 `TERM=dumb` 会自动启用纯文本输出。

纯文本模式会将状态表情符号替换为 ASCII 标记，例如 `[OK]`、`[INFO]`、`[WARN]`、`[ERROR]`、`[PASS]` 和 `[FAIL]`。CodeMender 还会关闭动画旋转图标和就地行重写，并呈现 ASCII 表格边框。在 `cm report` 中，纯文本模式会从 `table`、`md` 和 `html` 格式中移除界面表情符号，而不会更改 `json` 或 `sarif` 输出或代码差异。

默认情况下，重定向的文件和非交互式 CI/CD 流会使 `plain` 保持设置为 `false`，以便导出的 Markdown 和 HTML 报告保留状态图标。如需在 CI/CD 日志中移除表情符号和 Unicode 符号，请设置 `CM_PLAIN=true`、传递 `--plain` 或设置 `output.plain: true`。在非交互式流中以及设置 `NO_COLOR` 环境变量时，系统会自动省略终端颜色转义。

## Telemetry

为了帮助我们监控和改进产品运行状况，CLI 会向 Google 发送使用情况遥测数据：命令启动时的事件、命令退出时的事件以及命令报告的每个错误的事件。当 CLI 可以确定这些信息时，事件会标识运行 CLI 的 Google 账号或服务账号，以及它使用的 Google Cloud 项目。

遥测事件可能包含以下内容：

- 您的 Google 账号 ID 或服务账号 ID、 Google Cloud 项目 ID 以及团队 ID（如果您设置了团队 ID）。
- 每个命令的随机 ID、命令名称、服务器会话 ID、所选模型和 CLI 版本。
- 操作系统系列、平台和版本。
- 沙盒是否已开启，以及 `-y` (`--yes`) 是否设置为跳过[确认提示](../../index.md#confirmation-prompts)。
- 退出时：时长、退出代码和结果；词元数量；扫描的行数、文件数和字节数以及检测到的语言；按严重程度划分的发现结果数量，或验证或修复的结果。
- 出错时：错误类别和原因，以及 CLI 自身代码的堆栈轨迹。

遥测数据不包含源代码、文件内容、文件路径、提示、发现结果、补丁或出错提示文本。CLI 会将遥测数据发送到全球 Google 端点。遥测数据属于服务数据，如[Google Cloud 隐私权声明](https://cloud.google.com/terms/cloud-privacy-notice?hl=zh-cn)中所述。

默认情况下，遥测功能处于启用状态。如果您想停用遥测，请将 `CM_TELEMETRY_OPT_OUT` 环境变量设置为 `1` 或 `true`。

## 更新 CLI

CodeMender 具有内置更新机制，可帮助您将 CLI 保持在最新版本。

### 自动更新检查

默认情况下，当您运行命令时，CodeMender CLI 会在后台自动检查更新：

- **限制**：为尽量减少开销，自动检查每 24 小时最多运行一次。
- **需要交互式终端 (TTY)**：CLI 仅在交互式终端中运行时才会检查更新并提示您。在非交互式环境（例如 CI/CD 流水线或脚本）中，系统会跳过检查，并每天最多向 `stderr` 记录一次警告。
- **提示**：如果有新版本可用，`stderr` 上会显示以下提示：
  `none 🆕 A new CodeMender release is available: 1.1.0 Update now? (y/N):`
  如果您选择“是”（`y` 或 `yes`），CodeMender 会下载更新、替换二进制文件并退出。您必须再次运行命令，才能使用新版本执行该命令。如果您选择“否”，系统会跳过更新并执行原始命令。
- **离线容忍度**：如果您处于离线状态或无法访问发布代码库，则检查会静默失败，CodeMender 会继续执行您的命令。
- **绕过**：您可以通过向任何命令传递 `--yes` 或 `-y` 标志来绕过自动更新检查。

### 手动更新 (`cm update`)

您可以运行 `update` 命令，强制 CodeMender 立即检查并应用更新：

```bash
cm update
```

`cm update` 命令：

- 忽略 24 小时限制。
- 立即下载并应用更新，不提示用户（非交互式）。
- 不需要交互式终端（可安全地用于脚本和配置管理）。

如果 CLI 安装在需要更高权限的系统目录中，请使用 `sudo` 运行更新：

```bash
sudo cm update
```
