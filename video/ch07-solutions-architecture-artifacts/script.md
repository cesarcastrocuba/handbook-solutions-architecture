---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch07-solutions-architecture-artifacts.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 7, Solutions Architecture Artifacts

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Evidence for decisions, not deliverables.

Solutions architecture artifacts. Artifacts are evidence for decisions, not deliverables in
themselves: size them to the risk of the change.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch7-landscape-light.svg`)
- card: ch7
- reveal: main @record | panel-info @short | panel-takeaways @ideas | panel-when sections @sections

Here is the chapter at a glance. At its center, the record for requirements and quality scenarios:
its purpose, owner, minimum content and quality criteria. In short, artifacts record what a solution
must achieve, how it is structured and why, and how it runs and recovers. The key ideas: approval of
a design is not readiness, and a contradiction between two artifacts is a defect. Seven sections
cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1); the answer in Appendix L
- screen: *How much documentation before implementation? @documentation | Answer: as much as risk
  and reach require @risk | More questions in the chapter review @more

A question from the chapter review: how much design documentation should come before implementation?
Think about it. As much as the change's risk and reach require: a short design note for a reversible
change, and the full artifact chain for a new capability. The chapter review has more questions,
answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a new payment capability @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example gives a new payment capability the full chain, and a later
report change almost nothing. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
