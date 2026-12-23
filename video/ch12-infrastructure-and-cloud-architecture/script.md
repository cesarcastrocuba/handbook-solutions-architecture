---
book: solutions-architecture-handbook
book_commit: 695296048ca68c0d88701a7d56b35600468fc07d
subject:
  kind: chapter
  source: manuscript/chapters/ch12-infrastructure-and-cloud-architecture.qmd
language: en
target_seconds: 80
voice: owner-clone
status: approved
---

# Solutions Architecture Handbook: chapter 12, Infrastructure and Cloud Architecture

Each scene has a layout, what is shown, the book passage it is based on (`source`), and the spoken
text. Only the spoken text is narrated and captioned. A `figure` scene draws the chapter's own
figure from `assets/diagrams/src/` and reveals its parts (`reveal`) as the narration names them.

## 1. Title

- layout: title
- visual: the book's name, the chapter heading and one line on what the chapter covers
- source: chapter opening and Key Takeaway
- caption: Isolation, recovery and connectivity.

Infrastructure architecture maps workload requirements to isolation, recovery and connectivity.
Redundancy without recoverable state, identity and access is not resilience.

## 2. Recovery strategies

- layout: figure
- visual: Figure 12.5, the recovery strategies revealed from backup to active-active
- source: 12.4 Availability, Recovery and Continuity
- figure: ch08-recovery-topologies
- reveal: b @backup | pl @pilot | ws @warm | aa @active | cost @cost

Recovery strategies form a ladder. Backup and restore, measured in hours. A pilot light, with core
data replicated and compute started on failover. A warm standby, a scaled-down copy promoted on
failover. And active-active, with writes in several regions. Cost and complexity rise at every step,
and only measured exercises prove the result.

## 3. Worked example: a recovery topology

- layout: list
- visual: the recovery targets, the three options compared and the choice, then the exercises
- source: 12.8 Worked Example: Selecting a Recovery Topology
- screen: RTO thirty minutes, RPO five minutes @thirty | Single region: fails on regional loss
  @single | Active-active: conflicts not needed @active | *Warm standby selected @wins | Quarterly
  failover and restore exercises @quarterly

In the worked example, a critical API must recover within thirty minutes, losing at most five
minutes of data. A single region cannot survive a regional loss. Active-active would work, but adds
conflict handling the domain does not need. Warm standby wins. A quarterly exercise promotes the
standby and measures the result, and a separate restore test covers corrupted data.

## 4. Review checklist

- layout: list
- visual: four of the chapter's review questions, one by one
- source: Architecture Review Checklist, Infrastructure
- screen: Shared responsibility mapped to owners @responsibility | Fault domains include identity
  and DNS @fault | Recovery targets match exercises @targets | *Every environment rebuilt from code
  @rebuilt

Before a review, ask four questions. Does each shared responsibility have a control and an owner? Do
fault domains cover data, identity, domain names and third parties? Do recovery targets come from
business impact and match measured exercises? And can every environment be rebuilt from code?

## 5. Closing

- layout: closing
- visual: the book's name and address
- source: the chapter

The full chapter, with its tables and its sources, is in the Solutions Architecture Handbook.
