---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch09-data-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 9, Data Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: The architecture of authority.

Data architecture decides who owns each fact, what consistency it needs, and how every copy is
governed. A schema without an owner is a future inconsistency.

## 2. Authority and copies

- layout: figure
- visual: Figure 9.3, revealed from the system of record to reconciliation
- source: 9.2 Data Modeling, Storage and Flows
- figure: ch05-authority-and-copies
- reveal: so @owner | c @contract | d @delivered | cp @copies | u @consumer | rec @reconciled

Every business fact has one owner, its system of record. A data contract defines its meaning,
classification and compatibility. It is delivered as an API, an event or a data product, and copies
follow: replicas, caches and indexes. Each consumer weighs freshness, and copies are reconciled
against the authority.

## 3. Worked example: customer data

- layout: list
- visual: who owns which customer fact, how the contract changes and how deletion spreads
- source: 9.5 Worked Example: Customer Data with Explicit Ownership
- screen: CRM owns identity @owns | Billing owns invoices @billing | Search index: derived, never
  authoritative @search | New optional field: compatible @optional | *Deletion reaches every copy
  @deletion

In the worked example, CRM owns the customer's identity, and Billing owns invoices and payment
status. The search index is only a projection, never the authority. A new optional field is added
compatibly, while renaming the customer identifier needs a new contract version. And deletion
requests reach every derived store.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Data
- screen: One authority per fact @authority | Consistency chosen per invariant @consistency |
  Contracts define semantics @semantics | *Deletion covers every copy @deletion

Before a review, ask four questions. Is there one accountable authority per fact? Is consistency
chosen per invariant, with reconciliation where state can diverge? Do data contracts define
semantics, not only schema? And does deletion cover replicas, indexes, archives and backups?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
