---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch17-platform-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 17, Platform Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: A product with users, a contract and an owner.

Platform architecture. A platform is a product with users, a contract and an owner, not a collection
of shared tools.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch17-landscape-light.svg`)
- card: ch17
- reveal: main @checklist | panel-info @short | panel-takeaways @idea | panel-when sections
  @sections

Here is the chapter at a glance. At its center, a review checklist: scope justified by measured
demand, an owner and a contract for each capability, and isolation chosen per risk class. In short,
an internal platform is architecture that other solutions stand on. The key idea: a platform
succeeds when teams choose it as the easiest correct way to work. Thirteen sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 2); the answer in Appendix L
- screen: *Voluntary, outcome mandate or mandatory? @voluntary | Answer: by the risk a second
  implementation creates @unproven | More questions in the chapter review @more

A question from the chapter review: when should using a platform capability be voluntary, an outcome
mandate, or mandatory? Think about it. Voluntary when its value is unproven, an outcome mandate when
a control is required, and mandatory when a second implementation would itself create risk. The
chapter review has more questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: the reference checkout platform @example | Practice: flashcards, quiz,
  mind map, guided tour @practice | *Study this book @study

To see it applied, the worked example cuts the time to launch a service from three weeks to two
days. Then practice the chapter with its flashcards, quiz, mind map and guided tour, then Study this
book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
