---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch08-architecture-frameworks-methods-and-standards.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 8, Architecture Frameworks, Methods and Standards

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Tools for concerns, not a checklist.

Frameworks are tools for specific concerns, not a production checklist. Keep one authoritative
source per concern, and confirm which regulations really apply.

## 2. Frameworks in layers

- layout: figure
- visual: Figure 8.1, the four layers revealed from enterprise direction to standards
- source: 8.1 Positioning the Main Frameworks
- figure: ch15-positioning
- reveal: ent @enterprise | sol @solution | dec @decisions | std @standards

Frameworks sit in layers. Enterprise direction, for portfolios and transformation. Solution
description, for one system and its stakeholders. Decisions and evidence, for what was chosen and
proved. And standards and assurance, which place obligations on every layer.

## 3. Worked example: combining frameworks

- layout: list
- visual: how a modernization program combines frameworks, then the rule of one source per concern
- source: 8.5 Worked Example: Combining Frameworks in Practice
- screen: Enterprise method for direction @program | arc42 and C4 for each solution @solution | ADRs
  linked to enterprise constraints @records | *One authoritative source per concern @source

In the worked example, a modernization program frames capabilities and transitions with an
enterprise method. Each solution team describes its system with arc forty-two and C four views, and
records decisions linked to enterprise constraints. Each concern has one source: the requirements
for intent, the description for structure, and the decision log for choices.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Frameworks
- screen: Each framework for a concern no other covers @framework | One authoritative source per
  concern @authoritative | Tailored to scale and risk @tailored | *Applicable regulations confirmed
  @legal

Before a review, ask four questions. Is each framework used for a concern no other artifact covers?
Is there one authoritative source per concern? Are framework activities tailored to scale and risk?
And have legal owners confirmed which regulations apply?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
