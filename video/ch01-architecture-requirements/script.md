---
book: solutions-architecture-handbook
book_commit: ac8631bf3c041a6364576c3576ed788871b34b1c
subject:
  kind: chapter
  source: manuscript/chapters/ch01-architecture-requirements.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 1, Architecture Requirements

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: building it
needs the `card` layout of MediaForge and the edition's site (`book-html.zip`) unpacked into
`_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Quality bounded by its requirements.

Architecture requirements. The quality of an architecture is bounded by the quality of its
requirements: a requirement earns its place only when it names the outcome, the conditions, the
measure and the evidence.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, landscape, revealed part by part: the main block, What it
  is, Key takeaways, then the section chips
- source: the chapter's reference card (edition 6.9.0,
  `handbook-render/cards/web/ch1-landscape-light.svg`)
- card: ch1
- reveal: main @budget | panel-info @what | panel-takeaways @quality | panel-when sections @sections

Here is the chapter at a glance. At its center, a latency budget for a two-second acknowledgment:
two hundred milliseconds for the edge, two hundred and fifty for the checkout API, two hundred for
the order store write, and the rest as headroom. What it is: requirements are the inputs that
justify every decision. The key ideas: a quality attribute becomes testable as a six-part scenario,
and every constraint is recorded with its source and owner. Six sections build it up.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1, Section 1.3); the answer in Appendix L
- screen: *What turns “highly available” into a testable requirement? @highly | Answer: a six-part
  quality attribute scenario @scenario | More questions in the chapter review @more

A question from the chapter review: what turns highly available into a testable requirement? Think
about it. A quality attribute scenario: a source, a stimulus, an environment, an artifact, a
response, and a measure for that response. The chapter review has more questions, answered in
Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: always-on checkout @example | Practice: flashcards, quiz, mind map, guided
  tour @practice | *Study this book @study

To see it applied, the worked example turns an always-on checkout into an acceptance contract, with
budgets, and tests under zone loss. Then practice the chapter with its flashcards, quiz, mind map
and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
