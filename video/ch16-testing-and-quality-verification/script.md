---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch16-testing-and-quality-verification.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 16, Testing and Quality Verification

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Evidence behind every claim.

Tests are the evidence behind every architectural claim. Run each at the cheapest level that can see
the defect, and keep a red result believable.

## 2. From scenario to gate

- layout: figure
- visual: Figure 16.3, revealed from a quality scenario to the gate decision
- source: 16.3 Quality Attribute Testing
- figure: ch14-quality-verification-map
- reveal: q @scenario | m1 @load | m2 @fault | m3 @security | m4 @migration | e1 e2 e3 @environment
  | gate @gate

Start from a priority quality scenario. Choose the methods that can prove it: load tests, fault
injection, security scans or a migration rehearsal. Run each in the cheapest environment that can
see the problem, from the pipeline to production with a canary. Every result ends in a gate decision
with recorded evidence.

## 3. Worked example: the checkout tests

- layout: list
- visual: three scenario tests with their gates, then the regression they caught
- source: 16.5 Worked Example: The Checkout Test Strategy
- screen: Load test at 120% of peak @load | Provider blocked: no lost order @blocking | 10,000
  forced timeouts @thousand | *A 40 ms regression traced @regression

In the worked example, a load test at one hundred and twenty percent of peak blocks any release
slower than two seconds. Fault injection blocking the provider stops it if any order is lost. Ten
thousand forced timeouts must give no duplicate charge. Before one release, the load test showed a
regression of forty milliseconds, traced to a connection-pool change.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Testing
- screen: Every scenario linked to tests @scenario | Strategy proportionate to risk @strategy |
  Flaky tests quarantined @flaky | *Results by version @version

Before a review, ask four questions. Is every priority quality scenario linked to test evidence? Is
the test strategy proportionate to risk? Are flaky tests measured, quarantined with an owner and an
expiry? And can each release show its results by version?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
