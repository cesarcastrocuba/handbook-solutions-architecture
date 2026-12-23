---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch17-platform-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 17, Platform Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: A product with users, a contract and an owner.

A platform is a product with users, a contract and an owner, not a collection of shared tools.
Design it from measured demand.

## 2. Who is responsible for what

- layout: figure
- visual: Figure 17.3, the capability contract, then each side of the boundary
- source: 17.3 Responsibilities and Team Interactions
- figure: platform-responsibility
- reveal: c @contract | p1 p2 p3 @runs | w1 w2 w3 @keeps

Between the platform and each team stands a capability contract, with a responsibility matrix,
objectives and limits. The platform runs the runtime, patches it and provides baseline controls and
identity. The team keeps authorization, its own configuration and objectives, and its restore
exercises.

## 3. Worked example: a platform for the checkout

- layout: list
- visual: the starting point, the first roadmap, the exception, then the result after a year
- source: 17.13 Worked Example: A Platform for the Reference Checkout
- screen: Five teams, three weeks per service @five | Golden path, identity, dashboards @golden |
  Payments keeps its own pipeline @payments | *Two days to production @two

In the worked example, five teams take three weeks to launch a service. Discovery sets the first
roadmap: a golden path, workload identity, dashboards and audit logging. Payments keeps its own
pipeline for card data. After a year, a new service reaches production in two days, with no rise in
failed changes.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Platform
- screen: Scope from measured demand @scope | Owner, contract, lifecycle @owner | Responsibility
  split confirmed @responsibility | *Workloads serve without the control plane @control

Before a review, ask four questions. Is the platform's scope justified by measured demand? Does each
capability have an owner and a published contract? Is the responsibility split with each team
documented and confirmed? And do workloads keep serving when the platform's control plane is down?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
