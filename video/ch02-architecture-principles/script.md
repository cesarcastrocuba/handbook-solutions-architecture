---
book: solutions-architecture-handbook
book_commit: be86590fb8999f11a7029ee5dd9102f5cc8806a6
subject:
  kind: chapter
  source: manuscript/chapters/ch02-architecture-principles.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 2, Architecture Principles

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: the `card`
layout (MediaForge PR 66) and the card drawn with its parts (DiagramForge 0.9.0) are not released
yet, so this script cannot be built yet.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: A preference with a rationale.

Architecture principles. A principle is a durable decision preference, with a rationale, observable
consequences and an exception route; without them, it is a slogan that teams ignore.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, landscape, revealed part by part: the main block, What it
  is, Key takeaways, then the section chips
- source: the chapter's reference card (edition 6.7.0, `cards/web/ch2-light.svg`)
- card: ch2
- reveal: main @choice | panel-info @what | panel-takeaways @guardrail | panel-when sections
  @sections

Here is the chapter at a glance. At its center, a choice: how much structure does each principle
earn? Full anatomy for every principle, when several teams depend on them. Full anatomy only for
binding principles, when most decisions are local. Or no published principles, for one team with few
reusable decisions. What it is: a durable preference for making decisions, not an unconditional
rule. The key idea: a principle needs a guardrail, such as a dependency check or a required decision
record, that makes compliance observable. Sixteen sections cover it.

## 3. A question to answer

- layout: list
- visual: one review question, as a challenge, and where its answer is
- source: Chapter Review, Review Questions (question 4, Section 2.15); Appendix L
- screen: *Two principles conflict: three ways to resolve it? @conflict | The answer: Appendix L
  @appendix

Now a question from the chapter review. When two accepted principles conflict, what are the three
ways to resolve it, and when does each fit? Pause and answer it. The answer is in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a payments platform @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example writes principles for a payments platform, with an exception
that expires during a migration. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
