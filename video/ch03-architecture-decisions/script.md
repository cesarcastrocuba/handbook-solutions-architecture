---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch03-architecture-decisions.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 3, Architecture Decisions

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: building it
needs the `card` layout of MediaForge and the edition's site (`book-html.zip`) unpacked into
`_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Decisions that travel with their reasons.

Architecture decisions. A decision is durable only when its alternatives, criteria, consequences and
revisit trigger travel with it.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, landscape, revealed part by part: the main block, What it
  is, Key takeaways, then the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch3-landscape-light.svg`)
- card: ch3
- reveal: main @vocabulary | panel-info @short | panel-takeaways @evaluate | panel-when sections
  @sections

Here is the chapter at a glance. At its center, the decision vocabulary: requirements, constraints
and concerns lead to alternatives. A decision commits to one, with its rationale. Patterns are
reusable approaches, and mechanisms are the concrete implementation. In short, a decision is a
deliberate choice with a significant and lasting effect on structure, qualities, operations or cost.
The key ideas: evaluate at least two viable alternatives, and supersede a decision that stops
holding instead of silently editing it. Six sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1, Section 3.1); the answer in Appendix L
- screen: *Decision record, log entry or review note? @record | Answer: significance and
  reversibility decide @significance | More questions in the chapter review @more

A question from the chapter review: does a choice need a decision record, a log entry, or just a
review note? Think about it. It depends on significance and reversibility: a record for a
significant, hard-to-reverse choice, a log entry for a local, reversible one, and a review note for
a convention inside one team. The chapter review has more questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: modular monolith first @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example chooses a modular monolith before microservices, and names the
triggers for extracting a service. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
