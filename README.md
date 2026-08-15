# deslop

An [Agent Skill](https://agentskills.io) for rehabilitating low-quality, unmaintainable codebases.

Most "deslop" skills clean AI slop out of a single diff. This one takes on the whole codebase, and it is built around one thesis: **the human must make every architectural decision that lacks an obvious answer, and the agent must earn those decisions with evidence.**

## How it works

Three phases, with hard gates between them:

1. **Audit** (autonomous). Parallel read-only subagents map the real architecture: dependency structure, hotspots (churn x complexity), duplication, dead code, test reality, dependency rot, conventions, build health. Facts are cited. Judgments are withheld and flagged as numbered decision points. Output: `deslop/AUDIT.md`.
2. **Align** (human-in-the-loop). The agent briefs you, probes your risk policy (behavior preservation, frozen interfaces, sacred code, test bar, scope), then walks you through each decision point with evidence, options, tradeoffs, and one recommendation. It verifies you understand the consequences, not just that you clicked through. Output: `deslop/PLAN.md`, which you explicitly approve.
3. **Execute** (massively parallel). Subagents implement the approved work items in conflict-free waves, one commit per item, verifying after each. Any decision the plan does not answer stops the item and escalates back to you. No improvised architecture. Output: `deslop/REPORT.md` with before/after metrics.

The `deslop/` artifacts in your repo are the source of truth, so a rehabilitation can span many sessions and resume cleanly.

## Install

```bash
npx skills add elimelt/skill-deslop --skill deslop
```

## Use

Point your agent at a repo and ask:

> Deslop this codebase.

or

> This codebase is unmaintainable. Audit it and help me fix it.

## Validate

```bash
./scripts/validate.sh
```
