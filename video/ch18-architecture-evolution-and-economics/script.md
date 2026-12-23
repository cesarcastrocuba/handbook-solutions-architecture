---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch18-architecture-evolution-and-economics.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 18, Architecture Evolution and Economics

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Incremental, reversible, measured.

Change is cheapest when it is incremental, reversible and measured. Compare options on multi-year
cost and benefit, not on the license price.

## 2. Sourcing economics

- layout: figure
- visual: Figure 18.2, revealed from the capability to the unit cost
- source: 18.2 Architecture Economics and Sourcing
- figure: ch13-economics
- reveal: d @capability | b u m @building | c @total | a @record | x @protect | e @unit

For each capability, compare building, buying and a managed service. Count one-time and recurring
cost, risk and exit. Compare the multi-year total cost and benefit, and record the choice with its
assumptions. Protect an exit plan, and track the unit cost as demand grows.

## 3. Worked example: a legacy order capability

- layout: figure
- visual: Figure 18.1, the strangler fig migration revealed part by part
- source: 18.4 Worked Example: Modernizing a Legacy ERP Order Capability
- figure: strangler
- reveal: cl f @slice | n @new | l @legacy | acl @anti-corruption | rc @reconciliation

In the worked example, a twenty-year-old ERP is replaced one slice at a time. A routing layer sends
each slice to the new implementation or to the legacy system. An anti-corruption layer translates
the old status codes. Reconciliation compares both sides in a parallel run, and each slice keeps a
rollback window until its legacy function retires.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Evolution
- screen: Option justified by value @value | One writer per slice @writer | Multi-year cost
  comparisons @comparisons | *Retirement criteria for legacy @retirement

Before a review, ask four questions. Is the modernization option justified by capability value? Does
each slice have a single writer, reconciliation and rollback? Are cost comparisons multi-year,
including operations and exit? And does the roadmap include retirement criteria for legacy assets?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
