---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch19-ai-and-machine-learning-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 19, AI and Machine Learning Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: The system around the model.

An artificial intelligence system is only as trustworthy as its data provenance, authorization,
evaluation and fallback. The system around the model decides.

## 2. The smallest pattern that works

- layout: figure
- visual: Figure 19.2, the questions and patterns revealed in order
- source: 19.2 AI Solution Architecture Patterns
- figure: ch16-patterns
- reveal: q1 @knowledge | rag @retrieval | q2 @behavior | ft @fine-tuning | q3 @multi-step | ag
  @agentic | det @deterministic | hitl @human

Choose the smallest pattern that closes the measured gap. Do answers need current or protected
knowledge? Use retrieval. Is there a behavior gap that context cannot close? Consider fine-tuning.
Is bounded, multi-step tool use required? Then an agentic workflow. Otherwise, a simpler
deterministic solution. And keep a human in the loop when the impact requires it.

## 3. Worked example: a knowledge assistant

- layout: figure
- visual: Figure 19.3, the request revealed from the question to the answer, escalation and audit
- source: 19.9 Worked Example: Enterprise Knowledge Assistant
- figure: ai-rag-request-flow
- reveal: q @questions | auth @permissions | ret @retrieval | rank @reranked | prompt @prompt |
  model @model | guard @guardrails | ans @cites | human @expert | trace @audited

In the worked example, employees ask questions across policies and product documents. Their identity
and document permissions are checked before retrieval. Results are reranked and filtered, then a
prompt is assembled with citations. The model's output passes guardrails, and the answer cites its
sources or refuses. Uncertain cases go to a human expert, and every step is audited.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, AI
- screen: Retrieval authorized per user @authorized | Versions bound in a release manifest @manifest
  | Prompt injection tested @injection | *Human approval for high-impact actions @approval

Before a review, ask four questions. Is retrieval authorized per user and tenant at query time? Are
the model, prompt, index and evaluation set bound in one release manifest? Are prompt injection and
untrusted content tested? And are high-impact actions gated by human approval?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
