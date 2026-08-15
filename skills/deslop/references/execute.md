# Phase 3: Execute

Goal: implement the approved plan with massively parallel subagents, mechanically. All architectural judgment happened in Phase 2. Execution trades judgment for throughput and verification.

Precondition: `deslop/PLAN.md` has a checked approval line. If not, stop and return to Phase 2.

## Step 1: Safety net

Before the first refactoring commit:

1. Get the build and existing test suite green, or record exactly which tests fail at baseline so regressions are distinguishable from pre-existing failures.
2. Add characterization tests around hotspots the plan touches that currently lack coverage. Capture what the code does today, not what it should do; the risk policy governs which known-wrong behaviors to pin versus fix.
3. Commit the safety net separately. It must land before any wave.

## Step 2: Partition and fan out

- Work items are grouped in waves in the plan. Within a wave, items own disjoint file sets, so they can run fully parallel. Waves run in dependency order.
- Run each item as a subagent. Use worktree isolation when items mutate files concurrently. Keep one item per subagent; do not merge items to save overhead, it destroys attribution when verification fails.
- Each subagent's prompt contains, verbatim from the plan: the item's instructions, files owned, done criteria, verify command, the Invariants section, and the Risk Policy section. Plus the escalation rule below. Subagents do not get the whole conversation and must not need it; if an item is not executable this way, it was under-specified, which is a Phase 2 defect to fix with the user.
- One commit per work item, message referencing the item id.

## Escalation rule (include in every subagent prompt)

> If completing this item requires any decision not answered by the instructions, invariants, or risk policy, STOP. Do not guess, do not pick the conservative option, do not do a partial version. Report: what you completed, the exact decision you hit, and 2 to 3 options with tradeoffs. Leave the working tree clean for this item.

The orchestrator collects escalations into a decision queue. Take the queue to the user in batches, Phase 2 style: evidence, options, tradeoffs, recommendation. Record new decisions in the plan's decision log, respecify the item, and rerun it. A stalled item is cheap; an improvised architecture decision is the one failure this skill exists to prevent.

## Step 3: Verify

- **Per item:** run the item's verify command plus the test suite before accepting its result. On failure, the same subagent (or a fresh one with the failure attached) gets one repair attempt; after that, escalate to the orchestrator rather than looping.
- **Per wave:** after merging a wave, run the full suite and build from clean. Compare against baseline. Fix or revert before starting the next wave; never let two waves of breakage compound.
- **Invariant spot-checks:** each wave, verify the plan's invariants explicitly (contracts unchanged, sacred code untouched: `git diff --stat` against the sacred globs should be empty).

## Step 4: Track and report

- Check off work items in `deslop/PLAN.md` as they verify. The plan file is the resumable state; a new session continues from the first unchecked item.
- When all waves complete, write `deslop/REPORT.md`: baseline versus final metrics (from the audit's baseline section), the decision log summary, escalations that occurred and how they were resolved, and a short list of known remaining debt with the user's explicit deferrals.
- Deliver the report to the user in conversation, led by the before/after numbers. Offer, do not start, a follow-up round on the deferred items.
