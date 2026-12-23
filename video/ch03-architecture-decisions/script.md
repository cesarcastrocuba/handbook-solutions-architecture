---
book: solutions-architecture-handbook
book_commit: 7d454315657273a244f814f342fa057982ee3128
subject:
  kind: chapter
  source: manuscript/chapters/ch03-architecture-decisions.qmd
language: en
target_seconds: 88
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 3, Architecture Decisions

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Choices that keep their reasons.

A decision lasts only when its alternatives, criteria, consequences and revisit trigger travel with
it. The record is the evidence of that reasoning.

## 2. Is it significant?

- layout: figure
- visual: Figure 3.1, the significance screen, revealed from the candidate choice to the record type
- source: 3.1 Architectural Significance
- figure: ch03-significance
- reveal: c @candidate | q @boundary | std @standard | h @expensive | adr @record | log @log

Start with the candidate choice. Does it change a boundary, a quality attribute, an operating
obligation or a migration cost? If not, a team standard is enough. If it does and is expensive to
reverse, record an architecture decision record. If it is cheap to reverse, a decision log entry is
enough.

## 3. Worked example: modular monolith first

- layout: list
- visual: the three alternatives compared on the same criteria; the chosen one is highlighted, then
  the extraction triggers
- source: 3.6 Worked Example: Modular Monolith before Microservices
- screen: Conventional monolith @conventional | *Modular monolith @modular | Independent services
  @independently | Extraction triggers and a six-month review @triggers

In the worked example, one team builds a new commerce product. It compares a conventional
monolith, a modular monolith, and independently deployed services, on the same criteria. The
modular monolith wins: local transactions and low operating cost, with enforced module boundaries.
The record names the extraction triggers, such as separate teams or divergent release cadences,
and a six-month review.

## 4. Review checklist

- layout: list
- visual: the four questions of the chapter's review checklist, one by one
- source: Architecture Review Checklist, Decisions
- screen: The requirement or risk behind it @requirement | Two credible alternatives, same criteria
  @alternatives | Consequences, owner, status, triggers @consequences | *Evidence attached, not
  asserted @evidence

Before a review, ask four questions. Can you name the requirement or risk behind the decision?
Were at least two credible alternatives compared on the same criteria? Are consequences, owner,
status and triggers recorded? And is the evidence attached, rather than asserted?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
