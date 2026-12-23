---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch11-application-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 11, Application Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Boundaries that protect invariants.

A service boundary is useful only when it protects an invariant and an ownership boundary, not
merely because it can be deployed.

## 2. From module to service

- layout: figure
- visual: Figure 11.1, revealed from a cohesive responsibility to the split to avoid
- source: 11.1 Decomposition and Architectural Styles
- figure: ch07-decomposition
- reveal: c @cohesive | m @module | q @independent | k @keep | s @service | x @entity

Start from a cohesive responsibility with an invariant and an owner. Make it a module inside one
deployment. Is independent scale, release cadence or team autonomy truly needed? If not, keep the
module, enforced by dependency rules. If so, its port becomes a service contract. Never split one
service per database entity.

## 3. Worked example: the order service

- layout: figure
- visual: Figure 11.2, ports and adapters revealed from the domain outwards
- source: 11.8 Worked Example: Internal Design of the Order Service
- figure: ch07-hexagonal
- reveal: dom @domain | app @application | ports @ports | db prov @adapters | http msg @controller

In the worked example, the order service follows a hexagonal design. The domain enforces the order
state machine. The application layer checks the idempotency key and saves the order with its outbox
record. The domain defines ports for the repository, payment and events. Adapters implement them,
from the database to the provider client and the HTTP controller.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Application
- screen: Boundaries follow ownership and invariants @boundaries | Dependencies point inward @inward
  | Explicit state transitions @transitions | *One deadline across the chain @deadline

Before a review, ask four questions. Do deployable boundaries follow ownership and invariants? Are
dependencies directed inward and checked automatically? Are state transitions explicit, including
pending and unknown outcomes? And are resilience controls composed against one deadline?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
