---
book: solutions-architecture-handbook
book_commit: 9a1ec2316e6710b53ce898cfd822d776b7aa89d1
subject:
  kind: chapter
  source: manuscript/chapters/ch01-architecture-requirements.qmd
language: en
target_seconds: 88
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 1, Architecture Requirements

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Turning goals into requirements you can test.

Every architectural decision rests on its requirements. A requirement earns its place only when it
names the outcome, the conditions, the measure and the evidence.

## 2. A testable requirement

- layout: list
- visual: the six parts of a useful requirement, one by one; the measure is highlighted
- source: chapter opening, and 1.3 Quality Attribute Scenarios and Budgets
- screen: Source @source | Stimulus @stimulus | Environment @environment | Artifact @artifact |
  Response @response | *Measure @measure

"The platform must be scalable" cannot be tested. A useful requirement names its source, stimulus,
environment, artifact, response and measure.

## 3. Constraint, assumption or preference

- layout: figure
- visual: Figure 1.4, revealed from the candidate statement to where each kind is recorded
- source: 1.4 Architecture Constraints
- figure: ch01-constraints
- reveal: cand @candidate | q @imposed | mand @mandatory | asm @assumption | pref @preference |
  reg @register | log @log | exc @exception

Then sort every candidate statement. Is it imposed from outside? A mandatory obligation goes into
the constraint register. An assumption goes into the assumption log until it is confirmed. A
preference can be challenged. And when a constraint blocks the better design, it follows an
exception route.

## 4. Worked example: always-on checkout

- layout: figure
- visual: Figure 1.3, the chapter's worked example revealed from the request to the evidence
- source: 1.6 Worked Example, and 1.3 Quality Attribute Scenarios and Budgets
- figure: ch01-scenario-budget
- reveal: goal @stakeholder | scn @scenario | b1 b2 b3 @budgets | dec @pending | ev @tested

In the worked example, a stakeholder asks for an always-on checkout. The architect turns it into a
quality scenario: ninety-nine point nine percent of valid checkout requests return a durable order identifier within
two seconds. The two seconds are split into budgets for the edge, the order store and the payment
adapter. Payment is confirmed later, so the order is acknowledged as payment pending, and the design
is tested under zone loss and provider timeouts.

## 5. Review checklist

- layout: list
- visual: the four questions of the chapter's review checklist, one by one
- source: Architecture Review Checklist, Requirements
- screen: Measurable scenario: workload, boundary, percentile @measurable | Constraints apart from
  assumptions and preferences @constraints | Conflicting goals prioritized @conflicting |
  *Linked to a decision and a verification @link

Before a review, ask four questions. Is each significant requirement a measurable scenario? Are
constraints kept apart from assumptions and preferences? Are conflicting quality goals
prioritized? And does every significant requirement link to a decision and a verification?

## 6. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
