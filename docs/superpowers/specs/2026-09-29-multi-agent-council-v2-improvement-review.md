# Multi-Agent Council v2 Improvement Review

**Date:** 2026-09-29  
**Status:** Draft for further review  
**Scope:** Installation verification and prioritized improvements for the current `multi-agent-council` v2 skill.  
**Related document:** `docs/superpowers/specs/2026-03-19-multi-agent-council-redesign.md`

---

## Current installation status

The skill is enabled and available in the active Hermes profile.

- Hermes registers it as an enabled local skill.
- `skill_view` loads it successfully with readiness status `available`.
- Its canonical source in this environment is:
  `/Users/tomasdussaillant/repos/skills/skills/multi-agent-council/SKILL.md`
- Hermes discovers it outside the repository working directory as well.
- It is referenced from the repository source rather than copied to the top-level path `~/.hermes/skills/multi-agent-council`.

The skill does not need to be installed again for the current Hermes profile.

### Verification performed

The repository was clean before this document was added. All included static checks passed:

- 12 Python package-validator tests
- `tests/prompt-assertions.sh`
- `tests/value-function-check.sh`

These checks verify package structure and protocol contracts. They do not demonstrate that councils improve decision quality.

### Naming caveat

`hermes skills inspect multi-agent-council` resolves the short name to an unrelated community package on Skills Hub. The locally enabled version remains available in the current profile, but short-name installation or inspection is ambiguous.

Before publishing or distributing this implementation, either:

1. Rename it to a distinctive name such as `evidence-led-council`, or
2. Publish it under an explicit canonical identifier and document installation using the full identifier or direct URL.

Add `author`, `license`, and canonical `homepage` or repository metadata as part of that work.

---

## Overall assessment

The conceptual foundation is strong:

- Evidence is separated from inference, simulation, and unresolved hypotheses.
- Repeated model agreement is not treated as independent corroboration.
- Roles optimize distinct objectives instead of manufacturing disagreement.
- The Hermes native delegation model correctly uses fresh workers with explicit state for later rounds.
- Human checkpoints, waived checkpoints, dissent, missing agents, and unauthorized downstream actions are handled explicitly.
- The Judge is framed as an independent comparison rather than certification or a source of truth.
- Least-privilege access, honest telemetry, and external-state verification are incorporated throughout.

The main weakness is not missing sophistication. The package has become procedurally heavy without executed evidence that the additional machinery produces better decisions than a simpler single-agent baseline.

Current package size:

- Main `SKILL.md`: 1,495 words
- Reference documents: 36 files and 16,361 words

Do not add more roles, patterns, rounds, or modifier agents until outcome evaluations identify a concrete deficiency that requires them.

---

## Prioritized improvements

## 1. Turn behavioral fixtures into executable outcome evaluations

This is the highest-priority gap.

The skill correctly states that its current checks are structural and that the behavioral cases remain unexecuted:

- `skills/multi-agent-council/scripts/behavioral-cases.json:4`
- `skills/multi-agent-council/references/evaluation.md:13-29`

Most existing behavioral cases test protocol compliance—missing agents, marker echoes, quota failures, simulation boundaries—not whether a council reaches a more useful or better-supported decision.

### Proposed evaluation harness

Run the same task through:

1. Direct single-agent analysis
2. Quick council
3. Standard council
4. Selected ablations, such as:
   - no Round 2,
   - no Judge,
   - fewer seats,
   - shared research versus role-specific research.

For every run, preserve:

- Exact prompts and skill version
- Source packet and evidence boundaries
- Raw outputs
- Tool traces where available
- Latency
- Observable resource usage
- Missing or failed contributions

Evaluate each result on:

- Factual and source support
- Coverage of critical risks
- Calibration and uncertainty handling
- Decision usefulness
- Dissent fidelity
- Quality and discriminating power of the next proposed test
- Incremental value over the baseline

Use several substantive cases, not only protocol fixtures. Include architecture, business strategy, method design, and conflicting-source reconciliation. Prefer blind pairwise review where practical.

The runner should produce an immutable result artifact. Do not mark a fixture as executed merely by editing its status.

### Acceptance criterion

The council should be retained only where it materially improves decision quality, source support, risk coverage, or calibration relative to a comparable simpler baseline. More words, agents, disagreement, or consensus are not success metrics.

---

## 2. Make `SKILL.md` a router rather than a second manual

`skills/multi-agent-council/SKILL.md:59-87` repeats substantial mechanics already owned by:

- `references/execution-backends.md`
- `references/orchestration-guide.md`
- `references/proposal-document.md`

Reduce the main skill to:

- Activation and value gate
- Design mode versus execution mode
- Run configuration and acceptance
- Reference-loading decision tree
- Core safety and evidence invariants
- Final verification checklist

Move detailed backend lifecycle, packet construction, dispatch accounting, cross-examination, and synthesis mechanics to their owning references only.

### Intended effect

- Lower context cost on activation
- Less instruction duplication
- Fewer opportunities for contracts to drift
- Faster comprehension by the lead agent
- Easier backend-specific maintenance

---

## 3. Add structured output contracts for Hermes-native seats

Hermes supports `delegate_task(..., output_schema=...)`, but the current backend reference treats the schema as optional:

- `skills/multi-agent-council/references/execution-backends.md:18`

Define explicit schemas for:

- Round 1 position paper
- Round 2 response
- Judge output
- Run accounting

Suggested fields include:

- `status`
- `recommendation`
- `accepted_tradeoffs`
- `claims[]`
- `source_id`
- `source_type`
- `locator`
- `support_limits`
- `counterevidence`
- `confidence_rationale`
- `discriminating_test`
- `observable_usage`
- `blockers`

The lead should validate required fields and use Hermes's bounded correction retry for malformed responses. Preserve the original returned paper and render a readable Markdown version for synthesis.

For Claude interactive, Claude Code native, and manual export backends, retain an equivalent explicit Markdown contract when native schema enforcement is unavailable.

---

## 4. Resolve internal contract inconsistencies

### Round 2 response scope

The Council pattern asks each role to identify the strongest point from every other agent:

- `skills/multi-agent-council/references/patterns/council.md:48-53`

The shared deliberator prompt asks for one strongest counterargument:

- `skills/multi-agent-council/references/deliberator-prompt.md:86-96`

For a four-seat run, responding to every peer can conflict with the 300-word output cap. Standardize on:

> Address the single most decision-relevant counterclaim overall, plus any additional factual contradiction that would materially change the recommendation.

### Quick councils and dissent

The proposal template defines dissent as positions that survived Round 2:

- `skills/multi-agent-council/references/proposal-document.md:47-50`

Quick councils have one round. Replace this with “positions preserved from the final completed round.”

### Modifier expansion after convergence

The Council pattern suggests adding a Pre-mortem or Minority Report after convergence:

- `skills/multi-agent-council/references/patterns/council.md:82-85`

The main skill requires all modifier work to be accepted before dispatch:

- `skills/multi-agent-council/SKILL.md:51-53`

Clarify that the lead may propose the expansion but must receive acceptance before running it.

### Criteria weights

The proposal template expects decision weights:

- `skills/multi-agent-council/references/proposal-document.md:15-18`

The framing step does not require the decision owner to supply them. State that weights may be used only when supplied or approved by the decision owner. Otherwise preserve an unweighted priority order and label unknown preference tradeoffs.

### Value-gate consistency

The Council pattern describes itself broadly enough to weaken the main skill's stricter value gate:

- `skills/multi-agent-council/references/patterns/council.md:10-15`
- `skills/multi-agent-council/SKILL.md:31-37`

State explicitly that the Council pattern is selected only after the main value gate passes.

### Implementation language

The Council pattern currently asks for concrete implementation next steps. Ensure those are recommendations or handoff scope, not implied authorization to edit code, publish content, update CRM, create tickets, deploy, or communicate externally.

---

## 5. Make Quick councils genuinely quick

Quick currently reduces seats and rounds:

- `skills/multi-agent-council/SKILL.md:43-47`

It still routes into the full proposal document, which contains many sections and accounting requirements.

Create two output profiles:

### Quick decision memo

- Recommendation or experiment
- Key evidence
- Tradeoffs accepted
- Material dissent
- Uncertainty and missing evidence
- Cheapest next test
- Known run gaps

### Standard/Deep proposal

Use the complete proposal document, including detailed evidence, run accounting, publication routing, review triggers, and shutdown anomalies.

The Quick tier may use a minimal ledger while still preserving raw papers, expected-versus-received accounting, and material evidence locators.

---

## 6. Replace the vague “investigation” budget

The tier table uses “substantive source/tool investigations”:

- `skills/multi-agent-council/SKILL.md:43-49`

One investigation can involve an arbitrary number of retrieval or tool calls. The skill also requires timeboxes and output caps without providing defaults:

- `skills/multi-agent-council/SKILL.md:51`

Each tier should declare:

- Seats and rounds
- Maximum research questions per seat
- Retrieval or source allowance
- Output cap
- Corrective retries
- Lead verification allowance
- Soft runtime
- Expected total passes, including modifiers

Define how an investigation is counted, or replace it with units that can be observed consistently. The accepted configuration should expose the full workload rather than only deliberator work.

---

## 7. Improve role composition through assigned questions, not more personas

The current role catalog is already extensive. Keep roles as optional lenses, but require every seat configuration to declare:

- The unique decision-relevant question it owns
- The evidence type it should prioritize
- The failure mode it is intended to catch
- The tension it introduces relative to the other seats

Reject configurations where two roles investigate effectively the same question. Functional assignments such as “market evidence,” “execution capacity,” and “assumption falsification” are often clearer than theatrical identities.

---

## Proposed v2.1 scope

Keep v2.1 focused on operational reliability rather than adding capabilities:

1. Fix the identified contract inconsistencies.
2. Add compact and full output profiles.
3. Add Hermes-native output schemas.
4. Slim the main `SKILL.md` and remove duplicated mechanics.
5. Add an executable baseline-versus-council evaluation harness.
6. Resolve package provenance and short-name ambiguity.

### Explicit non-goals for v2.1

- No new roles
- No new patterns
- No extra default rounds
- No automatic modifiers
- No automatic downstream implementation
- No claim that the council improves decisions until outcome evaluations support it

---

## Review questions

Before implementation, decide:

1. Should the public skill retain the name `multi-agent-council`, or move to a unique name?
2. What concrete task set should serve as the initial outcome benchmark?
3. Should Quick councils use structured JSON internally and render Markdown, or remain Markdown-only?
4. What is the smallest observable research-budget unit that works across Hermes, Claude interactive, Claude Code native, and exported prompts?
5. Which parts of the current full proposal are mandatory for Standard runs versus destination-specific additions?
6. What measured improvement threshold justifies Round 2, the Judge, or additional seats?

The next design pass should answer these questions before changing the protocol.