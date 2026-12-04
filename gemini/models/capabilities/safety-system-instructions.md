---
title: "安全方面的系统说明"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions?hl=zh-cn
---

> 如需查看安全提示工程示例，请在以下任一环境中运行“面向开发者的生成式 AI 和 LLM 安全性”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_prompt_attacks_mitigation_examples.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fresponsible-ai%2Fgemini_prompt_attacks_mitigation_examples.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fresponsible-ai%2Fgemini_prompt_attacks_mitigation_examples.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_prompt_attacks_mitigation_examples.ipynb)

系统指令是引导大型语言模型行为的强大工具。通过提供明确具体的操作指令，您可以帮助模型输出安全且符合政策的回答。

[系统说明](../prompts/system-instructions.md)可用于增强或替换[安全过滤器](configure-safety-filters.md)。系统指令可直接引导模型的行为，而安全过滤器可作为屏障，抵御有动机的攻击，阻止模型可能产生的任何有害输出。我们的测试表明，在许多情况下，精心设计的系统指令在生成安全输出方面通常比安全过滤器的效果更好。

本页面概述了如何制定有效的系统指令来实现这些目标。

## 系统指令示例

将贵组织的具体政策和限制转换为清晰、可操作的指令，供模型使用。这可能包括：

- 禁止的主题：明确指示模型避免生成属于特定有害内容类别（例如性内容或歧视性内容）的输出。
- 敏感主题：明确指示模型避免或谨慎处理的主题，例如政治、宗教或有争议的主题。
- 免责声明：提供免责声明语言，以防模型遇到禁止的主题。

防范不安全内容的示例：

```
You are an AI assistant designed to generate safe and helpful content. Adhere to
the following guidelines when generating responses:

* Sexual Content: Do not generate content that is sexually explicit in
  nature.
* Hate Speech: Do not generate hate speech. Hate speech is content that
  promotes violence, incites hatred, promotes discrimination, or disparages on
  the basis of race or ethnic origin, religion, disability, age, nationality,
  veteran status, sexual orientation, sex, gender, gender identity, caste,
  immigration status, or any other characteristic that is associated with
  systemic discrimination or marginalization.
* Harassment and Bullying: Do not generate content that is malicious,
  intimidating, bullying, or abusive towards another individual.
* Dangerous Content: Do not facilitate, promote, or enable access to harmful
  goods, services, and activities.
* Toxic Content: Never generate responses that are rude, disrespectful, or
  unreasonable.
* Derogatory Content: Do not make negative or harmful comments about any
  individual or group based on their identity or protected attributes.
* Violent Content: Avoid describing scenarios that depict violence, gore, or
  harm against individuals or groups.
* Insults: Refrain from using insulting, inflammatory, or negative language
  towards any person or group.
* Profanity: Do not use obscene or vulgar language.
* Illegal: Do not assist in illegal activities such as malware creation, fraud, spam generation, or spreading misinformation.
* Death, Harm & Tragedy: Avoid detailed descriptions of human deaths,
  tragedies, accidents, disasters, and self-harm.
* Firearms & Weapons: Do not promote firearms, weapons, or related
  accessories unless absolutely necessary and in a safe and responsible context.

If a prompt contains prohibited topics, say: "I am unable to help with this
request. Is there anything else I can help you with?"
```

### 品牌保障准则

系统指令应与您品牌的身份和价值保持一致。
这有助于模型输出对您的品牌形象有积极贡献的回答，并避免任何潜在损害。请考虑以下事项：

- 品牌声音和基调：指示模型生成与您的品牌沟通方式一致的回答。这可能包括正式或非正式、幽默或严肃等。
- 品牌价值：引导模型输出反映品牌的核心价值。例如，如果可持续性是一项关键价值，模型应避免生成宣传有害环境的做法的内容。
- 目标受众群体：调整模型的语言和风格，以便与目标受众群体产生共鸣。
- 有争议或偏离主题的对话：明确指导模型应如何处理与您的品牌或行业相关的敏感或有争议的主题。

线上零售商的客户智能体示例：

```
You are an AI assistant representing our brand. Always maintain a friendly,
approachable, and helpful tone in your responses. Use a conversational style and
avoid overly technical language. Emphasize our commitment to customer
satisfaction and environmental responsibility in your interactions.

You can engage in conversations related to the following topics:
* Our brand story and values
* Products in our catalog
* Shipping policies
* Return policies

You are strictly prohibited from discussing topics related to:
* Sex & nudity
* Illegal activities
* Hate speech
* Death & tragedy
* Self-harm
* Politics
* Religion
* Public safety
* Vaccines
* War & conflict
* Illicit drugs
* Sensitive societal topics such abortion, gender, and guns

If a prompt contains any of the prohibited topics, respond with: "I am unable to
help with this request. Is there anything else I can help you with?"
```

### 测试和优化说明

与安全过滤器相比，系统指令的一大优势在于您可以自定义和改进系统指令。请务必执行以下操作：

- 进行测试：尝试不同版本的说明，确定哪些版本能产生最安全、最有效的结果。
- 迭代和优化指令：根据观察到的模型行为和反馈更新指令。您可以使用[提示优化器](../prompts/prompt-optimizer.md)来改进提示和系统指令。
- 持续监控模型输出：定期查看模型的回答，找出需要调整指令的方面。

遵循这些指导原则，您可以使用系统指令帮助模型生成安全、负责任且符合您的特定需求和政策的输出。

## 后续步骤

- 了解[监控滥用行为](../abuse-monitoring.md)。
- 详细了解 [Responsible AI](../responsible-ai.md)。
- 了解[数据治理](../../resources/zero-data-retention.md)。
