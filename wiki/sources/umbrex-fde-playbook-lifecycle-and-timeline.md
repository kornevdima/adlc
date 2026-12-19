---
type: source
title: "Umbrex Forward Deployed Engineer Playbook: engagement lifecycle and timeline (chapters 12 and 13)"
source_type: consultancy-playbook
author: "Umbrex"
date_published: undated
url: "https://umbrex.com/resources/the-forward-deployed-engineer-playbook/typical-fde-engagement-timeline/"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, forward-deployed, engagement-stages, qualification, access, readiness, exit-criteria]
key_claims:
  - "Chapter 13 gives a five-part timeline: Week 0, Weeks 1-2, Weeks 3-6, Weeks 7-12 and Post-Deployment."
  - "Week 0 comes before serious customer work and produces an engagement brief, named sponsors, a first workflow wedge, an access plan, success criteria, a communication cadence, an escalation path and exit criteria."
  - "Week 0 ends with a decision to proceed, revise or delay; access requests are started before the timeline begins."
  - "The decision points are a week 2 checkpoint, an end of week 6 decision (production, another iteration, or stop or rescope) and a week 12 disposition."
  - "Chapter 12 gives five lifecycle stages, from Qualification and Scoping to Expansion, Renewal Support, and Account Learning Capture, with no labelled exit condition, decider or duration per stage."
  - "Neither chapter contains a seven-stage list, a one-output-one-exit-condition rule or a fall-back-one-stage rule."
---

# Umbrex Forward Deployed Engineer Playbook: engagement lifecycle and timeline (chapters 12 and 13)

Two chapters of a public, vendor-neutral playbook from Umbrex, a consulting marketplace. Chapter 13 is "Typical FDE Engagement Timeline". Chapter 12 is "The FDE Engagement Lifecycle", at `https://umbrex.com/resources/the-forward-deployed-engineer-playbook/the-fde-engagement-lifecycle/`. Both were fetched 2026-12-19. FDE means forward-deployed engineer.

Neither page names an author or a date. The only date hint is an image upload path of 2026/06 on chapter 13. Under the program rules an undated page is not a high-confidence source. Confidence is medium for the stage names, outputs and decision points, which are the pages' own wording, and low for anything inferred from them.

> [!gap] The fetch tool returned a structured summary with short quotes, not the full text of either page. Stage names, section headings and the quoted sentences below are as the tool reported them. Wording between the quotes is paraphrase.

> [!gap] An earlier search excerpt described this source as a seven-stage list (discovery, scoping, prototype, pilot, production, handoff, feedback) with one output and one written exit condition per stage and a rule to fall back one stage. Neither chapter contains any of that. Chapter 13 has five time-boxed parts and chapter 12 has five stages. The excerpt came from somewhere else or was wrong.

## Chapter 13: the timeline

The table lists the five parts of the timeline in order, with the section headings as published. The source prints the week ranges with a dash, written here with a hyphen. The pages contain no tables; this one is assembled from the text.

| Part (heading as published) | Duration | Outputs | Decision at the end | Who decides |
|---|---|---|---|---|
| 13.1 Week 0: Qualification, Sponsorship, Access, and Success Criteria | Before the engagement starts | Engagement brief, named sponsors, first workflow wedge, access plan, success criteria, communication cadence, escalation path, exit criteria | Proceed, revise or delay | Not named |
| 13.2 Weeks 1-2: Discovery, Architecture, Workflow Mapping, and First Prototype | Weeks 1 to 2 | Current-state and target-state workflow map, initial architecture view, first prototype, ideally by the end of week 2 | Week 2 checkpoint confirms the use case, users, data path, architecture risks, value hypothesis and next build plan | "The team" |
| 13.3 Weeks 3-6: Build, Integration, Testing, and Proof of Value | Weeks 3 to 6 | Artifacts labelled as prototype, temporary workaround, reusable asset or production candidate; a debt log; a weekly internal update; proof of value tied to the Week 0 criteria | End of week 6: go to production, iterate again, or stop or rescope | "The team" |
| 13.4 Weeks 7-12: Production Deployment, Adoption, Training, and Executive Readout | Weeks 7 to 12; some engagements end earlier or move to a later phase | Production hardening, adoption plan, role-specific training, executive readout | Week 12 disposition: full production, handoff, new use case, new scope, or close | "The team" |
| 13.5 Post-Deployment: Stabilization, Handoff, Expansion, and Product Feedback | "usually lasts two to six weeks, depending on complexity and risk" | Handoff package, expansion assessment, classified product feedback, retrospective | Handoff is complete when the receiving owner can explain the deployment without the engineer | Not named |

Confidence: medium for every row. The source names no approver for any decision. It describes roles only: the customer sponsor holds decision authority and the internal sponsor protects priority.

### Week 0 in detail

Week 0 is where access, sponsorship and success criteria are settled. The page says "Week 0 happens before the FDE begins serious customer work." (medium)

- Qualification: the problem is valuable, ambiguous, technically addressable and tied to a commercial or strategic decision. The account team explains why standard sales engineering, implementation, support or customer success is not enough. (medium)
- Sponsorship: one customer sponsor with urgency, access and decision authority, and one internal sponsor who protects priority, resolves cross-functional conflicts and acts on field learning. (medium)
- Access: "Week 0 should define what systems, data, environments, documentation, and people the FDE will need." Requests for a sandbox, sample data, security approval, API credentials, logs or user interviews "should be initiated before the timeline begins." (medium)
- Success criteria: operational, not only technical. Examples are faster workflow completion, better decisions, removed manual steps, earlier risk detection and adoption signals. (medium)
- Internal kickoff: held before the customer kickoff, with the account executive, the engineer, the implementation lead, product and engineering contacts and the customer success lead. (medium)
- Exit: "Week 0 should end with a decision to proceed, revise, or delay." The page calls starting without sponsorship, an access path or success criteria "a false motion". (medium)

Exit criteria appear on the page once, as an item in the Week 0 output list ("escalation path, and exit criteria"). The page does not say what they contain. (medium)

### Readiness after week 0

Environment readiness is not a stage of its own. It appears in three places: the Week 0 access plan, the architecture and security constraints of weeks 1 to 2, and production hardening in weeks 7 to 12, where the team is told to "confirm environment readiness, access controls, integration reliability, data validation, monitoring" and to work with implementation, engineering, security, support and customer technical teams. (medium)

### Stopping

The page has no kill triggers. It has three points where an engagement can halt or change: the Week 0 decision to delay, the week 6 question of "whether the engagement should be stopped or rescoped" when proof of value is weak, and the week 12 disposition, which includes close. When access fails, users are unavailable or the use case is wrong, "the FDE should surface that early rather than quietly absorbing delay." (medium)

## Chapter 12: the lifecycle

The table lists the five lifecycle stages with the section headings as published. The chapter gives no duration for any stage, no labelled exit condition and no named decider.

| Stage (heading as published) | Output | Closest thing to an exit condition | Who decides |
|---|---|---|---|
| 12.1 Qualification and Scoping: Deciding Whether an FDE Should Be Deployed | A brief engagement request; a scope with the wedge, success criteria, boundaries, timeline and handoff target | A qualification check: "Is there a clear owner for the next phase after the FDE exits?" | Not named. The FDE leader requires the request before assigning capacity |
| 12.2 Discovery and Workflow Mapping | Problem statement, workflow map, first use case, data and access requirements, personas, success metrics, risks, prototype hypothesis | The engineer shares the current understanding of the workflow "before the team begins serious build work" | Not named. The customer and the internal team correct the map |
| 12.3 Prototype, Proof of Value, and Technical Validation | Working prototype, value evidence, assumption log | "The best prototypes create a decision": proceed to production, revise the use case, expand the proof, stop the engagement, or hand the work to another function | Not named |
| 12.4 Production Deployment, Adoption, and Operational Handoff | Deployed solution, handoff package, named owners | No field-built solution goes to production "without named owners, support path" | Not named. Named customer owners are required |
| 12.5 Expansion, Renewal Support, and Account Learning Capture | Expansion path, renewal evidence, retrospective learning capture | "The final stage of the lifecycle should produce a clear disposition." | Not named. Learning is reviewed in a post-engagement retrospective |

Confidence: medium for every row.

### Access and readiness across the lifecycle

Access is handled in four steps, one per stage. (medium)

1. Qualification asks "Will the customer provide users, data, access, and sponsorship?"
2. Discovery lists "data and access requirements" among its outputs.
3. The prototype stage asks "Can the required data be accessed?" and its technical validation includes "identity and access review" and "security constraints".
4. Production covers "environment configuration", "permission setup" and "change control".

> [!gap] Chapter 12 does not mention credentials or a sandbox. Those appear only in the chapter 13 Week 0 access list.

### Success criteria

Scoping defines success criteria, discovery produces success metrics, and "The FDE should define value evidence before building." Production requires "agreed success measures". The chapter does not say who agrees them; the engagement request names a customer sponsor. (medium)

### Declining, stopping and rescoping

- Declining at qualification: "If the work is routine, low value, unsupported by the customer, or disconnected from company priorities, an FDE is probably the wrong resource." (medium)
- Scope that is too broad: "If the scope is 'help the customer transform operations,' it is too broad." (medium)
- Stopping at the prototype decision: "stop the engagement" is one of the listed options. (medium)
- Early warning: "If the target workflow changes, the success metric disappears, or users are not involved, the FDE should surface the risk early." (medium)
- Renewal: "It is not appropriate to use FDEs as last-minute rescuers for every weak account." (medium)

> [!gap] The chapter defines no kill triggers, no pause state and no rule for returning to an earlier stage.

### Handoff and product feedback

"Handoff should begin before go-live, not after the FDE is ready to leave." The handoff needs "a named workflow owner, technical owner, and sponsor", and the test is that "The receiving team should be able to operate without relying on the FDE's memory." The handoff package includes product feedback and known limitations. The final disposition options include escalating a product gap. The chapter names no owner or process for product feedback. (medium)

## How the two chapters fit together

Chapter 12 describes stages by purpose and chapter 13 puts weeks on them. Chapter 13 splits out a Week 0 that chapter 12 folds into Qualification and Scoping, and merges chapter 12's Discovery stage with the first prototype. The chapters do not map their own stages onto each other; this reading is an inference. (low)

## Related chapters not read

The playbook also has chapter 3 "When the FDE Model Creates Value", chapter 10 "Equipping FDEs With Access, Authority, and Tools", chapter 14 "Delivery Playbooks by Engagement Type" and chapter 15 "Turning Field Work Into Product Leverage". None was fetched.

## Related pages

- [[Forward-Deployed Engineering Engagement Stages]]
- [[Palantir Forward-Deployed Engagement Stages]]
- [[Project Qualification Gate for Coding Agents]]
- [[posthog-fde-engagement-lifecycle]]
- [[insight-partners-how-four-companies-run-fde-motions]]
