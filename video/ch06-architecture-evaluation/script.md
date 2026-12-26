---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch06-architecture-evaluation.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 6, Architecture Evaluation

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Worth its findings, not its ceremony.

Architecture evaluation. An evaluation produces evidence that a design meets its requirements: it is
worth its findings, not its ceremony.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch6-landscape-light.svg`)
- card: ch6
- reveal: main @weight | panel-info @short | panel-takeaways @ideas | panel-when sections @sections

Here is the chapter at a glance. At its center, a choice of weight: a peer review for a reversible
change, a scenario workshop for a material one, or a full trade-off analysis when it is hard to
reverse. In short, evaluation judges whether a design can meet its quality scenarios while risks are
cheap to change. The key ideas: rank the scenarios with a utility tree, and turn assumptions into
measurements with fitness functions and spikes. Four sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 3); the answer in Appendix L
- screen: *Self-assessment, peers or an external team? @enough | Answer: it depends on how
  reversible the change is @reversible | More questions in the chapter review @more

A question from the chapter review: when is a self-assessment enough, and when are outside
evaluators worth their cost? Think about it. Self-assessment suits a reversible change or a
well-known pattern. Peers fit a material change, and an external team a hard-to-reverse investment
or regulatory scrutiny. The chapter review has more questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: the payment design @example | Practice: flashcards, quiz, mind map, guided
  tour @practice | *Study this book @study

To see it applied, the worked example finds that taking the order first, and the payment later,
wins. Then practice the chapter with its flashcards, quiz, mind map and guided tour, then Study this
book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
