---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch15-deployment-and-operations.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 15, Deployment and Operations

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Small, reversible, evidenced releases.

Safe change comes from small, reversible releases with evidence, not from heavier approval. Decide
in advance how each change is rolled back.

## 2. One artifact through the gates

- layout: figure
- visual: Figure 15.1, the pipeline revealed from the signed commit to production
- source: 15.1 Delivery Pipelines and Release Strategies
- figure: ch11-pipeline-gates
- reveal: c @commit | b @once | r @registry | g @gates | s @staging | p @production | rb @fix | n
  @provenance

A reviewed, signed commit is built once into an immutable artifact. The registry keeps it signed and
versioned. Tests, scans and policy gates decide whether it moves on, to staging, then to production
with a canary. A failure ends in a rollback or a fix forward, and a provenance record keeps the
evidence.

## 3. Worked example: a breaking schema change

- layout: figure
- visual: Figure 15.4, expand, migrate and contract across three releases
- source: 15.6 Worked Example: A Breaking Schema Change without Downtime
- figure: ch11-schema-evolution
- reveal: r1 @expand | r2 @migrate | r3 @contract | fw @there

In the worked example, a name column is split in three releases. Expand first, adding the given and
family name columns while old code keeps working. Then migrate: write both, backfill in small
verified batches, and move every reader. Only then contract, dropping the old column in a separate
release. From there, recovery is a fix forward, not a rollback.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Deployment
- screen: One signed artifact everywhere @artifact | Old and new versions coexist @coexist |
  Rollback limits stated @limits | *Readiness demonstrated, not documented @readiness

Before a review, ask four questions. Is the same signed artifact promoted through every environment?
Can old and new versions coexist with the current schema? Are rollback limits stated, including
irreversible data changes? And has operational readiness been demonstrated, not just documented?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
