E2B 协议兼容沙箱支持使用开源 E2B 软件开发工具包（SDK）和命令行工具（CLI）管理沙箱资源。本文介绍如何在 AgentKit 中创建 API Key 和沙箱模板、配置调用环境，并通过 Python SDK 管理实例、快照和指标。

## 背景信息

本文以 AgentKit 中基于 [函数服务（Volcano Engine Function as a Service，veFaaS）](https://docs.volcengine.com/docs/vefaas/what-is-vefaas)的 E2B 协议兼容沙箱为目标环境，介绍如何完成环境准备与配置，并使用开源 E2B SDK 或 CLI 管理沙箱实例、快照和指标。示例使用 Python SDK，重点说明实例生命周期管理与资源清理。

## 前提条件

* 已开通 AgentKit 服务。若未开通，请登录 [AgentKit控制台](https://console.volcengine.com/AgentKit)，根据系统引导开通产品。

* 已在目标地域开通并具备 **E2B 协议兼容**相关权限。

* 具备创建沙箱模板与生成 API Key 的控制台权限。

* 本地环境已安装`npm`或`pip`（用于安装 SDK）。

## 准备工作

请使用已开通目标区域权限的账号，创建沙箱模板并获取关键参数（`E2B_API_KEY`、`E2B_SANDBOX_ID`、`E2B_TEMPLATE_ID`）。

### 步骤一：创建并保存 E2B API Key

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在沙箱模板页面，单击“创建 E2B API Key”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_37e90c35d7da570c7ef5872f550666b2.png)

3. 在“创建 E2B API Key”页面填写名称，单击“创建 Key”按钮。

   > **说明**

   > 系统会自动生成 E2B API Key 名称，如果不符合要求您可修改。系统生成的 E2B API Key 名称和完整 Key 均以 `e2b_apikey_` 开头。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_48cac7c53ea7fe8f6e77b744e9ab4d61.png)

4. 创建成功后，立即复制并保存完整 Key。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_90782decc559431742edd677517762e7.png)

   > 说明

   > 完整 Key 仅在创建成功时展示一次，请立即复制并妥善保存，创建成功后仅展示脱敏后的 Key 值。

### 步骤二：创建开启 E2B 协议兼容的沙箱模板

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 单击“创建沙箱模板”按钮，在创建页面参照下表完成必要参数配置，其他参数按需配置，此处以预置模板类型为例，更多参数介绍请参见 [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools)。

   |**配置项** |**示例值** |**说明** |
   |---|---|---|
   |**基础配置** |||
   |名称 |Sandbox_test |设置新创建沙箱模板的名称。<br><br><br>* 同一账号下沙箱模板名称不可重复。<br><br>* 沙箱模板创建成功后，不支持修改名称。 |
   |类型 |预置模板，Code Sandbox。 |此处选择“**预置模板**”，并选择一种实际使用预置沙箱模板。各种沙箱模板的介绍以及适用场景，详见 [沙箱模板类型](https://docs.volcengine.com/docs/agentkit/tool-type)。 |
   |**权限与访问控制** |||
   |E2B 协议兼容 |开启 |开启 E2B 协议兼容后，沙箱模板可通过 MCP 服务对外提供兼容能力。请按实际需求配置 API Key、OAuth JWT 身份认证方式和 IAM 角色。<br><br>> **注意**<br><br><br>> E2B API Key 只应通过可信的密钥管理或环境变量注入。不要将 API Key、Template ID 与环境专属地址硬编码进应用代码或提交到版本库。<br> |

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_757d9363b7a25b319e665c79dd3212b7.png)

4. 配置完成后，单击目标沙箱模板名称，在“概览”页签右侧区域，记录`E2B_TEMPLATE_ID`。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f27997241d712693e7992d4e8f4aa293.png)

## 安装与环境变量配置

### 安装 E2B SDK

请根据您的运行语言安装 SDK。

* **JavaScript / TypeScript**

   ```JavaScript
   npm i e2b
   ```

* **Python**

   ```Python
   pip install e2b
   ```

### 选择控制面地址（E2B_API_URL）

|环境 |地域 |控制面地址 |
|---|---|---|
|生产 |* `cn-beijing`（北京）<br><br>* `cn-shanghai`（上海） |* `https://api.vefaas-e2b.sandbox-cn-beijing.volcapig.com`<br><br>* `https://api.vefaas-e2b.sandbox-cn-shanghai.volcapig.com` |
|开发 |`dev`（北京） |`https://api.vefaas-dev-e2b.sandbox-cn-beijing.volcapig.com` |

### 导入环境变量

运行示例前，请按下表设置环境变量，并将示例中的占位值替换为实际值，环境变量名称保持不变。

|环境变量 |**含义** |**获取方式** |
|---|---|---|
|E2B_API_URL<br><br> |E2B 协议兼容 API 的服务地址，用于指定 SDK/CLI 发送 API 请求的目标服务。 |按目标环境和地域选择地址，请见“[选择控制面地址](https://docs.volcengine.com/docs/agentkit/e2b-sdk-cli-integration-practice#do3O3fHX)”。（此处以北京生产环境地址为例） |
|E2B_API_KEY |访问凭据，用于 API 请求鉴权，请填写完整的 E2B API Key。 |在控制台的“沙箱模板”页面，单击“创建 E2B API Key”按钮，创建并复制保存 E2B API Key，操作请见“[步骤一：创建并保存 E2B API Key](https://docs.volcengine.com/docs/agentkit/e2b-sdk-cli-integration-practice#WPRATia6)”。 |
|E2B_TEMPLATE_ID |沙箱模板标识，用于创建沙箱实例。 |在沙箱模板列表中，单击目标模板名称，在“配置信息”页签“基本信息”区域获取，操作请见“[步骤二：创建开启 E2B 协议兼容的沙箱模板](https://docs.volcengine.com/docs/agentkit/e2b-sdk-cli-integration-practice#LgHIZGwn)”。 |

> **说明**

> 建议将模板 ID 与 API Key 统一通过环境变量注入，避免写死在代码中。

```bash
export E2B_API_URL=https://api.vefaas-e2b.sandbox-cn-beijing.volcapig.com
export E2B_API_KEY=<your-e2b-api-key>
export E2B_TEMPLATE_ID=<your-e2b-template-id>
```

## CLI 指令适配

大部分开源 E2B CLI 指令可直接用于 AgentKit 的 E2B 兼容沙箱。创建和列表筛选时，需要注意 Template ID 与 AgentKit E2B Function ID 的参数差异。

> **说明**

> 本节以 E2B CLI 为例，覆盖实例全生命周期常用命令。若您的 CLI 参数名或过滤字段与示例不一致，请以`e2b --help`的实际输出为准。

|操作 |指令名 |开源 E2B |
|---|---|---|
|创建实例 |e2b sandbox create  |`e2b sandbox create <E2B_TEMPLATE_ID>` |
|列出实例 |e2b sandbox list  |`e2b sandbox list -m vefaas_function_id=<E2B_TEMPLATE_ID>` |
|连接实例 |e2b sandbox connect |`e2b sandbox connect <E2B_SANDBOX_ID>` |
|查询实例 |e2b sandbox info |`e2b sandbox info <E2B_SANDBOX_ID>` |
|终止实例 |e2b sandbox kill |`e2b sandbox kill <E2B_SANDBOX_ID>` |
|暂停实例 |e2b sandbox pause |`e2b sandbox pause` |
|恢复实例 |e2b sandbox resume |`e2b sandbox resume` |
|查询指标 |e2b sandbox metrics |`e2b sandbox metrics <E2B_SANDBOX_ID>` |
|创建快照 |e2b sandbox snapshot create |`e2b sandbox snapshot create` |
|列出快照 |e2b sandbox snapshot list |`e2b sandbox snapshot list` |
|删除快照 |e2b sandbox snapshot delete |`e2b sandbox snapshot delete` |

## Python SDK 最小可运行示例

> **说明**

> 以下示例为 Python SDK 的最小可运行写法。模板 ID 统一从环境变量`E2B_TEMPLATE_ID`读取，避免写死到业务代码里。

### 基础环境变量

```Python
export E2B_API_URL=https://api.vefaas-e2b.sandbox-cn-beijing.volcapig.com
export E2B_API_KEY=<your-e2b-api-key>
export E2B_TEMPLATE_ID=<your-e2b-template-id>
```

### 创建实例、查询信息并关闭实例

> **说明**

> 使用`try/finally`，在操作结束或发生异常时调用`sandbox.kill()`销毁实例。

```python
import os
from e2b import Sandbox

sandbox = Sandbox.create(
    template=os.environ["E2B_TEMPLATE_ID"],
    timeout=60,
)

try:
    print("sandbox_id:", sandbox.sandbox_id)
    print("info:", sandbox.get_info())
finally:
    sandbox.kill()
```

### 连接已有实例并执行命令

> **说明**

> 连接已有实例后，通过`commands.run()`的`envs`参数为本次执行的命令设置环境变量。

```python
import os
from e2b import Sandbox

sandbox = Sandbox.connect(os.environ["E2B_SANDBOX_ID"], timeout=180)
result = sandbox.commands.run(
    "printf '%s' \"$RUN_VAR\"",
    envs={"RUN_VAR": "run_value"},
)
print(result.stdout)
```

### **创建实例时设置环境变量**

> **说明**

> 通过`Sandbox.create()`的`envs`参数为新建实例设置环境变量。示例将`MY_VAR`设置为`my_value`，并在实例中执行命令读取其值。

```python
import os
from e2b import Sandbox

sandbox = Sandbox.create(
    template=os.environ["E2B_TEMPLATE_ID"],
    timeout=120,
    envs={"MY_VAR": "my_value"},
)

try:
    print(sandbox.commands.run("printf '%s' \"$MY_VAR\"").stdout)
finally:
    sandbox.kill()
```

### 按模板列出实例

以下示例采用 Python SDK 2.15.x 的写法，通过请求头指定列表查询对象，并使用 `SandboxState.RUNNING` 筛选运行中的实例。本节同时提供通过 `metadata` 指定目标模板的补充示例。

#### 方式一：通过请求头指定查询对象

veFaaS 的列表接口需要指定沙箱应用 ID。通过 `default_headers` 设置请求头 `X-VeFaaS-Function-Id`，并传入 `E2B_TEMPLATE_ID` 的值。

```python
import os
from e2b import Sandbox, SandboxQuery, SandboxState
from e2b.api import default_headers

default_headers["X-VeFaaS-Function-Id"] = os.environ["E2B_TEMPLATE_ID"]
paginator = Sandbox.list(
    query=SandboxQuery(state=[SandboxState.RUNNING]),
    limit=20,
)

for item in paginator.next_items():
    print(item.sandbox_id, item.state, item.metadata)
```

#### 方式二：**通过 ** **`metadata`** ** 指定目标模板**

也可以在 `SandboxQuery` 的 `metadata` 参数中，通过 `vefaas_function_id` 指定目标模板。

```Python
import os
from e2b import Sandbox, SandboxQuery

paginator = Sandbox.list(
    query=SandboxQuery(
        metadata={"vefaas_function_id": os.environ["E2B_TEMPLATE_ID"]},
    ),
    limit=20,
)

for item in paginator.next_items():
    print(item.sandbox_id, item.state)
```

### 暂停与恢复

暂停会保留文件系统，恢复时会冷启动；内存中的进程状态不会恢复。下面示例用文件验证持久化效果：

```python
import os
from e2b import Sandbox

sandbox = Sandbox.create(template=os.environ["E2B_TEMPLATE_ID"], timeout=180)
sandbox.files.write("/tmp/e2b-marker.txt", "hello")
sandbox.pause()

resumed = Sandbox.connect(sandbox.sandbox_id, timeout=180)
try:
    print(resumed.files.read("/tmp/e2b-marker.txt"))
finally:
    resumed.kill()
```

### 创建快照并从快照恢复

快照适合保存初始化后的文件系统状态。

```Python
import os
import time
from e2b import Sandbox

source = Sandbox.create(
    template=os.environ["E2B_TEMPLATE_ID"],
    timeout=180,
    request_timeout=300,
)

snapshot_id = ""
restored = None

try:
    source.files.write("/tmp/e2b-snapshot-marker.txt", "snapshot-data")
    snapshot = source.create_snapshot(request_timeout=300)
    snapshot_id = snapshot.snapshot_id

    for attempt in range(8):
        try:
            restored = Sandbox.create(
                template=snapshot_id,
                timeout=180,
                request_timeout=300,
            )
            break
        except Exception as exc:
            if "snapshot is still in uploading status" not in str(exc).lower():
                raise
            time.sleep(4)

    print(restored.files.read("/tmp/e2b-snapshot-marker.txt"))
finally:
    if restored:
        restored.kill()
    source.kill()
    if snapshot_id:
        Sandbox.delete_snapshot(snapshot_id)
```

### 多实例分叉（快照方式）

当使用的 **E2B Python SDK 2.15.x** 未提供 `sandbox.fork()` 方法时，可先创建快照，再从同一快照创建多个实例。以下示例展示如何创建多个实例，并读取快照中保存的文件。

```Python
import os
from e2b import Sandbox

source = Sandbox.create(
    template=os.environ["E2B_TEMPLATE_ID"],
    timeout=180,
    request_timeout=300,
)

children = []
snapshot_id = ""

try:
    source.files.write("/tmp/e2b-fork-marker.txt", "shared-state")
    snapshot = source.create_snapshot(request_timeout=300)
    snapshot_id = snapshot.snapshot_id

    children = [
        Sandbox.create(
            template=snapshot_id,
            timeout=180,
            request_timeout=300,
        )
        for _ in range(3)
    ]

    for child in children:
        print(child.sandbox_id, child.files.read("/tmp/e2b-fork-marker.txt"))
finally:
    for child in children:
        child.kill()
    source.kill()
    if snapshot_id:
        Sandbox.delete_snapshot(snapshot_id)
```

### 查询指标

指标采集存在延迟。创建实例并产生负载后，建议等待约 120 秒再查询。

```python
import os
import time
from e2b import Sandbox

sandbox = Sandbox.create(template=os.environ["E2B_TEMPLATE_ID"], timeout=240)
try:
    sandbox.commands.run("python3 - <<'PY'\nprint(sum(range(10000)))\nPY")
    time.sleep(120)
    print(sandbox.get_metrics())
finally:
    sandbox.kill()
```

### 在沙箱中操作 Git 本地仓库

```python
import os
from e2b import Sandbox

sandbox = Sandbox.create(template=os.environ["E2B_TEMPLATE_ID"], timeout=180)
repo_path = "/tmp/repo"

try:
    sandbox.commands.run(f"mkdir -p {repo_path}")
    sandbox.git.init(repo_path, initial_branch="main")
    sandbox.git.configure_user("E2B Demo", "e2b-demo@example.com", path=repo_path)
    sandbox.files.write(f"{repo_path}/README.md", "# E2B demo\n")
    sandbox.git.add(repo_path, files=["README.md"])
    sandbox.git.commit(repo_path, "add readme")
    print(sandbox.git.status(repo_path))
finally:
    sandbox.kill()
```

## 资源清理与已知限制

* 对每一个通过 SDK/CLI 创建的实例，建议在 `finally` 中调用 `kill()`，避免资源泄露。

* 快照不再使用后调用 `Sandbox.delete_snapshot()` 删除；多实例分叉场景虚逐一回收子实例。

* 对快照恢复、构建等耗时较长操作，按需设置合理的 `timeout` 和 `request_timeout`，并预留足够的重试窗口。

* 当前 `/v2/sandboxes/{sandboxID}/connect` 路由暂不支持 veFaaS。
