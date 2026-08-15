# Phase 1: Audit

Goal: produce `deslop/AUDIT.md`, a briefing good enough that the user can make architectural decisions from it alone. The audit is autonomous. It is also strictly descriptive: it says what is, not what should be.

## The fact / judgment discipline

Every statement in the audit is one of two things:

- **Fact**: verifiable, cited. "`OrderService` imports 41 modules across 5 layers (`src/orders/service.py:1-60`)." "`utils.py` changed in 214 of the last 300 commits."
- **Decision point**: a fork where reasonable engineers would disagree. Do not resolve it. Number it, state the fork, and list the evidence that bears on it.

If you catch yourself writing "should", "messy", "bad", or "obviously", stop. Either convert it to a measured fact or move it into a decision point.

Exception: defects with one correct answer (a typo-broken comparison, an unused import) are not decision points. Collect them in a "mechanical fixes" list. The user approves the list as a whole in Phase 2, not item by item.

## Audit dimensions

Fan out parallel read-only subagents (Explore type), one per dimension. Scale to repo size; merge small dimensions for small repos.

1. **Structure and dependencies.** Entry points, module boundaries, the real dependency graph, layering violations, cycles. What are the actual seams, regardless of what the directory names claim?
2. **Hotspots.** Churn times complexity. Get churn from git: `git log --format= --name-only | sort | uniq -c | sort -rn | head -30`. Cross with file size and function length. The top of this list is where maintainability is won or lost.
3. **Duplication.** Copy-paste clusters, parallel implementations of the same concept, near-identical files. Name the concept each cluster is failing to share.
4. **Dead and unreachable code.** Unreferenced modules, feature-flagged-off paths, commented-out blocks, exports with no importers. Verify with searches before listing; a wrong dead-code claim destroys audit credibility.
5. **Test reality.** Not just coverage numbers. Which tests exist, which pass today, which assert real behavior versus mirror the implementation, which critical paths have none. Run the suite and record the actual result.
6. **Dependency and toolchain rot.** Outdated or abandoned dependencies, version pins that block upgrades, build warnings, deprecated API usage.
7. **Conventions and consistency.** The competing styles present (error handling, naming, config access, logging) and roughly what fraction of the code follows each. This tells the user which convention is cheapest to standardize on.
8. **Build, CI, and developer experience.** Can a newcomer build and test in one command? What is broken, slow, or undocumented in the loop?

Also collect baseline metrics for the final before/after report: line count, file count, test count and pass rate, build time, top-10 hotspot list.

## Decision point format

```markdown
### DP-3: What should own persistence for orders?

**Current state:** SQL is issued from 3 layers: handlers (11 sites), OrderService
(23 sites), and cron scripts (6 sites). Evidence: <file:line list>.
**Why it matters:** 4 of the last 10 bugfix commits touched duplicated queries
(<commit shas>).
**Evidence that bears on the choice:** the 3 call patterns actually in use;
the ORM already in the dependency tree but used in only one module.
```

No recommendation here. Options and recommendations come in Phase 2, where they can react to the user's risk policy.

## AUDIT.md template

```markdown
# Deslop audit: <repo>
Date, commit audited, how to regenerate.

## How to read this
One paragraph. Facts are cited. Decision points are yours to make in Phase 2.

## Codebase in five sentences
What it does, how big, main components, what runs where.

## Findings by dimension
One section per dimension above. Facts with evidence. Tables over prose.

## Decision points
DP-1 ... DP-n, ordered by how much of the codebase each affects.

## Mechanical fixes
The one-correct-answer list.

## Baseline metrics
The numbers for the final before/after comparison.
```

Keep the whole audit readable in about ten minutes. Detail beyond that goes in collapsible sections or appendix files under `deslop/`.
