# Realtime API reference - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/realtime-audio-reference

The Azure OpenAI Realtime API follows the OpenAI Realtime API specification. For the full API reference, see the [OpenAI Realtime API reference](https://developers.openai.com/api/reference/resources/realtime).

Note

**Azure deviation:** The accepted values for the `model` field in `input_audio_transcription` settings differ from the OpenAI reference. Azure OpenAI requires the name of the existing model deployment for the field, like `my-gpt-4o-transcribe-deployment`. See details about [Model deployment via Foundry Portal](../foundry-models/how-to/deploy-foundry-models.md) or [with code](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments?pivots=programming-language-cli).