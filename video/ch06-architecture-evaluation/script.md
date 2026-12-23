---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch06-architecture-evaluation.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 6, Architecture Evaluation

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Findings, not ceremony.

An evaluation is worth its findings, not its ceremony. Rank the scenarios that matter, and evaluate
again when an assumption breaks.

## 2. How much evaluation?

- layout: figure
- visual: Figure 6.2, revealed from the change under review to the record
- source: 6.1 Evaluation Foundations
- figure: ch12-evaluation-method-selection
- reveal: start @change | d1 @reversible | light @lightweight | d2 @uncertain | ws @workshop | full
  @full | esc @escalate | rec @record

Choose the weight from the cost of being wrong. Is the change reversible and inside one team? Then a
lightweight review is enough. If a few quality attributes are uncertain, run a workshop on the top
scenarios. Otherwise, a full evaluation. Escalate unbounded risk, and always record the scenarios,
trade-offs and open risks.

## 3. Worked example: the payment design

- layout: figure
- visual: Figure 6.1, the utility tree, revealed branch by branch
- source: 6.4 Worked Example: Evaluating the Payment Design
- figure: ch13-utility-tree
- reveal: u m m1 @utility | p p1 @acknowledged | a a1 @outage | i i1 @charge

In the worked example, the team evaluates the payment design with a utility tree. Three scenarios
rate high. Orders are acknowledged within two seconds. Orders are still taken during a provider
outage. And a timeout never causes a second charge. The design that takes the order first, and the
payment later, wins. Under load, acknowledgment drops from two point six seconds to zero point four.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Evaluation
- screen: Weight proportionate to risk @proportionate | Ranked scenarios, measurable responses
  @ranked | Independent evaluators @independent | *Every finding has an owner and a due date
  @finding

Before a review, ask four questions. Is the evaluation weight proportionate to risk? Are the
scenarios ranked, each with a measurable response? Were the evaluators independent of the design?
And does every finding have an owner and a due date?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
