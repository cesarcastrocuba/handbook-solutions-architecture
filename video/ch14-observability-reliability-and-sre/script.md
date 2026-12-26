---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch14-observability-reliability-and-sre.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 14, Observability, Reliability and SRE

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Objectives, not component health.

Observability, reliability and site reliability engineering. Reliability is managed through a few
user-centric objectives, not through component health.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch14-landscape-light.svg`)
- card: ch14
- reveal: main @parts | panel-info @short | panel-takeaways @ideas panel-when

Here is the chapter at a glance. At its center, six parts: telemetry architecture, service-level
management, incident response, reliability and capacity engineering, business observability, and a
worked example with an objective that changes behavior. In short, observability infers internal
behavior from telemetry, and reliability engineering turns business expectations into measurable
objectives. The key ideas: page on symptoms that threaten the objective, and let the error budget
decide when reliability work comes before new releases.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 2); the answer in Appendix L
- screen: *What should page a person? @page | Answer: symptoms that threaten the objective @symptoms
  | More questions in the chapter review @more

A question from the chapter review: what should page a person? Think about it. Symptoms that
threaten the objective. Burn-rate alerts track customer impact with few false alarms, while
component thresholds are noisy and work better as tickets. The chapter review has more questions,
answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: an objective that changes behavior @example | Practice: flashcards, quiz,
  mind map, guided tour @practice | *Study this book @study

To see it applied, the worked example pauses risky releases when the budget is spent, and tests it
with a game day. Then practice the chapter with its flashcards, quiz, mind map and guided tour, then
Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
