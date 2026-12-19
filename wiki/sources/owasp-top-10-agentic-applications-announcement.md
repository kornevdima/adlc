---
type: source
title: "OWASP Top 10 for Agentic Applications (announcement post)"
source_type: announcement
author: "John Sotiropoulos, Keren Katz, Ron F. Del Rosario (OWASP GenAI Security Project, Agentic Security Initiative)"
date_published: 2025-12-09
url: "https://genai.owasp.org/2025-12-09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, governance, owasp, agentic-security, least-agency, excessive-agency]
key_claims:
  - "The OWASP Agentic Security Initiative published a top ten of risks for agentic applications on 2025-12-09, with ids ASI01 to ASI10."
  - "Three of the ten concern what an agent is allowed to do: ASI02 Tool Misuse, ASI03 Identity and Privilege Abuse, ASI05 Unexpected Code Execution."
  - "The announcement names no mitigation. The mitigations are in the full Top 10 document, which was not read."
  - "Secondary summaries say the full document recasts least privilege as least agency: grant the minimum autonomy a bounded task needs (search excerpt, low)."
---

# OWASP Top 10 for Agentic Applications (announcement post)

The post that announced the OWASP Top 10 for Agentic Applications, dated 2025-12-09, from the Agentic Security Initiative of the OWASP GenAI Security Project. It was fetched on 2026-12-19. It lists the ten risks and their ids. It does not contain the mitigations, so this page is a pointer to the risk names and a record of what is still unread. Confidence is medium for the list, which is primary, and low for every statement about mitigations.

## The ten risks

| Id | Name |
|---|---|
| ASI01 | Agent Goal Hijack |
| ASI02 | Tool Misuse |
| ASI03 | Identity and Privilege Abuse |
| ASI04 | Agentic Supply Chain Vulnerabilities |
| ASI05 | Unexpected Code Execution |
| ASI06 | Memory and Context Poisoning |
| ASI07 | Insecure Inter-Agent Communication |
| ASI08 | Cascading Failures |
| ASI09 | Human-Agent Trust Exploitation |
| ASI10 | Rogue Agents |

(medium, source wording apart from "and" for the ampersand)

The post says the list comes with "actionable mitigations and new architectural blueprints" and that the work "ensures agency comes with accountability". It names earlier OWASP work on excessive agency as the starting point. It names incidents (EchoLeak, Amazon Q, Replit) as illustrations without analysis. It lists related OWASP guidance by title only, including secure agentic app development guidelines and a guide to secure vibe coding. (medium)

## From search excerpts, not from the fetched page

- ASI02 covers agents that misuse legitimate tools because of ambiguous prompts, over-privilege or poisoned inputs. (low)
- ASI03 covers agents that reuse, escalate or leak inherited credentials or access. (low)
- The full document recasts least privilege as "least agency": grant an agent only the minimum autonomy required for safe, bounded tasks. (low)
- An earlier OWASP taxonomy, "Agentic AI: Threats and Mitigations", reached version 1.1 in December 2025 and has a mitigation section. (low)

> [!gap] The announcement page does not mention least agency, least privilege, human approval for high-impact actions, sandboxing, tool permission scoping, logging or audit. Those belong to the full Top 10 document and to "Agentic AI: Threats and Mitigations", both outside the fetch budget. No OWASP mitigation is verified in this wiki.

> [!gap] The OWASP Top 10 for LLM Applications 2025 entry on excessive agency (LLM06) was not fetched. Its three root causes and its mitigations are not recorded here.

> [!gap] No OWASP document aimed at coding agents was found by the search. The secure vibe coding guide named in the post is unread.

Used in [[Project Qualification Gate for Coding Agents]].
