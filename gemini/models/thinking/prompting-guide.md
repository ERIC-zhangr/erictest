---
title: "思考提示指南"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/prompting-guide?hl=zh-cn
---

有效的提示对于最大限度地发挥 Gemini 思考模型的优势而言至关重要。本指南简要介绍了适用于思考模型的推荐提示实践。

## 从一般性指令开始

首先提供一些一般性的指令，描述期望获得的结果。先从一个低复杂度的提示开始，观察模型对应答的初步思考。

| **提示：** ``` Describe the most unusual or striking architectural feature you've ever seen in a building or structure. ``` **回答：** ``` <...> The most unusual architectural feature that has truly stayed with me is the "floating roof" of the Heydar Aliyev Center in Baku, Azerbaijan, designed by Zaha Hadid Architects. Visually, it's breathtaking. Imagine a vast, undulating landscape of pure white, seemingly draped over the building. It's not just a roof in the traditional sense; it's an extension of the ground, flowing seamlessly upwards and over the building's various spaces before curving back down to meet the earth again. There are no sharp angles, no rigid lines. Instead, everything is fluid, organic, and continuous. It resembles a giant, pristine white wave frozen in motion, or perhaps a sand dune sculpted by an unseen wind. <...> ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 提供分步说明

如果初步尝试未获得预期结果，可以提供更明确的分步说明来优化提示，引导 Gemini 更有针对性地去解决问题。这样，您就可以通过明确的建议和指导来引导模型初步理解任务。

| **提示：** ``` Now imagine that architectural feature is not just for looks, but has a specific function or purpose related to the building's environment or the people who use it. Explain what that function could be and how it enhances the building's overall design and usability. ``` **回答：** ``` <...> Let's imagine that the "floating roof" of the Heydar Aliyev Center is not purely aesthetic but serves a crucial environmental and user-centric function: it's designed as a sophisticated climate moderator and natural ventilation system for the Baku environment. Here's how this function would work and enhance the building: Function: Passive Climate Control and Natural Ventilation System Shading and Solar Heat Mitigation: The undulating curves of the white GFRC roof are strategically shaped and oriented to provide optimal shading throughout the day, year-round. Baku experiences intense sun, especially during the summer. The overhanging curves, acting like giant brise-soleils, would block direct sunlight from hitting the building's glass facade, significantly reducing solar heat gain. The varying heights and depths of the curves would create dynamic shade patterns, ensuring that different parts of the building are shaded at different times of the day, optimizing comfort and reducing the need for excessive air conditioning. The white color of the GFRC further enhances this by reflecting a large portion of the solar radiation. <...> ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 将多样本提示与思考功能结合使用

将多样本提示与思考功能结合使用可以进一步增强 Gemini 的理解能力，提高其回答的准确性。在提示中提供多个输入-输出对样本，为模型演示期望的行为及所需的输出格式。

| **提示：** ``` Example 1: User: What is the tallest mountain in the world? Assistant: Mount Everest Example 2: User: What is the largest ocean? Assistant: Pacific Ocean User: What is the longest river in the world? Assistant: ``` **回答：** ``` Amazon River ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 定义输出和行为

在构建用户将直接与模型互动的应用时，您可能需要提供相关风格指南来指示 Gemini 在进行输出和回答时应采用何种语气和格式。

### 系统指令

系统指令是指模型在处理提示之前所处理的一组指令。每次向模型输入提示时，模型都会先回想这些系统指令，因为通过这些指令可以获悉您期望的行为及回答。例如，您可以添加人设或角色、背景信息和格式设置指令等内容。

| **提示：** ``` System Instruction: You are a helpful and concise coding tutor. Always provide code examples and explain them briefly. User Prompt: Explain what is a closure in Javascript and give an example. ``` **回答：** ``` function outerFunction(outerVar) { function innerFunction(innerVar) { console.log(outerVar); // Accessing outerVar from outerFunction's scope console.log(innerVar); } return innerFunction; } const closureExample = outerFunction('I am from outer'); closureExample('I am from inner'); Explanation: A closure is created when a function (innerFunction in this example) is defined inside another function (outerFunction) and the inner function remembers and has access to the variables from the outer function's scope, even after the outer function has finished executing. In the example: outerFunction is called with 'I am from outer' and returns innerFunction. closureExample now holds a reference to innerFunction. When closureExample('I am from inner') is called, innerFunction executes. Even though outerFunction has already finished, innerFunction can still access and use outerVar (which is 'I am from outer') because of the closure. In essence, the innerFunction "closes over" the variables of its outer function's scope, creating a closure. ``` (gemini-2.5-pro-exp-03-25) |
| --- |

### 验证和反思

在系统指令或提示中直接添加具体的验证步骤。例如，让 Gemini 验证其来源、审查其推理过程、找出潜在错误并检查其最终回答。

| **提示：** ``` Verify the following statement and provide your sources: The capital of Brazil is Rio de Janeiro. ``` **回答：** ``` The statement "The capital of Brazil is Rio de Janeiro" is incorrect. The current capital of Brazil is Brasília. Rio de Janeiro was the capital of Brazil for a significant period, from 1763 to 1960. However, the capital was moved to Brasília in 1960 as part of a plan to develop the country's interior and create a more centrally located capital. Verification and Sources: You can easily verify this information from numerous reliable sources: Encyclopedias: Britannica: Searching for "Brazil" on Britannica will clearly state Brasília as the capital. https://www.britannica.com/place/Brazil (Look for the "Capital" information in the introductory summary or "Geography" section) Wikipedia: The Wikipedia article for "Brazil" also states Brasília as the capital. https://en.wikipedia.org/wiki/Brazil (Look in the infobox or introductory section) Government and Official Sources: CIA World Factbook: This is a highly reliable source for country information. Searching for "Brazil" will list Brasília as the capital. https://www.cia.gov/the-world-factbook/countries/brazil/ (Look under "Government" > "Capital") Official Website of the Brazilian Government (if accessible and in English): While navigating official government websites can sometimes be complex, they would definitively list Brasília as the capital. Geographic Resources: National Geographic: Their website and publications will confirm Brasília as the capital of Brazil. Atlases and Geography Textbooks: Any modern atlas or geography textbook will list Brasília as the capital. Why the confusion? The confusion might arise because: Rio de Janeiro is a very famous Brazilian city: It's a major tourist destination, known for its beaches, Carnival, and iconic landmarks like Christ the Redeemer. Its past status as capital adds to its historical significance and public recognition. Historical context: Rio de Janeiro was the capital for a long time. People who learned about Brazil in the past might remember it as the capital. In conclusion, the statement is false. The capital of Brazil is Brasília, not Rio de Janeiro. Rio de Janeiro was the former capital but is no longer the current capital. You can confidently use the sources listed above to verify this information. ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 调试和引导

Agent Studio 可让开发者在界面中查看模型的思考过程。当开发者在调试过程中检查提示时，这些信息会非常有用：

### 分析思考过程

仔细检查 Gemini 的思考过程，找出可能出错的地方。此项分析可为优化提示提供有价值的线索，并帮助您在应用中始终获得预期的回答。

示例场景：如果 Gemini 的思考过程表明它误解了复杂指令中的某个步骤，则您可以优化提示，明确说明该特定步骤。

| **提示：** ``` Step 1: Summarize the following article about quantum physics. Step 2: Translate the summary into Spanish. Step 3: Extract the key entities from the Spanish summary. Article: ... [Article Text] ... ``` **Gemini 的思考过程分析（示例）**： ``` The user wants me to process an article about Google's new quantum chip called Willow in three steps: Step 1: Summarize the article. Step 2: Translate the summary into Spanish. Step 3: Extract the key entities from the Spanish summary. Let's break down each step. Step 1: Summarize the article. I need to read the article and identify the main points. The article is about Google's new quantum chip, Willow, and its achievements. The key achievements are: Exponential error reduction as qubits scale up. Outperforming supercomputers in a benchmark computation (RCS). Willow is a step towards commercially relevant quantum computing. It's the first system below threshold for quantum error correction. It achieved a benchmark computation in under 5 minutes that would take a supercomputer 10 septillion years. It was fabricated in a new facility. It has state-of-the-art performance and high quality qubits. Google is looking towards real-world applications with Willow. Quantum computing will benefit AI. I will synthesize these points into a concise summary. Step 2: Translate the summary into Spanish. Once I have the summary in English, I will translate it into Spanish. I need to ensure the translation is accurate and natural-sounding in Spanish. Step 3: Extract the key entities from the Spanish summary. After translating the summary, I will identify and extract the key entities. Key entities are typically nouns or noun phrases that represent important objects, concepts, or actors. In this context, they will likely include: Names of chips (Willow, Sycamore) Companies/Organizations (Google Quantum AI, Google Research) Technologies (quantum chip, quantum computer, qubits, quantum error correction, superconducting quantum system, classical computers, supercomputers, AI) Benchmarks (random circuit sampling, RCS) People (Julian Kelly, Peter Shor, David Deutsch, Sergio Boixo, Hartmut Neven, John Preskill) Concepts (exponential error reduction, below threshold, beyond breakeven, state-of-the-art performance, commercially relevant applications, quantum mechanics, multiverse, T1 times, system benchmarks, algorithmic benchmarks) I will need to carefully review the Spanish summary to identify these entities and list them out. ``` |
| --- |

### 提供纠正反馈

如果您发现 Gemini 的推理存在错误或不一致，请在提示和系统指令中提供纠正反馈，以预测模型的回答可能在哪些方面偏离预期结果。

| **提示：** ``` You are an expert in botany. When asked to identify a plant, focus on leaf shape, flower structure, and stem characteristics. Identify this plant based on these characteristics: ... [Plant Characteristics Description] ... Previous incorrect response focused on habitat only. Please disregard habitat and focus on morphology. ``` **优化后的提示（如有需要，根据思考过程优化提示）**： ``` Previous incorrect response focused on habitat only. Please disregard habitat and focus on morphology. ``` **回答：** ``` Tabebuia vellosoi ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 充分利用长输出和长篇思考

思考过程会生成“想法”，作为 token 输出的一部分，展示 Gemini 的详细推理过程。如要充分利用这些输出，您可以：

### 检查推理过程

重点关注 Gemini 的推理过程（可在 Agent Studio 界面中查看），了解它如何分解任务以及如何为输出做出各种选择。这有助于您了解该模型得出结论的方式。

### 提供推理方面的指导

如果您希望输出内容特别长，不妨在提示中提供更多指导性指令，限定完成提示中呈现的任务所需的思考量。这样，您就可以为回答预留更多 token 输出。

*示例：如果您想要获得一份详细报告，则可以在提示中指定报告的各个部分和子部分，以引导 Gemini 进行思考并高效地构建输出内容。*

| **提示：** ``` Generate a detailed report on the impact of climate change on coastal ecosystems. Report Structure: Introduction Rising Sea Levels 2.1. Impact on Mangroves 2.2. Impact on Coral Reefs Ocean Acidification 3.1. Impact on Shellfish 3.2. Impact on Plankton Extreme Weather Events 4.1. Increased Storm Intensity 4.2. Coastal Erosion Conclusion Provide detailed analysis within each section. ``` **回答：** ``` <...> Climate Change Impact on Coastal Ecosystems: A Detailed Report 1. Introduction Coastal ecosystems, the dynamic interface between land and sea, are among the most productive and biodiverse environments on Earth. They provide crucial ecosystem services, including coastal protection, fisheries, carbon sequestration, and support for a vast array of species. However, these vital ecosystems are increasingly threatened by the multifaceted impacts of climate change. Driven by anthropogenic greenhouse gas emissions, climate change is manifesting in several interconnected ways that are profoundly altering the physical and chemical conditions of coastal environments. This report will delve into the key impacts of climate change on coastal ecosystems, focusing on rising sea levels, ocean acidification, and extreme weather events, and their specific consequences for critical habitats like mangroves and coral reefs, and key organisms like shellfish and plankton. Understanding these impacts is crucial for developing effective conservation and management strategies to mitigate the damage and enhance the resilience of these invaluable ecosystems. 2. Rising Sea Levels Rising sea levels are a direct and significant consequence of global warming, driven by thermal expansion of seawater and the melting of land ice (glaciers and ice sheets). This phenomenon poses a direct threat to low-lying coastal ecosystems by inundating habitats, altering salinity regimes, and increasing erosion rates. The rate of sea level rise is accelerating, and projections for the 21st century indicate a continued upward trend, with potentially devastating consequences for coastal environments. 2.1. Impact on Mangroves Mangrove forests are unique coastal ecosystems found in tropical and subtropical intertidal zones. They provide numerous benefits, including coastal protection against storms, nursery grounds for fish and invertebrates, and significant carbon sequestration... <...> ``` (gemini-2.5-pro-exp-03-25) |
| --- |

## 后续步骤

        窗口概览

### [思考型](../thinking.md)

了解 Gemini 的思考功能、支持的模型以及如何配置思考等级。

        指南

### [思考签名](thought-signatures.md)

了解如何使用思考签名在多轮和多步对话期间保留 Gemini 推理状态。

        指南

### [提示设计策略](../prompts/prompt-design-strategies.md)

探索 Gemini 模型的通用提示设计策略。
