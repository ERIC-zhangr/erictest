# 升级至 FC 云沙箱的建议与方案

- 来源：https://help.aliyun.com/zh/agentrun/agenrun-sandbox-upgrade-fc-cloud-sandbox-scheme
- 更新时间：2026-08-24 20:09:16

## 背景

随着 AI Agent 生态的蓬勃发展，阿里云推出了一款全新的专业沙箱产品——**FC 云沙箱**。作为一款面向 AI Agent 场景打造的安全可信代码执行环境，FC 云沙箱在**开发体验**、**产品功能**和**成本结构**方面均实现了显著跃升，致力于为您提供业界领先、对开发者更友好的沙箱服务。欢迎您从 AgentRun 沙箱升级到 [FC 云沙箱](https://fcnext.console.aliyun.com/cn-beijing/sandbox-instances)。

FC 云沙箱将为您带来以下价值：

- **拥抱业界标准，对接更广阔的生态**

  - 近 100% 兼容原生 E2B SDK，无缝接入丰富的开源 Agent 生态和社区最佳实践。
- **更丰富的产品能力，解锁更多高级场景**

  - 在基础代码执行能力之上，全新提供休眠唤醒（Pause/Resume）、Snapshots、DinD（Docker in Docker）和 OSWorld 等众多高级特性，覆盖更复杂、更多样的 AI Agent 应用场景。
- **大幅优化成本结构，综合成本降低 50% 以上**

  - 依托函数计算底层架构的资源调度优化与规模效应，FC 云沙箱在定价上实现了大幅优化，vCPU、内存和磁盘价格均有不同程度的下调，实现综合成本下降 50%～70%。

### 升级价值概览

|  |  |  |  |
| --- | --- | --- | --- |
| **维度** | **AgentRun 沙箱** | **FC 云沙箱** | **升级收益** |
| **成本** | 高 | 低（下降 50%～70%） | 同等用量下成本显著降低 |
| **功能集** | 基础沙箱能力 | 高级能力：1:N Fork、DinD、OSWorld 等 | 解锁高级场景能力 |
| **SDK** | AgentRun SDK | E2B SDK（业界标准） | 对接主流 Agent 生态，降低集成成本 |
| **生态兼容** | 私有 SDK | E2B 协议兼容 | 兼容开源社区工具和框架 |
| **迭代节奏** | 基础能力 | 持续演进 | 升级后持续获得新功能和优化 |

## 产品能力对比

### 核心功能

|  |  |  |
| --- | --- | --- |
| **功能项** | **AgentRun 沙箱** | **FC 云沙箱** |
| **沙箱生命周期管理** | 创建、删除 | 创建、删除、暂停、恢复等 |
| **沙箱模板** | - 内置代码解释器/浏览器/AIO 等官方模板 - 自定义模板 | - 内置代码解释器/浏览器/AIO 等官方模板 - 自定义模板 |
| **API Key** | 支持 | 支持 |
| **端口暴露与 HTTP 服务** | 无端口暴露/公网访问方法，仅支持沙箱内部访问 | 可通过 `get_host(port)` 拿到端口对外映射地址，实现 HTTP 服务对外访问 |
| **自定义域名** | 支持 | 支持 |
| **监控** | 仅支持 CPU、内存、网络等基础指标 | 全局概览（沙箱总实例数、运行中/已暂停/已终止沙箱数、启动速率、创建成功率等）及资源生命周期、性能等全维度监控 |
| **浅/深休眠** | 不支持 | 支持 |
| **1:N Fork** | 不支持 | 支持 |
| **DinD** | 不支持 | 支持 |
| **OSWorld** | 不支持 | 支持 |

### 成本优势

FC 云沙箱在定价上相比 AgentRun 沙箱有大幅优化，核心体现在以下几个方面：

|  |  |  |
| --- | --- | --- |
| **计费维度** | **成本变化** | **说明** |
| **vCPU 费用** | 约降低 70%～85% | 不同订阅计划下降百分比不同 |
| **内存费用** | 约降低 0%～50% | 不同订阅计划下降百分比不同 |
| **存储费用** | 约降低 89% | - 免费额度：从 10 GB 提升至 15 GB - 目录价：从 0.0198 元/GB/小时 下降至 0.0021 元/GB/小时 |
| **总体持有成本（2C4G 为例）** | 约降低 50%～70% | 综合各维度，典型客户场景下总成本显著下降 |

## SDK 升级指南

这是升级过程中最核心的工作。AgentRun 沙箱使用 AgentRun SDK，而 FC 云沙箱使用 E2B SDK。E2B 是业界广泛采用的开源沙箱 SDK，升级到 E2B SDK 后，可以无缝对接更广泛的 Agent 框架和开源生态。

### 核心概念映射

AgentRun SDK 与 AgentRun 沙箱是 **Template + Sandbox 两段式**：先建模板、再从模板起沙箱；代码执行走 `Context` 对象；文件有「沙箱内读写」和「本地↔沙箱传输」两套 API。升级后的对应关系如下：

|  |  |  |
| --- | --- | --- |
| **AgentRun SDK 概念** | **E2B SDK 概念** | **说明** |
| `Sandbox.create_template(...)` | `Template.build(Template().from_image(...))`；或直接用默认模板 | FC E2B 目前只支持从已有镜像构建或用默认模板，不支持逐层 pip\_install/apt\_install 构建 |
| `Sandbox.create(template_type=, ...)` | `Sandbox.create(template=..., timeout=...)` | 创建沙箱实例。E2B 的 `Sandbox(...)` 构造器只用于连接已有沙箱，创建必须用 `Sandbox.create()` |
| `Sandbox.connect(sandbox_id=)` | `Sandbox.connect(sandbox_id)` | 连接已有沙箱 |
| `sandbox.context.execute(code=)` | `sandbox.run_code(code)` | 执行代码。AgentRun 用 Context 维护跨轮状态；E2B 用 Jupyter Kernel |
| `sandbox.process.cmd(command=, cwd=, timeout=)` | `sandbox.commands.run(command, cwd=, timeout=)` | 执行 Shell 命令。AgentRun 的 `cwd` 为必填；E2B 可选，支持 `background=True` |
| `sandbox.file.write(path=, content=)` | `sandbox.files.write(path, content)` | 写入沙箱内文件 |
| `sandbox.file.read(path=)` | `sandbox.files.read(path)` | 读取沙箱内文件 |
| `sandbox.file_system.upload(local_file_path=, target_file_path=)` | `sandbox.files.write(path, open(local,'rb').read())` | 本地→沙箱上传文件 |
| `sandbox.file_system.download(path=, save_path=)` | `content = sandbox.files.read(path)` 后写本地 | 沙箱→本地下载文件 |
| `sandbox.check_health()` | `sandbox.is_running()` | 健康/存活检查 |
| `sandbox.stop()` | `sandbox.pause()` + `Sandbox.connect(sandbox_id)` 恢复 | 暂停/恢复。micro 规格模板可能不支持 pause，默认规格（如 base）可用 |
| `sandbox.delete()` / `Sandbox.delete_by_id(id)` | `sandbox.kill()` | 销毁沙箱实例 |
| Code Interpreter 沙箱无端口暴露 API | `sandbox.get_host(port)` | 升级到 E2B 后新增了端口暴露能力 |

**说明** 

关于 E2B 的两个 Python 包：`e2b`（基础包）提供沙箱创建、Shell 命令执行、文件操作、端口暴露；`e2b-code-interpreter` 在其上增加 `run_code()`（Jupyter Kernel，有状态多轮执行）。执行代码片段用 `e2b-code-interpreter`，只跑 Shell/文件用 `e2b` 即可。

### Python SDK 升级示例

#### 创建沙箱

**AgentRun SDK（升级前）**：AgentRun 是「先建模板、再起沙箱」两段式，起沙箱时用 `sandbox_idle_timeout_seconds` 控制空闲回收。

```
from agentrun.sandbox import Sandbox, TemplateInput, TemplateType

# 第一步：创建模板（可复用，用于批量起相同配置的沙箱）
template_name = "my-code-template"
template = Sandbox.create_template(
    input=TemplateInput(
        template_name=template_name,
        template_type=TemplateType.CODE_INTERPRETER,
        # 可选：cpu=2.0, memory=4096, disk_size=10240,
    )
)

# 第二步：从模板创建沙箱（推荐用 with 上下文管理器）
with Sandbox.create(
    template_type=TemplateType.CODE_INTERPRETER,
    template_name=template_name,
    sandbox_idle_timeout_seconds=600,
) as sandbox:
    print(f"沙箱 ID: {sandbox.sandbox_id}")
# 退出 with 块时自动删除沙箱

# 或手动管理生命周期
sandbox = Sandbox.create(
    template_type=TemplateType.CODE_INTERPRETER,
    template_name=template_name,
)
try:
    print(f"沙箱 ID: {sandbox.sandbox_id}")
finally:
    sandbox.delete()
# 模板不再需要时：Sandbox.delete_template(template_name)
```

**E2B SDK（升级后）**：最简单直接用默认模板（如 `base`）起沙箱；如需自定义环境，FC E2B 支持从已有镜像构建模板。

```
from e2b import Sandbox

# 方式一（推荐）：直接用默认模板起沙箱，无需建模板
# 注意：创建必须用 Sandbox.create(...)；Sandbox(...) 构造器只用于连接已有沙箱
with Sandbox.create(
    template="base",   # FC E2B 默认模板名（不传 template 也可）
    timeout=300        # 超时时间，单位：秒
) as sandbox:
    print(f"沙箱 ID: {sandbox.sandbox_id}")

# 或手动管理生命周期
sandbox = Sandbox.create(template="base", timeout=300)
try:
    print(f"沙箱 ID: {sandbox.sandbox_id}")
finally:
    sandbox.kill()
```

如果需要预置依赖/自定义环境，从已有镜像构建模板（FC E2B 不支持逐层 `pip_install` 构建，请把依赖打进镜像）：

```
from e2b import Sandbox, Template, default_build_logger

# 从已有镜像构建模板
build = Template.build(
    Template().from_image(
        "registry.cn-hangzhou.aliyuncs.com/your-namespace/your-image:tag",
        username="<registry-user>",
        password="<registry-pass>",
    ),
    name="my-python-template",
    cpu_count=2,
    memory_mb=2048,
    on_build_logs=default_build_logger(),
)

# 用构建出的模板起沙箱
with Sandbox.create(template=build.template_id, timeout=300) as sandbox:
    print(f"沙箱 ID: {sandbox.sandbox_id}")
```

**重要** 

AgentRun 的 `create_template` 是「选类型（CODE\_INTERPRETER/BROWSER/AIO）+ 填资源规格」，镜像由平台内置；E2B 侧在 FC 上是「用默认模板，或从一个已构建好的镜像建模板」——**不支持** `from_python_image().pip_install()` 这类逐层构建，自定义依赖需先打进镜像再 `from_image`。Python 同步 SDK 强烈建议使用 `with` 上下文管理器，手动创建时 AgentRun 用 `sandbox.delete()`，E2B 用 `sandbox.kill()`。

#### 执行代码

**AgentRun SDK（升级前）**：代码执行通过 `sandbox.context`。直接 `execute` 是无状态单次执行；用 `context.create()` 拿到 ctx 后连续 execute，变量/import 跨轮保持。

```
from agentrun.sandbox import Sandbox, TemplateType
from agentrun.sandbox.model import CodeLanguage

sandbox = Sandbox.create(
    template_type=TemplateType.CODE_INTERPRETER,
    template_name="my-code-template",
)

# 方式一：无状态单次执行
result = sandbox.context.execute(code="import math\nprint(f'Pi = {math.pi:.4f}')")
print(result)

# 方式二：有状态多轮执行（变量、import 跨轮保持）
with sandbox.context.create(language=CodeLanguage.PYTHON) as ctx:
    ctx.execute(code="import numpy as np")
    ctx.execute(code="arr = np.array([1, 2, 3])")
    result = ctx.execute(code="print(arr.sum())")
    print(result)

sandbox.delete()
```

**E2B SDK（升级后）**：

```
from e2b_code_interpreter import Sandbox

with Sandbox.create() as sandbox:
    execution = sandbox.run_code("import math\nprint(f'Pi = {math.pi:.4f}')")
    # execution.logs.stdout 是 List[str]（按行），取整体用 "".join(...)
    print("".join(execution.logs.stdout))
    print(execution.results)  # 最后一行表达式的富结果（图表/DataFrame 等）
```

**说明** 

AgentRun 需显式 `context.create()` 才能维持状态；E2B 的 `run_code` 默认就基于 Jupyter Kernel 维持状态。两者返回结构不同：E2B 的 `execution.logs.stdout` / `execution.logs.stderr` 是按行的 `List[str]`，`execution.results` 是富结果列表。

#### 执行 Shell 命令

**AgentRun SDK（升级前）**：通过 `sandbox.process.cmd`，`cwd` 为必填参数。

```
from agentrun.sandbox import Sandbox, TemplateType

sandbox = Sandbox.create(
    template_type=TemplateType.CODE_INTERPRETER,
    template_name="my-code-template",
)

result = sandbox.process.cmd(
    command="ls -la /home",
    cwd="/home",     # 必填
    timeout=30,
)
print(result["stdout"])
print(f"Exit code: {result['exitCode']}")

sandbox.delete()
```

**E2B SDK（升级后）**：

```
from e2b import Sandbox

with Sandbox.create() as sandbox:
    result = sandbox.commands.run(
        "ls -la /home",
        cwd="/home",   # 可选
        timeout=30,    # 单位：秒（Python SDK 用 timeout，不是 timeout_ms）
    )
    print(result.stdout)
    print(f"Exit code: {result.exit_code}")

    # 后台长驻进程（如起服务）
    proc = sandbox.commands.run("python3 -m http.server 8080", cwd="/tmp", background=True)
    print(f"pid: {proc.pid}")
```

**说明** 

AgentRun `cwd` 必填、无后台执行参数；E2B `cwd` 可选、支持 `background=True`。返回字段命名不同：AgentRun 用 `result["exitCode"]`，E2B 用 `result.exit_code`。超时单位：E2B Python SDK 用 `timeout`（秒），JS SDK 用 `timeoutMs`（毫秒）。

#### 文件操作

**AgentRun SDK（升级前）**：区分两套 API——`sandbox.file` 读写沙箱内文件内容；`sandbox.file_system` 负责本地↔沙箱上传下载及目录管理。

```
from agentrun.sandbox import Sandbox, TemplateType

sandbox = Sandbox.create(
    template_type=TemplateType.CODE_INTERPRETER,
    template_name="my-code-template",
)

# 本地 → 沙箱：上传文件
sandbox.file_system.upload(
    local_file_path="./data.csv",
    target_file_path="/home/user/data.csv",
)

# 沙箱 → 本地：下载文件
sandbox.file_system.download(
    path="/home/user/result.json",
    save_path="./result.json",
)

# 沙箱内文件内容读写
sandbox.file.write(path="/tmp/note.txt", content="hello", create_dir=True)
content = sandbox.file.read(path="/tmp/note.txt")

# 目录操作
sandbox.file_system.mkdir(path="/tmp/mydir", parents=True)
sandbox.file_system.list(path="/tmp")
sandbox.file_system.move(source="/tmp/a.txt", destination="/tmp/b.txt")
sandbox.file_system.remove(path="/tmp/mydir")

sandbox.delete()
```

**E2B SDK（升级后）**：E2B 用一套 `sandbox.files`，本地↔沙箱传输通过先在本地读/写字节实现。

```
from e2b import Sandbox

with Sandbox.create() as sandbox:
    # 本地 → 沙箱（等价于 AgentRun file_system.upload）
    with open("./data.csv", "rb") as f:
        sandbox.files.write("/home/user/data.csv", f.read())

    # 沙箱 → 本地（等价于 AgentRun file_system.download）
    # 下载二进制内容要传 format="bytes"
    content = sandbox.files.read("/home/user/result.bin", format="bytes")
    with open("./result.bin", "wb") as f:
        f.write(content)

    # 沙箱内读写（等价于 AgentRun file.write / file.read）
    sandbox.files.write("/tmp/note.txt", "hello")
    text = sandbox.files.read("/tmp/note.txt")

    # 目录操作
    sandbox.files.make_dir("/tmp/mydir")
    sandbox.files.list("/tmp")
    sandbox.files.rename("/tmp/a.txt", "/tmp/b.txt")
    sandbox.files.remove("/tmp/mydir")
```

#### 端口暴露与 HTTP 服务

AgentRun Code Interpreter 沙箱 SDK 没有端口暴露/公网访问方法。E2B 用 `get_host(port)` 直接拿到端口对外映射地址——这是升级**新增**的能力。

```
from e2b import Sandbox

with Sandbox.create() as sandbox:
    # 后台启动 HTTP 服务
    sandbox.commands.run("cd /app && python -m http.server 8080", background=True)

    # 获取外部可访问的 Host
    host = sandbox.get_host(8080)
    print(f"服务地址: https://{host}")
```

#### 暂停与恢复

E2B 用 `sandbox.pause()` 暂停沙箱，`Sandbox.connect(sandbox_id)` 恢复；暂停期间沙箱内的文件/进程状态会保留。创建时可用 `lifecycle` 控制「空闲超时后自动暂停 + 重连自动恢复」。

```
from e2b import Sandbox

# 创建时声明：空闲超时后自动暂停，重连时自动恢复
sandbox = Sandbox.create(
    template="base",
    timeout=300,
    lifecycle={"on_timeout": "pause", "auto_resume": True},
)
sandbox.files.write("/tmp/state.txt", "persist-me")
sandbox_id = sandbox.sandbox_id

# 显式暂停
sandbox.pause()

# 之后用 sandbox_id 恢复，状态保留
resumed = Sandbox.connect(sandbox_id)
assert resumed.files.read("/tmp/state.txt").strip() == "persist-me"
resumed.kill()
```

#### 指定 VPC（访问内网资源）

在 FC E2B 中，VPC 等 FC 扩展配置通过 `Sandbox.create` 的 `metadata` 参数、以 `fc.sandbox.*` 约定 key（值为 JSON 字符串）传入。

```
import json
from e2b import Sandbox

vpc_config = {
    "vpcId": "vpc-xxxxxxxx",
    "securityGroupId": "sg-xxxxxxxx",
    "vSwitchIds": ["vsw-xxxxxxxx"],
}
metadata = {"fc.sandbox.network.vpc": json.dumps(vpc_config)}

with Sandbox.create(template="base", timeout=300, metadata=metadata) as sandbox:
    r = sandbox.commands.run(
        "python3 -c \"import socket; socket.create_connection(('nas-host', 2049), 5); print('ok')\""
    )
    print(r.stdout)
```

#### 挂载 OSS

通过 `metadata` 传入 OSS 挂载点，并用 `fc.sandbox.auth.role` 指定授信角色（RAM Role ARN）。挂载后 OSS 目录在沙箱内表现为普通文件系统路径。

```
import json
from e2b import Sandbox

oss_config = {
    "mountPoints": [
        {
            "bucketName": "my-bucket",
            "mountDir": "/mnt/oss",
            "bucketPath": "/some/prefix",
            "endpoint": "oss-cn-hangzhou-internal.aliyuncs.com",
            "readOnly": False,
        }
    ]
}
metadata = {
    "fc.sandbox.storage.oss": json.dumps(oss_config),
    "fc.sandbox.auth.role": "acs:ram::<主账号ID>:role/<角色名>",
}

with Sandbox.create(template="base", timeout=300, metadata=metadata) as sandbox:
    files = sandbox.files.list("/mnt/oss")
    print(f"OSS 文件数: {len(files)}")
    sandbox.files.write("/mnt/oss/hello.txt", "written to oss\n")
```

**说明** 

`endpoint` 建议用内网（`*-internal.aliyuncs.com`）以走内网、免公网流量费；挂载 OSS 依赖 `fc.sandbox.auth.role` 指定的 RAM 角色具备对应 bucket 的读写权限。

### JavaScript / TypeScript SDK 升级示例

#### 创建沙箱与执行代码

**AgentRun SDK（升级前）**：也是「模板→沙箱」两段式，且需 `waitUntilReadyOrFailed()` 显式等待；代码执行走 `sandbox.context.create()` + `ctx.execute()`。

```
import { CodeInterpreterSandbox, Template, TemplateType, CodeLanguage } from '@agentrun/sdk';

// 第一步：建模板并等待就绪
const templateName = 'my-code-template';
const template = await Template.create({
  input: {
    templateName,
    templateType: TemplateType.CODE_INTERPRETER,
    sandboxIdleTimeoutInSeconds: 600,
  },
});
await template.waitUntilReadyOrFailed();

// 第二步：从模板起沙箱并等待运行/健康
const sandbox = await CodeInterpreterSandbox.createFromTemplate(templateName);
await sandbox.waitUntilRunning();
await sandbox.waitUntilReadyOrFailed();

// 执行代码（通过 context）
const ctx = await sandbox.context.create({ language: CodeLanguage.PYTHON });
const result = await ctx.execute({ code: "arr = [1,2,3,4,5]\nprint('Sum:', sum(arr))" });
console.log(result);

await ctx.delete();
await sandbox.delete();
await template.delete();
```

**E2B SDK（升级后）**：E2B 的 JS SDK 没有 `run_code`（Jupyter Kernel 仅限 Python），推荐先写入脚本再用 `commands.run` 执行。

```
import { Sandbox } from 'e2b';
import 'dotenv/config';

const sandbox = await Sandbox.create({
  template: 'default',
  timeoutMs: 300_000,  // 注意：E2B JS SDK 使用毫秒
});

try {
  await sandbox.files.write('/tmp/calc.js', `
    const arr = [1, 2, 3, 4, 5];
    console.log('Sum:', arr.reduce((a, b) => a + b, 0));
  `);
  const result = await sandbox.commands.run('node /tmp/calc.js');
  console.log(result.stdout);  // Sum: 15
} finally {
  await sandbox.kill();
}
```

#### 文件操作

**AgentRun SDK（升级前）**：

```
import { CodeInterpreterSandbox } from '@agentrun/sdk';

const sandbox = await CodeInterpreterSandbox.createFromTemplate('my-code-template');
await sandbox.waitUntilReadyOrFailed();

// 本地 → 沙箱
await sandbox.fileSystem.upload({
  localFilePath: './local.txt',
  targetFilePath: '/home/user/remote.txt',
});

// 沙箱 → 本地
await sandbox.fileSystem.download({
  path: '/home/user/result.txt',
  savePath: './result.txt',
});

// 沙箱内读写
await sandbox.file.write({ path: '/tmp/note.txt', content: 'hello' });
const content = await sandbox.file.read({ path: '/tmp/note.txt' });

await sandbox.delete();
```

**E2B SDK（升级后）**：

```
import { Sandbox } from 'e2b';
import fs from 'fs';
import 'dotenv/config';

const sandbox = await Sandbox.create();
try {
  // 本地 → 沙箱
  const content = fs.readFileSync('./local.txt');
  await sandbox.files.write('/home/user/remote.txt', content);

  // 沙箱 → 本地
  const result = await sandbox.files.read('/home/user/result.txt');
  fs.writeFileSync('./result.txt', result);
} finally {
  await sandbox.kill();
}
```

## 升级实施计划

### 推荐升级流程

整个升级过程建议按以下四个阶段推进，总周期约 10 天：

1. **阶段一：评估与准备**（建议 1 天）——梳理现有功能、盘点模板/镜像、确认规格映射、制定升级计划
2. **阶段二：开发与验证**（建议 3 天）——SDK 替换开发、功能回归测试、性能基准对比、异常场景覆盖
3. **阶段三：灰度切换**（建议 3 天）——灰度流量切入、监控指标观察、成本对比验证、问题快速回滚
4. **阶段四：全量升级与收尾**（建议 3 天）——全量切换、清理旧配置、复盘总结、文档归档

### 阶段一：评估与准备

目标：全面盘点当前在 AgentRun 沙箱上的使用情况，制定详细的升级计划。

|  |  |
| --- | --- |
| **评估项** | **具体内容** |
| 功能清单 | 梳理当前使用的所有沙箱功能（代码执行、文件操作、端口暴露等） |
| 模板/镜像 | 盘点自定义模板列表，确认 FC 云沙箱中是否有对应版本或需要重新构建 |
| 资源规格 | 记录当前使用的 CPU/内存/磁盘规格，映射到 FC 云沙箱的规格选项 |
| 依赖项 | 检查代码中对 AgentRun SDK 的所有依赖引用，评估改动范围 |

### 阶段二：开发与验证

目标：完成 SDK 升级开发，在 FC 云沙箱环境中验证功能和性能。

- 按照 SDK 升级指南逐项替换代码
- 通过在 E2B SDK 创建沙箱模板，确保环境配置与原 AgentRun 模板一致
- 编写回归测试用例，覆盖核心业务流程和边界场景
- 运行性能基准测试，对比两个平台的创建耗时、执行耗时和稳定性

### 阶段三：灰度切换

目标：小比例流量切入 FC 云沙箱，观察运行状况，验证成本和性能预期。

- 初始灰度比例 5%–10%，持续观察 2–3 天
- 重点监控：沙箱创建成功率、代码执行成功率、平均耗时、异常率
- 确认成本数据符合预期
- 如发现问题，通过配置开关快速回滚至 AgentRun 沙箱

### 阶段四：全量升级与收尾

目标：完成全量流量切换至 FC 云沙箱。

- 逐步提升灰度比例至 100%
- 确认所有业务流程在 FC 云沙箱上正常运行
- 清理 AgentRun SDK 相关旧配置和代码
