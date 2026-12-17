---
book: solutions-architecture-handbook
book_commit: 9a1ec2316e6710b53ce898cfd822d776b7aa89d1
subject:
  kind: chapter
  source: manuscript/chapters/ch03-architecture-decisions.qmd
language: en
target_seconds: 85
voice: owner-clone
status: draft
---

# Solutions Architecture Handbook: chapter 3, Architecture Decisions

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening
- caption: When a choice deserves a record, and how to write one.

A queue, a module boundary, a replica in another region. Without the reason behind them, nobody can
tell a deliberate compromise from accidental complexity.

## 2. Does it need a record?

- layout: figure
- visual: Figure 3.1, revealed from the candidate choice to the three kinds of record
- source: 3.1 Architectural Significance
- figure: ch03-significance
- reveal: c @candidate | q @boundary | h @expensive | adr @record an | log @decision log |
  std @team standard

Take a candidate choice. Does it change a boundary, a quality attribute, an operating obligation,
an exposure or a migration cost? And is it expensive to reverse? Then record an ADR. If it is cheap
to undo, a decision log entry is enough. Everything else is a team standard, reviewed in code.

## 3. The life of a record

- layout: figure
- visual: Figure 3.4, the states of an ADR revealed in order, the note last
- source: 3.4.1 ADR Lifecycle
- figure: ch03-adr-lifecycle
- reveal: p @proposed | a @accepted | r @rejected | s @supersedes | dp @deprecated | n @never

A record stays proposed while the alternatives are compared. A named approver makes it accepted,
and the options not chosen are rejected, with their rationale kept. When an assumption fails, a new
record supersedes it. A decision no longer recommended is deprecated. An accepted rationale is
never edited afterwards.

## 4. Five answers

- layout: list
- visual: the five answers a usable record gives, one by one; the trigger is highlighted
- source: 3.4.2 Anatomy of a Usable Record, and its Common Pitfall
- screen: Driver @driver | Alternatives @alternatives | Decision @decision | Consequences
  @consequences | *Trigger @trigger

A usable record gives five answers: the driver, the alternatives, the decision, its consequences,
and the trigger that would reopen it.

## 5. Closing

- layout: closing
- visual: the book's name and address, the review checklist and the appendices
- source: Architecture Review Checklist, Appendix A.5 and Appendix B
- screen: Review checklist @checklist | ADR example @example | ADR template @template

The chapter ends with a review checklist, and the appendices give a complete ADR example and a
template.
