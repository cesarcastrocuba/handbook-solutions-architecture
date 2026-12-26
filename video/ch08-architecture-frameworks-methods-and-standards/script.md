---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch08-architecture-frameworks-methods-and-standards.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 8, Architecture Frameworks, Methods and Standards

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Tools for specific concerns.

Architecture frameworks, methods and standards. They are tools for specific concerns, not a
production checklist.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch8-landscape-light.svg`)
- card: ch8
- reveal: main @checklist | panel-info @short | panel-takeaways @ideas | panel-when sections
  @sections

Here is the chapter at a glance. At its center, a review checklist: each framework used for a
concern nothing else covers, one authoritative source per concern, methods chosen for their purpose,
and regulations confirmed by legal owners. In short, frameworks, methods, notations and standards
work at different levels and complement each other. The key ideas: name the purpose of a method
first, and keep one authoritative source per concern. Five sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 4); the answer in Appendix L
- screen: *Who decides whether a regulation applies? @regulation | Answer: legal, privacy and
  compliance owners @legal | More questions in the chapter review @more

A question from the chapter review: who decides whether a regulation applies to a solution? Think
about it. The legal, privacy and compliance owners decide. The architect turns each obligation into
requirements, controls with owners, and evidence that they operate. The chapter review has more
questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a modernization program @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example splits a modernization program between enterprise planning and
solution teams, with one source per concern. Then practice the chapter with its flashcards, quiz,
mind map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
