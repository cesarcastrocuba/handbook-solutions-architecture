---
book: solutions-architecture-handbook
book_commit: 80d49e0aad7326aad4867d4744c5c5612c6db6e1
subject:
  kind: overview
language: en
target_seconds: 120
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: overview

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned.

## 1. Title

- layout: title
- visual: "Solutions Architecture Handbook" and the catalog summary, in the book's theme
- source: `book.yaml` (catalog summary)

A solution rarely fails because of one bad technology. It fails because nobody wrote down what it
had to achieve, why it was designed that way, or how anyone would know it was ready.

## 2. Purpose

- layout: statement
- visual: four verbs appear one by one: design, evaluate, document, govern
- source: Introduction, Purpose
- screen: Design @designing | Evaluate @evaluating | Document @documenting | Govern @governing

The Solutions Architecture Handbook is a practitioner reference for designing, evaluating,
documenting and governing solution architectures. It is written to be consulted during real
design work and reviews, not read once and forgotten.

## 3. Three disciplines

- layout: diagram
- visual: three columns, enterprise, solutions and software architecture, with scope and time
  horizon; the solutions column is highlighted
- source: Introduction, Enterprise, Solutions and Software Architecture (Architecture Discipline
  Comparison table)
- shape: columns
- screen: Enterprise: the whole organization, over years @Enterprise | *Solutions: several systems
  and teams, months to a few years @solution spans | Software: inside one system @Software

Solutions architecture sits between two neighbours. Enterprise architecture looks at the whole
organization over years. Software architecture looks inside one system. A solution spans several
systems and teams, over months to a few years, and that is the focus of this book.

## 4. What it covers

- layout: list
- visual: the parts of the book as five blocks, each lighting up as it is named
- source: Introduction, Structure of the Handbook
- screen: Practice: requirements, principles, decisions, governance, documentation, evaluation
  @practised | Technical domains: data, integration, application, infrastructure and cloud, security
  @technical | Operation and verification @operation | Platforms, evolution and economics @platforms
  | Artificial intelligence @artificial

It starts with how architecture is practised: requirements, principles, decisions, governance,
documentation and evaluation. Then come the technical domains: data, integration, application,
infrastructure and cloud, and security. Then operation and verification, and finally platforms,
evolution and economics, and artificial intelligence.

## 5. Evidence, not opinion

- layout: diagram
- visual: a requirement becomes a scenario, a decision record and a review checklist
- source: Introduction, Objectives (items 1, 2 and 5); Structure of the Handbook
- shape: flow
- screen: Measurable requirement @measurable | Explicit criteria @criteria | Decision record @record
  | Review on evidence @Review
- caption: Every chapter ends with a review checklist.

The thread through every chapter is evidence. Turn business needs into measurable requirements.
Compare alternatives with explicit criteria and record the decision. Review a design and decide,
on evidence, whether it is ready to build, release or operate. Every chapter ends with a review
checklist.

## 6. One running example

- layout: diagram
- visual: the checkout: Order, Inventory, Payments and Notification services, and the external
  payment provider
- source: Introduction, Reference Scenario
- shape: boxes
- screen: Order service @order | Inventory service @inventory | Payment service @payment |
  Notification service @notification
- caption: 500 orders per second at peak · no customer is ever charged twice

Examples share one online checkout, with order, inventory, payment and notification services,
five hundred orders per second at peak, and one rule above all: no customer is ever charged twice.

## 7. Who it is for

- layout: list
- visual: reader profiles appear as tags
- source: Introduction, Audience and Prerequisites
- screen: Solutions architects @solutions | Engineers who build and run it @engineers | Managers who
  ask the review questions @managers

It is written first for solutions architects, and also for the engineers who build and run the
solution, and for the managers who need to ask the right review questions.

## 8. Close

- layout: closing
- visual: the handbook's web address and its two companion books
- source: `book.yaml` (licence, repository); Introduction (companion handbooks)
- screen: Software Architecture Handbook @Software | Enterprise Architecture Handbook @Enterprise

The handbook is free to read online, and it has two companions: the Software and the Enterprise
Architecture Handbooks. This voice was generated with artificial intelligence from my own.
