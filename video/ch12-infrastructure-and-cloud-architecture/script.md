---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch12-infrastructure-and-cloud-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 12, Infrastructure and Cloud Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Isolation, recovery and connectivity.

Infrastructure and cloud architecture. It maps workload requirements to isolation, recovery and
connectivity decisions: choose the foundation before the products.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch12-landscape-light.svg`)
- card: ch12
- reveal: main @checklist | panel-info @short | panel-takeaways @ideas | panel-when sections
  @sections

Here is the chapter at a glance. At its center, a review checklist: shared responsibility mapped to
owners, recovery targets that match measured exercises, and every environment rebuilt from code. In
short, cloud architecture is a set of reliability, security and economic decisions, not a diagram of
managed services. The key ideas: redundancy without recoverable state is not resilience, and
recovery is proven by drills, not diagrams. Eight sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 3); the answer in Appendix L
- screen: *How can recovery be proven? @recovery | Answer: by exercises, each proving something
  different @exercises | More questions in the chapter review @more

A question from the chapter review: how can recovery be proven? Think about it. By exercises, each
proving something different. A restore drill proves the backup, a failover proves the topology, and
a tabletop reviews plans but proves no technology. The chapter review has more questions, answered
in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a recovery topology @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example chooses warm standby for a thirty-minute recovery, and proves
it every quarter. Then practice the chapter with its flashcards, quiz, mind map and guided tour,
then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
