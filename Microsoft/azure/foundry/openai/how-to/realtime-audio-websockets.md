# Use the GPT Realtime API via WebSockets - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio-websockets

Azure OpenAI GPT Realtime API for speech and audio offers access to models which support low-latency, "speech in, speech out" conversational interactions, translations or transcriptions.

You can use the Realtime API via WebRTC, SIP, or WebSocket to send audio input to the model and receive audio responses in real time.

Follow the instructions in this article to get started with the Realtime API via WebSockets. Use the Realtime API via WebSockets in server-to-server scenarios or when you want to modify or filter outputs before forwarding them to a user.

Tip

In most cases, use the [Realtime API via WebRTC](realtime-audio-webrtc.md) for real-time audio streaming in client-side applications such as a web application or mobile app. WebRTC is designed for low-latency, real-time audio streaming and is the best choice for most scenarios.

Please see [Realtime API for speech and audio](realtime-audio.md) for a general overview on Realtime API, including a list of supported models and protocols.

## Connection and authentication

The Realtime API (via `/realtime`) is built on [the WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) to facilitate fully asynchronous streaming communication between the end user and model.

The Realtime API is accessed via a secure WebSocket connection to the `/realtime` endpoint of your Azure OpenAI resource.

You can construct a full request URI by concatenating:

- The secure WebSocket (`wss://`) protocol.
- Your Azure OpenAI resource endpoint hostname, for example, `my-aoai-resource.openai.azure.com`
- The `openai/v1/realtime` API path.
- A `model` query string parameter with the name of your deployed realtime model.

The following example is a well-constructed `/realtime` request URI:

```http
wss://my-eastus2-openai-resource.openai.azure.com/openai/v1/realtime?model=gpt-realtime-deployment-name
```

Note

Use the `/openai/v1/realtime` path with `model=` as the query parameter. Don't include an `api-version` parameter.

To authenticate:

- **Microsoft Entra** (recommended): Use token-based authentication with the `/realtime` API for an Azure OpenAI resource with managed identity enabled. Apply a retrieved authentication token using a `Bearer` token with the `Authorization` header.
- **API key**: An `api-key`can be provided in one of two ways:
    - Using an `api-key` connection header on the pre-handshake connection. This option isn't available in a browser environment.
    - Using an `api-key` query string parameter on the request URI. Query string parameters are encrypted when using HTTPS/WSS.

## Prerequisites

Before you can use GPT real-time audio, you need:

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Microsoft Foundry resource. Create the resource in one of the [supported regions](realtime-audio.md#supported-models). For setup steps, see [Create a Microsoft Foundry resource](https://learn.microsoft.com/en-us/azure/ai-services/multi-service-resource?pivots=azportal).
- A deployment of a GPT realtime model in a supported region as described in the [supported models](realtime-audio.md#supported-models)section of the overview.
    - In the Foundry portal, open your project and navigate to **Build** &gt; **Catalog** &gt; **Model Catalog**. Search for the model you want, and select **Deploy** on the model page.
- **Required libraries**:
    - Python: `pip install websockets azure-identity`
    - JavaScript/Node.js: `npm install ws @azure/identity`

## Realtime API via WebSockets architecture

Once the WebSocket connection session to `/realtime` is established and authenticated, the functional interaction takes place via events for sending and receiving WebSocket messages. These events each take the form of a JSON object.

[![Diagram of the Realtime API authentication and connection sequence.](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/realtime-api-sequence.png)](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/realtime-api-sequence.png#lightbox)

Events can be sent and received in parallel and applications should generally handle them both concurrently and asynchronously.

- A client-side caller establishes a connection to `/realtime`, which starts a new [`session`](../realtime-audio-reference.md).
- A `session` automatically creates a default `conversation`. Multiple concurrent conversations aren't supported.
- The `conversation` accumulates input signals until a `response` is started, either via a direct event by the caller or automatically by voice activity detection (VAD).
- Each `response` consists of one or more `items`, which can encapsulate messages, function calls, and other information.
- Each message `item` has `content_part`, allowing multiple modalities (text and audio) to be represented across a single item.
- The `session` manages configuration of caller input handling (for example, user audio) and common output generation handling.
- Each caller-initiated [`response.create`](../realtime-audio-reference.md) can override some of the output [`response`](../realtime-audio-reference.md) behavior, if desired.
- Server-created `item` and the `content_part` in messages can be populated asynchronously and in parallel. For example, receiving audio, text, and function information concurrently in a round robin fashion.

::: zone pivot="programming-language-javascript"

## SDK Setup (JavaScript)

To set up a project with the `openai` JavaScript SDK, follow the steps below.

### Language-specific prerequisites

- [Node.js LTS or ESM support.](https://nodejs.org/)

### Set up

1. Create a new folder `realtime-audio-quickstart-js` and go to the quickstart folder with the following command:

    ```bash
    mkdir realtime-audio-quickstart-js && cd realtime-audio-quickstart-js
    ```
2. Create the `package.json` with the following command:

    ```bash
    npm init -y
    ```
3. Update the `type` to `module` in `package.json` with the following command:

    ```bash
    npm pkg set type=module
    ```
4. Install the OpenAI client library for JavaScript with:

    ```bash
    npm install openai
    ```
5. Install the `ws` package, which is required for WebSocket support:

    ```bash
    npm install ws
    ```
6. For the **recommended** keyless authentication with Microsoft Entra ID, install the `@azure/identity` package with:

    ```bash
    npm install @azure/identity
    ```

### Retrieve resource information

You need to retrieve the following information to authenticate your application with your Azure OpenAI resource:

# [Microsoft Entra ID](#tab/keyless)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [keyless authentication](https://learn.microsoft.com/en-us/azure/ai-services/authentication) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

# [API key](#tab/api-key)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_API_KEY` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. You can use either `KEY1` or `KEY2`. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [finding API keys](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

Important

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If you use an API key, store it securely in Azure Key Vault. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](https://learn.microsoft.com/en-us/azure/ai-services/authentication).

---

Caution

To use the recommended keyless authentication with the SDK, make sure that the `AZURE_OPENAI_API_KEY` environment variable isn't set.

## Text-to-text example (JavaScript)

# [Microsoft Entra ID](#tab/keyless)
1. Create the `index.js` file with the following code:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { DefaultAzureCredential, getBearerTokenProvider } from '@azure/identity';
    import { OpenAIRealtimeError } from 'openai/realtime/internal-base';
    
    let isCreated = false;
    let isConfigured = false;
    let responseDone = false;
    
    // Set this to false, if you want to continue receiving events after an error is received.
    const throwOnError = true;
    
    async function main() {
        // The endpoint of your Azure OpenAI resource is required. You can set it in the AZURE_OPENAI_ENDPOINT
        // environment variable or replace the default value below.
        // You can find it in the Microsoft Foundry portal in the Overview page of your Azure OpenAI resource.
        // Example: https://{your-resource}.openai.azure.com
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, "") + '/openai/v1';
    
        // The deployment name of your Azure OpenAI model is required. You can set it in the AZURE_OPENAI_DEPLOYMENT_NAME
        // environment variable or replace the default value below.
        // You can find it in the Foundry portal in the "Models + endpoints" page of your Azure OpenAI resource.
        // Example: gpt-realtime
        const deploymentName = process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
    
        // Keyless authentication
        const credential = new DefaultAzureCredential();
        const scope = 'https://ai.azure.com/.default';
        const azureADTokenProvider = getBearerTokenProvider(credential, scope);
        const token = await azureADTokenProvider();
    
        // The APIs are compatible with the OpenAI client library.
        // You can use the OpenAI client library to access the Azure OpenAI APIs.
        // Make sure to set the baseURL and apiKey to use the Azure OpenAI endpoint and token.
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName
        });
    
        realtimeClient.on('error', (receivedError) => receiveError(receivedError));
        realtimeClient.on('session.created', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('session.updated', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('response.output_text.delta', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('response.done', (receivedEvent) => receiveEvent(receivedEvent));
    
        console.log('Waiting for events...');
        while (!isCreated) {
            console.log('Waiting for session.created event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is created, configure it to use text only.
        const sessionConfig = {
            'type': 'realtime',
            'instructions': 'You are a helpful assistant. You respond by text.',
            'output_modalities': ['text']
        };
    
        realtimeClient.send({
            'type': 'session.update',
            'session': sessionConfig
        });
        while (!isConfigured) {
            console.log('Waiting for session.updated event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is configured, data can be sent to the session.    
        realtimeClient.send({
            'type': 'conversation.item.create',
            'item': {
                'type': 'message',
                'role': 'user',
                'content': [{
                    type: 'input_text',
                    text: 'Please assist the user.'
                }
                ]
            }
        });
    
        realtimeClient.send({
            type: 'response.create'
        });

        // While waiting for the session to finish, the events can be handled in the event handlers.
        // In this example, we just wait for the first response.done event.
        while (!responseDone) {
            console.log('Waiting for response.done event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        console.log('The sample completed successfully.');
        realtimeClient.close();
    }
    
    function receiveError(err) {
        if (err instanceof OpenAIRealtimeError) {
            console.error('Received an error event.');
            console.error(`Message: ${err.cause.message}`);
            console.error(`Stack: ${err.cause.stack}`);
        }
    
        if (throwOnError) {
            throw err;
        }
    }
    
    function receiveEvent(event) {
        console.log(`Received an event: ${event.type}`);
    
        switch (event.type) {
            case 'session.created':
                console.log(`Session ID: ${event.session.id}`);
                isCreated = true;
                break;
            case 'session.updated':
                console.log(`Session ID: ${event.session.id}`);
                isConfigured = true;
                break;
            case 'response.output_text.delta':
                console.log(`Text delta: ${event.delta}`);
                break;
            case 'response.done':
                console.log(`Response ID: ${event.response.id}`);
                console.log(`The final response is: ${event.response.output[0].content[0].text}`);
                responseDone = true;
                break;
            default:
                console.warn(`Unhandled event type: ${event.type}`);
        }
    }
    
    main().catch((err) => {
        console.error('The sample encountered an error:', err);
    });
    export {
        main
    };
    ```
2. Sign in to Azure with the following command:

    ```bash
    az login
    ```
3. Run the JavaScript file.

    ```bash
    node index.js
    ```

# [API key](#tab/api-key)
1. Create the `index.js` file with the following code:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { OpenAIRealtimeError } from 'openai/realtime/internal-base';
    
    let isCreated = false;
    let isConfigured = false;
    let responseDone = false;
    
    // Set this to false, if you want to continue receiving events after an error is received.
    const throwOnError = true;
    
    async function main() {
        // The endpoint of your Azure OpenAI resource is required. You can set it in the AZURE_OPENAI_ENDPOINT
        // environment variable or replace the default value below.
        // You can find it in the Foundry portal in the Overview page of your Azure OpenAI resource.
        // Example: https://{your-resource}.openai.azure.com
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, "") + '/openai/v1';
    
        // The deployment name of your Azure OpenAI model is required. You can set it in the AZURE_OPENAI_DEPLOYMENT_NAME
        // environment variable or replace the default value below.
        // You can find it in the Foundry portal in the "Models + endpoints" page of your Azure OpenAI resource.
        // Example: gpt-realtime
        const deploymentName = process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
    
        // API Key of your Azure OpenAI resource is required. You can set it in the AZURE_OPENAI_API_KEY
        // environment variable or replace the default value below.
        // You can find it in the Foundry portal in the Overview page of your Azure OpenAI resource.
        const token = process.env.AZURE_OPENAI_API_KEY || '<Your API Key>';
    
        // The APIs are compatible with the OpenAI client library.
        // You can use the OpenAI client library to access the Azure OpenAI APIs.
        // Make sure to set the baseURL and apiKey to use the Azure OpenAI endpoint and token.
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
    
        // Due to the current SDK limitation we need to explicitly
        // pass API key as Header
        const realtimeClient = await OpenAIRealtimeWS.create(
            openAIClient, 
            {
                model: deploymentName
            }
        );
    
        realtimeClient.on('error', (receivedError) => receiveError(receivedError));
        realtimeClient.on('session.created', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('session.updated', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('response.output_text.delta', (receivedEvent) => receiveEvent(receivedEvent));
        realtimeClient.on('response.done', (receivedEvent) => receiveEvent(receivedEvent));
    
        console.log('Waiting for events...');
        while (!isCreated) {
            console.log('Waiting for session.created event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is created, configure it to use text only.
        const sessionConfig = {
            'type': 'realtime',
            'instructions': 'You are a helpful assistant. You respond by text.',
            'output_modalities': ['text']
        };
    
        realtimeClient.send({
            'type': 'session.update',
            'session': sessionConfig
        });
        while (!isConfigured) {
            console.log('Waiting for session.updated event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is configured, data can be sent to the session.
        realtimeClient.send({
            'type': 'conversation.item.create',
            'item': {
                'type': 'message',
                'role': 'user',
                'content': [{
                    type: 'input_text',
                    text: 'Please assist the user.'
                }
                ]
            }
        });
    
        realtimeClient.send({
            type: 'response.create'
        });
    
        // While waiting for the session to finish, the events can be handled in the event handlers.
        // In this example, we just wait for the first response.done event.
        while (!responseDone) {
            console.log('Waiting for response.done event...');
            await new Promise((resolve) => setTimeout(resolve, 100));
        }
    
        console.log('The sample completed successfully.');
        realtimeClient.close();
    }
    
    function receiveError(err) {
        if (err instanceof OpenAIRealtimeError) {
            console.error('Received an error event.');
            console.error(`Message: ${err.cause.message}`);
            console.error(`Stack: ${err.cause.stack}`);
        }
    
        if (throwOnError) {
            throw err;
        }
    }
    
    function receiveEvent(event) {
        console.log(`Received an event: ${event.type}`);
    
        switch (event.type) {
            case 'session.created':
                console.log(`Session ID: ${event.session.id}`);
                isCreated = true;
                break;
            case 'session.updated':
                console.log(`Session ID: ${event.session.id}`);
                isConfigured = true;
                break;
            case 'response.output_text.delta':
                console.log(`Text delta: ${event.delta}`);
                break;
            case 'response.done':
                console.log(`Response ID: ${event.response.id}`);
                console.log(`The final response is: ${event.response.output[0].content[0].text}`);
                responseDone = true;
                break;
            default:
                console.warn(`Unhandled event type: ${event.type}`);
        }
    }
    
    main().catch((err) => {
        console.error('The sample encountered an error:', err);
    });
    export {
        main
    };
    ```
2. Run the JavaScript file.

    ```bash
    node index.js
    ```

---

Wait a few moments to get the response.

### Output

The script gets a response from the model and prints the transcript and audio data received.

The output will look similar to the following:

```console
Waiting for events...
Waiting for session.created event...
Received an event: session.created
Session ID: sess_EqDj5AEYZNPunY7H6clZU
Waiting for session.updated event...
Received an event: session.updated
Session ID: sess_EqDj5AEYZNPunY7H6clZU
Waiting for response.done event...
Received an event: response.output_text.delta
Text delta: Of
Received an event: response.output_text.delta
Text delta:  course
Received an event: response.output_text.delta
Text delta: ,
Received an event: response.output_text.delta
Text delta:  I
Received an event: response.output_text.delta
Text delta: ’m
Received an event: response.output_text.delta
Text delta:  here
Received an event: response.output_text.delta
Text delta:  to
Waiting for response.done event...
Received an event: response.output_text.delta
Text delta:  help
Received an event: response.output_text.delta
Text delta: .
Received an event: response.output_text.delta
Text delta:  What
Received an event: response.output_text.delta
Text delta:  do
Received an event: response.output_text.delta
Text delta:  you
Received an event: response.output_text.delta
Text delta:  need
Received an event: response.output_text.delta
Text delta:  assistance
Received an event: response.output_text.delta
Text delta:  with
Received an event: response.output_text.delta
Text delta: ?
Received an event: response.done
Response ID: resp_EqDj56hPFoRpGh1P7J8mN
The final response is: Of course, I’m here to help. What do you need assistance with?
The sample completed successfully.
```

## Audio-to-audio example (JavaScript)

The Realtime API's primary use case is "speech in, speech out" voice conversations. This section shows how to send audio input from a file and receive audio output.

To run this sample, you need an audio file in **PCM16 format at 24kHz mono**. You can convert an existing audio file using FFmpeg:

```bash
ffmpeg -i input.wav -ar 24000 -ac 1 -f s16le input.pcm
```

# [Microsoft Entra ID](#tab/keyless)
1. Create the `audio-in-audio-out.js` file with the following code:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { DefaultAzureCredential, getBearerTokenProvider } from '@azure/identity';
    import fs from 'fs';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, "") + '/openai/v1';
        const deploymentName = process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
    
        // Keyless authentication
        const credential = new DefaultAzureCredential();
        const scope = 'https://ai.azure.com/.default';
        const azureADTokenProvider = getBearerTokenProvider(credential, scope);
        const token = await azureADTokenProvider();
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
    
        const inputAudioFile = 'input.pcm';
        const outputAudioFile = 'output.pcm';
        let outputAudio = Buffer.alloc(0);
        let isConfigured = false;
        let responseDone = false;
    
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName
        });
    
        realtimeClient.on('session.updated', () => {
            console.log('Session configured for audio input/output.');
            isConfigured = true;
        });
    
        realtimeClient.on('response.audio.delta', (event) => {
            const audioChunk = Buffer.from(event.delta, 'base64');
            outputAudio = Buffer.concat([outputAudio, audioChunk]);
        });
    
        realtimeClient.on('response.audio_transcript.delta', (event) => {
            process.stdout.write(event.delta);
        });
    
        realtimeClient.on('conversation.item.input_audio_transcription.completed', (event) => {
            console.log(`\n[User said]: ${event.transcript}`);
        });
    
        realtimeClient.on('response.done', () => {
            responseDone = true;
        });
    
        realtimeClient.on('error', (err) => {
            console.error('Error:', err);
        });
    
        // Wait for session to be created
        await new Promise(resolve => setTimeout(resolve, 500));
    
        // Configure session for audio
        realtimeClient.send({
            type: 'session.update',
            session: {
                instructions: 'You are a helpful assistant. Respond conversationally.',
                input_audio_format: 'pcm16',
                output_audio_format: 'pcm16',
                input_audio_transcription: { model: 'whisper-1' },
                turn_detection: {
                    type: 'server_vad',
                    threshold: 0.5,
                    prefix_padding_ms: 300,
                    silence_duration_ms: 500,
                    create_response: true,
                },
                voice: 'alloy',
            }
        });
    
        while (!isConfigured) {
            await new Promise(resolve => setTimeout(resolve, 100));
        }
    
        // Read and send audio file in chunks
        console.log(`Reading audio from ${inputAudioFile}...`);
        const audioData = fs.readFileSync(inputAudioFile);
    
        const chunkSize = 4800; // 100ms of audio at 24kHz, 16-bit
        for (let i = 0; i < audioData.length; i += chunkSize) {
            const chunk = audioData.slice(i, i + chunkSize);
            realtimeClient.send({
                type: 'input_audio_buffer.append',
                audio: chunk.toString('base64')
            });
            await new Promise(resolve => setTimeout(resolve, 50));
        }
    
        console.log('Audio sent. Waiting for response...');
    
        // Commit the audio buffer
        realtimeClient.send({ type: 'input_audio_buffer.commit' });
    
        // Wait for response to complete
        while (!responseDone) {
            await new Promise(resolve => setTimeout(resolve, 100));
        }
    
        // Save output audio
        if (outputAudio.length > 0) {
            fs.writeFileSync(outputAudioFile, outputAudio);
            console.log(`\n\nSaved ${outputAudio.length} bytes of audio to ${outputAudioFile}`);
            console.log('Play with: ffplay -f s16le -ar 24000 -ac 1 output.pcm');
        }
    
        realtimeClient.close();
    }
    
    main().catch(console.error);
    ```
2. Sign in to Azure:

    ```bash
    az login
    ```
3. Run the JavaScript file:

    ```bash
    node audio-in-audio-out.js
    ```

# [API key](#tab/api-key)
1. Create the `audio-in-audio-out.js` file with the following code:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import fs from 'fs';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, "") + '/openai/v1';
        const deploymentName = process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
        const token = process.env.AZURE_OPENAI_API_KEY || '<Your API Key>';
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
    
        const inputAudioFile = 'input.pcm';
        const outputAudioFile = 'output.pcm';
        let outputAudio = Buffer.alloc(0);
        let isConfigured = false;
        let responseDone = false;
    
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName,
            options: {
                headers: { "api-key": token }
            }
        });
    
        realtimeClient.on('session.updated', () => {
            console.log('Session configured for audio input/output.');
            isConfigured = true;
        });
    
        realtimeClient.on('response.audio.delta', (event) => {
            const audioChunk = Buffer.from(event.delta, 'base64');
            outputAudio = Buffer.concat([outputAudio, audioChunk]);
        });
    
        realtimeClient.on('response.audio_transcript.delta', (event) => {
            process.stdout.write(event.delta);
        });
    
        realtimeClient.on('conversation.item.input_audio_transcription.completed', (event) => {
            console.log(`\n[User said]: ${event.transcript}`);
        });
    
        realtimeClient.on('response.done', () => {
            responseDone = true;
        });
    
        realtimeClient.on('error', (err) => {
            console.error('Error:', err);
        });
    
        // Wait for session to be created
        await new Promise(resolve => setTimeout(resolve, 500));
    
        // Configure session for audio
        realtimeClient.send({
            type: 'session.update',
            session: {
                instructions: 'You are a helpful assistant. Respond conversationally.',
                input_audio_format: 'pcm16',
                output_audio_format: 'pcm16',
                input_audio_transcription: { model: 'whisper-1' },
                turn_detection: {
                    type: 'server_vad',
                    threshold: 0.5,
                    prefix_padding_ms: 300,
                    silence_duration_ms: 500,
                    create_response: true,
                },
                voice: 'alloy',
            }
        });
    
        while (!isConfigured) {
            await new Promise(resolve => setTimeout(resolve, 100));
        }
    
        // Read and send audio file in chunks
        console.log(`Reading audio from ${inputAudioFile}...`);
        const audioData = fs.readFileSync(inputAudioFile);
    
        const chunkSize = 4800; // 100ms of audio at 24kHz, 16-bit
        for (let i = 0; i < audioData.length; i += chunkSize) {
            const chunk = audioData.slice(i, i + chunkSize);
            realtimeClient.send({
                type: 'input_audio_buffer.append',
                audio: chunk.toString('base64')
            });
            await new Promise(resolve => setTimeout(resolve, 50));
        }
    
        console.log('Audio sent. Waiting for response...');
    
        // Commit the audio buffer
        realtimeClient.send({ type: 'input_audio_buffer.commit' });
    
        // Wait for response to complete
        while (!responseDone) {
            await new Promise(resolve => setTimeout(resolve, 100));
        }
    
        // Save output audio
        if (outputAudio.length > 0) {
            fs.writeFileSync(outputAudioFile, outputAudio);
            console.log(`\n\nSaved ${outputAudio.length} bytes of audio to ${outputAudioFile}`);
            console.log('Play with: ffplay -f s16le -ar 24000 -ac 1 output.pcm');
        }
    
        realtimeClient.close();
    }
    
    main().catch(console.error);
    ```
2. Run the JavaScript file:

    ```bash
    node audio-in-audio-out.js
    ```

---

The script transcribes your audio input, generates a response, and saves the audio output to `output.pcm`. You can play the output audio with FFplay or convert it to another format with FFmpeg.

## Transcription example (JavaScript)

This example streams `input.pcm` and prints the transcript without generating a response. Use PCM16 audio at 24 kHz mono, as in the audio-to-audio example.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime transcription model deployment name. This model doesn't support voice activity detection, so the example commits the audio buffer explicitly.

# [Microsoft Entra ID](#tab/keyless)
1. Create `transcription.js`:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import { readFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-whisper';
        const token = await getBearerTokenProvider(
            new DefaultAzureCredential(), 'https://ai.azure.com/.default'
        )();
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const realtime = await OpenAIRealtimeWS.create(client, {
            intent: 'transcription',
        });
    
        try {
            await new Promise((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            type: 'transcription',
                            audio: { input: {
                                format: { type: 'audio/pcm', rate: 24000 },
                                transcription: {
                                    model: deploymentName, language: 'en',
                                },
                                turn_detection: null,
                            } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Send 100 ms chunks, then flush the transcript.
                        for (let i = 0; i < audio.length; i += 4800) {
                            realtime.send({
                                type: 'input_audio_buffer.append',
                                audio: audio.subarray(i, i + 4800)
                                    .toString('base64'),
                            });
                            await setTimeout(100);
                        }
                        realtime.send({ type: 'input_audio_buffer.commit' });
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on(
                    'conversation.item.input_audio_transcription.delta',
                    (event) => {
                        if (event.delta) process.stdout.write(event.delta);
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.completed',
                    (event) => {
                        if (!event.transcript.trim()) {
                            reject(new Error('The transcript is empty.'));
                            return;
                        }
                        console.log(`\nFinal transcript: ${event.transcript}`);
                        resolve();
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.failed',
                    (event) => reject(new Error(event.error.message))
                );
            });
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Sign in with `az login`, then run:

    ```shell
    node transcription.js
    ```

# [API key](#tab/api-key)
1. Create `transcription.js`:

    ```javascript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { readFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-whisper';
        const token = process.env.AZURE_OPENAI_API_KEY;
        if (!token) throw new Error('Set AZURE_OPENAI_API_KEY.');
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const realtime = await OpenAIRealtimeWS.create(client, {
            intent: 'transcription',
        });
    
        try {
            await new Promise((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            type: 'transcription',
                            audio: { input: {
                                format: { type: 'audio/pcm', rate: 24000 },
                                transcription: {
                                    model: deploymentName, language: 'en',
                                },
                                turn_detection: null,
                            } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Send 100 ms chunks, then flush the transcript.
                        for (let i = 0; i < audio.length; i += 4800) {
                            realtime.send({
                                type: 'input_audio_buffer.append',
                                audio: audio.subarray(i, i + 4800)
                                    .toString('base64'),
                            });
                            await setTimeout(100);
                        }
                        realtime.send({ type: 'input_audio_buffer.commit' });
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on(
                    'conversation.item.input_audio_transcription.delta',
                    (event) => {
                        if (event.delta) process.stdout.write(event.delta);
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.completed',
                    (event) => {
                        if (!event.transcript.trim()) {
                            reject(new Error('The transcript is empty.'));
                            return;
                        }
                        console.log(`\nFinal transcript: ${event.transcript}`);
                        resolve();
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.failed',
                    (event) => reject(new Error(event.error.message))
                );
            });
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Run:

    ```shell
    node transcription.js
    ```

---

Change the `language` hint from `en` to match your input audio.

## Translation example (JavaScript)

This example streams English audio from `input.pcm`, prints the Spanish translation, and saves translated speech to `translated.pcm`. Use PCM16 audio at 24 kHz mono.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime translation model deployment name.

# [Microsoft Entra ID](#tab/keyless)
1. Create `translation.js`:

    ```javascript
    import OpenAI from 'openai';
    import {
        OpenAIRealtimeTranslationWS
    } from 'openai/realtime/translations/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import { readFileSync, writeFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-translate';
        const token = await getBearerTokenProvider(
            new DefaultAzureCredential(), 'https://ai.azure.com/.default'
        )();
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const output = [];
        let transcript = '';
        const realtime = await OpenAIRealtimeTranslationWS.create(client, {
            model: deploymentName,
        });
    
        try {
            await new Promise((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            audio: { output: { language: 'es' } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Translation consumes 200 ms audio frames.
                        for (let i = 0; i < audio.length; i += 9600) {
                            realtime.send({
                                type: 'session.input_audio_buffer.append',
                                audio: audio.subarray(i, i + 9600)
                                    .toString('base64'),
                            });
                            await setTimeout(200);
                        }
                        // Flush pending output before closing.
                        realtime.session.close();
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on('session.output_transcript.delta', (event) => {
                    transcript += event.delta;
                    process.stdout.write(event.delta);
                });
                realtime.on('session.output_audio.delta', (event) => {
                    output.push(Buffer.from(event.delta, 'base64'));
                });
                realtime.on('session.closed', () => {
                    if (!transcript.trim() || !output.length) {
                        reject(new Error('Missing translated text or audio.'));
                        return;
                    }
                    resolve();
                });
            });
            const translated = Buffer.concat(output);
            writeFileSync('translated.pcm', translated);
            console.log(`\nSaved ${translated.length} bytes to translated.pcm`);
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Sign in with `az login`, then run:

    ```shell
    node translation.js
    ```

# [API key](#tab/api-key)
1. Create `translation.js`:

    ```javascript
    import OpenAI from 'openai';
    import {
        OpenAIRealtimeTranslationWS
    } from 'openai/realtime/translations/ws';
    import { readFileSync, writeFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main() {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-translate';
        const token = process.env.AZURE_OPENAI_API_KEY;
        if (!token) throw new Error('Set AZURE_OPENAI_API_KEY.');
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const output = [];
        let transcript = '';
        const realtime = await OpenAIRealtimeTranslationWS.create(client, {
            model: deploymentName,
        });
    
        try {
            await new Promise((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            audio: { output: { language: 'es' } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Translation consumes 200 ms audio frames.
                        for (let i = 0; i < audio.length; i += 9600) {
                            realtime.send({
                                type: 'session.input_audio_buffer.append',
                                audio: audio.subarray(i, i + 9600)
                                    .toString('base64'),
                            });
                            await setTimeout(200);
                        }
                        // Flush pending output before closing.
                        realtime.session.close();
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on('session.output_transcript.delta', (event) => {
                    transcript += event.delta;
                    process.stdout.write(event.delta);
                });
                realtime.on('session.output_audio.delta', (event) => {
                    output.push(Buffer.from(event.delta, 'base64'));
                });
                realtime.on('session.closed', () => {
                    if (!transcript.trim() || !output.length) {
                        reject(new Error('Missing translated text or audio.'));
                        return;
                    }
                    resolve();
                });
            });
            const translated = Buffer.concat(output);
            writeFileSync('translated.pcm', translated);
            console.log(`\nSaved ${translated.length} bytes to translated.pcm`);
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Run:

    ```shell
    node translation.js
    ```

---

Change `audio.output.language` from `es` to your target language. The script waits for `session.closed` to include the final translated audio.

Play the output:

```shell
ffplay -nodisp -autoexit -f s16le -sample_rate 24000 -ch_layout mono translated.pcm
```

::: zone-end

::: zone pivot="programming-language-python"

## SDK setup (Python)

To set up a project with the `openai` Python SDK, follow these steps.

### Language-specific prerequisites

- [Python 3.10 or later](https://www.python.org/).

### Microsoft Entra ID prerequisites

For the recommended keyless authentication with Microsoft Entra ID, you need to:

- Install the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli).
- Assign the **Cognitive Services OpenAI User** role to your user account. You can assign roles in the Azure portal under **Access control (IAM)** &gt; **Add role assignment**.

### Set up

1. Create a new folder `realtime-audio-quickstart-py` and go to the quickstart folder:

    ```bash
    mkdir realtime-audio-quickstart-py && cd realtime-audio-quickstart-py
    ```
2. Create and activate a virtual environment:

# [Windows](#tab/windows)
```shell
    py -3 -m venv .venv
    .venv\Scripts\activate
    ```

# [Linux](#tab/linux)
```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

# [macOS](#tab/macos)
```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

---

    Use `deactivate` to exit the virtual environment.
3. Install the OpenAI Python client library with WebSocket support:

    ```shell
    python -m pip install "openai[realtime]"
    ```
4. For the recommended keyless authentication with Microsoft Entra ID, install the `azure-identity` package:

    ```shell
    python -m pip install azure-identity
    ```

### Retrieve resource information

You need to retrieve the following information to authenticate your application with your Azure OpenAI resource:

# [Microsoft Entra ID](#tab/keyless)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [keyless authentication](https://learn.microsoft.com/en-us/azure/ai-services/authentication) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

# [API key](#tab/api-key)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_API_KEY` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. You can use either `KEY1` or `KEY2`. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [finding API keys](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

Important

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If you use an API key, store it securely in Azure Key Vault. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](https://learn.microsoft.com/en-us/azure/ai-services/authentication).

---

Caution

To use the recommended keyless authentication with the SDK, make sure that the `AZURE_OPENAI_API_KEY` environment variable isn't set.

## Text-to-text example (Python)

This example sends a text message, prints streamed text deltas, and displays the final response.

# [Microsoft Entra ID](#tab/keyless)
1. Create the `index.py` file with the following code:

    ```python
    import asyncio
    import os
    
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        async with client.realtime.connect(model=deployment_name) as connection:
            print("Waiting for events...")
            async for event in connection:
                if event.type == "session.created":
                    print(f"Received an event: {event.type}")
                    print(f"Session ID: {event.session.id}")
                    await connection.session.update(session={
                        "type": "realtime",
                        "instructions": (
                            "You are a helpful assistant. You respond by text."
                        ),
                        "output_modalities": ["text"],
                    })
                elif event.type == "session.updated":
                    print(f"Received an event: {event.type}")
                    print(f"Session ID: {event.session.id}")
                    await connection.conversation.item.create(item={
                        "type": "message",
                        "role": "user",
                        "content": [{
                            "type": "input_text",
                            "text": "Please assist the user.",
                        }],
                    })
                    await connection.response.create()
                elif event.type == "response.output_text.delta":
                    print(f"Received an event: {event.type}")
                    print(f"Text delta: {event.delta}")
                elif event.type == "response.done":
                    if event.response.status != "completed":
                        raise RuntimeError(
                            f"Response failed: {event.response.status_details}"
                        )
                    text = "".join(
                        content.text
                        for item in event.response.output
                        if item.type == "message"
                        for content in item.content
                        if content.type == "output_text"
                    )
                    if not text:
                        raise RuntimeError("The response contains no text.")
                    print(f"Received an event: {event.type}")
                    print(f"Response ID: {event.response.id}")
                    print(f"The final response is: {text}")
                    print("The sample completed successfully.")
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError("The connection closed before a response.")

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            async with AsyncOpenAI(
                websocket_base_url=base_url, api_key=token_provider()
            ) as client:
                await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Sign in to Azure:

    ```shell
    az login
    ```
3. Run the Python file:

    ```shell
    python index.py
    ```

# [API key](#tab/api-key)
1. Create the `index.py` file with the following code:

    ```python
    import asyncio
    import os
    
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        async with client.realtime.connect(model=deployment_name) as connection:
            print("Waiting for events...")
            async for event in connection:
                if event.type == "session.created":
                    print(f"Received an event: {event.type}")
                    print(f"Session ID: {event.session.id}")
                    await connection.session.update(session={
                        "type": "realtime",
                        "instructions": (
                            "You are a helpful assistant. You respond by text."
                        ),
                        "output_modalities": ["text"],
                    })
                elif event.type == "session.updated":
                    print(f"Received an event: {event.type}")
                    print(f"Session ID: {event.session.id}")
                    await connection.conversation.item.create(item={
                        "type": "message",
                        "role": "user",
                        "content": [{
                            "type": "input_text",
                            "text": "Please assist the user.",
                        }],
                    })
                    await connection.response.create()
                elif event.type == "response.output_text.delta":
                    print(f"Received an event: {event.type}")
                    print(f"Text delta: {event.delta}")
                elif event.type == "response.done":
                    if event.response.status != "completed":
                        raise RuntimeError(
                            f"Response failed: {event.response.status_details}"
                        )
                    text = "".join(
                        content.text
                        for item in event.response.output
                        if item.type == "message"
                        for content in item.content
                        if content.type == "output_text"
                    )
                    if not text:
                        raise RuntimeError("The response contains no text.")
                    print(f"Received an event: {event.type}")
                    print(f"Response ID: {event.response.id}")
                    print(f"The final response is: {text}")
                    print("The sample completed successfully.")
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError("The connection closed before a response.")

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        token = os.environ["AZURE_OPENAI_API_KEY"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        async with AsyncOpenAI(
            websocket_base_url=base_url,
            api_key=token,
            default_headers={"api-key": token},
        ) as client:
            await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Run the Python file:

    ```shell
    python index.py
    ```

---

Wait a few moments to get the response.

### Output

The script streams text deltas from the model and prints the final text response.

The output looks similar to the following:

```console
Waiting for events...
Received an event: session.created
Session ID: sess_EqE0hyplgsoNXKtze2wJD
Received an event: session.updated
Session ID: sess_EqE0hyplgsoNXKtze2wJD
Received an event: response.output_text.delta
Text delta: Of
Received an event: response.output_text.delta
Text delta:  course
Received an event: response.output_text.delta
Text delta: ,
Received an event: response.output_text.delta
Text delta:  I
Received an event: response.output_text.delta
Text delta: ’m
Received an event: response.output_text.delta
Text delta:  here
Received an event: response.output_text.delta
Text delta:  to
Received an event: response.output_text.delta
Text delta:  help
Received an event: response.output_text.delta
Text delta: .
Received an event: response.output_text.delta
Text delta:  Could
Received an event: response.output_text.delta
Text delta:  you
Received an event: response.output_text.delta
Text delta:  let
Received an event: response.output_text.delta
Text delta:  me
Received an event: response.output_text.delta
Text delta:  know
Received an event: response.output_text.delta
Text delta:  what
Received an event: response.output_text.delta
Text delta:  you
Received an event: response.output_text.delta
Text delta:  need
Received an event: response.output_text.delta
Text delta:  assistance
Received an event: response.output_text.delta
Text delta:  with
Received an event: response.output_text.delta
Text delta: ?
Received an event: response.done
Response ID: resp_EqE0hajnmRIPvF0DgUAyJ
The final response is: Of course, I’m here to help. Could you let me know what you need assistance with?
The sample completed successfully.
```

## Audio-to-audio example (Python)

This example sends audio input from a file, prints the response transcript, and saves the audio response to a file.

To run this sample, you need an audio file in **PCM16 format at 24 kHz mono**. You can convert an existing audio file with FFmpeg:

```shell
ffmpeg -i input.wav -ar 24000 -ac 1 -f s16le input.pcm
```

Place `input.pcm` in the folder where you run the sample. The sample uses server-side voice activity detection and adds trailing silence so that the service detects the end of the audio.

# [Microsoft Entra ID](#tab/keyless)
1. Create the `audio-in-audio-out.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
        output_audio_file = Path("output.pcm")
        output_audio = bytearray()
    
        async with client.realtime.connect(model=deployment_name) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "type": "realtime",
                        "instructions": (
                            "You are a helpful assistant. "
                            "Respond conversationally."
                        ),
                        "output_modalities": ["audio"],
                        "audio": {
                            "input": {
                                "transcription": {"model": "whisper-1"},
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                                "turn_detection": {
                                    "type": "server_vad",
                                    "threshold": 0.5,
                                    "prefix_padding_ms": 300,
                                    "silence_duration_ms": 500,
                                    "create_response": True,
                                    "interrupt_response": False,
                                },
                            },
                            "output": {
                                "voice": "alloy",
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                            },
                        },
                    })
                elif event.type == "session.updated":
                    print("Session configured for audio input/output.")
                    print(f"Reading audio from {input_audio_file}...")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 4800  # 100 ms of 24 kHz, 16-bit mono audio.
                    audio_data += b"\x00" * chunk_size * 10  # 1 s of silence.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.1)
                    print("Audio sent. Waiting for response...")
                elif event.type == "response.output_audio.delta":
                    output_audio.extend(base64.b64decode(event.delta))
                elif event.type == "response.output_audio_transcript.delta":
                    print(event.delta, end="", flush=True)
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.completed"
                ):
                    print(f"\n[User said]: {event.transcript}")
                elif event.type == "response.done":
                    if event.response.status != "completed":
                        raise RuntimeError(
                            f"Response failed: {event.response.status_details}"
                        )
                    if not output_audio:
                        raise RuntimeError("The response contains no audio.")
                    output_audio_file.write_bytes(output_audio)
                    print(
                        f"\n\nSaved {len(output_audio)} bytes of audio "
                        f"to {output_audio_file}"
                    )
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError("The connection closed before a response.")

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            async with AsyncOpenAI(
                websocket_base_url=base_url, api_key=token_provider()
            ) as client:
                await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Sign in to Azure:

    ```shell
    az login
    ```
3. Run the Python file:

    ```shell
    python audio-in-audio-out.py
    ```

# [API key](#tab/api-key)
1. Create the `audio-in-audio-out.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
        output_audio_file = Path("output.pcm")
        output_audio = bytearray()
    
        async with client.realtime.connect(model=deployment_name) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "type": "realtime",
                        "instructions": (
                            "You are a helpful assistant. "
                            "Respond conversationally."
                        ),
                        "output_modalities": ["audio"],
                        "audio": {
                            "input": {
                                "transcription": {"model": "whisper-1"},
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                                "turn_detection": {
                                    "type": "server_vad",
                                    "threshold": 0.5,
                                    "prefix_padding_ms": 300,
                                    "silence_duration_ms": 500,
                                    "create_response": True,
                                    "interrupt_response": False,
                                },
                            },
                            "output": {
                                "voice": "alloy",
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                            },
                        },
                    })
                elif event.type == "session.updated":
                    print("Session configured for audio input/output.")
                    print(f"Reading audio from {input_audio_file}...")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 4800  # 100 ms of 24 kHz, 16-bit mono audio.
                    audio_data += b"\x00" * chunk_size * 10  # 1 s of silence.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.1)
                    print("Audio sent. Waiting for response...")
                elif event.type == "response.output_audio.delta":
                    output_audio.extend(base64.b64decode(event.delta))
                elif event.type == "response.output_audio_transcript.delta":
                    print(event.delta, end="", flush=True)
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.completed"
                ):
                    print(f"\n[User said]: {event.transcript}")
                elif event.type == "response.done":
                    if event.response.status != "completed":
                        raise RuntimeError(
                            f"Response failed: {event.response.status_details}"
                        )
                    if not output_audio:
                        raise RuntimeError("The response contains no audio.")
                    output_audio_file.write_bytes(output_audio)
                    print(
                        f"\n\nSaved {len(output_audio)} bytes of audio "
                        f"to {output_audio_file}"
                    )
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError("The connection closed before a response.")

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        token = os.environ["AZURE_OPENAI_API_KEY"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        async with AsyncOpenAI(
            websocket_base_url=base_url,
            api_key=token,
        ) as client:
            await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Run the Python file:

    ```shell
    python audio-in-audio-out.py
    ```

---

The script saves the audio response to `output.pcm`. Play the output audio with FFplay:

```shell
ffplay -nodisp -autoexit -f s16le -sample_rate 24000 -ch_layout mono output.pcm
```

You can also convert the output to a WAV file with FFmpeg:

```shell
ffmpeg -f s16le -ar 24000 -ac 1 -i output.pcm output.wav
```

## Transcription example (Python)

This example streams audio from `input.pcm` and prints the transcript without generating a conversational response. Use the same **PCM16 format at 24 kHz mono** as the audio-to-audio example.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime transcription model deployment name. The model used in this example doesn't support voice activity detection, so we disable turn detection and commits the audio buffer after sending the file.

# [Microsoft Entra ID](#tab/keyless)
1. Create the `transcription.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
    
        # Select a transcription session instead of a conversation.
        async with client.realtime.connect(
            extra_query={"intent": "transcription"}
        ) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "type": "transcription",
                        "audio": {
                            "input": {
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                                "transcription": {
                                    "model": deployment_name,
                                    "language": "en",
                                },
                                "turn_detection": None,
                            },
                        },
                    })
                elif event.type == "session.updated":
                    print("Session configured for transcription.")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 4800  # 100 ms of 24 kHz, 16-bit mono audio.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.1)
                    # Commit the file to flush the final transcript.
                    await connection.input_audio_buffer.commit()
                    print("Audio sent. Waiting for transcription...")
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.delta"
                ):
                    print(event.delta, end="", flush=True)
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.completed"
                ):
                    if not event.transcript.strip():
                        raise RuntimeError("The transcript is empty.")
                    print(f"\nFinal transcript: {event.transcript}")
                    break
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.failed"
                ):
                    raise RuntimeError(
                        f"Transcription failed: {event.error.message}"
                    )
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError(
                    "The connection closed before transcription completed."
                )

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            async with AsyncOpenAI(
                websocket_base_url=base_url, api_key=token_provider()
            ) as client:
                await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Sign in to Azure:

    ```shell
    az login
    ```
3. Run the Python file:

    ```shell
    python transcription.py
    ```

# [API key](#tab/api-key)
1. Create the `transcription.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
    
        # Select a transcription session instead of a conversation.
        async with client.realtime.connect(
            extra_query={"intent": "transcription"}
        ) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "type": "transcription",
                        "audio": {
                            "input": {
                                "format": {
                                    "type": "audio/pcm",
                                    "rate": 24000,
                                },
                                "transcription": {
                                    "model": deployment_name,
                                    "language": "en",
                                },
                                "turn_detection": None,
                            },
                        },
                    })
                elif event.type == "session.updated":
                    print("Session configured for transcription.")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 4800  # 100 ms of 24 kHz, 16-bit mono audio.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.1)
                    # Commit the file to flush the final transcript.
                    await connection.input_audio_buffer.commit()
                    print("Audio sent. Waiting for transcription...")
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.delta"
                ):
                    print(event.delta, end="", flush=True)
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.completed"
                ):
                    if not event.transcript.strip():
                        raise RuntimeError("The transcript is empty.")
                    print(f"\nFinal transcript: {event.transcript}")
                    break
                elif (
                    event.type
                    == "conversation.item.input_audio_transcription.failed"
                ):
                    raise RuntimeError(
                        f"Transcription failed: {event.error.message}"
                    )
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError(
                    "The connection closed before transcription completed."
                )

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        token = os.environ["AZURE_OPENAI_API_KEY"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        async with AsyncOpenAI(
            websocket_base_url=base_url,
            api_key=token,
        ) as client:
            await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Run the Python file:

    ```shell
    python transcription.py
    ```

---

The `language` setting is a hint for the input language. Change `en` to match your audio.

For an English recording of "Hello, how are you today?", the output looks like this:

```output
Session configured for transcription.
Audio sent. Waiting for transcription...
 Hello. How are you today?
Final transcript: Hello. How are you today?
```

## Translation example (Python)

This example streams English audio from `input.pcm`, prints the Spanish translation, and saves translated speech to `translated.pcm`. Use **PCM16 format at 24 kHz mono** for the input.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime translation model deployment name. The example uses a dedicated translation session, not a conversational prompt.

# [Microsoft Entra ID](#tab/keyless)
1. Create the `translation.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
        output_audio_file = Path("translated.pcm")
        output_audio = bytearray()
        output_transcript = []
    
        async with client.realtime.translations.connect(
            model=deployment_name
        ) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "audio": {"output": {"language": "es"}},
                    })
                elif event.type == "session.updated":
                    print("Session configured for translation to Spanish.")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 9600  # Translation uses 200 ms audio frames.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.session.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.2)
                    # Flush pending output before closing the session.
                    await connection.session.close()
                    print("Audio sent. Waiting for translation...")
                elif event.type == "session.output_transcript.delta":
                    output_transcript.append(event.delta)
                    print(event.delta, end="", flush=True)
                elif event.type == "session.output_audio.delta":
                    output_audio.extend(base64.b64decode(event.delta))
                elif event.type == "session.closed":
                    if not "".join(output_transcript).strip():
                        raise RuntimeError("The translation contains no text.")
                    if not output_audio:
                        raise RuntimeError("The translation contains no audio.")
                    output_audio_file.write_bytes(output_audio)
                    print(
                        f"\n\nSaved {len(output_audio)} bytes of audio "
                        f"to {output_audio_file}"
                    )
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError(
                    "The connection closed before translation completed."
                )

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            async with AsyncOpenAI(
                websocket_base_url=base_url, api_key=token_provider()
            ) as client:
                await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Sign in to Azure:

    ```shell
    az login
    ```
3. Run the Python file:

    ```shell
    python translation.py
    ```

# [API key](#tab/api-key)
1. Create the `translation.py` file with the following code:

    ```python
    import asyncio
    import base64
    import os
    from pathlib import Path
    
    from openai import AsyncOpenAI

    async def run_example(client: AsyncOpenAI, deployment_name: str) -> None:
        input_audio_file = Path("input.pcm")
        output_audio_file = Path("translated.pcm")
        output_audio = bytearray()
        output_transcript = []
    
        async with client.realtime.translations.connect(
            model=deployment_name
        ) as connection:
            async for event in connection:
                if event.type == "session.created":
                    await connection.session.update(session={
                        "audio": {"output": {"language": "es"}},
                    })
                elif event.type == "session.updated":
                    print("Session configured for translation to Spanish.")
                    audio_data = input_audio_file.read_bytes()
                    chunk_size = 9600  # Translation uses 200 ms audio frames.
                    for i in range(0, len(audio_data), chunk_size):
                        chunk = audio_data[i:i + chunk_size]
                        await connection.session.input_audio_buffer.append(
                            audio=base64.b64encode(chunk).decode("ascii")
                        )
                        await asyncio.sleep(0.2)
                    # Flush pending output before closing the session.
                    await connection.session.close()
                    print("Audio sent. Waiting for translation...")
                elif event.type == "session.output_transcript.delta":
                    output_transcript.append(event.delta)
                    print(event.delta, end="", flush=True)
                elif event.type == "session.output_audio.delta":
                    output_audio.extend(base64.b64decode(event.delta))
                elif event.type == "session.closed":
                    if not "".join(output_transcript).strip():
                        raise RuntimeError("The translation contains no text.")
                    if not output_audio:
                        raise RuntimeError("The translation contains no audio.")
                    output_audio_file.write_bytes(output_audio)
                    print(
                        f"\n\nSaved {len(output_audio)} bytes of audio "
                        f"to {output_audio_file}"
                    )
                    break
                elif event.type == "error":
                    raise RuntimeError(
                        f"Realtime API error: {event.error.message}"
                    )
            else:
                raise RuntimeError(
                    "The connection closed before translation completed."
                )

    async def main() -> None:
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
        deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
        token = os.environ["AZURE_OPENAI_API_KEY"]
        base_url = (
            endpoint.replace("https://", "wss://").rstrip("/") + "/openai/v1"
        )
    
        async with AsyncOpenAI(
            websocket_base_url=base_url,
            api_key=token,
        ) as client:
            await run_example(client, deployment_name)

    if __name__ == "__main__":
        asyncio.run(main())
    ```
2. Run the Python file:

    ```shell
    python translation.py
    ```

---

Change `audio.output.language` from `es` to your target language. The script waits for `session.closed` before saving the output so that it includes the final translated audio.

For an English recording of "Hello, how are you today?", the output looks like this:

```output
Session configured for translation to Spanish.
Audio sent. Waiting for translation...
Hola, ¿cómo están hoy?

Saved 345600 bytes of audio to translated.pcm
```

Play the translated speech with FFplay:

```shell
ffplay -nodisp -autoexit -f s16le -sample_rate 24000 -ch_layout mono translated.pcm
```

::: zone-end

::: zone pivot="programming-language-typescript"

## SDK setup (TypeScript)

To set up a project with the `openai` JavaScript SDK and TypeScript, follow these steps.

### Language-specific prerequisites

- [Node.js 22.18 or later](https://nodejs.org/).

### Microsoft Entra ID prerequisites

For the recommended keyless authentication with Microsoft Entra ID, you need to:

- Install the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli).
- Assign the **Cognitive Services OpenAI User** role to your user account. You can assign roles in the Azure portal under **Access control (IAM)** &gt; **Add role assignment**.

### Set up

1. Create a new folder `realtime-audio-quickstart-ts` and go to the quickstart folder:

    ```bash
    mkdir realtime-audio-quickstart-ts && cd realtime-audio-quickstart-ts
    ```
2. Create `package.json` and enable ECMAScript modules:

    ```bash
    npm init -y
    npm pkg set type=module
    ```
3. Install the OpenAI client library and the `ws` package for WebSocket support:

    ```bash
    npm install openai ws
    ```
4. For the recommended keyless authentication with Microsoft Entra ID, install the `@azure/identity` package:

    ```bash
    npm install @azure/identity
    ```
5. Install TypeScript and the type definitions for Node.js and `ws` locally:

    ```bash
    npm install --save-dev typescript@latest @types/node @types/ws
    ```
6. Initialize the TypeScript configuration:

    ```bash
    npx tsc --init
    ```
7. Replace the contents of `tsconfig.json` with the following configuration:

    ```json
    {
      "compilerOptions": {
        "rootDir": "./src",
        "outDir": "./dist",
        "module": "NodeNext",
        "moduleResolution": "NodeNext",
        "target": "ES2022",
        "types": ["node"],
        "strict": true,
        "noUncheckedIndexedAccess": true,
        "verbatimModuleSyntax": true,
        "erasableSyntaxOnly": true,
        "rewriteRelativeImportExtensions": true,
        "noEmitOnError": true,
        "skipLibCheck": true
      },
      "include": ["src/**/*.ts"]
    }
    ```
8. Create the source folder and add a build command:

    ```bash
    mkdir src
    npm pkg set scripts.build=tsc
    ```

    Run `npm run build` to type-check the examples and emit JavaScript to `dist`. Node.js 22.18 or later can also run the TypeScript source files directly, as shown in the examples.

### Retrieve resource information

You need to retrieve the following information to authenticate your application with your Azure OpenAI resource:

# [Microsoft Entra ID](#tab/keyless)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [keyless authentication](https://learn.microsoft.com/en-us/azure/ai-services/authentication) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

# [API key](#tab/api-key)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_API_KEY` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. You can use either `KEY1` or `KEY2`. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [finding API keys](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

Important

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If you use an API key, store it securely in Azure Key Vault. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](https://learn.microsoft.com/en-us/azure/ai-services/authentication).

---

Caution

To use the recommended keyless authentication with the SDK, make sure that the `AZURE_OPENAI_API_KEY` environment variable isn't set.

## Text-to-text example (TypeScript)

# [Microsoft Entra ID](#tab/keyless)
1. Create the `src/index.ts` file with the following code:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import { OpenAIRealtimeError } from 'openai/realtime/internal-base';
    import type {
        RealtimeServerEvent, RealtimeSessionCreateRequest
    } from 'openai/resources/realtime/realtime';
    
    let isCreated = false;
    let isConfigured = false;
    let responseDone = false;
    
    // Set this to false to continue receiving events after an error.
    const throwOnError = true;
    
    async function main(): Promise<void> {
        const endpoint =
            process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, '') + '/openai/v1';
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
    
        // Keyless authentication
        const credential = new DefaultAzureCredential();
        const scope = 'https://ai.azure.com/.default';
        const azureADTokenProvider = getBearerTokenProvider(credential, scope);
        const token = await azureADTokenProvider();
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName
        });
    
        realtimeClient.on('error', receiveError);
        realtimeClient.on('session.created', receiveEvent);
        realtimeClient.on('session.updated', receiveEvent);
        realtimeClient.on('response.output_text.delta', receiveEvent);
        realtimeClient.on('response.done', receiveEvent);
    
        console.log('Waiting for events...');
        while (!isCreated) {
            console.log('Waiting for session.created event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is created, configure it to use text only.
        const sessionConfig: RealtimeSessionCreateRequest = {
            type: 'realtime',
            instructions: 'You are a helpful assistant. You respond by text.',
            output_modalities: ['text']
        };
    
        realtimeClient.send({
            type: 'session.update',
            session: sessionConfig
        });
        while (!isConfigured) {
            console.log('Waiting for session.updated event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        realtimeClient.send({
            type: 'conversation.item.create',
            item: {
                type: 'message',
                role: 'user',
                content: [{
                    type: 'input_text',
                    text: 'Please assist the user.'
                }]
            }
        });
        realtimeClient.send({ type: 'response.create' });
    
        while (!responseDone) {
            console.log('Waiting for response.done event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        console.log('The sample completed successfully.');
        realtimeClient.close();
    }
    
    function receiveError(err: OpenAIRealtimeError): void {
        console.error('Received an error event.');
        console.error(`Message: ${err.message}`);
        console.error(`Stack: ${err.stack}`);
        if (throwOnError) {
            throw err;
        }
    }
    
    function receiveEvent(event: RealtimeServerEvent): void {
        console.log(`Received an event: ${event.type}`);
    
        switch (event.type) {
            case 'session.created':
                if ('id' in event.session) {
                    console.log(`Session ID: ${event.session.id}`);
                }
                isCreated = true;
                break;
            case 'session.updated':
                if ('id' in event.session) {
                    console.log(`Session ID: ${event.session.id}`);
                }
                isConfigured = true;
                break;
            case 'response.output_text.delta':
                console.log(`Text delta: ${event.delta}`);
                break;
            case 'response.done': {
                console.log(`Response ID: ${event.response.id}`);
                const message = event.response.output?.[0];
                if (message?.type !== 'message'
                    || message.role !== 'assistant') {
                    throw new Error('The response contains no message.');
                }
                const text = message.content[0]?.text;
                if (!text) {
                    throw new Error('The response contains no text.');
                }
                console.log(`The final response is: ${text}`);
                responseDone = true;
                break;
            }
            default:
                console.warn(`Unhandled event type: ${event.type}`);
        }
    }
    
    main().catch((err: unknown) => {
        console.error('The sample encountered an error:', err);
        process.exitCode = 1;
    });
    export { main };
    ```
2. Sign in to Azure:

    ```bash
    az login
    ```
3. Type-check and run the TypeScript file:

    ```bash
    npm run build
    node src/index.ts
    ```

# [API key](#tab/api-key)
1. Create the `src/index.ts` file with the following code:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { OpenAIRealtimeError } from 'openai/realtime/internal-base';
    import type {
        RealtimeServerEvent, RealtimeSessionCreateRequest
    } from 'openai/resources/realtime/realtime';
    
    let isCreated = false;
    let isConfigured = false;
    let responseDone = false;
    
    // Set this to false to continue receiving events after an error.
    const throwOnError = true;
    
    async function main(): Promise<void> {
        const endpoint =
            process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, '') + '/openai/v1';
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
        const token = process.env.AZURE_OPENAI_API_KEY || '<Your API Key>';
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName,
            options: {
                headers: { 'api-key': token }
            }
        });
    
        realtimeClient.on('error', receiveError);
        realtimeClient.on('session.created', receiveEvent);
        realtimeClient.on('session.updated', receiveEvent);
        realtimeClient.on('response.output_text.delta', receiveEvent);
        realtimeClient.on('response.done', receiveEvent);
    
        console.log('Waiting for events...');
        while (!isCreated) {
            console.log('Waiting for session.created event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        // After the session is created, configure it to use text only.
        const sessionConfig: RealtimeSessionCreateRequest = {
            type: 'realtime',
            instructions: 'You are a helpful assistant. You respond by text.',
            output_modalities: ['text']
        };
    
        realtimeClient.send({
            type: 'session.update',
            session: sessionConfig
        });
        while (!isConfigured) {
            console.log('Waiting for session.updated event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        realtimeClient.send({
            type: 'conversation.item.create',
            item: {
                type: 'message',
                role: 'user',
                content: [{
                    type: 'input_text',
                    text: 'Please assist the user.'
                }]
            }
        });
        realtimeClient.send({ type: 'response.create' });
    
        while (!responseDone) {
            console.log('Waiting for response.done event...');
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        console.log('The sample completed successfully.');
        realtimeClient.close();
    }
    
    function receiveError(err: OpenAIRealtimeError): void {
        console.error('Received an error event.');
        console.error(`Message: ${err.message}`);
        console.error(`Stack: ${err.stack}`);
        if (throwOnError) {
            throw err;
        }
    }
    
    function receiveEvent(event: RealtimeServerEvent): void {
        console.log(`Received an event: ${event.type}`);
    
        switch (event.type) {
            case 'session.created':
                if ('id' in event.session) {
                    console.log(`Session ID: ${event.session.id}`);
                }
                isCreated = true;
                break;
            case 'session.updated':
                if ('id' in event.session) {
                    console.log(`Session ID: ${event.session.id}`);
                }
                isConfigured = true;
                break;
            case 'response.output_text.delta':
                console.log(`Text delta: ${event.delta}`);
                break;
            case 'response.done': {
                console.log(`Response ID: ${event.response.id}`);
                const message = event.response.output?.[0];
                if (message?.type !== 'message'
                    || message.role !== 'assistant') {
                    throw new Error('The response contains no message.');
                }
                const text = message.content[0]?.text;
                if (!text) {
                    throw new Error('The response contains no text.');
                }
                console.log(`The final response is: ${text}`);
                responseDone = true;
                break;
            }
            default:
                console.warn(`Unhandled event type: ${event.type}`);
        }
    }
    
    main().catch((err: unknown) => {
        console.error('The sample encountered an error:', err);
        process.exitCode = 1;
    });
    export { main };
    ```
2. Type-check and run the TypeScript file:

    ```bash
    npm run build
    node src/index.ts
    ```

---

Wait a few moments to get the response.

### Output

The script streams text deltas from the model and prints the final text response.

The output looks similar to the following:

```console
Waiting for events...
Waiting for session.created event...
Received an event: session.created
Session ID: sess_EqECTXAKk8ZAlnXORltKL
Waiting for session.updated event...
Received an event: session.updated
Session ID: sess_EqECTXAKk8ZAlnXORltKL
Waiting for response.done event...
Received an event: response.output_text.delta
Text delta: Sure
Received an event: response.output_text.delta
Text delta: ,
Received an event: response.output_text.delta
Text delta:  I'm
Received an event: response.output_text.delta
Text delta:  here
Received an event: response.output_text.delta
Text delta:  to
Received an event: response.output_text.delta
Text delta:  assist
Received an event: response.output_text.delta
Text delta: .
Received an event: response.output_text.delta
Text delta:  How
Received an event: response.output_text.delta
Text delta:  can
Received an event: response.output_text.delta
Text delta:  I
Received an event: response.output_text.delta
Text delta:  help
Received an event: response.output_text.delta
Text delta:  you
Received an event: response.output_text.delta
Text delta:  today
Received an event: response.output_text.delta
Text delta: ?
Received an event: response.done
Response ID: resp_EqECTqcqnt8u8PdNf9YET
The final response is: Sure, I'm here to assist. How can I help you today?
The sample completed successfully.
```

## Audio-to-audio example (TypeScript)

The Realtime API's primary use case is "speech in, speech out" voice conversations. This example sends audio input from a file and receives audio output.

To run this sample, you need an audio file in **PCM16 format at 24 kHz mono**. You can convert an existing audio file with FFmpeg:

```bash
ffmpeg -i input.wav -ar 24000 -ac 1 -f s16le input.pcm
```

Place `input.pcm` in the folder where you run the sample. The sample appends one second of silence so that server-side turn detection triggers a response automatically.

# [Microsoft Entra ID](#tab/keyless)
1. Create the `src/audio-in-audio-out.ts` file with the following code:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import fs from 'fs';
    
    async function main(): Promise<void> {
        const endpoint =
            process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, '') + '/openai/v1';
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
    
        // Keyless authentication
        const credential = new DefaultAzureCredential();
        const scope = 'https://ai.azure.com/.default';
        const azureADTokenProvider = getBearerTokenProvider(credential, scope);
        const token = await azureADTokenProvider();
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
    
        const inputAudioFile = 'input.pcm';
        const outputAudioFile = 'output.pcm';
        let outputAudio = Buffer.alloc(0);
        let isCreated = false;
        let isConfigured = false;
        let responseDone = false;
    
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName
        });
    
        realtimeClient.on('session.created', () => {
            isCreated = true;
        });
    
        realtimeClient.on('session.updated', () => {
            console.log('Session configured for audio input/output.');
            isConfigured = true;
        });
    
        realtimeClient.on('response.output_audio.delta', (event) => {
            const audioChunk = Buffer.from(event.delta, 'base64');
            outputAudio = Buffer.concat([outputAudio, audioChunk]);
        });
    
        realtimeClient.on('response.output_audio_transcript.delta', (event) => {
            process.stdout.write(event.delta);
        });
    
        realtimeClient.on(
            'conversation.item.input_audio_transcription.completed',
            (event) => {
                console.log(`\n[User said]: ${event.transcript}`);
            }
        );
    
        realtimeClient.on('response.done', (event) => {
            if (event.response.status !== 'completed') {
                throw new Error(
                    'Response failed: '
                    + JSON.stringify(event.response.status_details)
                );
            }
            responseDone = true;
        });
    
        realtimeClient.on('error', (err) => {
            console.error('Error:', err);
            realtimeClient.close();
            throw err;
        });
    
        while (!isCreated) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        realtimeClient.send({
            type: 'session.update',
            session: {
                type: 'realtime',
                instructions:
                    'You are a helpful assistant. Respond conversationally.',
                output_modalities: ['audio'],
                audio: {
                    input: {
                        format: { type: 'audio/pcm', rate: 24000 },
                        transcription: { model: 'whisper-1' },
                        turn_detection: {
                            type: 'server_vad',
                            threshold: 0.5,
                            prefix_padding_ms: 300,
                            silence_duration_ms: 500,
                            create_response: true,
                        },
                    },
                    output: {
                        format: { type: 'audio/pcm', rate: 24000 },
                        voice: 'alloy',
                    },
                },
            }
        });
    
        while (!isConfigured) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        console.log(`Reading audio from ${inputAudioFile}...`);
        const audioData = Buffer.concat([
            fs.readFileSync(inputAudioFile),
            Buffer.alloc(48000), // One second of 24 kHz, 16-bit mono silence.
        ]);
        const chunkSize = 4800; // 100 ms of 24 kHz, 16-bit mono audio.
        for (let i = 0; i < audioData.length; i += chunkSize) {
            const chunk = audioData.subarray(i, i + chunkSize);
            realtimeClient.send({
                type: 'input_audio_buffer.append',
                audio: chunk.toString('base64')
            });
            await new Promise<void>((resolve) => setTimeout(resolve, 50));
        }
    
        console.log('Audio sent. Waiting for response...');
    
        while (!responseDone) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        if (outputAudio.length === 0) {
            realtimeClient.close();
            throw new Error('The response contains no audio.');
        }
        fs.writeFileSync(outputAudioFile, outputAudio);
        console.log(
            `\n\nSaved ${outputAudio.length} bytes of audio `
            + `to ${outputAudioFile}`
        );
        console.log('Play with: ffplay -f s16le -ar 24000 -ac 1 output.pcm');
    
        realtimeClient.close();
    }
    
    main().catch((err: unknown) => {
        console.error('The sample encountered an error:', err);
        process.exitCode = 1;
    });
    ```
2. Sign in to Azure:

    ```bash
    az login
    ```
3. Type-check and run the TypeScript file:

    ```bash
    npm run build
    node src/audio-in-audio-out.ts
    ```

# [API key](#tab/api-key)
1. Create the `src/audio-in-audio-out.ts` file with the following code:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import fs from 'fs';
    
    async function main(): Promise<void> {
        const endpoint =
            process.env.AZURE_OPENAI_ENDPOINT || 'AZURE_OPENAI_ENDPOINT';
        const baseUrl = endpoint.replace(/\/$/, '') + '/openai/v1';
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime';
        const token = process.env.AZURE_OPENAI_API_KEY || '<Your API Key>';
    
        const openAIClient = new OpenAI({
            baseURL: baseUrl,
            apiKey: token,
        });
    
        const inputAudioFile = 'input.pcm';
        const outputAudioFile = 'output.pcm';
        let outputAudio = Buffer.alloc(0);
        let isCreated = false;
        let isConfigured = false;
        let responseDone = false;
    
        const realtimeClient = await OpenAIRealtimeWS.create(openAIClient, {
            model: deploymentName
        });
    
        realtimeClient.on('session.created', () => {
            isCreated = true;
        });
    
        realtimeClient.on('session.updated', () => {
            console.log('Session configured for audio input/output.');
            isConfigured = true;
        });
    
        realtimeClient.on('response.output_audio.delta', (event) => {
            const audioChunk = Buffer.from(event.delta, 'base64');
            outputAudio = Buffer.concat([outputAudio, audioChunk]);
        });
    
        realtimeClient.on('response.output_audio_transcript.delta', (event) => {
            process.stdout.write(event.delta);
        });
    
        realtimeClient.on(
            'conversation.item.input_audio_transcription.completed',
            (event) => {
                console.log(`\n[User said]: ${event.transcript}`);
            }
        );
    
        realtimeClient.on('response.done', (event) => {
            if (event.response.status !== 'completed') {
                throw new Error(
                    'Response failed: '
                    + JSON.stringify(event.response.status_details)
                );
            }
            responseDone = true;
        });
    
        realtimeClient.on('error', (err) => {
            console.error('Error:', err);
            realtimeClient.close();
            throw err;
        });
    
        while (!isCreated) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        realtimeClient.send({
            type: 'session.update',
            session: {
                type: 'realtime',
                instructions:
                    'You are a helpful assistant. Respond conversationally.',
                output_modalities: ['audio'],
                audio: {
                    input: {
                        format: { type: 'audio/pcm', rate: 24000 },
                        transcription: { model: 'whisper-1' },
                        turn_detection: {
                            type: 'server_vad',
                            threshold: 0.5,
                            prefix_padding_ms: 300,
                            silence_duration_ms: 500,
                            create_response: true,
                        },
                    },
                    output: {
                        format: { type: 'audio/pcm', rate: 24000 },
                        voice: 'alloy',
                    },
                },
            }
        });
    
        while (!isConfigured) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        console.log(`Reading audio from ${inputAudioFile}...`);
        const audioData = Buffer.concat([
            fs.readFileSync(inputAudioFile),
            Buffer.alloc(48000), // One second of 24 kHz, 16-bit mono silence.
        ]);
        const chunkSize = 4800; // 100 ms of 24 kHz, 16-bit mono audio.
        for (let i = 0; i < audioData.length; i += chunkSize) {
            const chunk = audioData.subarray(i, i + chunkSize);
            realtimeClient.send({
                type: 'input_audio_buffer.append',
                audio: chunk.toString('base64')
            });
            await new Promise<void>((resolve) => setTimeout(resolve, 50));
        }
    
        console.log('Audio sent. Waiting for response...');
    
        while (!responseDone) {
            await new Promise<void>((resolve) => setTimeout(resolve, 100));
        }
    
        if (outputAudio.length === 0) {
            realtimeClient.close();
            throw new Error('The response contains no audio.');
        }
        fs.writeFileSync(outputAudioFile, outputAudio);
        console.log(
            `\n\nSaved ${outputAudio.length} bytes of audio `
            + `to ${outputAudioFile}`
        );
        console.log('Play with: ffplay -f s16le -ar 24000 -ac 1 output.pcm');
    
        realtimeClient.close();
    }
    
    main().catch((err: unknown) => {
        console.error('The sample encountered an error:', err);
        process.exitCode = 1;
    });
    ```
2. Type-check and run the TypeScript file:

    ```bash
    npm run build
    node src/audio-in-audio-out.ts
    ```

---

The script transcribes your audio input, generates a response, and saves the audio output to `output.pcm`. You can play the output audio with FFplay or convert it to another format with FFmpeg.

## Transcription example (TypeScript)

This example streams `input.pcm` and prints the transcript without generating a response. Use PCM16 audio at 24 kHz mono, as in the audio-to-audio example.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime transcription model deployment name. This model doesn't support voice activity detection, so the example commits the audio buffer explicitly.

# [Microsoft Entra ID](#tab/keyless)
1. Create `src/transcription.ts`:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import { readFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main(): Promise<void> {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-whisper';
        const token = await getBearerTokenProvider(
            new DefaultAzureCredential(), 'https://ai.azure.com/.default'
        )();
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const realtime = await OpenAIRealtimeWS.create(client, {
            intent: 'transcription',
        });
    
        try {
            await new Promise<void>((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            type: 'transcription',
                            audio: { input: {
                                format: { type: 'audio/pcm', rate: 24000 },
                                transcription: {
                                    model: deploymentName, language: 'en',
                                },
                                turn_detection: null,
                            } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Send 100 ms chunks, then flush the transcript.
                        for (let i = 0; i < audio.length; i += 4800) {
                            realtime.send({
                                type: 'input_audio_buffer.append',
                                audio: audio.subarray(i, i + 4800)
                                    .toString('base64'),
                            });
                            await setTimeout(100);
                        }
                        realtime.send({ type: 'input_audio_buffer.commit' });
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on(
                    'conversation.item.input_audio_transcription.delta',
                    (event) => {
                        if (event.delta) process.stdout.write(event.delta);
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.completed',
                    (event) => {
                        if (!event.transcript.trim()) {
                            reject(new Error('The transcript is empty.'));
                            return;
                        }
                        console.log(`\nFinal transcript: ${event.transcript}`);
                        resolve();
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.failed',
                    (event) => reject(new Error(event.error.message))
                );
            });
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error: unknown) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Sign in with `az login`, then type-check and run:

    ```shell
    npm run build
    node src/transcription.ts
    ```

# [API key](#tab/api-key)
1. Create `src/transcription.ts`:

    ```typescript
    import OpenAI from 'openai';
    import { OpenAIRealtimeWS } from 'openai/realtime/ws';
    import { readFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main(): Promise<void> {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-whisper';
        const token = process.env.AZURE_OPENAI_API_KEY;
        if (!token) throw new Error('Set AZURE_OPENAI_API_KEY.');
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const realtime = await OpenAIRealtimeWS.create(client, {
            intent: 'transcription',
        });
    
        try {
            await new Promise<void>((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            type: 'transcription',
                            audio: { input: {
                                format: { type: 'audio/pcm', rate: 24000 },
                                transcription: {
                                    model: deploymentName, language: 'en',
                                },
                                turn_detection: null,
                            } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Send 100 ms chunks, then flush the transcript.
                        for (let i = 0; i < audio.length; i += 4800) {
                            realtime.send({
                                type: 'input_audio_buffer.append',
                                audio: audio.subarray(i, i + 4800)
                                    .toString('base64'),
                            });
                            await setTimeout(100);
                        }
                        realtime.send({ type: 'input_audio_buffer.commit' });
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on(
                    'conversation.item.input_audio_transcription.delta',
                    (event) => {
                        if (event.delta) process.stdout.write(event.delta);
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.completed',
                    (event) => {
                        if (!event.transcript.trim()) {
                            reject(new Error('The transcript is empty.'));
                            return;
                        }
                        console.log(`\nFinal transcript: ${event.transcript}`);
                        resolve();
                    }
                );
                realtime.on(
                    'conversation.item.input_audio_transcription.failed',
                    (event) => reject(new Error(event.error.message))
                );
            });
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error: unknown) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Type-check and run:

    ```shell
    npm run build
    node src/transcription.ts
    ```

---

Change the `language` hint from `en` to match your input audio.

## Translation example (TypeScript)

This example streams English audio from `input.pcm`, prints the Spanish translation, and saves translated speech to `translated.pcm`. Use PCM16 audio at 24 kHz mono.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime translation model deployment name.

# [Microsoft Entra ID](#tab/keyless)
1. Create `src/translation.ts`:

    ```typescript
    import OpenAI from 'openai';
    import {
        OpenAIRealtimeTranslationWS
    } from 'openai/realtime/translations/ws';
    import {
        DefaultAzureCredential, getBearerTokenProvider
    } from '@azure/identity';
    import { readFileSync, writeFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main(): Promise<void> {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-translate';
        const token = await getBearerTokenProvider(
            new DefaultAzureCredential(), 'https://ai.azure.com/.default'
        )();
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const output: Buffer[] = [];
        let transcript = '';
        const realtime = await OpenAIRealtimeTranslationWS.create(client, {
            model: deploymentName,
        });
    
        try {
            await new Promise<void>((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            audio: { output: { language: 'es' } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Translation consumes 200 ms audio frames.
                        for (let i = 0; i < audio.length; i += 9600) {
                            realtime.send({
                                type: 'session.input_audio_buffer.append',
                                audio: audio.subarray(i, i + 9600)
                                    .toString('base64'),
                            });
                            await setTimeout(200);
                        }
                        // Flush pending output before closing.
                        realtime.session.close();
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on('session.output_transcript.delta', (event) => {
                    transcript += event.delta;
                    process.stdout.write(event.delta);
                });
                realtime.on('session.output_audio.delta', (event) => {
                    output.push(Buffer.from(event.delta, 'base64'));
                });
                realtime.on('session.closed', () => {
                    if (!transcript.trim() || !output.length) {
                        reject(new Error('Missing translated text or audio.'));
                        return;
                    }
                    resolve();
                });
            });
            const translated = Buffer.concat(output);
            writeFileSync('translated.pcm', translated);
            console.log(`\nSaved ${translated.length} bytes to translated.pcm`);
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error: unknown) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Sign in with `az login`, then type-check and run:

    ```shell
    npm run build
    node src/translation.ts
    ```

# [API key](#tab/api-key)
1. Create `src/translation.ts`:

    ```typescript
    import OpenAI from 'openai';
    import {
        OpenAIRealtimeTranslationWS
    } from 'openai/realtime/translations/ws';
    import { readFileSync, writeFileSync } from 'node:fs';
    import { setTimeout } from 'node:timers/promises';
    
    async function main(): Promise<void> {
        const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
        if (!endpoint) throw new Error('Set AZURE_OPENAI_ENDPOINT.');
        const deploymentName =
            process.env.AZURE_OPENAI_DEPLOYMENT_NAME || 'gpt-realtime-translate';
        const token = process.env.AZURE_OPENAI_API_KEY;
        if (!token) throw new Error('Set AZURE_OPENAI_API_KEY.');
        const client = new OpenAI({
            baseURL: endpoint.replace(/\/$/, '') + '/openai/v1',
            apiKey: token,
        });
        const audio = readFileSync('input.pcm');
        const output: Buffer[] = [];
        let transcript = '';
        const realtime = await OpenAIRealtimeTranslationWS.create(client, {
            model: deploymentName,
        });
    
        try {
            await new Promise<void>((resolve, reject) => {
                realtime.on('error', reject);
                realtime.socket.on('close', () => {
                    reject(new Error('Connection closed before completion.'));
                });
                realtime.on('session.created', () => {
                    realtime.send({
                        type: 'session.update',
                        session: {
                            audio: { output: { language: 'es' } },
                        },
                    });
                });
                realtime.on('session.updated', async () => {
                    try {
                        // Translation consumes 200 ms audio frames.
                        for (let i = 0; i < audio.length; i += 9600) {
                            realtime.send({
                                type: 'session.input_audio_buffer.append',
                                audio: audio.subarray(i, i + 9600)
                                    .toString('base64'),
                            });
                            await setTimeout(200);
                        }
                        // Flush pending output before closing.
                        realtime.session.close();
                    } catch (error) {
                        reject(error);
                    }
                });
                realtime.on('session.output_transcript.delta', (event) => {
                    transcript += event.delta;
                    process.stdout.write(event.delta);
                });
                realtime.on('session.output_audio.delta', (event) => {
                    output.push(Buffer.from(event.delta, 'base64'));
                });
                realtime.on('session.closed', () => {
                    if (!transcript.trim() || !output.length) {
                        reject(new Error('Missing translated text or audio.'));
                        return;
                    }
                    resolve();
                });
            });
            const translated = Buffer.concat(output);
            writeFileSync('translated.pcm', translated);
            console.log(`\nSaved ${translated.length} bytes to translated.pcm`);
        } finally {
            realtime.close();
        }
    }
    
    main().catch((error: unknown) => {
        console.error(error);
        process.exitCode = 1;
    });
    ```
2. Type-check and run:

    ```shell
    npm run build
    node src/translation.ts
    ```

---

Change `audio.output.language` from `es` to your target language. The script waits for `session.closed` to include the final translated audio.

Play the output:

```shell
ffplay -nodisp -autoexit -f s16le -sample_rate 24000 -ch_layout mono translated.pcm
```

::: zone-end

::: zone pivot="ai-foundry-portal"

## Use the GPT real-time audio

To chat with your deployed GPT realtime model in the [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs)**Real-time audio** playground, follow these steps:

1. Go to the [Foundry portal](https://ai.azure.com/?cid=learnDocs) and select the project that has your realtime model deployment.
2. Select **Playgrounds** from the left pane.
3. Select **Audio playground** &gt; **Try the Audio playground**.

    Note

    Use the **Audio playground**, not the **Chat playground**, for the realtime interactions described in this section.
4. Select your realtime model deployment from the **Deployment** dropdown.
5. Optionally, you can edit contents in the **Give the model instructions and context** text box. Give the model instructions about how it should behave and any context it should reference when generating a response. You can describe the assistant's personality, tell it what it should and shouldn't answer, and tell it how to format responses.
6. Optionally, change settings such as threshold, prefix padding, and silence duration.
7. Select **Start listening** to start the session. You can speak into the microphone to start a chat.
8. You can interrupt the chat at any time by speaking. You can end the chat by selecting the **Stop listening** button.

::: zone-end

::: zone pivot="programming-language-csharp"

## SDK setup (C#)

To set up a project with the OpenAI .NET SDK, follow these steps.

### Language-specific prerequisites

- [.NET 8 SDK or later](https://dotnet.microsoft.com/download).

### Microsoft Entra ID prerequisites

For the recommended keyless authentication with Microsoft Entra ID, you need to:

- Install the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli).
- Assign the **Cognitive Services OpenAI User** role to your user account. You can assign roles in the Azure portal under **Access control (IAM)** &gt; **Add role assignment**.

### Set up

1. Create a console project and go to the project folder:

    ```dotnetcli
    dotnet new console --name RealtimeAudioQuickstartCSharp
    cd RealtimeAudioQuickstartCSharp
    ```
2. Install the latest stable OpenAI client library. Version 2.9.1 or later is required:

    ```dotnetcli
    dotnet add package OpenAI
    ```
3. For the recommended keyless authentication with Microsoft Entra ID, install the `Azure.Identity` package:

    ```dotnetcli
    dotnet add package Azure.Identity
    ```

    The Realtime SDK types are experimental. The examples suppress the associated compiler diagnostics with `#pragma warning` directives.

### Retrieve resource information

You need to retrieve the following information to authenticate your application with your Azure OpenAI resource:

# [Microsoft Entra ID](#tab/keyless)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [keyless authentication](https://learn.microsoft.com/en-us/azure/ai-services/authentication) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

# [API key](#tab/api-key)
| Variable name | Value |
| --- | --- |
| `AZURE_OPENAI_ENDPOINT` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. |
| `AZURE_OPENAI_API_KEY` | This value can be found in the **Keys and Endpoint** section when examining your resource from the Azure portal. You can use either `KEY1` or `KEY2`. |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | This value will correspond to the custom name you chose for your deployment when you deployed a model. This value can be found under **Resource Management** &gt; **Model Deployments** in the Azure portal. |

Learn more about [finding API keys](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables) and [setting environment variables](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-environment-variables).

Important

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If you use an API key, store it securely in Azure Key Vault. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](https://learn.microsoft.com/en-us/azure/ai-services/authentication).

---

Caution

To use the recommended keyless authentication, make sure that the `AZURE_OPENAI_API_KEY` environment variable isn't set.

## Text-to-text example (C#)

This example sends a text message, prints streamed text deltas, and displays the final response.

# [Microsoft Entra ID](#tab/keyless)
1. Replace the contents of `Program.cs` with the following code. The example retrieves an Entra access token and passes it as the `ApiKeyCredential` value. The SDK sends this value as a bearer token in the WebSocket handshake.

    ```csharp
    #pragma warning disable OPENAI002, SCME0001
    using Azure.Core;
    using Azure.Identity;
    using OpenAI.Realtime;
    using System.ClientModel;
    using System.Text;
    
    static string GetRequiredEnvironmentVariable(string name)
    {
        string? value = Environment.GetEnvironmentVariable(name);
        return !string.IsNullOrWhiteSpace(value)
            ? value
            : throw new InvalidOperationException(
                $"Environment variable '{name}' is required.");
    }
    
    static Uri BuildRealtimeEndpointUri(string endpoint)
    {
        string normalized = endpoint.TrimEnd('/');
        if (!normalized.EndsWith(
            "/openai/v1", StringComparison.OrdinalIgnoreCase))
        {
            normalized += "/openai/v1";
        }
        return new Uri(normalized, UriKind.Absolute);
    }
    
    string endpoint = GetRequiredEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
    string deploymentName =
        GetRequiredEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT_NAME");
    
    DefaultAzureCredential credential = new();
    AccessToken token = await credential.GetTokenAsync(
        new TokenRequestContext(["https://ai.azure.com/.default"]));
    // The SDK sends this credential value as a bearer token.
    RealtimeClient client = new(
        new ApiKeyCredential(token.Token), new RealtimeClientOptions
    {
        Endpoint = BuildRealtimeEndpointUri(endpoint),
    });
    
    using RealtimeSessionClient sessionClient =
        await client.StartConversationSessionAsync(model: deploymentName);
    
    RealtimeConversationSessionOptions sessionOptions = new()
    {
        Instructions = "You are a helpful assistant. You respond by text.",
        // Text-only output disables audio generation.
        OutputModalities = { RealtimeOutputModality.Text },
    };
    
    StringBuilder responseText = new();
    Console.WriteLine("Waiting for events...");
    await foreach (
        RealtimeServerUpdate update in sessionClient.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated created:
                Console.WriteLine("Received an event: session.created");
                Console.WriteLine(
                    $"Session ID: {created.Session.Patch.GetString("$.id"u8)}");
                await sessionClient.ConfigureConversationSessionAsync(
                    sessionOptions);
                break;
            case RealtimeServerUpdateSessionUpdated updated:
                Console.WriteLine("Received an event: session.updated");
                Console.WriteLine(
                    $"Session ID: {updated.Session.Patch.GetString("$.id"u8)}");
                await sessionClient.AddItemAsync(
                    RealtimeItem.CreateUserMessageItem(
                        "Please assist the user."));
                await sessionClient.StartResponseAsync();
                break;
            case RealtimeServerUpdateResponseOutputTextDelta delta:
                Console.WriteLine(
                    "Received an event: response.output_text.delta");
                Console.WriteLine($"Text delta: {delta.Delta}");
                responseText.Append(delta.Delta);
                break;
            case RealtimeServerUpdateResponseDone done:
                if (done.Response.Status != RealtimeResponseStatus.Completed)
                {
                    throw new InvalidOperationException(
                        $"Response failed: {done.Response.Status}");
                }
                if (responseText.Length == 0)
                {
                    throw new InvalidOperationException(
                        "The response contains no text.");
                }
                Console.WriteLine("Received an event: response.done");
                Console.WriteLine($"Response ID: {done.Response.Id}");
                Console.WriteLine($"The final response is: {responseText}");
                Console.WriteLine("The sample completed successfully.");
                return;
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Code}: "
                    + error.Error.Message);
        }
    }
    throw new InvalidOperationException(
        "The connection closed before a response.");
    #pragma warning restore OPENAI002, SCME0001
    ```
2. Sign in to Azure:

    ```azurecli
    az login
    ```
3. Build and run the sample:

    ```dotnetcli
    dotnet run
    ```

# [API key](#tab/api-key)
1. Replace the contents of `Program.cs` with the following code:

    ```csharp
    #pragma warning disable OPENAI002, SCME0001
    using OpenAI.Realtime;
    using System.ClientModel;
    using System.Text;
    
    static string GetRequiredEnvironmentVariable(string name)
    {
        string? value = Environment.GetEnvironmentVariable(name);
        return !string.IsNullOrWhiteSpace(value)
            ? value
            : throw new InvalidOperationException(
                $"Environment variable '{name}' is required.");
    }
    
    static Uri BuildRealtimeEndpointUri(string endpoint)
    {
        string normalized = endpoint.TrimEnd('/');
        if (!normalized.EndsWith(
            "/openai/v1", StringComparison.OrdinalIgnoreCase))
        {
            normalized += "/openai/v1";
        }
        return new Uri(normalized, UriKind.Absolute);
    }
    
    string endpoint = GetRequiredEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
    string deploymentName =
        GetRequiredEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT_NAME");
    string apiKey = GetRequiredEnvironmentVariable("AZURE_OPENAI_API_KEY");
    
    RealtimeClient client = new(
        new ApiKeyCredential(apiKey), new RealtimeClientOptions
    {
        Endpoint = BuildRealtimeEndpointUri(endpoint),
    });
    using RealtimeSessionClient sessionClient =
        await client.StartConversationSessionAsync(model: deploymentName);
    
    RealtimeConversationSessionOptions sessionOptions = new()
    {
        Instructions = "You are a helpful assistant. You respond by text.",
        // Text-only output disables audio generation.
        OutputModalities = { RealtimeOutputModality.Text },
    };
    
    StringBuilder responseText = new();
    Console.WriteLine("Waiting for events...");
    await foreach (
        RealtimeServerUpdate update in sessionClient.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated created:
                Console.WriteLine("Received an event: session.created");
                Console.WriteLine(
                    $"Session ID: {created.Session.Patch.GetString("$.id"u8)}");
                await sessionClient.ConfigureConversationSessionAsync(
                    sessionOptions);
                break;
            case RealtimeServerUpdateSessionUpdated updated:
                Console.WriteLine("Received an event: session.updated");
                Console.WriteLine(
                    $"Session ID: {updated.Session.Patch.GetString("$.id"u8)}");
                await sessionClient.AddItemAsync(
                    RealtimeItem.CreateUserMessageItem(
                        "Please assist the user."));
                await sessionClient.StartResponseAsync();
                break;
            case RealtimeServerUpdateResponseOutputTextDelta delta:
                Console.WriteLine(
                    "Received an event: response.output_text.delta");
                Console.WriteLine($"Text delta: {delta.Delta}");
                responseText.Append(delta.Delta);
                break;
            case RealtimeServerUpdateResponseDone done:
                if (done.Response.Status != RealtimeResponseStatus.Completed)
                {
                    throw new InvalidOperationException(
                        $"Response failed: {done.Response.Status}");
                }
                if (responseText.Length == 0)
                {
                    throw new InvalidOperationException(
                        "The response contains no text.");
                }
                Console.WriteLine("Received an event: response.done");
                Console.WriteLine($"Response ID: {done.Response.Id}");
                Console.WriteLine($"The final response is: {responseText}");
                Console.WriteLine("The sample completed successfully.");
                return;
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Code}: "
                    + error.Error.Message);
        }
    }
    throw new InvalidOperationException(
        "The connection closed before a response.");
    #pragma warning restore OPENAI002, SCME0001
    ```
2. Build and run the sample:

    ```dotnetcli
    dotnet run
    ```

---

Wait a few moments to get the response.

### Output

The script streams text deltas from the model and prints the final text response.

The output looks similar to the following:

```console
Waiting for events...
Received an event: session.created
Session ID: sess_EqEO9UZp5d2ofoA4Aj8St
Received an event: session.updated
Session ID: sess_EqEO9UZp5d2ofoA4Aj8St
Received an event: response.output_text.delta
Text delta: Sure
Received an event: response.output_text.delta
Text delta: ,
Received an event: response.output_text.delta
Text delta:  I
Received an event: response.output_text.delta
Text delta: ’m
Received an event: response.output_text.delta
Text delta:  here
Received an event: response.output_text.delta
Text delta:  to
Received an event: response.output_text.delta
Text delta:  assist
Received an event: response.output_text.delta
Text delta: .
Received an event: response.output_text.delta
Text delta:  What
Received an event: response.output_text.delta
Text delta:  do
Received an event: response.output_text.delta
Text delta:  you
Received an event: response.output_text.delta
Text delta:  need
Received an event: response.output_text.delta
Text delta:  help
Received an event: response.output_text.delta
Text delta:  with
Received an event: response.output_text.delta
Text delta: ?
Received an event: response.done
Response ID: resp_EqEOA3IM5gcU5Ihnq4ciS
The final response is: Sure, I’m here to assist. What do you need help with?
The sample completed successfully.
```

## Audio-to-audio example (C#)

This example sends audio input from a file, prints the response transcript, and saves the audio response to a file.

To run this sample, you need an audio file in **PCM16 format at 24 kHz mono**. You can convert an existing audio file with FFmpeg:

```shell
ffmpeg -i input.wav -ar 24000 -ac 1 -f s16le input.pcm
```

Place `input.pcm` in the project folder. The sample streams the file with trailing silence so that server-side turn detection triggers a response automatically.

# [Microsoft Entra ID](#tab/keyless)
1. Replace the contents of `Program.cs` with the following code:

    ```csharp
    #pragma warning disable OPENAI002
    using Azure.Core;
    using Azure.Identity;
    using OpenAI.Realtime;
    using System.ClientModel;
    
    static string GetRequiredEnvironmentVariable(string name)
    {
        string? value = Environment.GetEnvironmentVariable(name);
        return !string.IsNullOrWhiteSpace(value)
            ? value
            : throw new InvalidOperationException(
                $"Environment variable '{name}' is required.");
    }
    
    static Uri BuildRealtimeEndpointUri(string endpoint)
    {
        string normalized = endpoint.TrimEnd('/');
        if (!normalized.EndsWith(
            "/openai/v1", StringComparison.OrdinalIgnoreCase))
        {
            normalized += "/openai/v1";
        }
        return new Uri(normalized, UriKind.Absolute);
    }
    
    string endpoint = GetRequiredEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
    string deploymentName =
        GetRequiredEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT_NAME");
    
    DefaultAzureCredential credential = new();
    AccessToken token = await credential.GetTokenAsync(
        new TokenRequestContext(["https://ai.azure.com/.default"]));
    // The SDK sends this credential value as a bearer token.
    RealtimeClient client = new(
        new ApiKeyCredential(token.Token), new RealtimeClientOptions
    {
        Endpoint = BuildRealtimeEndpointUri(endpoint),
    });
    
    using RealtimeSessionClient sessionClient =
        await client.StartConversationSessionAsync(model: deploymentName);
    
    RealtimeConversationSessionOptions sessionOptions = new()
    {
        Instructions = "You are a helpful assistant. Respond conversationally.",
        OutputModalities = { RealtimeOutputModality.Audio },
        AudioOptions = new()
        {
            InputAudioOptions = new()
            {
                AudioFormat = new RealtimePcmAudioFormat(),
                AudioTranscriptionOptions = new() { Model = "whisper-1" },
                // Server VAD creates a response when speech ends.
                TurnDetection = new RealtimeServerVadTurnDetection
                {
                    DetectionThreshold = 0.5f,
                    PrefixPadding = TimeSpan.FromMilliseconds(300),
                    SilenceDuration = TimeSpan.FromMilliseconds(500),
                    CreateResponseEnabled = true,
                    InterruptResponseEnabled = false,
                },
            },
            OutputAudioOptions = new()
            {
                AudioFormat = new RealtimePcmAudioFormat(),
                Voice = RealtimeVoice.Alloy,
            },
        },
    };
    
    const string inputAudioFile = "input.pcm";
    const string outputAudioFile = "output.pcm";
    using MemoryStream outputAudio = new();
    
    await foreach (
        RealtimeServerUpdate update in sessionClient.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated:
                await sessionClient.ConfigureConversationSessionAsync(
                    sessionOptions);
                break;
            case RealtimeServerUpdateSessionUpdated:
                Console.WriteLine("Session configured for audio input/output.");
                Console.WriteLine($"Reading audio from {inputAudioFile}...");
                byte[] audioData = await File.ReadAllBytesAsync(inputAudioFile);
                // Trailing silence lets server VAD detect the end of speech.
                Array.Resize(ref audioData, audioData.Length + 48000);
                const int chunkSize = 4800; // 100 ms of audio.
                for (int i = 0; i < audioData.Length; i += chunkSize)
                {
                    int count = Math.Min(chunkSize, audioData.Length - i);
                    await sessionClient.SendInputAudioAsync(
                        BinaryData.FromBytes(audioData.AsMemory(i, count)));
                    await Task.Delay(100);
                }
                Console.WriteLine("Audio sent. Waiting for response...");
                break;
            case RealtimeServerUpdateResponseOutputAudioDelta delta:
                await outputAudio.WriteAsync(delta.Delta.ToMemory());
                break;
            case RealtimeServerUpdateResponseOutputAudioTranscriptDelta delta:
                Console.Write(delta.Delta);
                break;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionCompleted
                transcription:
                Console.WriteLine($"\n[User said]: {transcription.Transcript}");
                break;
            case RealtimeServerUpdateResponseDone done:
                if (done.Response.Status != RealtimeResponseStatus.Completed)
                {
                    throw new InvalidOperationException(
                        $"Response failed: {done.Response.Status}");
                }
                if (outputAudio.Length == 0)
                {
                    throw new InvalidOperationException(
                        "The response contains no audio.");
                }
                await File.WriteAllBytesAsync(
                    outputAudioFile, outputAudio.ToArray());
                Console.WriteLine(
                    $"\n\nSaved {outputAudio.Length} bytes of audio "
                    + $"to {outputAudioFile}");
                return;
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Code}: "
                    + error.Error.Message);
        }
    }
    throw new InvalidOperationException(
        "The connection closed before a response.");
    #pragma warning restore OPENAI002
    ```
2. Sign in to Azure:

    ```azurecli
    az login
    ```
3. Build and run the sample:

    ```dotnetcli
    dotnet run
    ```

# [API key](#tab/api-key)
1. Replace the contents of `Program.cs` with the following code:

    ```csharp
    #pragma warning disable OPENAI002
    using OpenAI.Realtime;
    using System.ClientModel;
    
    static string GetRequiredEnvironmentVariable(string name)
    {
        string? value = Environment.GetEnvironmentVariable(name);
        return !string.IsNullOrWhiteSpace(value)
            ? value
            : throw new InvalidOperationException(
                $"Environment variable '{name}' is required.");
    }
    
    static Uri BuildRealtimeEndpointUri(string endpoint)
    {
        string normalized = endpoint.TrimEnd('/');
        if (!normalized.EndsWith(
            "/openai/v1", StringComparison.OrdinalIgnoreCase))
        {
            normalized += "/openai/v1";
        }
        return new Uri(normalized, UriKind.Absolute);
    }
    
    string endpoint = GetRequiredEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
    string deploymentName =
        GetRequiredEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT_NAME");
    string apiKey = GetRequiredEnvironmentVariable("AZURE_OPENAI_API_KEY");
    
    RealtimeClient client = new(
        new ApiKeyCredential(apiKey), new RealtimeClientOptions
    {
        Endpoint = BuildRealtimeEndpointUri(endpoint),
    });
    using RealtimeSessionClient sessionClient =
        await client.StartConversationSessionAsync(model: deploymentName);
    
    RealtimeConversationSessionOptions sessionOptions = new()
    {
        Instructions = "You are a helpful assistant. Respond conversationally.",
        OutputModalities = { RealtimeOutputModality.Audio },
        AudioOptions = new()
        {
            InputAudioOptions = new()
            {
                AudioFormat = new RealtimePcmAudioFormat(),
                AudioTranscriptionOptions = new() { Model = "whisper-1" },
                // Server VAD creates a response when speech ends.
                TurnDetection = new RealtimeServerVadTurnDetection
                {
                    DetectionThreshold = 0.5f,
                    PrefixPadding = TimeSpan.FromMilliseconds(300),
                    SilenceDuration = TimeSpan.FromMilliseconds(500),
                    CreateResponseEnabled = true,
                    InterruptResponseEnabled = false,
                },
            },
            OutputAudioOptions = new()
            {
                AudioFormat = new RealtimePcmAudioFormat(),
                Voice = RealtimeVoice.Alloy,
            },
        },
    };
    
    const string inputAudioFile = "input.pcm";
    const string outputAudioFile = "output.pcm";
    using MemoryStream outputAudio = new();
    
    await foreach (
        RealtimeServerUpdate update in sessionClient.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated:
                await sessionClient.ConfigureConversationSessionAsync(
                    sessionOptions);
                break;
            case RealtimeServerUpdateSessionUpdated:
                Console.WriteLine("Session configured for audio input/output.");
                Console.WriteLine($"Reading audio from {inputAudioFile}...");
                byte[] audioData = await File.ReadAllBytesAsync(inputAudioFile);
                // Trailing silence lets server VAD detect the end of speech.
                Array.Resize(ref audioData, audioData.Length + 48000);
                const int chunkSize = 4800; // 100 ms of audio.
                for (int i = 0; i < audioData.Length; i += chunkSize)
                {
                    int count = Math.Min(chunkSize, audioData.Length - i);
                    await sessionClient.SendInputAudioAsync(
                        BinaryData.FromBytes(audioData.AsMemory(i, count)));
                    await Task.Delay(100);
                }
                Console.WriteLine("Audio sent. Waiting for response...");
                break;
            case RealtimeServerUpdateResponseOutputAudioDelta delta:
                await outputAudio.WriteAsync(delta.Delta.ToMemory());
                break;
            case RealtimeServerUpdateResponseOutputAudioTranscriptDelta delta:
                Console.Write(delta.Delta);
                break;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionCompleted
                transcription:
                Console.WriteLine($"\n[User said]: {transcription.Transcript}");
                break;
            case RealtimeServerUpdateResponseDone done:
                if (done.Response.Status != RealtimeResponseStatus.Completed)
                {
                    throw new InvalidOperationException(
                        $"Response failed: {done.Response.Status}");
                }
                if (outputAudio.Length == 0)
                {
                    throw new InvalidOperationException(
                        "The response contains no audio.");
                }
                await File.WriteAllBytesAsync(
                    outputAudioFile, outputAudio.ToArray());
                Console.WriteLine(
                    $"\n\nSaved {outputAudio.Length} bytes of audio "
                    + $"to {outputAudioFile}");
                return;
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Code}: "
                    + error.Error.Message);
        }
    }
    throw new InvalidOperationException(
        "The connection closed before a response.");
    #pragma warning restore OPENAI002
    ```
2. Build and run the sample:

    ```dotnetcli
    dotnet run
    ```

---

The script saves the audio response to `output.pcm`. Play the output audio with FFplay:

```shell
ffplay -nodisp -autoexit -f s16le -sample_rate 24000 -ch_layout mono output.pcm
```

You can also convert the output to a WAV file with FFmpeg:

```shell
ffmpeg -f s16le -ar 24000 -ac 1 -i output.pcm output.wav
```

## Transcription example (C#)

This example sends `input.pcm` and prints the transcript without generating a conversational response. Use **PCM16 format at 24 kHz mono**, as in the audio-to-audio example.

Use OpenAI .NET 2.15.0 or later for this example.

Set `AZURE_OPENAI_DEPLOYMENT_NAME` to your realtime transcription model deployment name. This model doesn't support voice activity detection, so disable turn detection and commit the audio after sending the file.

# [Microsoft Entra ID](#tab/keyless)
1. Replace the contents of `Program.cs` with the following code:

    ```csharp
    #pragma warning disable OPENAI002
    using Azure.Core;
    using Azure.Identity;
    using OpenAI.Realtime;
    using System.ClientModel;
    
    string endpoint = Environment.GetEnvironmentVariable(
        "AZURE_OPENAI_ENDPOINT")
        ?? throw new InvalidOperationException("Set AZURE_OPENAI_ENDPOINT.");
    string deploymentName = Environment.GetEnvironmentVariable(
        "AZURE_OPENAI_DEPLOYMENT_NAME")
        ?? throw new InvalidOperationException(
            "Set AZURE_OPENAI_DEPLOYMENT_NAME.");
    
    DefaultAzureCredential credential = new();
    AccessToken token = await credential.GetTokenAsync(
        new TokenRequestContext(["https://ai.azure.com/.default"]));
    RealtimeClient client = new(
        new ApiKeyCredential(token.Token), new RealtimeClientOptions
    {
        Endpoint = new Uri(endpoint.TrimEnd('/') + "/openai/v1"),
    });
    
    using RealtimeSessionClient session =
        await client.StartTranscriptionSessionAsync();
    RealtimeTranscriptionSessionInputAudioOptions inputOptions = new()
    {
        AudioFormat = new RealtimePcmAudioFormat(),
        AudioTranscriptionOptions = new()
        {
            Model = deploymentName,
            Language = "en",
        },
    };
    inputOptions.DisableTurnDetection();
    RealtimeTranscriptionSessionOptions options = new()
    {
        AudioOptions = new() { InputAudioOptions = inputOptions },
    };
    
    await foreach (RealtimeServerUpdate update in session.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated:
                await session.ConfigureTranscriptionSessionAsync(options);
                break;
            case RealtimeServerUpdateSessionUpdated:
                using (FileStream audio = File.OpenRead("input.pcm"))
                {
                    await session.SendInputAudioAsync(audio);
                }
                await session.CommitPendingAudioAsync();
                Console.WriteLine("Audio sent. Waiting for transcription...");
                break;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionCompleted
                completed:
                if (string.IsNullOrWhiteSpace(completed.Transcript))
                {
                    throw new InvalidOperationException(
                        "The transcript is empty.");
                }
                Console.WriteLine($"Final transcript: {completed.Transcript}");
                return;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionFailed
                failed:
                throw new InvalidOperationException(
                    $"Transcription failed: {failed.Error.Message}");
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Message}");
        }
    }
    throw new InvalidOperationException(
        "The connection closed before transcription completed.");
    #pragma warning restore OPENAI002
    ```
2. Sign in to Azure:

    ```azurecli
    az login
    ```
3. Run the example:

    ```dotnetcli
    dotnet run
    ```

# [API key](#tab/api-key)
1. Replace the contents of `Program.cs` with the following code:

    ```csharp
    #pragma warning disable OPENAI002
    using OpenAI.Realtime;
    using System.ClientModel;
    
    string endpoint = Environment.GetEnvironmentVariable(
        "AZURE_OPENAI_ENDPOINT")
        ?? throw new InvalidOperationException("Set AZURE_OPENAI_ENDPOINT.");
    string deploymentName = Environment.GetEnvironmentVariable(
        "AZURE_OPENAI_DEPLOYMENT_NAME")
        ?? throw new InvalidOperationException(
            "Set AZURE_OPENAI_DEPLOYMENT_NAME.");
    string apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY")
        ?? throw new InvalidOperationException("Set AZURE_OPENAI_API_KEY.");
    
    RealtimeClient client = new(
        new ApiKeyCredential(apiKey), new RealtimeClientOptions
    {
        Endpoint = new Uri(endpoint.TrimEnd('/') + "/openai/v1"),
    });
    
    using RealtimeSessionClient session =
        await client.StartTranscriptionSessionAsync();
    RealtimeTranscriptionSessionInputAudioOptions inputOptions = new()
    {
        AudioFormat = new RealtimePcmAudioFormat(),
        AudioTranscriptionOptions = new()
        {
            Model = deploymentName,
            Language = "en",
        },
    };
    inputOptions.DisableTurnDetection();
    RealtimeTranscriptionSessionOptions options = new()
    {
        AudioOptions = new() { InputAudioOptions = inputOptions },
    };
    
    await foreach (RealtimeServerUpdate update in session.ReceiveUpdatesAsync())
    {
        switch (update)
        {
            case RealtimeServerUpdateSessionCreated:
                await session.ConfigureTranscriptionSessionAsync(options);
                break;
            case RealtimeServerUpdateSessionUpdated:
                using (FileStream audio = File.OpenRead("input.pcm"))
                {
                    await session.SendInputAudioAsync(audio);
                }
                await session.CommitPendingAudioAsync();
                Console.WriteLine("Audio sent. Waiting for transcription...");
                break;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionCompleted
                completed:
                if (string.IsNullOrWhiteSpace(completed.Transcript))
                {
                    throw new InvalidOperationException(
                        "The transcript is empty.");
                }
                Console.WriteLine($"Final transcript: {completed.Transcript}");
                return;
            case
                RealtimeServerUpdateConversationItemInputAudioTranscriptionFailed
                failed:
                throw new InvalidOperationException(
                    $"Transcription failed: {failed.Error.Message}");
            case RealtimeServerUpdateError error:
                throw new InvalidOperationException(
                    $"Realtime API error: {error.Error.Message}");
        }
    }
    throw new InvalidOperationException(
        "The connection closed before transcription completed.");
    #pragma warning restore OPENAI002
    ```
2. Run the example:

    ```dotnetcli
    dotnet run
    ```

---

::: zone-end