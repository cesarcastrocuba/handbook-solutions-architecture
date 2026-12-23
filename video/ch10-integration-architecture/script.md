---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch10-integration-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 10, Integration Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: The architecture of failure semantics.

Integration architecture is the architecture of failure semantics. The contract says what happens on
a duplicate, a reorder or a timeout.

## 2. Publish once, process once

- layout: figure
- visual: Figure 10.3, the transactional outbox and the idempotent consumer, revealed in order
- source: 10.3 Reliable Delivery and Distributed Consistency
- figure: outbox
- reveal: t ob @transaction | rl @relay | b @broker | ib @inbox | ef @effect

The order and its event are written in one transaction, to the orders table and the outbox. A relay
publishes the event to the broker, at least once. The consumer records each event identifier in an
inbox, so a duplicate produces the business effect only once.

## 3. Worked example: an unknown payment outcome

- layout: figure
- visual: Figure 10.4, revealed from the payment command to reconciliation
- source: 10.7 Worked Example: Order and Payment Integration
- figure: ch06-unknown-outcome
- reveal: req @payment | ded @deduplicates | call @provider | out @outcome | ok @authorized | unk
  @unknown | q @queries | rec @reconciliation

In the worked example, the order workflow sends a payment command with a stable attempt identifier.
Payments deduplicates it and calls the provider with that identifier as idempotency key. If the
outcome is authorized or declined, it is published. If it is unknown, the order stays pending, and
no new attempt is made. Payments queries the provider, and reconciliation closes the case.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Integration
- screen: Owners and a versioned contract @owners | Style justified @style | Outbox and idempotent
  consumer @outbox | *Unknown outcomes reconciled @unknown

Before a review, ask four questions. Does every interface have named owners and a versioned
contract? Is the integration style justified against latency, coupling and failure? Are the outbox
and the idempotent consumer protected separately? And are unknown outcomes settled by
reconciliation, instead of by trying again?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
