---
book: solutions-architecture-handbook
book_commit: be86590fb8999f11a7029ee5dd9102f5cc8806a6
subject:
  kind: chapter
  source: manuscript/chapters/ch03-architecture-decisions.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 3, Architecture Decisions

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them. Card format pilot: the `card`
layout (MediaForge PR 66) and the card drawn with its parts (DiagramForge 0.9.0) are not released
yet, so this script cannot be built yet.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Decisions that travel with their reasons.

Architecture decisions. A decision is durable only when its alternatives, criteria, consequences and
revisit trigger travel with it.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, landscape, revealed part by part: the main block, What it
  is, Key takeaways, then the section chips
- source: the chapter's reference card (edition 6.7.0, `cards/web/ch3-light.svg`)
- card: ch3
- reveal: main @vocabulary | panel-info @what | panel-takeaways @evaluate | panel-when sections
  @sections

Here is the chapter at a glance. At its center, the decision vocabulary: requirements, constraints
and concerns lead to alternatives. A decision commits to one, with its rationale. Patterns are
reusable approaches, and mechanisms are the concrete implementation. What it is: a deliberate choice
with a significant and lasting effect on structure, qualities, operations or cost. The key ideas:
evaluate at least two viable alternatives, and supersede a decision that stops holding instead of
silently editing it. Six sections cover it.

## 3. A question to answer

- layout: list
- visual: one review question, as a challenge, and where its answer is
- source: Chapter Review, Review Questions (question 1, Section 3.1); Appendix L
- screen: *Decision record, RFC, log entry or review note? @decide | The answer: Appendix L
  @appendix

Now a question from the chapter review. How do you decide whether a choice needs a decision record,
a request for comments, a log entry, or only a code review note? Pause and answer it. The answer is
in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: modular monolith first @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example chooses a modular monolith before microservices, and names the
triggers for extracting a service. Then practice the chapter with its flashcards, quiz, mind map and
guided tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
