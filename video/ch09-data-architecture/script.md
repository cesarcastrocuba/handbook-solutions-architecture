---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch09-data-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 9, Data Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: The architecture of authority.

Data architecture. It is the architecture of authority: who owns each fact, and how every copy is
governed.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch9-landscape-light.svg`)
- card: ch9
- reveal: main @parts | panel-info @short | panel-takeaways @ideas panel-when

Here is the chapter at a glance. At its center, five parts: data principles, modeling, storage and
flows, trusted data, distributed data fundamentals, and a worked example on customer data. In short,
data architecture begins with semantic ownership: which domain is authoritative for a fact. The key
ideas: publish a data principle only with its enforcement, and decide the failure behavior of a
critical write path before choosing the datastore.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1); the answer in Appendix L
- screen: *How is a data principle enforced? @enforced | Answer: a gate, an approver or an expiring
  exception @gate | More questions in the chapter review @more

A question from the chapter review: how must a data principle be enforced before it is published?
Think about it. Decide its enforcement first: an automated gate when it can be checked, a named
approver when it needs judgment, or an exception with an expiry. The chapter review has more
questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: customer data with explicit ownership @example | Practice: flashcards,
  quiz, mind map, guided tour @practice | *Study this book @study

To see it applied, the worked example gives each customer fact one owner, and sends deletion
requests to every derived store. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
