---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch16-testing-and-quality-verification.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 16, Testing and Quality Verification

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: The evidence behind every claim.

Testing and quality verification. Tests are the evidence behind every architectural claim: derive
them from the priority quality scenarios.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch16-landscape-light.svg`)
- card: ch16
- reveal: main @method | panel-info @short | panel-takeaways @ideas | panel-when sections @sections

Here is the chapter at a glance. At its center, each quality attribute and the method that produces
its evidence: load tests for performance, fault injection for resilience, timed restores, contract
tests and architecture tests. In short, a test strategy states how the solution is shown to meet its
requirements. The key ideas: the test portfolio follows where the risk sits, and flaky tests are
quarantined with an owner and an expiry. Five sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1); the answer in Appendix L
- screen: *What shapes a test portfolio? @shape | Answer: where the risk sits @cheapest | More
  questions in the chapter review @more

A question from the chapter review: why should the shape of a test portfolio follow the
architecture's risk? Think about it. Because each test runs at the cheapest level that can see the
defect, and defects sit where the risk is, often in the interactions. The chapter review has more
questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: the checkout test strategy @example | Practice: flashcards, quiz, mind
  map, guided tour @practice | *Study this book @study

To see it applied, the worked example blocks any release slower than two seconds at peak load. Then
practice the chapter with its flashcards, quiz, mind map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
