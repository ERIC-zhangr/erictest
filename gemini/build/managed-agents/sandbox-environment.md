---
title: "Agent Platform 沙盒环境中的 Managed Agents API"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment?hl=zh-cn
---

> 此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”、[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中的“智能体 AI 服务”条款以及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 这些正式发布前的产品处于内部测试和审核的不同阶段。因此，**请勿在这些产品中使用专有、敏感或其他机密数据**。这些产品仅供客户进行有限的测试和评估，您不得将其用于商业或生产目的。

Agent Platform 上的 Managed Agents API 在标准的隔离式 Linux 沙盒中运行。在这个安全的全代管式式执行容器中，自定义智能体可以开箱即用地进行推理、规划工作流、执行 bash 命令以及读取或写入文件。

每个沙盒环境都提供以下核心系统和控制措施：

- **持久性文件系统：**在多轮互动中安全地持久保存文件、智能体逻辑和执行状态。
- **Bash 终端：**提供安全的环境，用于执行终端命令、运行自定义脚本和处理本地文件。
- **网络隔离：**默认停用外部网络访问。您可以明确声明网络 `allowlist`，以便智能体访问公共互联网资源或下载外部库。
- **可扩展集成：**支持动态导入自定义功能，包括标准 Web API、Model Context Protocol (MCP) 服务器或 Skill Registry 中的技能。

## 沙盒权限和安全

为了维护标准企业安全边界，远程沙盒在以下权限模型下运行：

- **网络隔离：**默认情况下，沙盒在没有外部网络访问权限的情况下运行。通过在环境配置中设置网域许可清单，明确启用连接性。如需查看许可清单示例，请参阅[配置网络访问权限](create-manage.md#configure-network-access)。
- **最小权限执行：**启用网络访问权限后，容器不具备特权管理凭据或权限。默认情况下，它只能查询可公开访问的互联网位置。
- **Cloud Storage 和技能注册表装载的数据范围：**当您从 [Cloud Storage](create-manage.md#create-basic-agent) 或[技能注册表](../skill-registry.md)附加外部数据源时，系统会为环境提供降级授权令牌，这些令牌旨在仅访问代理配置中指定的特定目录或技能。沙盒不包含任何环境凭据，也无法访问项目中的其他代码库或文件。
- **MCP 凭证范围限定：**[Model Context Protocol (MCP) 服务器](create-manage.md#create-agent-mcp)的标头配置（包含后端身份验证令牌）仅在访问配置中定义的特定 MCP 端点时传输。

## 执行和生命周期管理

以下标准参数用于控制沙盒的执行和生命周期：

- **沙盒环境：**智能体在全代管式沙盒环境中运行，并使用 Antigravity 框架进行编排。
- **沙盒存留时间 (TTL)：**沙盒环境的标准存留时间 (TTL) 为 7 天。每次新互动都会自动重置此计时器，以确保活跃的智能体保持可用状态。
- **智能体配置持久性：**后端会持久存储智能体配置，这些配置会一直保留，直到您向 Agents API 发送明确的 `DELETE` 请求。
- **智能体协作：**如果您在互动期间提供相同的 `env_id`，则多个智能体将共享同一环境。

## 预装软件

沙盒包含一组标准 Linux 实用程序：

| 类别 | 软件包/工具 |
| --- | --- |
| **UNIX 工具** | - `bc` - `curl` - `fd-find` - `gawk` - `gcloud CLI` - `git` - `htop` - `iproute2` - `jq` - `lsof` - `procps` - `ripgrep` - `rsync` - `tree` - `unzip` - `wget` - `which` |
| **Python 3.11 软件包** | - `ast-grep-cli` - `beautifulsoup4` - `google-genai` - `numpy` - `pandas` - `pyyaml` - `requests` |
| **Node.js 20 全局软件包** | - `create-next-app` - `create-vite` - `typescript` |

启用网络访问权限后，代理可以在运行时使用 `pip install` 或 `npm install` 安装其他软件包。这些软件包会持久保存在环境快照中，并可供重复使用同一 `env_id` 的互动使用。

## 技能挂载架构

当您在智能体的 `base_environment.sources` 中配置来自技能注册表等来源的外部技能时，这些资源会直接附加到沙盒文件系统中。系统会将每项技能放置在指定的目标目录中，并保留原始技能包目录结构。这种组织方式有助于确保智能体始终能够发现各个技能文件。

### 来源配置示例

以下示例附加了技能注册表中的三项技能：

```json
"sources": [
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/pdf-skill",
    "target": "/.agent/skills/"
  },
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/finance-skill",
    "target": "/.agent/skills/"
  },
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/git-skill",
    "target": "/.agent/other-skills/"
  }
]
```

### 装载后的沙盒文件系统结构

预配沙盒环境后，文件会在容器中装载和结构化，如下所示：

```
/ (root)
└── .agent/
    ├── skills/                    <-- Mount Target for pdf-skill & finance-skill
    │   ├── pdf-skill/             <-- Preserved skill directory
    │   │   ├── SKILL.md
    │   │   └── scripts/
    │   └── finance-skill/         <-- Preserved skill directory
    │       ├── SKILL.md
    │       └── scripts/
    └── other-skills/              <-- Mount Target for git-skill
        └── git-skill/             <-- Preserved skill directory
            ├── SKILL.md
            └── scripts/
```

## 沙盒内置工具

在代管式环境中运行时，智能体可以使用多个默认工具：

| 工具名称 | 说明 |
| --- | --- |
| `bash` | 在沙盒终端中执行 shell 命令并返回输出。 |
| `file_system` | 读取、写入和删除文件内容，以及列出目录内容。 |

## 后续步骤

        概览

### [Agent Platform 上的 Managed Agents API 概览](../managed-agents.md)

了解 Agent Platform 上的 Managed Agents API，这是一个配置驱动型、以 REST 为优先的环境，用于构建自主智能体。

        指南

### [创建和管理代理](create-manage.md)

了解如何使用 REST API 创建、更新、列出、获取和删除代理。

        指南

### [与代理互动](interact-with-agents.md)

了解如何在运行时与智能体互动、管理会话状态以及动态替换配置。
