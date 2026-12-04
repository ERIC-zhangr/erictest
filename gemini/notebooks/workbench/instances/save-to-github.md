---
title: "将笔记本保存到 GitHub"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/save-to-github?hl=zh-cn
---

本页面介绍了如何使用 `jupyterlab-git` 扩展程序将 Agent Platform Workbench 实例的笔记本文件保存到 GitHub。您可以执行此操作来创建笔记本的备份或向他人提供笔记本。

在 Agent Platform Workbench 实例中，您可以使用 `jupyterlab-git` 扩展程序来帮助您进行版本控制。如需了解详情，请参阅 GitHub 上的 [`jupyterlab-git`](https://github.com/jupyterlab/jupyterlab-git/blob/main/README.md)。

## 创建一个 GitHub 代码库。

如果您还没有 [GitHub](https://github.com/) 代码库，则必须创建一个。

创建 GitHub 代码库时，请确保选中**使用自述文件初始化此代码库**复选框，以便能够克隆 GitHub 代码库。

![使用自述文件初始化 GitHub 代码库。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-01.png?hl=zh-cn)

## 在 Agent Platform Workbench 实例中克隆 GitHub 代码库

如需在 Agent Platform Workbench 实例中克隆 GitHub 代码库，请完成以下步骤：

1. 在 GitHub 代码库中，点击**代码**按钮，然后点击**本地**标签页。
2. 复制 **HTTPS** 网址。
3. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
4. 点击**打开 JupyterLab** 以打开 Agent Platform Workbench 实例。
5. 在 JupyterLab folder **文件浏览器**中，选择要克隆 GitHub 代码库的文件夹。例如，主文件夹。

   ![Gemini Enterprise Agent Platform Workbench 中的 JupyterLab 文件浏览器，突出显示了可以在其中克隆 GitHub 代码库的主文件夹。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-04.png?hl=zh-cn)
6. 在 JupyterLab 中，依次选择 **Git > 克隆代码库**。
7. 在**克隆代码库**对话框中，粘贴您的 GitHub 代码库的 HTTPS 网址。

   ![对话框，显示了代码库网址的字段以及用于子模块和下载代码库的选项。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-06.png?hl=zh-cn)
8. 如果出现提示，请输入您的凭据。

  - 如果您使用 GitHub 用户名和密码，请输入您的 GitHub 用户名和密码。
  - 如果您对 GitHub 使用双重验证，请创建一个[个人访问令牌](https://help.github.com/en/articles/creating-a-personal-access-token-for-the-command-line)并使用该令牌。

9. 点击**克隆**。
10. 您的 Agent Platform Workbench 实例会将代码库显示为新文件夹。如果您没有看到作为文件夹显示的已克隆 GitHub 代码库，请点击**刷新文件列表** (Refresh File List) 按钮。

    ![Gemini Enterprise Agent Platform Workbench 中的 JupyterLab 文件浏览器，突出显示了“Refresh File List”（刷新文件列表）按钮。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-09.png?hl=zh-cn)

## 使用 GitHub 用户信息配置实例

1. 在 JupyterLab 中，打开代码库所在的文件夹。
2. 选择 **Git > 在终端中打开 Git 代码库**以打开 Git 终端窗口。
3. 在 Git 终端窗口中输入以下命令，以配置您的 Git 用户名和电子邮件地址：

   ```scdoc
   git config --global user.name "USERNAME"
   git config --global user.email "EMAIL_ADDRESS"
   ```

   替换以下内容：

  - `USERNAME`：您的 GitHub 用户名
  - `EMAIL_ADDRESS`：您的 GitHub 账号电子邮件地址

4. 如果您的 GitHub 账号需要 SSH 身份验证，请完成以下步骤来关联您的账号：

  1. 从 Agent Platform Workbench 实例的 Git 终端中，按照 GitHub 的[生成新 SSH 密钥说明](https://help.github.com/en/github/authenticating-to-github/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)进行操作。
  2. 按照[将 SSH 密钥添加到 GitHub 账号说明](https://help.github.com/en/github/authenticating-to-github/adding-a-new-ssh-key-to-your-github-account)进行操作。

5. 关闭 Git 终端窗口。

## 将提交的文件添加到 GitHub 代码库

1. 在 JupyterLab 中，打开代码库所在的文件夹。
2. [添加一个新笔记本](create-console-quickstart.md#open-a-new-notebook-file)。
3. 选择 **Git** 标签。您的新笔记本列在**未跟踪** (Untracked) 分组中。
4. 如需添加新笔记本作为 GitHub 代码库的文件，请右键点击新笔记本，然后选择**跟踪**。在 **Git** 标签页上，您的笔记本现已添加到**暂存**分组中。
5. 要将新笔记本提交到 GitHub 代码库，请在 **Git** 标签页上的**摘要**字段中添加提交注释，然后点击**提交**。
6. 选择 **Git > 推送至远程分支**。

   `git push` 命令运行完毕后，您提交的文件将位于 GitHub 代码库中。

  - 如果您使用 GitHub 用户名和密码，请在出现提示时输入您的 GitHub 用户名和密码。
  - 如果您对 GitHub 使用双重身份验证，请输入您的 GitHub 用户名和个人访问令牌。

## 后续步骤

- [使用 Cloud Storage 备份和恢复文件](restore-cloud-storage.md)
- [使用快照备份和恢复数据](restore-snapshot.md)
