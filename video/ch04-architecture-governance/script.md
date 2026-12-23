---
book: solutions-architecture-handbook
book_commit: 7d454315657273a244f814f342fa057982ee3128
subject:
  kind: chapter
  source: manuscript/chapters/ch04-architecture-governance.qmd
language: en
target_seconds: 88
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 4, Architecture Governance

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Decision rights, guardrails and feedback.

Governance is not a committee that approves every change. It is a feedback system that allocates
decision rights and produces evidence.

## 2. Review in proportion to risk

- layout: figure
- visual: Figure 4.1, the risk-tiered operating model, revealed from the proposal to the feedback loop
- source: 4.1 Governance Operating Model
- figure: governance
- reveal: p @change | a @automated | c @classification | t1 @low | t2 @medium | t3 @irreversible |
  r @recorded | v @verified

A change proposal first passes automated guardrails. A risk classification then routes it. Low
risk, the team decides. Medium risk, the platform and data owners are consulted. High risk or
irreversible, a focused review, and a risk owner accepts it. The decision is recorded, then
verified with evidence.

## 3. Worked example: a regional data replica

- layout: figure
- visual: Figure 4.4, the review flow, revealed along the replica's path to verified conditions
- source: 4.11 Worked Example: Risk-Based Review of a Regional Data Replica, and 4.4 Architecture
  Review and Assurance
- figure: ch04-review-flow
- reveal: b @brief | q @alternatives | d @evidence | y @conditionally | v @deployment | n

In the worked example, a team proposes a customer-data replica in a second region. Automated policy
checks encryption, backup and network first. Because the data crosses a residency boundary, a
focused review follows. It starts from a one-page brief and asks about alternatives, failure modes
and evidence. The replica is approved conditionally, with a deletion control, a residency test and
a named risk owner, all verified after deployment.

## 4. Review checklist

- layout: list
- visual: four of the chapter's six review questions, one by one
- source: Architecture Review Checklist, Governance
- screen: Decision classes and review times published @published | Repeatable rules automated
  @automated | Exceptions with owner and expiry @exception | *Conditions verified after deployment
  @verified

Before a review, ask four questions. Are decision classes and review times published? Are
repeatable rules automated? Does every exception have an owner, controls and an expiry date? And
are approval conditions verified after deployment?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
