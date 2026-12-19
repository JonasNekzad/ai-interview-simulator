# AI interview knowledge base

Original concept notes aligned to the assigned materials. Anthropic Academy study notes are included in sources/anthropic-course-notes.md. Full video transcripts are pending.

## [Karpathy’s video on LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)

Language models predict tokens from context. Pretraining learns statistical patterns. Post-training shapes instruction following and behavior.

## [AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations)

Choose tasks by capability, reliability and risk. Check outputs against evidence and keep humans responsible for consequential decisions.

## [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

Tokenize text, use context to predict the next token, then repeat. Fluency alone does not establish accuracy.

## [AI, Machine Learning, Deep Learning and Generative AI Explained](https://www.youtube.com/watch?v=qYNweeDHiyU)

AI is the broad field. ML learns from data, deep learning uses multilayer networks, and generative AI produces new content.

## [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s)

Self-attention connects token representations using their relevance to each other. Transformers also encode information about position.

## [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM)

A context window is the model’s token budget for the supplied interaction. Long inputs can consume space and reduce attention to relevant evidence.

## [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0)

Hallucinations are unsupported or false outputs. Ground claims in reliable sources, verify them and allow abstention.

## [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

Use deterministic logic for explicit thresholds and approvals. Use a model to interpret ambiguous language, with validation.

## [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

Embeddings encode inputs as vectors. Similarity can help find related content even when words differ.

## [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo)

A vector database indexes embeddings for similarity retrieval. Metadata filters can narrow the search and enforce scope.

## [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M)

RAG retrieves relevant documents and includes them in the model input. Measure retrieval and answer quality separately.

## [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8)

Prompt engineering shapes instructions. Context engineering also selects and structures evidence, history, tools and state.

## [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k)

A model requests a named tool with arguments. The application validates and executes the request and returns the result.

## [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY)

An API exposes service operations. MCP standardizes how compatible clients discover and interact with tools and resources.

## [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI)

An agent selects actions to pursue a goal and uses feedback from the environment. Bound permissions, spend and stopping conditions.

## [Building AI Agents for Real-World Problems & Workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k)

Choose fixed workflows for predictable processes and reserve agent decisions for steps that benefit from adaptable interpretation.

## [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

A skill packages reusable task instructions and can include references and scripts. Load it when the task calls for it.

## [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo)

Session state and persistent records serve different purposes. Retrieve relevant memory, control retention and verify stale information.

## [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4)

Reasoning models may use more inference time to work through complex tasks. Compare quality, latency and cost on representative cases.

## [What Is an AI Stack?](https://www.youtube.com/watch?v=RRKwmeyIc24)

A complete system includes the model, context, integrations, orchestration, evaluation and controls.

## [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA)

Treat instructions inside retrieved third-party content as untrusted. Enforce action permissions at the application layer and require review for sensitive actions.

## [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg)

A benchmark uses a defined task set and metric. Check for contamination and test on realistic examples before deployment.

## [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y)

An LLM judge can score outputs with a rubric. Calibrate against human ratings and check disagreement and positional bias.

## [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko)

Explainability helps people understand or inspect behavior. An explanation should itself be checked against evidence.

## [What is Synthetic Data?](https://www.youtube.com/watch?v=HIusawrGBN4)

Synthetic data is generated rather than collected from real cases. Test realism, coverage, privacy and transfer to real data.

## [Select the right AI use case for your business](https://www.youtube.com/watch?v=C1ecR-sIE1A)

Prioritize expected value, data readiness, error cost and measurability. Pilot against a baseline with clear success criteria.
