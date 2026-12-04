# MAI-Transcribe - Speech Service - Foundry Tools

来源：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe

MAI-Transcribe is a speech-to-text model family built by the Microsoft AI team. MAI-Transcribe-2 supports 60 languages, and MAI-Transcribe-2.5 supports 65 languages. MAI-Transcribe-2 supports a wide range of workloads including video captioning, meetings, clinical notes, call center documentation, accessibility tools, content creation, and voice agents. The model provides speaker diarization, strong performance in noisy environments, word-level timestamps, automatic language identification, keyword biasing, code switching, and configurable transcription styles (clean transcripts without fillers, or verbatim).

The following models are supported:

- `MAI-Transcribe-2.5`
- `MAI-Transcribe-2`

Note

For data privacy information, see [Fast transcription data privacy](https://learn.microsoft.com/azure/foundry/responsible-ai/speech-service/speech-to-text/data-privacy-security#fast-transcription).

## Prerequisites

- An Azure subscription. You can [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- [A Microsoft Foundry resource for Speech](https://portal.azure.com/#create/Microsoft.CognitiveServicesAIFoundry) in the Azure portal.
- The Speech resource key and region. After your Speech resource is deployed, select **Go to resource** to view and manage keys. For the current list of supported regions, see the **Transcribe with MAI-Transcribe** column in [Speech service regions](https://learn.microsoft.com/azure/ai-services/speech-service/regions?tabs=llmspeech#regions).
- An audio file in one of these formats: WAV, MP3, FLAC, or Ogg-Opus. For the maximum file size and audio duration, see the `audio` parameter in the [Transcriptions - Transcribe](https://learn.microsoft.com/en-us/rest/api/speechtotext/transcriptions/transcribe) REST reference. If you enable speaker diarization, see the note on recording length in the next section.

## Use a MAI-Transcribe model

Both MAI-Transcribe-2.5 and MAI-Transcribe-2 support the following features, configurable through API parameters.

Note

The examples below use MAI-Transcribe-2.5. To use MAI-Transcribe-2 instead, set `enhancedMode.model` to `"MAI-Transcribe-2"`.

| Feature | Parameter | Values | Default | Description |
| --- | --- | --- | --- | --- |
| **Model selection***(Required)* | `enhancedMode.``model` | `"MAI-Transcribe-2"` or `"MAI-Transcribe-2.5"` | None | **Set to call the MAI-Transcribe model.** |
| **Enhanced mode***(Required)* | `enhancedMode.``enabled` | `true` | `false` | `false` | **Set to `true` to call MAI-Transcribe.** |
| **Speaker diarization** | `diarization.``enabled` | `true` | `false` | `false` | Segments the recording by speaker and attributes each segment to the correct person. Returns speaker-labelled segments with `speaker`, `offsetMilliseconds`, and `durationMilliseconds` metadata. Supports shorter recordings than transcription without diarization; see the note that follows this table. |
| **Keyword biasing** | `phraseList.phrases` | Array of strings | `[]` | Biases recognition toward supplied keywords. MAI-Transcribe-2.5 supports up to 10,000 words, and MAI-Transcribe-2 supports up to 200 keywords. Use for domain-specific terminology, abbreviations, product names, and proper nouns that are hard to disambiguate from context alone. Terms are hints, not forced output. |
| **Word-level timestamps** | `modelOptions.``timestamps` | `"word"` | `"segment"` | `"none"` | `none` | Controls timing granularity. `"word"` returns `offsetMilliseconds` and `durationMilliseconds` for every word, enabling precise alignment, search, navigation, and editing. `"segment"` returns timing information for each segment: the output transcript is partitioned into segments by language and speaker. So when diarization is enabled, a segment is created for each speaker and language, and when it's disabled it's created for each language. `"none"` omits timing data. |
| **Transcription styles** | `modelOptions.``transcribeStyle` | `"verbatim"` | `"clean"` | `"verbatim"` | Controls output style. `"verbatim"` captures speech exactly as spoken, including filler words and false starts, for compliance, QA, and analysis workloads. `clean` removes fillers to produce readable captions, notes, and published transcripts. |
| **Language selection** | `locales` | [`"language_code"`] | *Unspecified (Automatic Detection)* | Allows forcing transcription in a specific language. This is a very strong hint to the model, and don't specify it unless you're absolutely certain that the recording is in the given language, and the default auto-detection doesn't work. Only one language can be provided here. MAI-Transcribe-2 supports 60 languages, and MAI-Transcribe-2.5 supports 65 languages. |
| **Code switching** | *Automatic* | — | — | For commonly blended language pairs such as Hinglish and Spanglish, handles conversations that move between languages mid-utterance. |
| **Noise robustness** | *Inherent* | — | — | Maintains transcription quality on audio recorded outside controlled environments, including background noise, overlapping speech, and variable microphone quality. |

::: zone pivot="ai-foundry"

To start using transcription with enhanced mode, first follow the [LLM Speech quickstart](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech?tabs=new-foundry%2Cwindows&amp;pivots=ai-foundry). Then, specify the `Model`.

::: zone-end

::: zone pivot="programming-language-rest"

To use the MAI-Transcribe model:

- Set the `enhancedMode.enabled` property to `true` in the request.
- Set the `enhancedMode.model` property to `"MAI-Transcribe-2"` or `"MAI-Transcribe-2.5"` in the request.
- Use one of the regions where MAI-Transcribe is available, as listed in the **Transcribe with MAI-Transcribe** column in [Speech service regions](https://learn.microsoft.com/azure/ai-services/speech-service/regions?tabs=llmspeech#regions).

```azurecli
curl --location 'https://YourResourceName.cognitiveservices.azure.com/speechtotext/transcriptions:transcribe?api-version=2025-10-15' \
--header 'Content-Type: multipart/form-data' \
--header 'Ocp-Apim-Subscription-Key: <YourSpeechResourceKey>' \
--form 'audio=@"YourAudioFile.wav"' \
--form 'definition={ 
  "enhancedMode": {
    "enabled": true,
    "model": "MAI-Transcribe-2.5"
  }
}'
```

Optionally, for `MAI-Transcribe-2.5` and `MAI-Transcribe-2`, enable speaker `diarization` to distinguish between speakers and attribute words to the right person within a recording.

```
 --form 'definition={ 
  "enhancedMode": {
    "enabled": true,
    "model": "MAI-Transcribe-2.5"
  },
  "diarization": {"enabled": true}
}
```

Optionally, for `MAI-Transcribe-2.5` and `MAI-Transcribe-2`, control the transcript style using `transcribeStyle`. The default output is `verbatim` if you need the raw spoken content preserved, including fillers (“um”, “uh”), false starts, and self‑corrections. Set `transcribeStyle` to `clean` if you need a readability‑optimized transcript that removes filler words and auto‑formats common speech patterns.

```
 --form 'definition={ 
  "enhancedMode": {
    "enabled": true,
    "model": "MAI-Transcribe-2.5",
    "modelOptions": {
      "transcribeStyle": "clean"
    }
  }
}
```

Optionally, for `MAI-Transcribe-2.5` and `MAI-Transcribe-2`, enable word‑level `timestamps` to provide precise timing for every word, supporting accurate alignment, search, navigation, and editing.

```
 --form 'definition={ 
  "enhancedMode": {
    "enabled": true,
    "model": "MAI-Transcribe-2.5",
    "modelOptions": {
      "timestamps": "word"
    }
  }
}
```

Optionally, add a list of phrases to increase accuracy in specialized domains by using `phraseList.phrases`. This feature implements keyword biasing. MAI-Transcribe-2.5 supports up to 10,000 words, and MAI-Transcribe-2 supports up to 200 keywords.

```
 --form 'definition={ 
  "enhancedMode": {
    "enabled": true,
    "model": "MAI-Transcribe-2.5"
  }, 
  "phraseList": {
     "phrases": ["phrase 1", "phrase 2"]
   },
 }'
```

Optionally, specify a language code in `locales` to force recognition in a single language. If you don't specify, the model automatically detects the language. For example:

```
--form 'definition={
  "locales": ["en"],
  "enhancedMode": {
    "enabled": true,
    "model":"MAI-Transcribe-2.5"
  }
}'
```

::: zone-end

::: zone pivot="programming-language-python"

To start using the MAI-Transcribe model, first follow the [Azure Speech API's quickstart guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech?tabs=new-foundry%2Cwindows&amp;pivots=programming-language-python) to use Fast Transcription API's `enhancedMode`. Then, specify `MAI-Transcribe-2` in the `enhancedMode.model` property. See the complete guide for all the parameters supported by MAI-Transcribe, currently only available under the **REST API** tab.

::: zone-end

::: zone pivot="programming-language-csharp"

To start using the MAI-Transcribe model, first follow the [Azure Speech API's quickstart guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech?tabs=new-foundry%2Cwindows&amp;pivots=programming-language-python) to use Fast Transcription API's `enhancedMode`. Then, specify `MAI-Transcribe-2` in the `enhancedMode.model` property. See the complete guide for all the parameters supported by MAI-Transcribe, currently only available under the **REST API** tab.

::: zone-end

::: zone pivot="programming-language-javascript"

To start using the MAI-Transcribe model, first follow the [Azure Speech API's quickstart guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech?tabs=new-foundry%2Cwindows&amp;pivots=programming-language-python) to use Fast Transcription API's `enhancedMode`. Then, specify `MAI-Transcribe-2` in the `enhancedMode.model` property. See the complete guide for all the parameters supported by MAI-Transcribe, currently only available under the **REST API** tab.

::: zone-end

::: zone pivot="programming-language-java"

To start using the MAI-Transcribe model, first follow the [Azure Speech API's quickstart guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech?tabs=new-foundry%2Cwindows&amp;pivots=programming-language-python) to use Fast Transcription API's `enhancedMode`. Then, specify `MAI-Transcribe-2` in the `enhancedMode.model` property. For a complete guide to all the parameters supported by MAI-Transcribe, see the **REST API** tab.

::: zone-end

## Supported regions for MAI-Transcribe-2 and MAI-Transcribe-2.5

MAI-Transcribe-2 and MAI-Transcribe-2.5 are available in the following Azure regions:

| Region | MAI-Transcribe-2 | MAI-Transcribe-2.5 |
| --- | --- | --- |
| `centralindia` | Supported | Supported |
| `centralus` | Supported | Supported |
| `eastus` | Supported | Supported |
| `northeurope` | Supported | Supported |
| `southeastasia` | Supported | Supported |
| `swedencentral` | Supported | Supported |
| `westeurope` | Supported | Supported |
| `westus` | Supported | Supported |
| `westus2` | Supported | Supported |

For regional availability of other Speech features, see [Speech service regions](https://learn.microsoft.com/azure/ai-services/speech-service/regions?tabs=llmspeech#regions).

## Language support

By default, the model operates in multilingual mode. The following table compares the 60 languages supported by MAI-Transcribe-2 with the 65 languages supported by MAI-Transcribe-2.5:

| Language code | Language | MAI-Transcribe-2.5 support | MAI-Transcribe-2 support |
| --- | --- | --- | --- |
| `af` | Afrikaans | ✅ | ✅ |
| `ar` | Arabic | ✅ | ✅ |
| `as` | Assamese | ✅ | ✅ |
| `az` | Azerbaijani | ✅ | ✅ |
| `bg` | Bulgarian | ✅ | ✅ |
| `bn` | Bengali | ✅ | ✅ |
| `bs` | Bosnian | ✅ | ✅ |
| `ca` | Catalan | ✅ | ✅ |
| `cs` | Czech | ✅ | ✅ |
| `cy` | Welsh | ✅ |  |
| `da` | Danish | ✅ | ✅ |
| `de` | German | ✅ | ✅ |
| `el` | Greek | ✅ | ✅ |
| `en` | English | ✅ | ✅ |
| `es` | Spanish | ✅ | ✅ |
| `et` | Estonian | ✅ | ✅ |
| `fa` | Persian | ✅ | ✅ |
| `fi` | Finnish | ✅ | ✅ |
| `fil` | Filipino | ✅ | ✅ |
| `fr` | French | ✅ | ✅ |
| `gl` | Galician | ✅ | ✅ |
| `gu` | Gujarati | ✅ | ✅ |
| `he` | Hebrew | ✅ | ✅ |
| `hi` | Hindi | ✅ | ✅ |
| `hr` | Croatian | ✅ |  |
| `hu` | Hungarian | ✅ | ✅ |
| `hy` | Armenian | ✅ | ✅ |
| `id` | Indonesian | ✅ | ✅ |
| `is` | Icelandic | ✅ | ✅ |
| `it` | Italian | ✅ | ✅ |
| `ja` | Japanese | ✅ | ✅ |
| `jv` | Javanese | ✅ |  |
| `kk` | Kazakh | ✅ | ✅ |
| `kn` | Kannada | ✅ | ✅ |
| `ko` | Korean | ✅ | ✅ |
| `lt` | Lithuanian | ✅ | ✅ |
| `lv` | Latvian | ✅ | ✅ |
| `mk` | Macedonian | ✅ | ✅ |
| `ml` | Malayalam | ✅ | ✅ |
| `mr` | Marathi | ✅ | ✅ |
| `ms` | Malay | ✅ | ✅ |
| `my` | Burmese | ✅ |  |
| `nb` | Norwegian Bokmål | ✅ | ✅ |
| `ne` | Nepali | ✅ | ✅ |
| `nl` | Dutch | ✅ | ✅ |
| `or` | Odia | ✅ | ✅ |
| `pa` | Punjabi (Gurmukhi script) | ✅ | ✅ |
| `pl` | Polish | ✅ | ✅ |
| `pt` | Portuguese | ✅ | ✅ |
| `ro` | Romanian | ✅ | ✅ |
| `ru` | Russian | ✅ | ✅ |
| `sk` | Slovak | ✅ | ✅ |
| `sl` | Slovenian | ✅ | ✅ |
| `sr` | Serbian | ✅ |  |
| `sv` | Swedish | ✅ | ✅ |
| `sw` | Swahili | ✅ | ✅ |
| `ta` | Tamil | ✅ | ✅ |
| `te` | Telugu | ✅ | ✅ |
| `th` | Thai | ✅ | ✅ |
| `tr` | Turkish | ✅ | ✅ |
| `uk` | Ukrainian | ✅ | ✅ |
| `ur` | Urdu | ✅ | ✅ |
| `vi` | Vietnamese | ✅ | ✅ |
| `yue` | Cantonese | ✅ | ✅ |
| `zh` | Chinese (simplified) | ✅ | ✅ |

### Use MAI-Transcribe with Voice Live

You can also use the MAI-Transcribe model for input audio transcription in the [Voice Live API](https://learn.microsoft.com/azure/ai-services/speech-service/voice-live). Set the `model` field in the `input_audio_transcription` session configuration. For details, see [How to customize Voice Live input and output](https://learn.microsoft.com/azure/ai-services/speech-service/voice-live-how-to-customize).

## Quotas and limits

The following table summarizes the default quotas and limits for MAI-Transcribe.

| Quota | Standard (S0) |
| --- | --- |
| Default requests per minute | 600 requests per minute (RPM) |
| Default audio hours per day | 100 audio hours per day |

To increase these limits, submit a quota increase request.

For more information, see [Fast transcription: Increase maximum requests per minute](https://learn.microsoft.com/azure/ai-services/speech-service/speech-services-quotas-and-limits#fast-transcription-increase-maximum-requests-per-minute).

### Request a quota increase

To increase the concurrent request limit for your resource, submit a support request. You can also use a support request to check the current limit. Follow these steps to collect your resource information and submit the request:

1. Go to the [Azure portal](https://portal.azure.com/).
2. Select the resource for which you want to increase the concurrent request limit.
3. In the **Resource Management** group, select **Properties**.
4. Copy and save the values of the following fields:

    - **Subscription ID**
    - **Resource ID**
    - **Location** (your endpoint region)
5. Ensure that you have the required information listed in the previous steps.
6. Go to the [Foundry Tools Quota Increase Request form](https://aka.ms/foundry-tools-quota-increase).
7. Provide the requestor details:

    - First name
    - Last name
    - Work or organization email address
    - Company or organization name
8. Provide the resource information:

    - Azure subscription ID
    - Foundry Tools resource ID
    - Foundry Tools resource region
9. Provide the requested quota increase:

    - New quota limits requested: requests per minute (RPM) and daily audio hours
    - Average audio length per API request
    - Business justification for the limit increase. Include "MAI-Transcribe: maximum requests per minute and hours per day".
10. Select the Foundry Tools product **Azure Speech**, and then select **Next**.
11. Select the Azure Speech feature for which you're requesting an increase:

    - **Maximum requests per minute for fast transcription**
12. Add the additional feature-specific information requested in the form, and then select **Next**.
13. On the final page, provide additional account contact information or your partner's contact name and email address.
14. Answer the two confirmation questions, and then select **Submit**.
15. Note the support request number in Azure portal notifications. You will be contacted shortly about your request.

You will receive a confirmation email that includes your application ID. Check your spam folder if you don't receive the email. Ensure that you can receive follow-up communication about your case.