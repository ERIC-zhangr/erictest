本文介绍如何在 DeliveryAI 中下载桌面客户端，以及如何安装和登录 DeliveryAI CLI。适合首次获取客户端、切换设备，或为本地 Agent / 自动化脚本准备命令行入口的场景。

## 进入下载与安装页面

您可以通过单击左下角账号区域旁边的“下载桌面客户端”按钮，进入“下载与安装”页面。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a0fe037f454607f89ff4d01c682e7f6.png)

“下载与安装”页面分为“桌面端”和“CLI”两个页签：

* 桌面端：用于下载 macOS Apple 芯片版、macOS Intel 芯片版和 Windows 64 位安装包。

* CLI：用于在本地终端安装 DeliveryAI CLI，并完成登录。

## 下载桌面端

如果您希望直接使用图形化客户端处理需求、会话和个人设置，可在“桌面端”页签下载适合当前设备的安装包。

1. 进入“下载与安装 \> 桌面端”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc1ac1bf70351c1068635244c35a7409.png)

2. 根据设备类型选择对应版本：

   * macOS Apple 芯片版

   * macOS Intel 芯片版

   * Windows 64 位版

3. 单击对应卡片底部的下载按钮。

4. 下载完成后打开安装包，按系统提示完成安装。

5. 首次启动客户端后，使用您的 DeliveryAI 账号登录，并选择目标产品空间继续工作。

## 安装 DeliveryAI CLI

CLI 页签支持两种方式：让 AI 帮您安装，或手动执行安装命令。当前 CLI 适用于 macOS 或 Linux 环境，且要求 Node.js `22.12.0+`；登录时需要通过浏览器完成授权。

### 方式一：让 AI 帮您安装

如果您已经在本地使用 Agent 工具，可以直接复制页面中的安装提示词，让 AI 在本地终端辅助完成检查、安装和登录。

> **说明**

> 该方式适合熟悉本地 Agent 工作流、希望减少手动敲命令的用户。执行前请先确认终端所在环境允许访问 npm 官方源，并具备安装全局 npm 包的权限。

1. 进入“下载与安装 \> CLI”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d344e6d9db0bcfa66f797412130431f7.png)

2. 选择“让 AI 帮你安装”页签，并单击“复制安装提示词”。

3. 在本地 Agent 对话中粘贴提示词并执行，让 AI 按页面要求检查运行环境、安装 CLI 和内置 Skill，并引导您完成浏览器授权登录。

### 方式二：手动安装

如果您更希望手动完成安装，可在“手动安装”页签复制页面提供的命令，按顺序执行。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c1191495e176679e0fee2b58b1ba38ea.png)

## 后续建议

完成安装后，建议继续完成以下动作：

* 在 CLI 中先做一次简单查询，确认当前账号能访问的产品空间。

* 如需在无浏览器或外部自动化环境中接入 DeliveryAI，可进一步使用“令牌管理”页面创建访问令牌。

* 如果 CLI 或 Skill 安装后未立即生效，重启本地 Agent 客户端或新建会话后再试。
