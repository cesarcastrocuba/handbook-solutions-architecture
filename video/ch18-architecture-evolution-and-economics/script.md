---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch18-architecture-evolution-and-economics.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 18, Architecture Evolution and Economics

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Incremental, reversible and measured.

Architecture evolution and economics. Change is cheapest when it is incremental, reversible and
measured.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch18-landscape-light.svg`)
- card: ch18
- reveal: main @parts | panel-info @short | panel-takeaways @ideas panel-when

Here is the chapter at a glance. At its center, four parts: modernization and migration,
architecture economics and sourcing, sustainable evolution and roadmaps, and a worked example that
modernizes a legacy order capability. In short, evolutionary architecture makes the cost of change
visible and manageable. The key ideas: old and new can coexist when each slice has one authoritative
writer, and options are compared on multi-year cost, risk, reversibility and exit, not on license
price.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1); the answer in Appendix L
- screen: *Why is a single replacement the riskiest? @replacement | Answer: all the risk in one
  window @window | More questions in the chapter review @more

A question from the chapter review: why is a single replacement release usually the riskiest way to
modernize? Think about it. It concentrates integration and cutover risk in one window, and leaves a
long gap before the first real evidence. The chapter review has more questions, answered in Appendix
L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a legacy order capability @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example replaces an old order system one slice at a time. Then
practice the chapter with its flashcards, quiz, mind map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
