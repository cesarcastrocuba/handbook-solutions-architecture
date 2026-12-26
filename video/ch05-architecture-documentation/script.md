---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch05-architecture-documentation.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 5, Architecture Documentation

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Document for decisions, not for completeness.

Architecture documentation. Document for decisions, not for completeness: a small set of owned,
consistently named views beats a complete catalog that nobody trusts.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch5-landscape-light.svg`)
- card: ch5
- reveal: main @parts | panel-info @short | panel-takeaways @ideas panel-when

Here is the chapter at a glance. At its center, four parts: architecture views and communication,
dynamic views and quality scenarios, documentation practice, and a worked example. In short,
documentation answers stakeholder concerns with the smallest coherent set of views, and keeps them
true. The key ideas: choose views by stakeholder concern, and check the description against the
deployed system after every change.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 2); the answer in Appendix L
- screen: *How much dynamic behavior for a critical flow? @dynamic | Answer: draw its failure
  branches @failure | More questions in the chapter review @more

A question from the chapter review: how much dynamic behavior should a critical flow model? Think
about it. A flow that crosses a trust boundary, holds money or depends on a third party needs its
failure branches, because recovery reviews are made on them. The chapter review has more questions,
answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: right-sizing the checkout description @example | Practice: flashcards,
  quiz, mind map, guided tour @practice | *Study this book @study

To see it applied, the worked example keeps only the views that carry risk, and finds one provider
named three ways. Then practice the chapter with its flashcards, quiz, mind map and guided tour,
then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
