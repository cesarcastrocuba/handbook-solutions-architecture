---
book: solutions-architecture-handbook
book_commit: 81975f801e1f78e5b2fb1ed121826501d69d6411
subject:
  kind: chapter
  source: manuscript/chapters/ch13-security-architecture.qmd
language: en
target_seconds: 85
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 13, Security Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. The `card` scene shows the chapter's reference
card and reveals its parts (`reveal`) as the narration names them; building it needs the edition's
site (`book-html.zip`) unpacked into `_site/`.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and the card's subtitle
- source: the chapter card's header and the first Key Takeaway
- caption: Designed against threats, proven with evidence.

Security architecture. Security is designed against specific threats and proven with evidence in the
deployed topology.

## 2. The chapter at a glance

- layout: card
- visual: the chapter's reference card, revealed part by part while the camera moves in on each: the
  main block, What it is, Key takeaways, then When to use this chapter and the section chips
- source: the chapter's reference card (edition 6.12.0,
  `handbook-render/cards/web/ch13-landscape-light.svg`)
- card: ch13
- reveal: main @levels | panel-info @short | panel-takeaways @ideas | panel-when sections @sections

Here is the chapter at a glance. At its center, three levels of verification: basic for any web
application, standard for most business applications, and advanced for critical systems. In short,
security architecture starts with assets, trust boundaries, threat actors and misuse paths. The key
ideas: authorization is where most serious access failures happen, and an accountable owner accepts
residual risk. Ten sections cover it.

## 3. A question and its answer

- layout: list
- visual: one review question, its answer from the chapter, and a pointer to the other review
  questions
- source: Chapter Review, Review Questions (question 1); the answer in Appendix L
- screen: *How much threat modeling for a change? @threat | Answer: depth follows the change @depth
  | More questions in the chapter review @more

A question from the chapter review: how much threat modeling does a change justify? Think about it.
Depth follows the change. A change inside one trust boundary gets a light review, a new interface a
workshop, and a high-impact design a full attack-tree study. The chapter review has more questions,
answered in Appendix L.

## 4. See it, then practice it

- layout: list
- visual: the worked example in one line, then the chapter's practice box and the Study this book
  section
- source: the worked example, the Practice this chapter box and Study this book
- screen: Worked example: a partner interface @example | Practice: flashcards, quiz, mind map,
  guided tour @practice | *Study this book @study

To see it applied, the worked example protects a partner interface against credential theft, replay
and cross-tenant access. Then practice the chapter with its flashcards, quiz, mind map and guided
tour, then Study this book.

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
