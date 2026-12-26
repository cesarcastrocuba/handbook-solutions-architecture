---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch10-integration-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 10, Integration Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: The architecture of failure semantics.

Integration architecture. It is the architecture of failure semantics: the contract says what
happens on a duplicate, a reorder or a timeout.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch10-landscape-light.svg`)
- card: ch10
- reveal: main @carries | panel-info @short | panel-takeaways @ideas | panel-when sections @sections

Here is the chapter at a glance. At its center, what carries an interface: a direct contract, an
enterprise bus, a workflow orchestrator, or a dedicated adapter, each with its cost. In short,
integration architecture defines the contracts and failure semantics between systems that evolve
independently. The key ideas: deliver breaking changes by expand and contract, and resolve an
unknown outcome by a status query and reconciliation. Seven sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 4); the answer in Appendix L
- screen: *Unknown outcome: why not retry blindly? @unknown | Answer: query the status and reconcile
  @side | More questions in the chapter review @more

A question from the chapter review: when the outcome of a remote call is unknown, why is a blind
retry dangerous? Think about it. Because the remote side effect may already have happened, and a
blind retry duplicates it. The workflow queries the status and reconciles instead. The chapter
review has more questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: order and payment @example | Practice: flashcards, quiz, mind map, guided
  tour @practice | *Study this book @study

To see it applied, the worked example keeps an order pending when the payment outcome is unknown,
until reconciliation closes it. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
