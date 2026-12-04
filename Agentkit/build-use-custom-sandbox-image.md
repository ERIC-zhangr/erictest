自定义 Sandbox（沙箱）镜像用于预装业务依赖、定制启动方式或交付特定运行环境。本文介绍如何使用 AgentKit 命令行工具（Command Line Interface，CLI）基于 Dockerfile 构建镜像、发布到容器镜像服务（Container Registry，CR），并将其配置为 AgentKit 沙箱模板。

## 使用场景

当您需要交付特定的 Sandbox 运行环境时，可以使用自定义镜像能力。通过持续交付（CP）流水线和 Dockerfile 配置，可对镜像构建流程进行标准化、自动化和复用。

> **注意**

> 构建上下文会被打包上传。请使用 `.dockerignore` 排除无关文件和任何密钥、配置文件或本地构建产物；不要将访问凭证写入 Dockerfile 或镜像层。

## 前提条件

* 本机已安装可用的 AgentKit CLI。

* 已开通 AgentKit 服务并完成 AgentKit 登录配置。若未开通，请登录 [AgentKit控制台](https://console.volcengine.com/AgentKit)，根据系统引导开通产品。

* 已配置具有 CR、持续交付（CP）相关资源权限的火山引擎访问凭证。

* 已准备好要打包的应用代码、依赖文件或 Skill 文件。

## 准备工作

### 安装 AgentKit CLI 并配置凭证

1. 在终端执行以下命令，安装 AgentKit CLI。

```Bash
curl -fsSL https://agentkit-cli.tos-cn-beijing.volces.com/install.sh | sh
```

2. 在终端配置 Access Key 和 Secret Key。

> **说明**

> 请将示例中的 `<your-access-key>` 和 `<your-secret-key>` 替换为您的实际凭证。

```Bash
export VOLCENGINE_ACCESS_KEY="<your-access-key>"
export VOLCENGINE_SECRET_KEY="<your-secret-key>"
```

## 生成 Dockerfile

使用默认模板生成 Dockerfile，或显式指定模板和输出路径。

### 方法一：使用默认模板

在项目目录中执行以下命令，使用默认模板生成 Dockerfile。

> **说明**

* > 默认使用 `package` 模板。

* > 未使用`-o`指定输出路径时，将按模板名生成文件。

* > `package` 模板对应的默认文件名为 `./Dockerfile.install-package`。

```Bash
agentkit sandbox init
```

### 方法二：指定模板和输出路径

> **注意**

> 以下示例使用 `--force`，目标文件存在时会覆盖该文件，执行前请确认是否需要保留原文件。

执行以下命令，选择 `package` 模板并指定输出路径。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d3ecade377d8686c1c110cb209b92549.png)

```Bash
agentkit sandbox init-dockerfile \
  --template package \
  -o ./Dockerfile \
  --force
```

常用参数说明如下：

|参数 |说明 |
|---|---|
|`--template` |用于选择生成 Dockerfile 时使用的模板。支持以下选项：<br><br><br>*  `package` （默认）：安装 npm 包。<br><br>* `skill` ：将本地 Codex Skill 文件复制到沙箱中。<br><br>* `web-server `：通过 nginx 转发请求。<br><br><br>> **说明**<br><br><br><br>* > 常见模板包括 `package`、`skill`、`web-server`；CLI 还支持 `aio`、`code`、`code-install-package`、`code-install-skills`、`code-web-server` 等模板。<br><br><br>* > 可使用命令`agentkit sandbox init --help`查看当前版本 CLI 支持的模板和参数信息。<br> |
|`-o` |指定 Dockerfile 输出路径。未指定时，CLI 会根据模板生成默认文件名，即 `./Dockerfile.install-package`。 |
|`--force` |目标文件已存在时覆盖；未指定时，遇到同名文件会报错退出。 |

## 构建镜像并推送到 CR

使用 `agentkit sandbox build` 基于 Dockerfile 构建镜像。您可以使用默认配置，也可以指定构建目录、Dockerfile 路径、镜像仓库、命名空间和标签。

### 方法一：使用默认配置

在项目根目录下，执行以下命令，使用默认配置构建镜像。

```Bash
agentkit sandbox build
```

### 方法二：指定构建参数

执行以下命令，指定构建目录、Dockerfile、镜像仓库、命名空间和标签。

> **说明**

> 构建过程会依次完成项目归档、上传、构建实例创建和 CR 资源检查。看到示例图中的 `Build status: Succeeded` 后，记录镜像地址、命名空间、仓库和标签，供创建模板时选择。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8bfc3e723e71c01d5fa79b92b257b7e6.png)

```Bash
agentkit sandbox build \
  --project-dir . \
  --dockerfile Dockerfile \
  --image-name agentkit-custom-sandbox-image \
  --namespace agentkit \
  --tag "{{timestamp}}"
```

|参数 |说明 |
|---|---|
|`--project-dir` |作为构建上下文打包上传的目录，默认是当前目录。 |
|`--dockerfile` |相对于 `--project-dir` 的 Dockerfile 路径，默认是 `Dockerfile`。 |
|`--image-name` / `--repo` |CR 中的镜像仓库名称，默认是 `agentkit-custom-sandbox-image`。 |
|`--namespace` |CR 命名空间，默认是 `agentkit`。 |
|`--tag` |镜像版本标签。使用 `{{timestamp}}` 可自动生成时间戳，避免覆盖已验证的版本。 |

## 创建自定义 Sandbox 模板

1. 前往 [AgentKit 控制台](https://console.volcengine.com/agentkit)，创建自定义 Sandbox 模板。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6c118c5be73979008f9f69c1491805db.png)

2. 参考下表配置必要参数，其他参数按需配置。

   |**配置项** |说明 |**说明** |
   |---|---|---|
   |**基础配置** |||
   |类型 |选择**自定义**，使用自定义容器镜像。 |使用自定义容器镜像。 |
   |镜像 |选择**从仓库选择**，并从 CR 中选择刚构建的镜像仓库及明确的版本标签。 |Skills Sandbox 镜像。 |
   |启动命令 |沙箱启动入口，例如`/opt/gem/run.sh`。 |沙箱启动入口。 |
   |监听端口 |Sandbox 服务端口，例如`8000`。 |Sandbox 服务端口。 |

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_408bf1a72905b8ebc1c20fa20faccb25.png)

3. 配置完成后，记录 Sandbox 模板 ID，方便后续观测。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8e9e8765369035b6a2267ac100628442.png)

## 查看日志与镜像信息

### 查看 CP 构建日志

1. 登录 [CP Workspace](https://console.volcengine.com/cp/region:cp+cn-beijing/v2/workspace?limit=10&start=0&tab=all)。

2. 在工作区列表中，单击目标工作区名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bc7f153a2489dc9940135bd98cc39fd1.png)

3. 在流水线列表中，单击目标流水线名称，并单击目标运行记录。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3eba42f724696f8d02ec742438a2706.png)

4. 在流水线详情中，单击目标节点，查看构建日志。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5374bfb598589f0449b09d5b9b7b7f6b.png)

### 查看 CR 镜像信息

1. 登录 [CR 实例控制台](https://console.volcengine.com/cr/region:cr+cn-beijing/instances)。

2. 在实例列表中，单击目标实例卡片的“进入实例”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e1562ef7a2140d548179c78383baf3ea.png)

3. 选择左侧导航栏的“OCI 制品仓库”，并单击目标仓库名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_46e020dbc8dbf449e7a9d3f1c3509846.png)

4. 在仓库详情页，查看镜像仓库信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7416a33b13e78384b9a77f29ce619c35.png)
