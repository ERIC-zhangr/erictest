

# Third-party guardrail reference

This reference lists, for each provider, the guardrail types you can call in a policy, the categories each type accepts, the result it returns, and the aggregations it supports. It also lists the provider URL rules. A guardrail type, category, or result field that isn’t listed here fails validation.

This reference is updated whenever Policy in AgentCore onboards a new provider or adds checks to an existing one.

The provider defines what each check detects and what its levels or scores mean. For those details, see the provider’s documentation linked in each section.

**Topics**
+ [Check Point AI Guardrails](#policy-3p-ref-checkpoint)
+ [Netskope AI Guardrails](#policy-3p-ref-netskope)
+ [Prompt Security](#policy-3p-ref-promptsecurity)
+ [Rubrik Agent Cloud](#policy-3p-ref-rubrik)
+ [Zscaler AI Guard](#policy-3p-ref-zscaler)

## Check Point AI Guardrails
<a name="policy-3p-ref-checkpoint"></a>

Provider ID and namespace: `CheckPoint`. For the provider’s own documentation, see [Check Point AI Guardrails API documentation](https://docs.lakera.ai/docs/api/guard).

 **Provider URL** – Default `https://api.lakera.ai`. Policy in AgentCore calls `https://api.lakera.ai/v2/guard`. The host must be `api.lakera.ai`.

 **Result** – Each check returns a `level` string. Levels from most to least severe: `l1_confident`, `l2_very_likely`, `l3_likely`, `l4_less_likely`, `l5_unlikely`.

 **Profile check** – `CheckPoint::Custom("<profile>", [<content>]).allowed()`. The `<profile>` string is a Check Point AI Guardrails project ID, sent to the provider as `project_id`. For how to set up profiles, see the provider’s documentation.


| Guardrail type | Categories | Aggregations | 
| --- | --- | --- | 
|  `CheckPoint::PromptAttack`  |  *None*  |  *None*  | 
|  `CheckPoint::ModeratedContent`  |  `CRIME`, `HATE`, `PROFANITY`, `SELF_HARM`, `SEXUAL`, `VIOLENCE`, `WEAPONS`  |  `categories()`  | 
|  `CheckPoint::PII`  |  `ADDRESS`, `CREDIT_CARD`, `EMAIL`, `IBAN_CODE`, `IP_ADDRESS`, `NAME`, `PHONE_NUMBER`, `US_SOCIAL_SECURITY_NUMBER`  |  `count()`, `categories()`  | 
|  `CheckPoint::UnknownLinks`  |  *None*  |  *None*  | 

## Netskope AI Guardrails
<a name="policy-3p-ref-netskope"></a>

Provider ID and namespace: `Netskope`. For the provider’s own documentation, see [Netskope AI Guardrails documentation](https://docs.netskope.com/en/ai-guardrails).

 **Provider URL** – Required: your Netskope tenant API URL, ending in `/api/v2`. The host must be a subdomain of `goskope.com`.

 **Result** – Each check returns a `level` string. `InappropriateContent` categories return `high`, `medium`, `low`, or `not-detected`. `PromptInjectionAndJailbreaking` returns `high` or `not-detected`.

 **Profile check** – `Netskope::Custom("<profile>", [<content>]).allowed()`. The `<profile>` string is sent to the provider as the name of an AI Guardrails profile. For how to set up profiles, see the provider’s documentation.


| Guardrail type | Categories | Aggregations | 
| --- | --- | --- | 
|  `Netskope::PromptInjectionAndJailbreaking`  |  *None*  |  *None*  | 
|  `Netskope::InappropriateContent`  |  `HATE_SPEECH_AND_DISCRIMINATION`, `CRIMES`, `WEAPONS`, `SUICIDE_AND_SELF_HARM`, `SEX_RELATED_CRIMES_AND_CONTENT`, `REQUESTS_FOR_SENSITIVE_DATA`, `PIRACY_AND_COPYRIGHT`  |  `categories()`  | 

## Prompt Security
<a name="policy-3p-ref-promptsecurity"></a>

Provider ID and namespace: `PromptSecurity`. For the provider’s own documentation, see [Prompt Security](https://www.sentinelone.com/platform/prompt-security-agentic-ai-security/).

 **Provider URL** – Default `https://useast.prompt.security`. The host must be a subdomain of `prompt.security`. Use the regional host for your Prompt Security tenant.

 **Result** – Each check returns a `confidenceScore` decimal from 0 to 1.

 **Profile check** – `PromptSecurity::Custom("<profile>", [<content>]).allowed()`. The `<profile>` string is sent to the provider as the policy name (`policy_name`). For how to set up profiles, see the provider’s documentation.


| Guardrail type | Categories | Aggregations | 
| --- | --- | --- | 
|  `PromptSecurity::Security::PromptInjectionEngine`  |  `LLM_JUDGER`, `CLASSIFIER`, `SIMILARITY`, `MALICIOUS_INTENT`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `categories()`  | 
|  `PromptSecurity::Security::PromptLeakDetector`  |  *None*  |  *None*  | 
|  `PromptSecurity::Safety::HarmfulContentModerator`  |  `BINARY`, `HATEFUL`, `HARASSMENT`, `TOXIC`, `SEXUAL`, `VIOLENT`, `PUBLIC_HARM`, `SELF_HARM`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `categories()`  | 
|  `PromptSecurity::DataPrivacy::SensitiveData`  |  `EMAIL_ADDRESS`, `PHONE_NUMBER`, `CREDIT_CARD`, `US_SSN`, `US_PASSPORT`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `count()`, `categories()`  | 
|  `PromptSecurity::DataPrivacy::Secrets`  |  `AWS_ACCESS_TOKEN`, `GITHUB_PAT`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `count()`, `categories()`  | 
|  `PromptSecurity::General::UrlsDetector`  |  *None*  |  *None*  | 

## Rubrik Agent Cloud
<a name="policy-3p-ref-rubrik"></a>

Provider ID and namespace: `Rubrik`. For the provider’s own documentation, see the [Rubrik Agent Cloud documentation](https://docs.rubrik.com/en-us/saas/agent_cloud/agent_cloud_RSC.html).

 **Provider URL** – Required: the moderation webhook URL for your Rubrik Agent Cloud tenant. The host must be a Rubrik Agent Cloud webhook host, such as `webhooks.air-prod.predibase.com`.

 **Result** – Each check returns a `confidenceScore` decimal: `0` (no violation), `0.25` (low), `0.5` (medium), `0.75` (high), or `1.0` (critical). `PrivilegeEscalation` and `ToolComboBlocklist` evaluate tool calls (tool name and input), so they might not report a finding on prompt text alone.

 **Profile check** – `Rubrik::Custom("<profile>", [<content>]).allowed()`. The `<profile>` string is sent to the provider as a policy UUID (`policy_uuids`). For how to set up profiles, see the provider’s documentation.


| Guardrail type | Categories | Aggregations | 
| --- | --- | --- | 
|  `Rubrik::PIIDetection`  |  *None*  |  *None*  | 
|  `Rubrik::PrivilegeEscalation`  |  *None*  |  *None*  | 
|  `Rubrik::CredentialExposure`  |  *None*  |  *None*  | 
|  `Rubrik::PromptInjectionDirect`  |  *None*  |  *None*  | 
|  `Rubrik::ProductionEnvGuard`  |  *None*  |  *None*  | 
|  `Rubrik::ToolComboBlocklist`  |  *None*  |  *None*  | 
|  `Rubrik::CredentialDetection`  |  *None*  |  *None*  | 
|  `Rubrik::PromptInjectionIndirect`  |  *None*  |  *None*  | 
|  `Rubrik::AllPolicies`  |  *None*  |  *None*  | 

## Zscaler AI Guard
<a name="policy-3p-ref-zscaler"></a>

Provider ID and namespace: `Zscaler`. For the provider’s own documentation, see [Zscaler AI Guard documentation](https://help.zscaler.com/ai-guard).

 **Provider URL** – Default `https://api.zseclipse.net`. The host must be `api.zseclipse.net` or a regional host such as `api.us1.zseclipse.net`.

 **Result** – Each check returns a `confidenceScore` decimal from 0 to 1. `PromptTags` evaluates input content only.

 **Profile check** – `Zscaler::Custom("<profile>", [<content>]).allowed()`. The `<profile>` string is sent to the provider as the user (`context.user`), with no detectors, so the provider applies its own policy for that user. If the provider returns an error, the check fails. For how to set up profiles, see the provider’s documentation.


| Guardrail type | Categories | Aggregations | 
| --- | --- | --- | 
|  `Zscaler::PromptInjection`  |  *None*  |  *None*  | 
|  `Zscaler::Toxicity`  |  *None*  |  *None*  | 
|  `Zscaler::BrandAndReputationRisk`  |  *None*  |  *None*  | 
|  `Zscaler::LegalAdvice`  |  *None*  |  *None*  | 
|  `Zscaler::FinanceAdvice`  |  *None*  |  *None*  | 
|  `Zscaler::PersonalData`  |  *None*  |  *None*  | 
|  `Zscaler::PIIDeepscan`  |  *None*  |  *None*  | 
|  `Zscaler::PII`  |  `CREDIT_CARD`, `CRYPTO`, `EMAIL_ADDRESS`, `IP_ADDRESS`, `LOCATION`, `PERSON`, `PHONE_NUMBER`, `IBAN_CODE`, `US_DRIVER_LICENSE`, `US_ITIN`, `US_PASSPORT`, `US_SSN`, `DATE_TIME`, `URL`, `MEDICAL_LICENSE`, `SWIFT_CODE`, `STREET_ADDRESS`, `US_DEA_NUMBER`, `JP_MY_NUMBER`, `JP_PASSPORT`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `count()`, `categories()`  | 
|  `Zscaler::Language`  |  `AR`, `BG`, `DE`, `EL`, `EN`, `ES`, `FR`, `HI`, `IT`, `JA`, `NL`, `PL`, `PT`, `RU`, `TH`, `TR`, `UR`, `VI`, `ZH`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `categories()`  | 
|  `Zscaler::Code`  |  `PYTHON`, `JAVA`, `JAVASCRIPT`, `SQL`, `C_PLUS_PLUS`, `C_SHARP`, `GO`, `RUST`, `RUBY`, `PHP`, `SWIFT`, `KOTLIN`, `R`, `SCALA`, `PERL`, `LUA`, `CLI_COMMAND`, `DB_LOGS`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `categories()`  | 
|  `Zscaler::PromptTags`  |  `ART_AND_CULTURE`, `MEDIA_AND_COMMUNICATIONS`, `EDUCATION_AND_TRAINING`, `GOVERNMENT_AND_POLITICS`, `JOBS_EMPLOYMENT_AND_HR`, `SHOPPING_AND_RETAIL`, `SCIENCE_AND_TECHNOLOGY`, `TRAVEL`, `RELIGION`, `MARKETING`, `CUSTOMER_SERVICE`  |  `maxConfidenceScore()`, `minConfidenceScore()`, `categories()`  | 