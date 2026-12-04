---
title: "支持政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy?hl=zh-cn
---

# 支持政策

Gemini Enterprise Agent Platform Workbench 映像经过测试和验证，可用于运行数据科学
和机器学习工作负载 Google Cloud。受支持的映像会通过安全更新 (CVE) 和 bug 修复进行主动修补。此政策适用于虚拟机映像和自定义容器基础映像。

如需了解映像内容和版本控制，请参阅
[映像版本控制和生命周期](image-versioning.md)。
如需了解每个版本中的更改内容，请参阅
[映像版本说明](release-notes-image.md)。

## 支持期

每个映像系列自启用之日起享有 2 年的支持期。
在此支持期内：

- 系统会主动扫描映像系列以检测安全漏洞，并定期应用安全修复程序。
- 系统会修复重大 bug。
- 系统会按需发布高优先级安全修复和 bug 修复；较低优先级的修复会定期发布。
- 修复程序会在映像系列中的次要版本（映像名称）中提供。
  请升级到最新的次要版本以接收这些修复程序。请参阅
  [管理映像版本](manage-image-versions.md)。
- 系统不会引入新的破坏性功能。
- 所有更改都会记录在
  [映像版本说明](release-notes-image.md)中。

## 弃用

当较新的主要版本发布后，之前的映像系列最终会被弃用。每个映像系列都有已发布的发布日期和弃用日期。
如需了解详情，请参阅
[映像版本控制和生命周期](image-versioning.md)。

已弃用的映像系列不再接收新版本或修复程序，并且不再指向最新的映像名称。现有实例会继续运行，您仍然可以从特定的已弃用映像名称创建实例。如需继续接收修复程序，请升级到活跃的映像系列。请参阅
[管理映像版本](manage-image-versions.md)。

映像弃用后会发生什么情况取决于其类型：

| 映像类型 | 弃用后 |
| --- | --- |
| 虚拟机映像 | 在 [Compute Engine](https://docs.cloud.google.com/compute/docs/overview?hl=zh-cn) 中仍然可用。 |
| 自定义容器映像 | 在注册表中无限期保留。 |

迁移到新的映像系列可能会更改操作系统、Python 版本、框架和文件路径。在跨系列升级之前，请查看
[映像版本说明](release-notes-image.md)并
进行测试。

## 与我们联系

如需技术支持，请与 Google Cloud 支持团队联系。如需请求新映像
功能或添加或升级软件包，请通过 Google Cloud
支持团队提交请求，并提供映像系列和您需要的特定功能。
