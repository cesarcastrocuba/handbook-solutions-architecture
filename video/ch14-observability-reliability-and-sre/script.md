---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch14-observability-reliability-and-sre.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 14, Observability, Reliability and SRE

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Objectives users can feel.

Reliability is managed through a few user-centric objectives, not component health. Let the error
budget decide when reliability comes first.

## 2. The error-budget loop

- layout: figure
- visual: Figure 14.2, the loop revealed from the indicator to releases and reliability work
- source: 14.2 Service-Level Management
- figure: slo-loop
- reveal: sli @edge | slo @objective | alert @alerts | inc @incidents | pm @postmortem | pol @policy
  | rel @releases

Measure the indicator at the edge, where users feel it. The objective sets an error budget.
Burn-rate alerts page on fast consumption and open a ticket on slow consumption. Incidents get a
response and a postmortem with actions. When the budget is spent, the policy pauses risky releases,
and reliability work comes first.

## 3. Worked example: an objective that changes behavior

- layout: list
- visual: the objective, its alerts and policy, then the game day
- source: 14.6 Worked Example: An SLO that Changes Behavior
- screen: Objective for order acceptance @acceptance | Burn-rate alerts @burn | Budget spent: risky
  releases pause @pause | Game day: provider latency @game | *Pending orders, not lost orders
  @pending

In the worked example, the team sets an objective for order acceptance, measured at the edge.
Burn-rate alerts page on fast consumption. When the budget is spent, risky releases pause. A game
day injects payment-provider latency, and the dashboard must tell orders correctly held as pending
from lost or duplicated ones.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Reliability
- screen: Indicators of user-visible outcomes @visible | Alerts on burn rate, with an owner @alerts
  | Error-budget policy agreed @policy | *Capacity for degraded dependencies @capacity

Before a review, ask four questions. Do the indicators measure user-visible outcomes? Are alerts
based on burn rate, each with an owner and a runbook? Is there an agreed policy for an exhausted
error budget? And is capacity planned for bursts and degraded dependencies?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
