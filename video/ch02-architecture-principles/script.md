---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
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
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: building it
needs the `card` layout of MediaForge and the edition's site (`book-html.zip`) unpacked into
`_site/`.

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
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch2-landscape-light.svg`)
- card: ch2
- reveal: main @choice | panel-info @short | panel-takeaways @guardrail | panel-when sections
  @sections

Here is the chapter at a glance. At its center, a choice: how much structure does each principle
earn? Full anatomy for every principle when several teams depend on them, only for binding
principles when most decisions are local, or no published principles for a single delivery team. In
short, a principle is a durable preference for making decisions, not an unconditional rule. The key
idea: a principle needs a guardrail, such as a dependency check, that makes compliance observable.
Sixteen sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 4, Section 2.15); the answer in Appendix L
- screen: *Two principles conflict: how do you resolve it? @conflict | Answer: revise it, grant a
  time-bound exception, or make a bounded compromise @revise | More questions in the chapter review
  @more

A question from the chapter review: when two principles conflict, how do you resolve it? Think about
it. Revise the principle if it is too absolute, grant a time-bound exception for one justified case,
or make a bounded compromise when both outcomes are mandatory. The chapter review has more
questions, answered in Appendix L.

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
