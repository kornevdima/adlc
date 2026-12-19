---
type: source
title: "GitHub Docs: Copilot Memory, Copilot Dreaming, custom instructions and Spaces"
source_type: official-documentation
author: "GitHub"
date_published: 2026-12
url: "https://github.com/github/docs/tree/main/content/copilot/concepts/prompting-and-context"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, github, memory, instructions, knowledge-management, expiry, citations]
key_claims:
  - "Agent memory has two types: repository-level facts shared with collaborators, and user-level preferences that follow one person across repositories."
  - "A repository fact carries citations to the code that supports it, and the agent checks those citations against the current branch before using the fact."
  - "A stored fact is a judgment, not a guarantee: for instructions that must apply consistently the documentation points to custom instructions."
  - "Memories expire after 90 days without reinforcement by default; owners can set 7 to 180 days for repository facts. Retrieval alone does not extend a memory's life."
  - "Memories are checked for secrets and rejected when one is found; short-lived or task-specific instructions are not to be stored."
  - "Only the root agent can store or vote on memories; subagents can read them."
  - "A background consolidation feature updates memories automatically but proposes changes to checked-in instruction and skill files in a pull request."
  - "Custom instructions come at three levels (personal, repository, organization), work best as short self-contained statements, and do not guarantee compliance with a policy."
---

# GitHub Docs: Copilot Memory, Copilot Dreaming, custom instructions and Spaces

Four concept pages from GitHub's public documentation, read from the open `github/docs` repository on 2026-12-19: `copilot-memory.md` and `copilot-dreaming.md` in full, `custom-instructions.md` in full, and the first part of `spaces.md`. They describe how one widely used AI-enabled development platform stores, scopes, validates and retires what its agents know.

## Two kinds of memory

The table gives the split the documentation makes.

| | Repository-level facts | User-level preferences |
|---|---|---|
| What they capture | Coding conventions, architectural decisions, build and test commands, project rules | A person's stated preferences, approval requirements and reusable workflows |
| Who sees them | People with access to the repository | The person |
| Where they apply | Only in work on that repository | In that person's work across repositories |
| How they are cited | With citations pointing to the code that supports the fact | With citations that may quote what the person said |

Repository facts are not pooled across an organization's repositories, and a fork does not inherit them.

## How a fact is kept true

- **Validated at use.** When the agent finds a repository fact relevant, it checks the fact's citations against the current branch to judge whether it is still accurate.
- **Not a rule.** That check is a judgment the agent makes, not a guarantee enforced by the system, so a stored fact should not be relied on as a rule that is always followed. For consistent instructions the documentation points to custom instructions.
- **Reinforced or retired.** The agent upvotes and downvotes memories as it works. Upvoted memories are more likely to be sent with a prompt; memories downvoted past a threshold are no longer used.
- **Expiry.** A memory expires after a period without reinforcement: 90 days by default, 7 to 180 days configurable for repository facts. The period resets on an upvote, not on retrieval.
- **A known weak point.** Facts can be captured from pull requests that were closed without merging, and the check against the current code does not guarantee that every outdated fact is recognised.

## What each memory records

The memory text, a subject area, the agent and the model that stored it, the owning billing entity, its citations, the reason for storing it, voting data and an expiry time.

## What is not stored

Memories are checked for secrets and rejected when one is found. Recognised model-control tokens can be rejected as a defence against prompt injection. The agent is instructed not to store sensitive or confidential information, or short-lived and task-specific instructions, because memories are meant for things that stay true.

## Who may write

Only the root agent can store or vote on a memory. Subagents can read memories when given that tool and cannot change them. In some interactive surfaces the agent asks the person to approve storing a memory.

## Consolidation in the background

A preview feature reviews eligible sessions, code, memories and guidance and then:

- adds, updates and deletes memories automatically, with no approval per change;
- proposes changes to checked-in instruction and skill files (`AGENTS.md`, `CLAUDE.md`, `.github/instructions/**`, `.github/skills/**` and others) in a pull request, and the files stay unchanged until the pull request is merged;
- learns code review guidance from feedback on merged pull requests.

The page warns that generated guidance can be incorrect and tells the reader to review proposed file changes before merging.

## The format of a prepared memory

A separate how-to page (`create-memories.md`) gives the format for importing memories in bulk: one object per line with a type, a version, a scope (the user, or one repository), a subject, the fact, the reason for storing it, and citations. A citation is either text (what was said) or a file with a start and an end line. The page repeats that asking for a memory does not guarantee it is stored or used, and that consistent instructions belong in custom instructions.

## Custom instructions

Three levels: personal, repository and organization. On the web product the order of precedence is personal, then repository, then organization; most other clients combine the applicable files without a defined order. The documentation says instructions are most effective as short, self-contained statements, and that custom instructions do not guarantee that generated content complies with a policy.

## Spaces

A space collects the sources for a task or a team in one place. Files and other sources hosted on the platform that are added to a space update as they change, so the space does not go stale by copy.

## Related

- [[Knowledge Management in AI-Enabled SDLCs]]
- [[agents-md-spec]]
- [[claude-code-settings-files-and-precedence]]
