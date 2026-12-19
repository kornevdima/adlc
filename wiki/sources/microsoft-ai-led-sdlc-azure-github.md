---
type: source
title: "An AI-led SDLC: an end-to-end agentic software development lifecycle with Azure and GitHub"
source_type: vendor-blog
author: "owaino (Microsoft, Apps on Azure Blog)"
date_published: 2026-02-05
url: "https://techcommunity.microsoft.com/t5/apps-on-azure-blog/an-ai-led-sdlc-building-an-end-to-end-agentic-software/ba-p/4491896"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, agentic-sdlc, microsoft, github, spec-kit, lifecycle-stages, gates]
key_claims:
  - "The demonstrated life cycle has five steps: spec-driven development, implementation, code quality review, build and deploy, day-two operations."
  - "Spec Kit turns one problem statement plus a constitution into requirements, a plan, tasks and checklists, which become a GitHub issue for the coding agent."
  - "A human reviews the coding agent's pull request and can request changes or take over; a preview environment is created when review is requested."
  - "Build and deploy runs on deterministic pipelines with no agents."
  - "An operations agent investigates incidents and files issues that can be assigned back to the coding agent, which closes the loop."
---

# An AI-led SDLC with Azure and GitHub (Microsoft)

A Microsoft Community Hub post (version 2.0, 2026-02-05) by a Microsoft employee who writes under the handle owaino. It walks through one end-to-end build of a small new application. It is a worked demonstration on Microsoft and GitHub tools, not an official Microsoft method. Confidence is medium: a dated first-party post, read through a fetch summary, by one author.

## Steps, tools and artifacts

The table lists the five steps in the order the post gives them.

| Step | Tool or agent | Input | Artifact |
|---|---|---|---|
| 1. Spec-driven development | GitHub Spec Kit, plus the author's own spec-to-issue tool | One problem statement and the Spec Kit constitution | Requirements, plan, tasks, checklists; a GitHub issue, optionally assigned to the coding agent |
| 2. Implementation | GitHub Copilot coding agent, running in GitHub Actions | The issue and task breakdown | Branch, commits, pull request, test results, screenshots for interface changes |
| 3. Code quality review | GitHub Code Quality (preview), with Copilot acting on static analysis findings | The pull request | Findings in the pull request, automatic fixes, a summary |
| 4. Build and deploy | GitHub Actions, deterministic, no agents | Reviewed code | Deployments promoted from dev through to production |
| 5. Day-two operations | Azure SRE agent with a GitHub sub-agent | Logs, metrics and traces | Incident investigations, GitHub issues, a daily summary |

## Human gates

- Pull request review. A person reviews the agent's pull request, comments to request changes, or takes the work over. A workflow creates a preview environment when review is requested so the reviewer can try the change.
- Code quality findings support human review and do not replace it, in the author's words as summarized.
- Operations. The agent acts on approved action types, or borrows the user's permissions for approved actions; escalation goes to an on-call engineer.

A separate search result for GitHub's enterprise rollout guide states that Copilot cannot merge pull requests by itself and that repository rulesets can protect target branches. That page was not fetched. Confidence medium.

> [!gap] The post does not say that a person reviews the generated spec before the issue goes to the coding agent, and it names no approval gate for promotion to production. Both are stated gates in other models in the wiki.

## Roles

The post names developers, architects, testers, site reliability engineers, an on-call engineer and business analysts. It says these roles remain and that their work moves toward managing agents and fixing problems.

## Readiness conditions

The only stated precondition is the Spec Kit constitution, which records the organization's standards and stack preferences. In the demonstration it required test-driven development, a coverage floor and Azure-native services. The post gives no formal readiness list.

## Project type

The demonstration builds a new application from scratch and then adds one feature to it with a second spec. The post does not use the words greenfield or brownfield and has no maturity levels.

## Caveats the author gives

- The post will age quickly.
- An unattended coding agent may do worse than an agent in the editor that gets steady input.
- Autonomous operations fixes can hide problems or make the running system drift from its infrastructure code.
- Not covered: inner-loop development, enterprise patterns, custom agents.

## Where it is used

- [[Agentic SDLC Stages in Published Practice]] compares this model with the others in the wiki.
- [[spec-kit-research]] holds the wiki's notes on Spec Kit itself.

(Source: [[microsoft-ai-led-sdlc-azure-github]])
