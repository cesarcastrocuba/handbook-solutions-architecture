---
book: solutions-architecture-handbook
book_commit: 7d454315657273a244f814f342fa057982ee3128
subject:
  kind: chapter
  source: manuscript/chapters/ch02-architecture-principles.qmd
language: en
target_seconds: 88
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 2, Architecture Principles

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Decision preferences that teams can apply and test.

A principle is a durable preference for making decisions. Without a rationale and an exception
route, it is only a slogan.

## 2. Anatomy of a principle

- layout: figure
- visual: Figure 2.1, the principle and its six elements, revealed as the narration names them
- source: 2.1 Purpose and Anatomy of a Principle
- figure: ch02-principle-anatomy
- reveal: p @principle | s @statement | r @rationale | i @implications | g @guardrails |
  e @exception | o @owner | n @slogan

A usable principle states six things. The statement, in one scoped sentence. The rationale it
serves. The implications, including their cost. Guardrails that make adherence measurable. The
exception conditions and who approves them. And the owner who revises it. Miss one, and it turns
into a slogan.

## 3. Worked example: a payments platform

- layout: list
- visual: the three principles of the payments team, then the time-limited exception, highlighted
- source: 2.16 Worked Example: Principles for a Payments Platform
- screen: Single writer for authoritative state @writer | Every money-moving operation is
  idempotent @idempotent | Prefer asynchronous integration across domains @asynchronous |
  *Time-limited exception with reconciliation @migration

In the worked example, a payments team publishes three principles. A single writer for
authoritative state. Every money-moving operation is idempotent. And asynchronous integration
across domains. During a migration, the legacy billing system must keep writing to a shared table
for six months. The team records an exception that expires on a fixed date, and a nightly
reconciliation compares both systems.

## 4. Review checklist

- layout: list
- visual: the four questions of the chapter's review checklist, one by one
- source: Architecture Review Checklist, Principles
- screen: Rationale, guardrails, exceptions and an owner @rationale | Principles apart from
  policies and standards @policies | Exceptions time-limited and tracked @tracked |
  *Recurring exceptions revise the principle @recurring

Before a review, ask four questions. Does each principle have a rationale, guardrails, exceptions
and an owner? Is it kept apart from policies and standards? Are exceptions time-limited and
tracked? And have recurring exceptions led to a revision of the principle?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
