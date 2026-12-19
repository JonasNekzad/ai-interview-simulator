# Interview knowledge base

These notes draw on the English captions of all 25 assigned videos. V01 is by Andrej Karpathy. V02–V25 are by IBM Technology. Each time link opens a source passage. The business exercises are original applications for interview practice.

## C01 · [AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations)

Use the [Anthropic Academy study notes](sources/anthropic-course-notes.md) to distinguish prediction, knowledge, working memory and steerability. Ask which limitation explains a particular failure and what would change the outcome.

## V01 · [Karpathy’s video on LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)

> “for the same prefix of tokens we're always getting a different answer” — [English captions, 48:59](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=2939s)

Tokenization changes what counts as a single step. A model assigns probabilities to possible continuations. Sampling can produce different answers to an identical prompt. Post-training shapes how a model responds to requests.

**Interview exercise**  
Why might an LLM miss a count in an invoice reference? Distinguish tokens from characters and suggest a verifiable counting tool.

**Source passages**  
[12:07](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=727s) · [48:59](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=2939s) · [1:00:52](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=3652s) · [1:58:34](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=7114s)

## V02 · [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

> “during training, the model learns to predict the next word in a sentence.” — [English captions, 3:29](https://www.youtube.com/watch?v=5sLYAQS9sWQ&t=209s)

Training data supplies examples, the transformer sets out how information flows, and training adjusts weights to improve prediction. A narrower set of examples can adapt a model to a task.

**Interview exercise**  
Would you fine-tune a writing style or an exchange rate? Explain why rates require a current source.

**Source passages**  
[02:20](https://www.youtube.com/watch?v=5sLYAQS9sWQ&t=140s) · [03:25](https://www.youtube.com/watch?v=5sLYAQS9sWQ&t=205s) · [04:02](https://www.youtube.com/watch?v=5sLYAQS9sWQ&t=242s)

## V03 · [AI, Machine Learning, Deep Learning and Generative AI Explained](https://www.youtube.com/watch?v=qYNweeDHiyU)

> “we're looking for outliers.” — [English captions, 4:06](https://www.youtube.com/watch?v=qYNweeDHiyU&t=246s)

Detecting unusual behaviour and generating an explanation serve different goals. Learning a pattern from examples is one approach within AI. Deep networks can serve both predictive and generative tasks.

**Interview exercise**  
Compare flagging an unusual payment with drafting an email to investigate it. Give each a separate success measure.

**Source passages**  
[03:07](https://www.youtube.com/watch?v=qYNweeDHiyU&t=187s) · [04:06](https://www.youtube.com/watch?v=qYNweeDHiyU&t=246s) · [06:19](https://www.youtube.com/watch?v=qYNweeDHiyU&t=379s)

## V04 · [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s)

> “Transformers use something called an attention mechanism.” — [English captions, 4:04](https://www.youtube.com/watch?v=ZXiruGOCn9s&t=244s)

The translation example illustrates how attention lets other positions inform the meaning of a token. Parallel processing of training sequences is compatible with generating one output token at a time.

**Interview exercise**  
Explain how “interest” changes between a loan note and a customer survey. Avoid assuming that every transformer has both an encoder and decoder.

**Source passages**  
[01:51](https://www.youtube.com/watch?v=ZXiruGOCn9s&t=111s) · [03:57](https://www.youtube.com/watch?v=ZXiruGOCn9s&t=237s) · [04:35](https://www.youtube.com/watch?v=ZXiruGOCn9s&t=275s)

## V05 · [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM)

> “performance degrades when the model must carefully consider the information that is in the middle of long context.” — [English captions, 10:16](https://www.youtube.com/watch?v=-QVoIxEpFkM&t=616s)

Chat history, instructions and retrieved documents compete for a finite budget measured in tokens. If an earlier turn drops out, the model may infer what was said. A token can be shorter than a word.

**Interview exercise**  
Distinguish a missing consolidation rule from one that is present but overlooked. Compare the actual input with the response.

**Source passages**  
[01:59](https://www.youtube.com/watch?v=-QVoIxEpFkM&t=119s) · [03:41](https://www.youtube.com/watch?v=-QVoIxEpFkM&t=221s) · [07:44](https://www.youtube.com/watch?v=-QVoIxEpFkM&t=464s) · [10:10](https://www.youtube.com/watch?v=-QVoIxEpFkM&t=610s)

## V06 · [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0)

> “LLMs may generalize from data without being able to verify its accuracy or relevance.” — [English captions, 4:30](https://www.youtube.com/watch?v=cfqtFvWOfg0&t=270s)

A statement can contradict another sentence or conflict with external facts. Even a reliable training set may omit the fact needed for a new question. Examples can guide format without proving an answer.

**Interview exercise**  
For a made-up revenue driver, ask what evidence would establish the cause. Accept an explicit statement of uncertainty.

**Source passages**  
[00:55](https://www.youtube.com/watch?v=cfqtFvWOfg0&t=55s) · [02:11](https://www.youtube.com/watch?v=cfqtFvWOfg0&t=131s) · [04:15](https://www.youtube.com/watch?v=cfqtFvWOfg0&t=255s) · [08:12](https://www.youtube.com/watch?v=cfqtFvWOfg0&t=492s)

## V07 · [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

> “A rules engine points at the exact condition that triggered the decision.” — [English captions, 4:42](https://www.youtube.com/watch?v=i1ZmNUbRGD4&t=282s)

A rule can expose the exact condition that decided a refund. An agent can interpret an ambiguous explanation, but its assessment may vary. In a combined workflow the clear cases can be settled first.

**Interview exercise**  
Who should decide a spending limit? Look for a policy check independent of the model, plus a route for ambiguous cases.

**Source passages**  
[02:25](https://www.youtube.com/watch?v=i1ZmNUbRGD4&t=145s) · [03:41](https://www.youtube.com/watch?v=i1ZmNUbRGD4&t=221s) · [04:38](https://www.youtube.com/watch?v=i1ZmNUbRGD4&t=278s) · [06:44](https://www.youtube.com/watch?v=i1ZmNUbRGD4&t=404s)

## V08 · [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

> “CBOW predicts a target word based on its surrounding context words.” — [English captions, 6:29](https://www.youtube.com/watch?v=wgfSDrqYMJ4&t=389s)

A vector represents patterns of word usage. In Word2Vec, CBOW infers a missing word from surrounding words. Skip-gram reverses that prediction task.

**Interview exercise**  
Explain why “supplier” may retrieve “vendor” while two similar account names could still refer to different entities.

**Source passages**  
[02:34](https://www.youtube.com/watch?v=wgfSDrqYMJ4&t=154s) · [03:20](https://www.youtube.com/watch?v=wgfSDrqYMJ4&t=200s) · [06:13](https://www.youtube.com/watch?v=wgfSDrqYMJ4&t=373s)

## V09 · [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo)

> “those relationships can definitely be represented there.” — [English captions, 4:48](https://www.youtube.com/watch?v=t9IDoenf-lo&t=288s)

A vector database makes similarity search practical across many stored representations. Search and recommendations can share this mechanism even when their outputs differ.

**Interview exercise**  
How would you retrieve an expense clause? Combine meaning-based search with exact entity and policy-date filters.

**Source passages**  
[01:34](https://www.youtube.com/watch?v=t9IDoenf-lo&t=94s) · [04:20](https://www.youtube.com/watch?v=t9IDoenf-lo&t=260s) · [06:00](https://www.youtube.com/watch?v=t9IDoenf-lo&t=360s)

## V10 · [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M)

> “First, go and retrieve relevant content.” — [English captions, 4:04](https://www.youtube.com/watch?v=T-D1OfcDW1M&t=244s)

The changing moon count illustrates how a once-plausible answer can become stale. Retrieval brings evidence into the request. A weak retriever can also cause unnecessary refusals.

**Interview exercise**  
Inspect which passages reached the model. Then supply a known-correct passage and check the response against it. Distinguish missing evidence from a misread source.

**Source passages**  
[01:06](https://www.youtube.com/watch?v=T-D1OfcDW1M&t=66s) · [04:08](https://www.youtube.com/watch?v=T-D1OfcDW1M&t=248s) · [04:57](https://www.youtube.com/watch?v=T-D1OfcDW1M&t=297s) · [05:35](https://www.youtube.com/watch?v=T-D1OfcDW1M&t=335s)

## V11 · [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8)

> “state ensures that the agent doesn't lose context mid task.” — [English captions, 5:12](https://www.youtube.com/watch?v=vD0E3EUb8-8&t=312s)

Wording and examples can guide the response. A travel assistant also needs the correct destination, booking state and access to current information. These are separate design decisions.

**Interview exercise**  
A close assistant uses the wrong period. Decide whether to rewrite instructions, pass the period explicitly or repair a tool call.

**Source passages**  
[00:53](https://www.youtube.com/watch?v=vD0E3EUb8-8&t=53s) · [02:28](https://www.youtube.com/watch?v=vD0E3EUb8-8&t=148s) · [05:08](https://www.youtube.com/watch?v=vD0E3EUb8-8&t=308s) · [06:08](https://www.youtube.com/watch?v=vD0E3EUb8-8&t=368s)

## V12 · [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k)

> “In your application, you're responsible for creating the tool definition.” — [English captions, 1:03](https://www.youtube.com/watch?v=h8gMhXYAv1k&t=63s)

A tool definition describes an available operation. The model can request it, the application executes it, and the result becomes input for the response. The requested arguments may be incorrect.

**Interview exercise**  
Walk through a rate lookup. Require validation of currencies, reporting date, returned data and any error response.

**Source passages**  
[00:26](https://www.youtube.com/watch?v=h8gMhXYAv1k&t=26s) · [01:03](https://www.youtube.com/watch?v=h8gMhXYAv1k&t=63s) · [02:16](https://www.youtube.com/watch?v=h8gMhXYAv1k&t=136s) · [02:44](https://www.youtube.com/watch?v=h8gMhXYAv1k&t=164s)

## V13 · [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY)

> “resources are read only data items or documents the server can provide.” — [English captions, 4:43](https://www.youtube.com/watch?v=7j1t3UZA1TY&t=283s)

An API specifies how to use a service. MCP provides a shared way for a client to discover and use capabilities such as tools and readable resources. A server may call an existing API.

**Interview exercise**  
Distinguish reading a policy from submitting an expense. Identify where the application must enforce permissions.

**Source passages**  
[01:34](https://www.youtube.com/watch?v=7j1t3UZA1TY&t=94s) · [04:37](https://www.youtube.com/watch?v=7j1t3UZA1TY&t=277s) · [07:01](https://www.youtube.com/watch?v=7j1t3UZA1TY&t=421s) · [09:57](https://www.youtube.com/watch?v=7j1t3UZA1TY&t=597s)

## V14 · [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI)

> “Another capability of agents is the ability to act.” — [English captions, 6:35](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=395s)

An agent can plan, call tools and revise the next step after observing a result. A fixed retrieval workflow may be sufficient for a narrower question.

**Interview exercise**  
When should an invoice lookup stop retrying? Require a stopping rule, safe handling of repeated actions and escalation.

**Source passages**  
[03:54](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=234s) · [06:19](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=379s) · [07:35](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=455s) · [08:53](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=533s)

## V15 · [Building AI Agents for Real-World Problems & Workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k)

> “Some requests follow a well-defined and low-risk execution path. Others require validation, approval, and sometimes escalations.” — [English captions, 3:45](https://www.youtube.com/watch?v=4Vg2aVtrX8k&t=225s)

Employee onboarding illustrates coordination across systems. Some requests can follow a predictable path while others need additional checks or human approval.

**Interview exercise**  
Trace an invoice from extraction to matching and approval. Explain what happens when the purchase order is missing.

**Source passages**  
[02:04](https://www.youtube.com/watch?v=4Vg2aVtrX8k&t=124s) · [03:45](https://www.youtube.com/watch?v=4Vg2aVtrX8k&t=225s) · [04:39](https://www.youtube.com/watch?v=4Vg2aVtrX8k&t=279s) · [06:05](https://www.youtube.com/watch?v=4Vg2aVtrX8k&t=365s)

## V16 · [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

> “These are the step-by-step workflows, the rules, the examples of input and output” — [English captions, 3:16](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=196s)

A skill stores a procedure in a named folder. Its description supports discovery, its instructions guide execution, and additional references can be loaded on demand. A tool connection serves a different purpose.

**Interview exercise**  
Use this simulator to explain what launches the interview, what sets the sequence and what supplies evidence.

**Source passages**  
[01:34](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=94s) · [03:02](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=182s) · [04:25](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=265s) · [05:45](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=345s) · [06:47](https://www.youtube.com/watch?v=Lg-meK5IU8Q&t=407s)

## V17 · [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo)

> “the agent just sees a lightweight index” — [English captions, 5:49](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=349s)

Working memory holds the current task. Semantic memory supplies facts, procedural memory supplies methods, and episodic memory recalls earlier events. Selecting relevant records helps control context size.

**Interview exercise**  
Classify a current invoice, a supplier term, a matching procedure and a past dispute. Explain which could become stale.

**Source passages**  
[02:20](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=140s) · [03:19](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=199s) · [05:38](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=338s) · [06:48](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=408s)

## V18 · [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4)

> “It all adds latency and processing time.” — [English captions, 1:45](https://www.youtube.com/watch?v=enLbj0igyx4&t=105s)

Training can reward successful problem solving. At inference, more evaluation or search can consume additional time and compute. Extra effort alone cannot validate a result.

**Interview exercise**  
Compare a complex reconciliation with a simple lookup. Decide where additional reasoning time has measurable value.

**Source passages**  
[00:53](https://www.youtube.com/watch?v=enLbj0igyx4&t=53s) · [01:45](https://www.youtube.com/watch?v=enLbj0igyx4&t=105s) · [03:33](https://www.youtube.com/watch?v=enLbj0igyx4&t=213s) · [05:19](https://www.youtube.com/watch?v=enLbj0igyx4&t=319s)

## V19 · [What Is an AI Stack?](https://www.youtube.com/watch?v=RRKwmeyIc24)

> “You might need to supplement with additional data.” — [English captions, 5:47](https://www.youtube.com/watch?v=RRKwmeyIc24&t=347s)

Infrastructure limits model options. Data provides business context, orchestration coordinates operations, and the interface determines what a user sees and can correct.

**Interview exercise**  
A dashboard shows the wrong currency. Trace the value through the source, transformation, model and display before changing models.

**Source passages**  
[00:54](https://www.youtube.com/watch?v=RRKwmeyIc24&t=54s) · [03:44](https://www.youtube.com/watch?v=RRKwmeyIc24&t=224s) · [05:42](https://www.youtube.com/watch?v=RRKwmeyIc24&t=342s) · [06:40](https://www.youtube.com/watch?v=RRKwmeyIc24&t=400s) · [07:38](https://www.youtube.com/watch?v=RRKwmeyIc24&t=458s)

## V20 · [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA)

> “the system should only have the capabilities that it absolutely needs and no more.” — [English captions, 7:51](https://www.youtube.com/watch?v=jrHRe9lSqqA&t=471s)

An instruction may arrive directly in a prompt or indirectly through a retrieved file. A benign user request can still bring hostile text into the model input. Restricted permissions limit possible effects.

**Interview exercise**  
For an uploaded receipt, separate extracting fields from authorising payments. Verify that a hostile document cannot override approval checks.

**Source passages**  
[03:15](https://www.youtube.com/watch?v=jrHRe9lSqqA&t=195s) · [05:05](https://www.youtube.com/watch?v=jrHRe9lSqqA&t=305s) · [07:49](https://www.youtube.com/watch?v=jrHRe9lSqqA&t=469s)

## V21 · [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg)

> “they may not be able to accurately capture edge cases or very specific or unusual scenarios.” — [English captions, 5:17](https://www.youtube.com/watch?v=kDY4TodQwbg&t=317s)

A benchmark combines examples, a test procedure and metrics. A narrow or saturated benchmark can hide weaknesses on fresh cases and rare exceptions.

**Interview exercise**  
Select an expense classifier using unseen real cases. Explain the differing cost of false approvals and unnecessary reviews.

**Source passages**  
[01:22](https://www.youtube.com/watch?v=kDY4TodQwbg&t=82s) · [02:06](https://www.youtube.com/watch?v=kDY4TodQwbg&t=126s) · [05:11](https://www.youtube.com/watch?v=kDY4TodQwbg&t=311s)

## V22 · [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y)

> “the longer output can be repetitive or go off track” — [English captions, 4:38](https://www.youtube.com/watch?v=trfUBIDeI1Y&t=278s)

Direct evaluation scores a response against a rubric. Pairwise evaluation compares alternatives. Ordering and length can influence a judge even when factual quality is unchanged.

**Interview exercise**  
Test a judge with swapped answer order and short versus padded responses. Check agreement against independent human decisions.

**Source passages**  
[00:44](https://www.youtube.com/watch?v=trfUBIDeI1Y&t=44s) · [01:55](https://www.youtube.com/watch?v=trfUBIDeI1Y&t=115s) · [03:48](https://www.youtube.com/watch?v=trfUBIDeI1Y&t=228s) · [04:27](https://www.youtube.com/watch?v=trfUBIDeI1Y&t=267s)

## V23 · [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko)

> “And then we have decision understanding.” — [English captions, 2:36](https://www.youtube.com/watch?v=jFHPEQi55Ko&t=156s)

Prediction quality, traceability and a decision-maker’s understanding answer different questions. A fraud reviewer needs evidence about the flagged transaction and the factors driving the decision.

**Interview exercise**  
Distinguish why a model flagged a payment from proof that fraud occurred. Specify the records a reviewer should inspect.

**Source passages**  
[00:42](https://www.youtube.com/watch?v=jFHPEQi55Ko&t=42s) · [02:19](https://www.youtube.com/watch?v=jFHPEQi55Ko&t=139s) · [04:17](https://www.youtube.com/watch?v=jFHPEQi55Ko&t=257s)

## V24 · [What is Synthetic Data?](https://www.youtube.com/watch?v=HIusawrGBN4)

> “It can't replicate the kind of unanticipated events that may occur in real life.” — [English captions, 4:26](https://www.youtube.com/watch?v=HIusawrGBN4&t=266s)

Generated data can supply labels or examples that are scarce in operational records. A generator may omit important variation. Success on generated cases alone is weak evidence of performance in production.

**Interview exercise**  
Design rare duplicate-invoice cases. Validate against real examples and check for leakage of sensitive records.

**Source passages**  
[01:57](https://www.youtube.com/watch?v=HIusawrGBN4&t=117s) · [02:41](https://www.youtube.com/watch?v=HIusawrGBN4&t=161s) · [04:12](https://www.youtube.com/watch?v=HIusawrGBN4&t=252s) · [05:42](https://www.youtube.com/watch?v=HIusawrGBN4&t=342s)

## V25 · [Select the right AI use case for your business](https://www.youtube.com/watch?v=C1ecR-sIE1A)

> “Do you really need GenAI for this project” — [English captions, 2:29](https://www.youtube.com/watch?v=C1ecR-sIE1A&t=149s)

The decision starts with the business outcome. Compare existing capabilities, integration effort, available skills and total cost before selecting a generative model.

**Interview exercise**  
Compare a threshold rule with a draft commentary tool. Give a baseline, benefit measure and reason to halt a pilot.

**Source passages**  
[00:59](https://www.youtube.com/watch?v=C1ecR-sIE1A&t=59s) · [01:49](https://www.youtube.com/watch?v=C1ecR-sIE1A&t=109s) · [02:23](https://www.youtube.com/watch?v=C1ecR-sIE1A&t=143s)
