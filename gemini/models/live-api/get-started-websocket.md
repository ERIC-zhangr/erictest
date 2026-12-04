---
title: "通过 WebSocket 开始使用 Gemini Live API"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket?hl=zh-cn
---

本教程介绍了如何使用 WebSocket 连接到 Gemini Live API。在本教程中，您将构建一个实时多模态应用，该应用使用纯原生 JavaScript 前端并使用 Python 服务器来处理身份验证和代理。

## 准备工作

完成以下步骤以设置您的环境。

1. [安装 Git](https://git-scm.com/downloads)。
2. [安装 Python 3](https://www.python.org/downloads/)。

## 克隆演示应用

克隆演示应用代码库并前往该目录：

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-demo-app
```

### 项目结构

该应用包含以下文件：

```
/
├── server.py            # WebSocket proxy + HTTP server
├── requirements.txt     # Python dependencies
└── frontend/
    ├── index.html       # UI
    ├── geminilive.js    # Gemini API client
    ├── mediaUtils.js    # Audio/video streaming
    ├── tools.js         # Custom tool definitions
    └── script.js        # App logic
```

## 运行后端服务器

后端 (`server.py`) 负责处理身份验证，并充当客户端与 Gemini Live API 之间的 WebSocket 代理。

如要运行后端服务器，请运行以下命令：

1. 安装依赖项：

   ```bash
   pip3 install -r requirements.txt
   ```
2. 向 Google Cloud进行身份验证：

   ```bash
   gcloud auth application-default login
   ```
3. 启动服务器：

   ```bash
   python3 server.py
   ```

## 打开前端界面并与 Gemini 连接

前端管理音频和视频的捕获与播放。`geminilive.js` 文件处理与后端的 WebSocket 连接。

```javascript
const client = new GeminiLiveAPI(proxyUrl, projectId, model);
client.addFunction(toolInstance); // Add custom tools
client.connect(accessToken); // Connect (token optional with proxy)
```

如需打开前端界面并与 Gemini 连接，请执行以下操作：

1. 打开浏览器并前往 [http://localhost:8000](http://localhost:8000)。
2. 在**项目 ID** 字段中，输入 Google Cloud 项目的 ID。
3. 点击**连接**。

## 与 Gemini 互动

请尝试执行以下操作：

- **文字输入**：您可以在消息字段中输入消息，然后点击**发送**，从而撰写消息发送给 Gemini。Gemini 会使用音频回复消息。
- **语音输入**：如需与 Gemini 对话，请点击**启动麦克风**。
  Gemini 会使用音频回答提示。
- **视频输入**：如需让 Gemini 通过摄像头查看，请点击**启动摄像头**。你可以与 Gemini 聊聊它通过摄像头看到的内容。

## 后续步骤

- 了解如何[配置语言和语音](configure-language-voice.md)。
- 了解如何[配置 Gemini 功能](configure-gemini-capabilities.md)。
- 了解 [Gemini Live API 最佳实践](best-practices.md)。
