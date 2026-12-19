# Anthropic Academy | AI Capabilities and Limitations

Original practice notes based on the provider's public course materials.
[Claude Academy course](https://academy.claude.com/courses/ai-capabilities-and-limitations)
[Assigned Coursera course](https://www.coursera.org/learn/ai-capabilities-and-limitations)

## Getting started
A classifier assigns labels, a predictor estimates a target, and a generative model produces new output such as text. During pretraining an LLM learns patterns from a large corpus. Post-training can shape how it follows instructions, responds to feedback, and expresses uncertainty. A model's agreeable tone is not evidence that a claim is correct.

## Next-token prediction
A text model repeatedly predicts a distribution over possible next tokens using the context it has received. Decoding selects a token and the model continues from the expanded sequence. A natural-sounding continuation can include an unsupported detail. Ask the candidate to distinguish fluency from a checked factual claim.

## Knowledge
Learned knowledge varies with what the model saw during training and when it was trained. When a reporting task depends on a current exchange rate or a company-specific policy, use the relevant trusted source or tool and check the returned evidence. A confident answer alone does not establish that the model had access to the required fact.

## Working memory
The context window limits the text the model can consider in a request. Even within that limit, a key detail can be missed among irrelevant material. For a long reporting pack, retrieve the passages that support the question, label the reporting period and entity, and pass in a focused context. Reintroduce essential information if later turns no longer contain it.

## Steerability
Instructions can shape format and scope. A concrete output contract is easier to check than a vague request to produce a good answer. For example, require one row per claim, a reference to the source, and an explicit indication of insufficient evidence. Use code or independent checks for arithmetic and compliance with the contract.

## Combined practice
A controller asks an LLM to explain a variance from a long management report. Discuss whether a poor answer stems from unavailable knowledge, overloaded context, vague instructions, or plausible-sounding fabrication. Explain a specific correction and how to verify it.
