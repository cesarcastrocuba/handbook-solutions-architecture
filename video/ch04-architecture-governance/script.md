---
book: solutions-architecture-handbook
book_commit: c6c4073e7a6ea6fa404e684411fbda6f0af3121e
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
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: the `card`
layout (MediaForge PR 66) and the card drawn with its parts (DiagramForge 0.9.0) are not released
yet, so this script cannot be built yet.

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
- source: the chapter's reference card (edition 6.7.0, `cards/web/ch4-light.svg`)
- card: ch4
- reveal: main @checklist | panel-info @what | panel-takeaways @authority | panel-when sections
  @sections

Here is the chapter at a glance. At its center, the review checklist: published decision classes and
review times, repeatable rules automated, every exception with an owner and an expiry, conditions
verified after deployment, evidence ready for audits, and one owning team per component. What it is:
a system of decision rights, guardrails and feedback, not a committee that approves every change.
The key ideas: authority follows the scope and reversibility of a change, and governance is measured
by cycle time, not by meeting volume. Eleven sections cover it.

## 3. A question to answer

- layout: list
- visual: one review question, as a challenge, and where its answer is
- source: Chapter Review, Review Questions (question 2, Section 4.3); Appendix L
- screen: *Block, warn, or leave it to a drift audit? @guardrail | The answer: Appendix L @appendix

Now a question from the chapter review. When should a guardrail block a change, warn about it, or be
left to a scheduled drift audit? Pause and answer it. The answer is in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a regional data replica @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example takes a customer-data replica in a second region through a
focused review, approved with conditions that are checked after deployment. Then practice the
chapter with its flashcards, quiz, mind map and guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
