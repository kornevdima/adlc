---
type: source
source_type: documentation
title: "Claude Enterprise administrator guide: deployment, configuration and adoption playbook"
author: Anthropic
date_published: 2026-12-19
url: https://academy.claude.com/tutorials/claude-enterprise-administrator-guide
confidence: medium
key_claims:
  - "The guide stages a Claude Enterprise rollout in four named phases: Technical Setup, Change Management & Launch, Enablement & Training, Scaling Adoption."
  - "Phase 1 must be complete before launch and ends in an 11-item pre-launch checklist; it is the only phase with a stated gate."
  - "A phased rollout starts with a pilot of 50 to 100 users synced by SCIM, monitored for 2 to 4 weeks, then expands by department."
  - "Phase 2 sets numeric adoption targets, for example weekly active users at 70% of licensed seats and 3 or more hours saved per user per week."
  - "Phase 4 rolls features out in a fixed order: core features, intelligence features, integrations (Claude Code, Skills), automation."
  - "The guide names no partner or forward-deployed role and describes an internal administrator's rollout, not a delivery engagement."
created: 2026-12-19
updated: 2026-12-19
tags:
  - anthropic
  - enterprise-rollout
  - governance
  - adoption
---

# Claude Enterprise administrator guide

Anthropic's tutorial for the administrator who rolls Claude Enterprise out to an organisation. The page carries no publication date and no named author; `date_published` above is the fetch date. The old address `claude.com/resources/tutorials/claude-enterprise-administrator-guide` redirects to the Academy address in the frontmatter. The Claude Code admin setup page points to this guide for single sign-on, provisioning and seat assignment (from a search result, medium confidence).

This is the nearest thing Anthropic publishes to a staged deployment model. It stages the adoption of a product inside one company. It does not stage a delivery project.

## The four phases

The table lists each phase with what it requires and the gate it states, if any.

| Phase | What it covers | Stated requirements | Gate |
|---|---|---|---|
| Phase 1: Technical Setup | Domain verification, single sign-on (SAML 2.0 or OIDC), provisioning (SCIM recommended, just-in-time or manual), optional domain claiming, security review, Claude Code seats and spend limits | Test single sign-on with a small pilot group before enforcing it. Review data retention, the Compliance API, audit logs and role-based access with IT and information security. Domain claiming is irreversible. | Complete "before launching Claude to your organization". An 11-item pre-launch checklist closes the phase. |
| Phase 2: Change Management & Launch | Success metrics, champions, a communications timeline | 2 to 3 champions per department or team. Messages two weeks before launch, on launch day, in the first week after, then ongoing. | None stated |
| Phase 3: Enablement & Training | All-staff sessions of 30 to 60 minutes, department enablement with an executive sponsor, office hours, Claude Code training | Office hours weekly or every two weeks in the first 30 to 60 days. A department follow-up 2 to 4 weeks later. | None stated. Course completion can optionally be tied to access. |
| Phase 4: Scaling Adoption | Expansion to further teams, feature rollout order, impact measurement, ongoing governance | A named program owner, quarterly business reviews, a retrospective at each rollout phase, an allowlist of approved connectors | None stated. The phase begins "after initial deployment". |

(Source: [[claude-enterprise-administrator-guide]], medium confidence, undated page fetched 2026-12-19.)

## Pilot and expansion

The guide's phased rollout uses a pilot of 50 to 100 users synced through SCIM. The administrator monitors the pilot for 2 to 4 weeks, expands department by department, then opens access to the whole organisation. Manual provisioning is described as best for small, controlled pilots.

## Success metrics set in phase 2

| Metric | Target |
|---|---|
| Weekly active users | 70% of licensed seats |
| Messages per user per week | 25 or more |
| Feature adoption (Projects, Artifacts) | 40% of active users |
| Time saved per user per week | 3 or more hours |
| User satisfaction | 4.0 or higher out of 5.0, quarterly survey |
| Tasks augmented | 5 or more per week |

## Feature rollout order in phase 4

1. Core features: Projects, Artifacts, Connectors.
2. Intelligence features: Enterprise Search, Research.
3. Integrations: Claude Code, Skills.
4. Automation: scheduled tasks, custom connectors.

## What the guide does not define

> [!gap] The guide states one gate only, the pre-launch checklist at the end of phase 1. Phases 2 to 4 have no entry or exit criteria. It has no partner section and no mention of forward-deployed engineers.

The page was read through a summarising fetch, so the checklist items and wording above are a faithful summary, not a verbatim copy. Read the page before quoting it.

## Related

- [[Anthropic Deployment Phases and Partner Certification]]: where this guide sits among Anthropic's other published material.
- [[claude-ai-native-sdlc-playbook]]: Anthropic's six-stage delivery lifecycle, the staged model for building software with Claude.
- [[Gates as Checkpoints Without Documents]]: the pre-launch checklist is a gate in this sense.
