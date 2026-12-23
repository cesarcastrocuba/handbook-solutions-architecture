---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch07-solutions-architecture-artifacts.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 7, Solutions Architecture Artifacts

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Evidence for decisions, sized to the risk.

Artifacts are evidence for decisions, not deliverables. Size them to the risk, link them by
identifier, and treat a contradiction between two of them as a defect.

## 2. The artifact chain

- layout: figure
- visual: Figure 7.1, the chain revealed step by step, then the two transversal artifacts
- source: 7.1 Artifact Catalog and Traceability
- figure: chain
- reveal: a @objective | b @requirements | c @high | d @low | e @tests | f @runbooks | t @decision

The chain runs from the objective, to the product requirements and scenarios, the high-level design,
the low-level design, the tests, and the runbooks. Decision records and interface agreements cross
every step.

## 3. Worked example: a payment capability

- layout: list
- visual: the artifacts of a new capability, then the much smaller set for a later change
- source: 7.7 Worked Example: Right-Sizing Artifacts for a Payment Capability
- screen: Full chain for a new capability @full | ADR: asynchronous confirmation @asynchronous | ICD
  with the provider @interface | Readiness review before the first cohort @readiness | *A report
  field: contract update and tests @later

In the worked example, a new payment capability gets the full chain: requirements, a high-level
design, and a decision record for asynchronous confirmation. An interface agreement fixes the
provider contract, and a readiness review comes before go-live. A later change that only adds a
field to an internal report needs just a contract update and tests.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Artifacts
- screen: Proportional to risk @proportional | Owner, status, location, trigger @owner | Linked by
  identifier @identifier | *Linked artifacts agree @agree

Before a review, ask four questions. Is the artifact set proportional to the risk? Does each
artifact have an owner, status, location and review trigger? Are artifacts linked by identifier, not
copied? And do linked artifacts agree on thresholds, contracts and decisions?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
