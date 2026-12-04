# Connect a voice agent with WebRTC - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/connect-voice-agent-webrtc

Use WebRTC to connect a browser application to a Microsoft Foundry voice agent. WebRTC is well suited to real-time voice interactions because it provides:

- **Low latency** for natural conversations.
- **Built-in media handling** for microphone and speaker audio.
- **Network resilience** for packet loss and jitter.

Audio travels directly between the browser and the voice agent. A small Node.js backend handles authentication and session setup without exposing the bearer token to the browser.

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

## How the connection works

A WebRTC voice-agent session uses three channels:

| Channel | Purpose |
| --- | --- |
| Control WebSocket | Authenticates the session, exchanges the SDP offer and answer, and carries tool calls and agent events. The browser connects through your backend because browser WebSockets can't set an `Authorization` header. |
| WebRTC media tracks | Send microphone input to the voice agent and return agent audio directly to the browser. |
| `voice-live-events` data channel | Carries voice activity, transcripts, and response events. |

The following diagram shows how the browser, your backend, and the voice agent connect. Control messages pass through your backend, while audio and events flow directly between the browser and the voice agent over WebRTC.

[![Diagram of a voice agent WebRTC connection. The browser opens a control WebSocket to your backend, which uses a Microsoft Entra token to open an authenticated WebSocket to the voice agent and relays SDP and control events. Microphone audio, agent audio, and transcripts and events on the voice-live-events data channel flow directly between the browser and the voice agent over a WebRTC peer connection.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/voice-agent-webrtc/webrtc-connection-flow.svg)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/voice-agent-webrtc/webrtc-connection-flow.svg#lightbox)

The service applies the saved agent's model, instructions, and tools when it creates the session. Don't send this configuration from the browser.

## Prerequisites

- Follow the [JavaScript voice agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript) to create and test a voice agent that uses a service-managed model. Skip the quickstart cleanup so that the agent still exists, and keep `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_VOICE_AGENT_NAME` set in your shell.
- A WebRTC-capable browser with a microphone.

## Set up the WebRTC sample

The sample consists of a Node.js control-channel backend and a browser client.

### Step 1: Create the project

Run these commands:

```bash
mkdir voice-agent-webrtc
cd voice-agent-webrtc
npm init --yes
npm pkg set type=module
npm install @azure/identity ws
mkdir public
```

### Step 2: Create the control-channel backend

Create `server.mjs` in the project root with the following code. It serves the browser files and opens the agent's authenticated control WebSocket. The saved agent supplies the model, instructions, and tools.

Important

For production, use HTTPS/WSS, authenticate and authorize browser connections, validate the WebSocket `Origin`, and configure STUN/TURN as needed. See the [production readiness checklist](../concepts/voice-agent-best-practice.md#production-readiness-checklist).

```javascript
import { randomUUID } from "node:crypto";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";

import { DefaultAzureCredential } from "@azure/identity";
import { WebSocket, WebSocketServer } from "ws";

const projectEndpoint = process.env.FOUNDRY_PROJECT_ENDPOINT;
const agentName = process.env.FOUNDRY_VOICE_AGENT_NAME;

if (!projectEndpoint || !agentName) {
  throw new Error("Set FOUNDRY_PROJECT_ENDPOINT and FOUNDRY_VOICE_AGENT_NAME.");
}

const credential = new DefaultAzureCredential();
const staticFiles = {
  "/": [new URL("./public/index.html", import.meta.url), "text/html"],
  "/client.js": [
    new URL("./public/client.js", import.meta.url),
    "text/javascript",
  ],
};

const server = createServer(async (request, response) => {
  const path = new URL(request.url, "http://localhost").pathname;
  const file = staticFiles[path];
  if (!file) {
    response.writeHead(404).end("Not found");
    return;
  }

  try {
    response.setHeader("Content-Type", file[1]);
    response.end(await readFile(file[0]));
  } catch (error) {
    console.error("Static file error:", error.message);
    response.writeHead(500).end("Internal server error");
  }
});

const browserSockets = new WebSocketServer({ noServer: true });

server.on("upgrade", (request, socket, head) => {
  if (new URL(request.url, "http://localhost").pathname !== "/voice") {
    socket.destroy();
    return;
  }

  browserSockets.handleUpgrade(request, socket, head, (browser) => {
    browserSockets.emit("connection", browser);
  });
});

browserSockets.on("connection", async (browser) => {
  let upstream;
  browser.on("error", (error) => {
    console.error("Browser WebSocket error:", error.message);
    upstream?.close();
  });

  const relay = (source, target) => {
    source.on("message", (data, isBinary) => {
      if (target.readyState === WebSocket.OPEN) {
        target.send(data, { binary: isBinary });
      }
    });
  };

  try {
    const accessToken = await credential.getToken(
      "https://ai.azure.com/.default",
    );
    const upstreamUrl = new URL(projectEndpoint);
    upstreamUrl.protocol = "wss:";
    upstreamUrl.pathname =
      `${upstreamUrl.pathname.replace(/\/$/, "")}` +
      `/agents/${encodeURIComponent(agentName)}` +
      "/endpoint/protocols/voice";
    upstreamUrl.searchParams.set("api-version", "v1");
    upstreamUrl.searchParams.set("transport", "webrtc");
    upstreamUrl.searchParams.set("agent_session_id", randomUUID());

    upstream = new WebSocket(upstreamUrl, {
      headers: {
        Authorization: `Bearer ${accessToken.token}`,
        "Foundry-Features": "VoiceAgents=V1Preview",
      },
    });

    await new Promise((resolve, reject) => {
      upstream.once("open", resolve);
      upstream.once("error", reject);
    });

    upstream.on("error", (error) => {
      console.error("Voice agent WebSocket error:", error.message);
      browser.close(1011, "Voice agent connection failed");
    });
    relay(browser, upstream);
    relay(upstream, browser);
    browser.once("close", () => upstream.close());
    upstream.once("close", () => browser.close());

    // This demo-only message tells the browser that the authenticated
    // upstream socket is ready. It isn't a Foundry protocol event.
    browser.send(JSON.stringify({ type: "proxy.ready" }));
  } catch (error) {
    if (browser.readyState === WebSocket.OPEN) {
      browser.send(
        JSON.stringify({ type: "proxy.error", message: error.message }),
      );
      browser.close(1011, "Proxy connection failed");
    }
    upstream?.close();
  }
});

server.listen(3000, "localhost", () => {
  console.log("Open http://localhost:3000");
});
```

### Step 3: Create the browser client

Create `public/index.html`.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Voice agent WebRTC sample</title>
  </head>
  <body>
    <main>
      <h1>Voice agent WebRTC sample</h1>
      <button id="start" type="button">Start call</button>
      <button id="stop" type="button" disabled>End call</button>
      <p id="status" role="status" aria-live="polite">Disconnected</p>
      <audio id="remoteAudio" autoplay controls playsinline></audio>
    </main>
    <script type="module" src="/client.js"></script>
  </body>
</html>
```

Create `public/client.js` with the following code. It connects to the backend, requests microphone access, and plays the agent's audio. Keep the `voice-live-events` data channel creation before `createOffer()`, and apply the `rtc.call.sdp.created` answer before sending application control messages. The sample waits up to three seconds for ICE gathering and doesn't use trickle ICE.

The browser follows the same core WebRTC pattern as the GPT Realtime and Voice Live samples: create a peer connection, add microphone and remote audio tracks, create a data channel, exchange an SDP offer and answer, and apply the remote description. Unlike the GPT Realtime token pattern, this voice-agent sample exchanges SDP over the authenticated control WebSocket.

```javascript
const startButton = document.querySelector("#start");
const stopButton = document.querySelector("#stop");
const status = document.querySelector("#status");
const remoteAudio = document.querySelector("#remoteAudio");

let controlSocket;
let dataChannel;
let microphoneStream;
let peerConnection;

function showStatus(message) {
  status.textContent = message;
}

function errorMessage(event) {
  const code = event.error?.code;
  const message = event.message ?? event.error?.message ?? "Call failed";
  return code ? `${code}: ${message}` : message;
}

function waitForControlEvent(type) {
  const socket = controlSocket;
  return new Promise((resolve, reject) => {
    const finish = (callback, value) => {
      socket.removeEventListener("message", onMessage);
      callback(value);
    };
    const onMessage = ({ data }) => {
      try {
        const event = JSON.parse(data);
        if (event.type === type) {
          finish(resolve, event);
        } else if (
          event.type === "proxy.error" ||
          event.type === "rtc.call.error"
        ) {
          finish(reject, new Error(errorMessage(event)));
        }
      } catch (error) {
        finish(reject, error);
      }
    };
    socket.addEventListener("message", onMessage);
    socket.addEventListener(
      "close",
      () => reject(new Error("The control WebSocket closed.")),
      { once: true },
    );
  });
}

async function startCall() {
  startButton.disabled = true;
  showStatus("Connecting control channel");

  // 1. Open the authenticated control channel through the backend.
  const protocol = location.protocol === "https:" ? "wss:" : "ws:";
  controlSocket = new WebSocket(`${protocol}//${location.host}/voice`);
  const socket = controlSocket;
  socket.onclose = () => {
    if (controlSocket === socket) stopCall("The control WebSocket closed.");
  };
  await waitForControlEvent("proxy.ready");

  // 2. Create the peer connection and play remote audio.
  const peer = new RTCPeerConnection();
  peerConnection = peer;
  const remoteStream = new MediaStream();
  remoteAudio.srcObject = remoteStream;
  peer.ontrack = ({ track }) => remoteStream.addTrack(track);
  peer.onconnectionstatechange = () => {
    if (peerConnection !== peer) return;
    showStatus(`Media: ${peer.connectionState}`);
    if (peer.connectionState === "failed") stopCall("Media connection failed.");
  };

  // 3. Add microphone input and the required data channel.
  microphoneStream = await navigator.mediaDevices.getUserMedia({ audio: true });
  microphoneStream
    .getTracks()
    .forEach((track) => peer.addTrack(track, microphoneStream));
  dataChannel = peer.createDataChannel("voice-live-events");
  dataChannel.onmessage = ({ data }) => {
    console.log("Voice agent event:", JSON.parse(data).type);
  };

  // 4. Create and send the SDP offer.
  const offer = await peer.createOffer();
  await peer.setLocalDescription(offer);
  await new Promise((resolve) => {
    const finish = () => {
      peer.onicegatheringstatechange = null;
      resolve();
    };
    peer.onicegatheringstatechange = () => {
      if (peer.iceGatheringState === "complete") finish();
    };
    if (peer.iceGatheringState === "complete") finish();
    else setTimeout(finish, 3000);
  });

  const answerPromise = waitForControlEvent("rtc.call.sdp.created");
  controlSocket.send(
    JSON.stringify({
      type: "rtc.call.sdp.create",
      sdp_offer: peer.localDescription.sdp,
    }),
  );
  showStatus("Waiting for SDP answer");

  // 5. Apply the SDP answer to start media.
  const answer = await answerPromise;
  await peer.setRemoteDescription({
    type: "answer",
    sdp: answer.sdp_answer,
  });
  controlSocket.onmessage = ({ data }) => {
    const event = JSON.parse(data);
    if (event.type === "rtc.call.error") stopCall(errorMessage(event));
  };
  stopButton.disabled = false;
  showStatus("Connecting media");
}

function stopCall(message = "Disconnected") {
  const socket = controlSocket;
  controlSocket = undefined;
  dataChannel?.close();
  dataChannel = undefined;
  microphoneStream?.getTracks().forEach((track) => track.stop());
  microphoneStream = undefined;
  peerConnection?.close();
  peerConnection = undefined;
  socket?.close(1000, "Call ended");
  remoteAudio.srcObject = null;
  startButton.disabled = false;
  stopButton.disabled = true;
  showStatus(message);
}

startButton.onclick = () =>
  startCall().catch((error) => stopCall(error.message));
stopButton.onclick = () => stopCall();
```

### Step 4: Start a call

1. In the shell where you set the environment variables, start the backend.

    ```bash
    node server.mjs
    ```
2. Open `http://localhost:3000` in the browser.
3. Select **Start call**, allow microphone access, and wait for `Media: connected`.
4. Speak to the agent and listen to its response. If audio doesn't play, select play on the audio control.
5. Select **End call** to release the microphone and close the connections.

Note

WebRTC changes the connection transport, but existing voice-agent tracing, monitoring, evaluation, and stored-conversation workflows continue to work. See [Voice agent tracing, monitoring, and evaluation](../concepts/voice-agent-observability.md).

## Preview limits

| Control relay limit | Value | What to do |
| --- | --- | --- |
| Session duration | One hour | Start a new session when the relay closes. |
| Control-channel idle time | Five minutes | Keep the session active through supported control events, or start a new session after an idle close. |
| Reassembled control frame | 256 KiB | Keep SDP and JSON control messages below the limit. An oversized frame closes with WebSocket code `1009`. |

Network and browser policies can end media earlier.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `401` or `403` | Check the token scope (`https://ai.azure.com/.default`) and permission to invoke the agent. |
| `404` | Check WebRTC preview availability, `transport=webrtc`, and the agent name. |
| `rtc.call.error` | Read `error.code` and `error.message`; `missing_sdp` means an absent or empty offer. Start a new session after a terminal error. |
| Stuck at `connecting` | Check ICE candidates, firewall rules, and STUN/TURN configuration. |
| Agent can't hear you | Check microphone permission, the input device, and the local audio track. |
| No agent audio | Check the remote audio track and select play on the audio control. |