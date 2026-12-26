---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch15-deployment-and-operations.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 15, Deployment and Operations

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Small, reversible, well-evidenced releases.

Deployment and operations. Safe change comes from small, reversible releases with clear evidence, not
from heavier approval.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch15-landscape-light.svg`)
- card: ch15
- reveal: main @environments | panel-info @short | panel-takeaways @idea | panel-when sections
  @sections

Here is the chapter at a glance. At its center, how many environments a delivery path needs:
ephemeral previews plus one production-like environment, the classic four, or production plus a
shared pre-production, depending on the risk of the change. In short, deployment architecture
decides how changes reach production safely and how teams reverse them. The key idea: a deployed
service is not an operable one. Six sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 2); the answer in Appendix L
- screen: *Release flag, canary or configuration? @flag | Answer: by what varies and what can go
  wrong @visible | More questions in the chapter review @more

A question from the chapter review: when should a change be exposed through a release flag, a
canary, or deploy-time configuration? Think about it. A flag when the change must ship before it is
visible, a canary when the risk is behavioral and measurable, and configuration when it varies per
environment. The chapter review has more questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a schema change @example | Practice: flashcards, quiz, mind map, guided
  tour @practice | *Study this book @study

To see it applied, the worked example splits a column in three releases: expand, migrate and
contract. Then practice the chapter with its flashcards, quiz, mind map and guided tour, then Study
this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
