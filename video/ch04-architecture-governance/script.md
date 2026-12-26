---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch04-architecture-governance.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 4, Architecture Governance

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: building it
needs the `card` layout of MediaForge and the edition's site (`book-html.zip`) unpacked into
`_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Governance is a feedback system.

Architecture governance. Governance is a feedback system that allocates decision rights and produces
evidence; if it slows every change without improving risk decisions, it is not governing.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, landscape, revealed part by part: the main block, What it
  is, Key takeaways, then the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch4-landscape-light.svg`)
- card: ch4
- reveal: main @checklist | panel-info @short | panel-takeaways @authority | panel-when sections
  @sections

Here is the chapter at a glance. At its center, the review checklist: published decision classes,
repeatable rules automated, every exception with an owner and an expiry, and conditions verified
after deployment. In short, governance is a system of decision rights, guardrails and feedback, not
a committee that approves every change. The key ideas: authority follows the scope and reversibility
of a change, and governance is measured by cycle time, not by meeting volume. Eleven sections cover
it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 2, Section 4.3); the answer in Appendix L
- screen: *Block, warn, or leave it to a drift audit? @guardrail | Answer: block a deterministic
  rule, warn when context matters, audit after deployment @deterministic | More questions in the
  chapter review @more

A question from the chapter review: when should a guardrail block a change, warn, or leave it to a
drift audit? Think about it. Block when the rule is deterministic and the risk material; warn when
context matters; audit when violations only appear after deployment. The chapter review has more
questions, answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a regional data replica @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example takes a customer-data replica in a second region through a
focused review, approved with conditions checked after deployment. Then practice the
chapter with its flashcards, quiz, mind map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
