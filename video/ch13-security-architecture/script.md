---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch13-security-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 13, Security Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Controls traced to threats.

Security is designed against specific threats and proven with evidence. Every control traces to a
threat, has an owner and is verified.

## 2. The threat modeling loop

- layout: figure
- visual: Figure 13.1, the loop revealed from assets to residual risk
- source: 13.1 Threat Modeling and Security Requirements
- figure: ch09-threat-model-loop
- reveal: a @assets | b @boundaries | c @rank | d @controls | e @verify | f @residual

Threat modeling is a loop. Start with assets, actors and data flows. Draw the trust boundaries and
abuse paths. Rank the threats. Map controls to owners and tests. Verify them with reviews, scans and
penetration tests. And an accountable owner accepts the residual risk, explicitly.

## 3. Worked example: a partner API

- layout: figure
- visual: Figure 13.10, revealed from the partner system to the audit log
- source: 13.10 Worked Example: Threat-Modeling a Partner API
- figure: partner-threat-model
- reveal: partner @partner | gw @gateway | t @threats | ord db @ownership | sec @secrets | aud
  @audit

In the worked example, a partner submits purchase orders through an API gateway. The threats are
credential theft, replay, cross-tenant access, schema abuse and denial of service. The gateway
authenticates, validates and limits the rate. The order service checks tenant ownership and replay.
Secrets rotate automatically, and every submission leaves an audit record.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Security
- screen: Boundaries and ranked threats current @boundaries | Authorization per resource and tenant
  @resource | Short-lived, rotatable credentials @credentials | *Vulnerabilities ranked by
  exploitation @exploitation

Before a review, ask four questions. Are trust boundaries, assets and ranked threats documented and
current? Is authorization enforced per resource and tenant? Are credentials short-lived and
rotatable? And are vulnerabilities prioritized by exploitation and context, not by score alone?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
