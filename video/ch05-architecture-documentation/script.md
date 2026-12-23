---
book: solutions-architecture-handbook
book_commit: 7d454315657273a244f814f342fa057982ee3128
subject:
  kind: chapter
  source: manuscript/chapters/ch05-architecture-documentation.qmd
language: en
target_seconds: 88
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 5, Architecture Documentation

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: A few owned views that people trust.

Document for decisions, not for completeness. A small set of owned views, checked against the
running system, beats a complete catalog that nobody trusts.

## 2. Each view answers a concern

- layout: figure
- visual: Figure 5.1, each stakeholder group revealed with the view that answers its concern
- source: 5.1.1 Views and Stakeholders
- figure: ch12-view-concern-map
- reveal: c1 v1 @product | c2 v2 @structure | c3 v3 @runtime | c4 v4 @operations | c5 v5 @security |
  c6 v6 @board | n @owner

Start from the people who read it. Product needs the system context. Engineers need the structure
and the runtime behavior, with failure paths. Operations needs the deployment view. Security needs
the trust boundaries. And the board needs the decisions. Every view has an owner and a revision
trigger.

## 3. Worked example: the checkout description

- layout: list
- visual: the checkout's view set with the owner of each, then the inconsistency the build found
- source: 5.4 Worked Example: Right-Sizing the Checkout Description
- screen: Context: solutions architect @context | Container: checkout lead @container | Payment
  sequence: payments lead @sequence | Deployment: SRE lead @deployment | *One provider, three names
  @three

In the worked example, the checkout keeps only the views that carry risk: context, container, the
payment sequence with its unknown path, and deployment, each with an owner. The documentation build
compares them with the service catalog. It found the payment provider named three different ways,
and the names were fixed in the diagrams.

## 4. Review checklist

- layout: list
- visual: four of the chapter's six review questions, one by one
- source: Architecture Review Checklist, Documentation
- screen: A named stakeholder concern @stakeholder | Consistent names across views @consistent |
  Failure paths in sequences @failure | *Owner, trigger and review date @date

Before a review, ask four questions. Does each view answer a named stakeholder concern? Are names
consistent across views and with the deployed system? Do failure paths appear in sequence diagrams?
And does every view have an owner, a revision trigger and a review date?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
