---
name: deslop
description: "Rehabilitate a low-quality, unmaintainable codebase in three phases: an autonomous evidence-gathering audit, a human-in-the-loop architecture alignment dialogue where the user makes every non-obvious decision, and massively parallel subagent execution of the agreed plan. Use when asked to deslop, clean up, rehabilitate, modernize, or restore maintainability to a whole codebase (not just a single diff or branch)."
---

# Deslop

Turn an unmaintainable codebase into a maintainable one without making architectural decisions on the user's behalf.

## Core thesis

Codebase rehabilitation fails in two ways:

1. The agent decides the architecture unilaterally. The user inherits a structure they never chose and cannot defend.
2. The user decides blind. They pick a target architecture without knowing what the code actually does today.

This skill splits the work by comparative advantage. The agent gathers evidence and executes. The human makes every architectural decision that lacks an obvious answer. The agent's job is to make those decisions easy: real evidence, concrete options, honest tradeoffs.

## Phases and gates

Run three phases in order. Each gate is hard. Do not skip or soften it.

| Phase | Mode | Gate to pass |
|-------|------|--------------|
| 1. Audit | Autonomous, parallel | `deslop/AUDIT.md` written, facts separated from judgments |
| 2. Align | Human-in-the-loop | User gives explicit approval of `deslop/PLAN.md` |
| 3. Execute | Parallel subagents, mechanical | All work items verified, final report delivered |

**Phase 1: Audit.** Map what exists. Fan out parallel read-only subagents across the audit dimensions. Record facts with evidence (`file:line`, numbers, git data). Hold all judgments. Flag every place where multiple reasonable target designs exist as a numbered decision point. Follow `references/audit.md`. Output: `deslop/AUDIT.md`.

**Phase 2: Align.** This phase is a dialogue, not a monologue. Brief the user on the audit. Resolve every decision point with them: present current state, 2 to 4 options, tradeoffs, and a recommendation. Probe their risk policy (behavior preservation, API stability, test bar, sacred code, scope). Confirm real understanding, not just fast clicking. End with a written plan the user explicitly approves. Follow `references/align.md`. Output: `deslop/PLAN.md` with an approval line.

**Phase 3: Execute.** Only after explicit approval. Build the safety net first. Partition work items into conflict-free tracks and fan out subagents. Execution is mechanical: all judgment already happened in Phase 2. Any question the plan does not answer stops that work item and escalates to the human. Follow `references/execute.md`.

## Rules that hold in every phase

- Facts and judgments never mix. A fact cites evidence. A judgment waits for the human.
- Never begin alignment without an audit artifact. Opinions without evidence waste the user's decisions.
- Never execute architectural changes without an approved plan. Mechanical prep (running the test suite, measuring baselines) is allowed earlier.
- During execution, never improvise architecture. Escalate instead. A stalled work item is cheap; a wrong unilateral decision is not.
- Keep `deslop/AUDIT.md` and `deslop/PLAN.md` current. They are the source of truth across sessions.

## Resuming

Check for existing artifacts before starting:

- `deslop/PLAN.md` exists with an approval line: resume Phase 3 from the first unchecked work item.
- `deslop/PLAN.md` exists without approval, or `deslop/AUDIT.md` exists alone: resume Phase 2.
- Neither exists: start Phase 1.

If the codebase changed materially since the artifact was written (check `git log` since its timestamp), tell the user and offer a re-audit of the changed areas.

## Resources

- `references/audit.md`: audit dimensions, evidence standards, decision-point format, AUDIT.md template.
- `references/align.md`: briefing format, decision protocol, risk-policy probes, alignment verification, PLAN.md template.
- `references/execute.md`: safety net, work partitioning, subagent contract, escalation protocol, verification.
