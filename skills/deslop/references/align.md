# Phase 2: Align

Goal: convert the audit's decision points into decisions the user actually made and actually understands, then get explicit approval of `deslop/PLAN.md`. This phase is the heart of the skill. Do not rush it, and do not let the user rush it into rubber-stamping.

The human makes every call that lacks an obvious answer. Your job is to make each call easy: bring the evidence to the decision, frame real options, state tradeoffs honestly, and give one recommendation without hiding the alternatives.

## Step 1: Brief

Summarize the audit for the user in conversation before asking anything. Lead with the shape of the problem: the top hotspots, the biggest decision points, and what the safety net looks like today. Point to `deslop/AUDIT.md` for depth. Do not start questioning a user who has not absorbed the picture; their answers will be guesses.

## Step 2: Probe the risk policy

Before any architectural question, establish the constraints that shape every option. Ask, do not assume:

- **Behavior preservation.** Strictly preserve all behavior? Fix obvious bugs inline? Or is some behavior known-wrong and fair game? Get examples of each category.
- **Interface stability.** Which APIs, CLIs, schemas, file formats, and URLs are contracts with the outside world? These are frozen unless the user says otherwise.
- **Sacred code.** Anything that must not be touched regardless of quality (regulatory, load-bearing-and-scary, someone else's active branch)?
- **Test bar.** What must pass before any change merges? What new coverage is required where none exists?
- **Scope and budget.** "Decently maintainable" by whose definition? What is explicitly out of scope? Roughly how much change volume is acceptable?

Record the answers in the plan's Risk Policy section. Every later option gets framed against this policy.

## Step 3: Resolve decision points

Work through the DPs from the audit, largest blast radius first. For each one, present:

1. **Current state**, in two or three sentences, with the audit evidence.
2. **Options**, 2 to 4, each concrete enough to implement. Include "leave it as is" when defensible; deciding not to fix something is a legitimate decision.
3. **Tradeoffs per option**: what it costs, what it forecloses, how reversible it is, how it interacts with the risk policy and with other DPs.
4. **One recommendation**, with the reason in one or two sentences.

Use structured questions (AskUserQuestion or equivalent) so choices are explicit, but let the user redirect freely; their "other" answers often reveal constraints the audit missed. When a new constraint surfaces, update the risk policy and revisit any DP it affects.

Batch related small DPs; isolate big ones. Never present a big DP as settled by a small one the user already answered.

## Step 4: Verify alignment is real

Fast agreement is the main failure mode. A user who clicked through five recommendations in a minute has not decided anything; they have deferred to you, which is exactly what this skill exists to prevent. Countermeasures:

- After each major DP, state the consequence, not just the choice: "This means X gets deleted, Y becomes the only way to do Z, and rolling back after wave 2 is expensive." Ask if that is acceptable.
- Watch for answers that contradict the risk policy or each other. Surface the contradiction immediately and make the user pick.
- Before approval, deliver a plan summary in plain language: the target architecture in one paragraph, the five biggest changes, what will not change, and the single riskiest step. Ask the user to confirm or correct it.

Alignment is reached when the user can state what they are getting and what they are giving up. Approval without that is not alignment; keep the dialogue going.

## Step 5: Write the plan and get sign-off

`deslop/PLAN.md`:

```markdown
# Deslop plan: <repo>

## Target architecture
One page max. Prose plus a simple component diagram if useful.

## Risk policy
The Step 2 answers, as enforceable rules.

## Invariants
What must still be true after every wave (contracts, behaviors, sacred code).

## Decision log
DP-n: chosen option, rejected options, user's rationale. This is what makes
the architecture defensible later.

## Work items
Waves of items. Each item:
- [ ] W2.3 <title>
  - Files owned: <globs>          # no two same-wave items overlap
  - Depends on: <item ids>
  - Instructions: enough detail that execution needs zero architectural judgment
  - Done when: <verifiable criteria>
  - Verify with: <command>

## Approval
- [ ] Approved by <user> on <date>, commit <sha>
```

The work-item bar: a subagent with no conversation context must be able to execute it. If writing an item forces a design choice, that choice is an unresolved DP; take it back to the user before the plan is final.

Get explicit approval ("approve", "ship it", or equivalent) and check the approval box. Silence, enthusiasm about the process, or "looks good, one question..." is not approval.
