---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch19-ai-and-machine-learning-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 19, AI and Machine Learning Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Provenance, authorization, evaluation and fallback.

Artificial intelligence and machine learning architecture. It is only as trustworthy as its data
provenance, authorization, evaluation and fallback.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch19-landscape-light.svg`)
- card: ch19
- reveal: main @takeaway | panel-info @short | panel-takeaways @ideas | panel-when sections
  @sections

Here is the chapter at a glance. At its center, the key takeaway: model quality is one attribute,
and the system around the model decides whether the capability is safe, affordable and operable. In
short, the architecture decides which data may be used, who may ask, and how output is verified. The
key ideas: for retrieval, the knowledge plane is the architecture, and models are selected with
evidence from the actual workload. Nine sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 4); the answer in Appendix L
- screen: *A wrong action versus a wrong answer? @action | Answer: an action can change a system of
  record @ignored | More questions in the chapter review @more

A question from the chapter review: how does a wrong action by an agent differ from a wrong answer?
Think about it. A wrong answer can be read and ignored, while a wrong action can change a system of
record. So an agent gets narrow tools, budgets and approval gates. The chapter review has more
questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a knowledge assistant @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example applies document permissions before retrieval, and the
assistant cites its sources or refuses. Then practice the chapter with its flashcards, quiz, mind
map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
