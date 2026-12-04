---
title: "第 5 步：测试受 IAP 保护的应用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/view-app?hl=zh-cn
---

在本部分中，您将通过在浏览器中查看已部署到 Cloud Run 的应用，对应用进行测试。只有在 Google 管理的证书的状态变为 `ACTIVE` 后，您才能查看应用。预配 Google 管理的证书最多可能需要 60 分钟时间。如需详细了解 Google 管理的 SSL 证书，请参阅[使用 Google 管理的 SSL 证书](https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs?hl=zh-cn#certificate-resource-status)。

## 查看您的证书状态

1. 前往 Google Cloud 控制台中的**经典证书**标签页。

   [前往“经典证书”](https://console.cloud.google.com/security/ccm/list/lbCertificates?hl=zh-cn)
2. 在**状态**列中，查看 `my-genai-app-certificate` 证书的状态。

   状态变为**有效**后，您可以继续学习本教程的其余部分。请注意，证书预配最多可能需要 60 分钟。

## 查看已部署的应用

1. 使用您在 IAP 中配置的主账号登录。
2. 在浏览器中，打开以下网址：

   ```
   https://DOMAIN_NAME/app
   ```

   将 `DOMAIN_NAME` 替换为证书创建期间提供的域名。
