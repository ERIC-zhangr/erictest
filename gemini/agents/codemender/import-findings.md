---
title: "导入第三方安全发现结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/import-findings?hl=zh-cn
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

如果您已在使用第三方静态分析或漏洞扫描工具，则可以直接将发现结果导入 CodeMender，以便立即进行验证和修补。

## 导入安全性报告

CodeMender 会解析外部安全报告，并在其本地数据库中注册发现结果。

### 导入 JSON 格式的发现结果文件

如需从 JSON 文件导入发现结果，请使用 `--file`（或 `-f`）标志。JSON 文件包含一系列发现结果，例如：

```json
[
  {
    "source_id": "wiz-issue-001",
    "scanner": "Wiz Green Agent",
    "file_path": "src/auth/session_manager.py",
    "start_line": 42,
    "end_line": 47,
    "snippet": "cursor.execute(\"SELECT * FROM users WHERE id = \" + user_id)",
    "title": "SQL Injection",
    "message": "Raw user input concatenated in SQL query",
    "severity": "HIGH",
    "scanner_severity": "HIGH",
    "vuln_type": "CWE-89",
    "labels": ["SAST", "REACHABLE"],
    "triage_status": "OPEN",
    "remediation": [
      "Replace string concatenation with parameterized query bindings."
    ],
    "suppression_guidance": ""
  }
]
```

每个发现结果都支持以下字段：

- `file_path`（必需）：项目目录中受影响文件的路径。
- `start_line` 和 `end_line`：易受攻击代码的第一行和最后一行。一个发现结果可能跨越多行。对于单行，您可以设置 `line`，而不是 `start_line` 和 `end_line`。
- `snippet`：存在漏洞的代码。如果发现结果既没有行范围也没有代码段，则表示它涵盖整个文件，`cm fix` 会在文件中搜索易受攻击的代码。
- `title`、`message`、`analysis`、`vuln_type` 和 `vuln_id`：发现结果的说明。每个发现结果都需要至少包含其中一个字段。
- `severity`：`CRITICAL`、`HIGH`、`MEDIUM`、`LOW` 或 `INFO`。默认值为 `MEDIUM`。
- `source_id`（别名：`external_id`、`id`、`rule_id`、`ruleId`）：`cm report import --format json` 随生成的 `finding_id` 一起返回的外部扫描器标识符。
- `scanner`（别名：`source`）、`scanner_severity`（别名：`external_severity`）、`labels`（别名：`tags`）、`triage_status`（别名：`triage`、`verdict`）、`remediation`（别名：`remediation_guidance`、`remediation_steps`、`recommendation`）和 `suppression_guidance`（别名：`suppression`、`suppression_steps`）：外部扫描器分类和修复元数据。
  CodeMender 会在发现结果的分析中保留这些字段，并将其转发给 `cm fix`，以便修复智能体查看扫描器严重级别、标签、修复步骤和抑制指南。

您还可以导入 SARIF 2.1.0 报告或 CSV 文件。对于 SARIF 文件，CodeMender 会读取 `result.properties`（`id`、`external_id`、`source_id`、`severity`、`labels`、`tags`、`triage_status`、`remediation`、`suppression_guidance`）、`result.guid`、`result.ruleId`、`result.suppressions`、`run.tool.driver.name` 和匹配的 `rules[].help` 元数据。CSV 文件需要一个包含 `file_path` 和至少一个其他字段的标题行，例如您使用 `cm report --format csv` 导出的文件。如需了解您的 CLI 版本支持的格式，请运行 `cm report import --help`。

运行导入命令：

```bash
cm report import --file ./findings.json
```

### 发出 JSON 映射以进行 CI/CD 关联

在自动化流水线中，传递 `--format json` 以输出从每个输入发现结果的从 0 开始的 `input_index` 和外部 `source_id` 到其持久化 CodeMender `finding_id` 的结构化映射：

```bash
cm report import --file ./findings.json --project-dir . --format json
```

使用 `--format json` 时，警告和跳过发现结果通知会发送到标准错误，因此标准输出仅包含 JSON 载荷：

```json
{
  "session_id": "import_1732995000",
  "imported_count": 1,
  "findings": [
    {
      "input_index": 0,
      "source_id": "wiz-issue-001",
      "file_path": "src/auth/session_manager.py",
      "line": 42,
      "start_line": 42,
      "end_line": 47,
      "severity": "HIGH",
      "title": "SQL Injection",
      "finding_id": "d4a8e2bc-1234-4567-89ab-cdef01234567",
      "status": "OPEN"
    }
  ]
}
```

如果本地数据库中已存在某个发现结果，`finding_id` 会返回现有的去重 ID，并且 `status` 会反映其存储状态。您可以将输出直接通过管道传输到 `jq` 和 `cm fix`：

```bash
FINDING_ID=$(cm report import -f ./findings.json --format json \
    | jq -r '.findings[0].finding_id')
cm fix "$FINDING_ID" --yes
```

如需查看完整的 GitHub Actions 工作流，该工作流可导入 Wiz Green Agent 发现结果、转发完整的分类上下文、使用代码库测试验证补丁，并遵循非补丁抑制结果，请参阅[使用 GitHub Actions 修复 Wiz 发现结果](integrate-with-cicd.md#wiz-github-actions)。

### 交互式导入模式

如果您没有 JSON 文件，则可以运行不带 `--file` 标志的 import 命令，在终端中进入交互式向导：

```bash
cm report import
```

按照提示输入每个发现结果的路径、行号、严重程度和说明。在任意提示处输入 `q` 即可完成并保存。

## 处理导入的发现结果

导入外部发现结果后：

1. 使用 `cm report import --format json` 返回的 `finding_id` 值，或运行 `cm report` 以列出已注册的发现结果并获取其 `<finding-id>` 值。
2. 可选：对导入的发现结果运行验证，以生成概念验证漏洞利用：

   ```bash
   cm verify FINDING_ID
   ```
3. 为发现结果生成并验证安全补丁：

   ```bash
   cm fix FINDING_ID
   ```
