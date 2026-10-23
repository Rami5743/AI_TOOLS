---
name: strategy-audit
description: >-
  Review the strategy of a DRAFT — a skeleton whose main theorems and definitions
  are in place but whose proofs are still missing: is the plan sound, which of the
  conditions in its definitions are redundant, and what is genuinely missing. Use
  when the user points at a draft and asks to go over the strategy, to say whether
  an approach can work, whether a hypothesis is needed, which conditions are
  superfluous, where a definition is circular or has no base case, or asks "do you
  know how to fill in the details" while telling you not to fill them in yet. Not
  for checking proofs that are already written — that is math-audit — and not for
  writing them, which is fill-proofs.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Auditing the strategy of a draft

The input is a **draft**, not a finished paper: main theorems, a web of definitions, and
proofs that are still `??`. The job is to say whether the plan can work, and to audit the
definitions — not to write the proofs. Resist writing them even when the next step is
obvious; the user will ask separately. If the proofs are already written and the question
is whether they are correct, this is the wrong skill: use `math-audit`.

## The three rules that matter most

**1. Decide whether something is a finding before you write it up.** If the write-up ends
in "but this is avoidable", or "but for the objects in question this does not arise", it
was not a finding. Cut it, or leave one line. A long section whose own conclusion is that
it was not needed buries the findings that are.

**2. Lead with the verdict.** If the verdict is "no problem", say so first and stop. Never
present machinery whose purpose dissolves by the end of the argument.

**3. Check a claimed defect against the paper's own conventions and definitions first.**
This is where almost every false alarm comes from. Before calling anything a defect, read
the conventions section and re-read the definition that the suspect clause belongs to.

## Scope

The draft is the `.tex` **up to `\end{document}`**. Material inside `\begin{comment}` and
anything after `\end{document}` is not part of it: do not rely on it, do not audit it, and
do not cite it as if the draft contained it. A draft often carries a lot of such
material — half-written sections parked after the end, earlier versions of a definition
commented out — and treating it as live is a common way to produce findings that are not
about the draft at all. Say in the report where the boundary falls, and list which of the
citations are inside it.

## What "redundant" means

Fix the criterion in writing, at the top of the report, because the user means something
precise by it:

> A condition is **redundant** if it holds for every object the definition is applied to,
> or for every such object that satisfies the *remaining* conditions the same definition
> imposes, together with the conditions imposed by the definitions it invokes.

Hypotheses the paper does not make do not count. "Good characteristic", "simply connected
derived group", "characteristic zero", a standard-hypotheses package — a condition that
follows from one of those is **not** redundant. Where a condition is a known theorem under
such a hypothesis, record that separately, as information about the literature, and never
as a proposal to adopt the hypothesis. Proposing to strengthen the paper's standing
assumptions is almost always the wrong answer.

Use four verdicts and no others: **redundant**, **not redundant** (with an object that
satisfies everything else and fails it, if you have one), **undetermined** (no derivation
and no counterexample — say so plainly), and **missing** (the opposite of redundant: used
but never stated).

## Sorting what you find

Three piles, kept visibly apart:

- **Findings** — defects in the definitions or in the architecture.
- **Proof obligations** — lemmas the argument will need that the paper simply has not
  reached yet. These are *not* defects. A one-line list at the end is the right amount of
  space for them. Do not dress them up as gaps.
- **Editorial** — empty abstract, wrong word, stale cross-reference. One list, no prose.

## Where hypotheses actually enter

Distinguish, every time:

- a hypothesis of the **condition** — then nothing is hidden, the condition simply says
  what it says;
- a hypothesis of **your proof** that the condition is redundant — then it is your
  problem, not the paper's, and it may well be removable.

When it is the second kind, try to remove it by choosing a better witness before reporting
it. The usual move is to replace a canonical but badly behaved object by a cruder one with
the same relevant invariants.

## Things worth checking in any recursive definition

- **Is the recursion well founded?** Find the base clauses — the ones that refer to no
  smaller object — and then check that *every* recursive clause really decreases the
  parameter the definition recurses on. A clause that passes to an isogenous, dual or
  otherwise equally large object does not.
- **Does each clause propagate the standing conditions?** A definition of the form "X holds
  if (property) and one of (A), (B), (C)" needs (property) to survive each of (A), (B),
  (C). Check them one at a time; usually some do and some do not.
- **Does the hereditary version supply what the theorems need?** A hypothesis like "all
  sub-objects of this kind are good" often already delivers a condition that looks
  missing. Check whether the object is a sub-object of itself under the paper's own
  definition — it usually is, via the trivial parameter — before declaring a gap.
- **Does a notion get applied to objects it was not defined for?** A definition stated for
  connected / reduced / irreducible objects, quietly applied to one that is not, is a real
  defect, and often the clause that looks like a restriction is only a well-definedness
  requirement.

## Judging the strategy itself

Beyond the clause-by-clause audit, say whether the plan can work. What distinguishes a
real endorsement from a polite one is a numerical or structural coincidence that a wrong
design would not produce: a constant in a hypothesis that turns out to be exactly the
constant a cited lemma needs, a borderline case of an inequality that falls exactly on the
one object where the conclusion is known to be sharp, a hypothesis whose only role is to
exclude exactly the degenerate case the method cannot see. Look for those, and if you find
one, say so — it is the most useful sentence in the report. If you cannot find one, say
that too.

Also state, in a few lines each, how you would fill in the main missing proofs — enough
that the user can tell whether you have understood the mechanism — without writing them.

## The report

A self-contained `strategy-audit.tex` and its compiled `strategy-audit.pdf`, in English,
committed to the draft's repository (its `AI_Reports/`, `notes/` or `reports/` directory
if one exists, otherwise the root) and handed to the user. Self-contained means it
compiles on its own: never `\input` the draft, never `\Cref` into its labels; refer to its
results by printed number plus `file:line`. Numbers in a draft move, so quote the
statement's name as well as its number.

Structure: scope; summary with the redundancy criterion; what changed in the draft, if you
edited it; the strategy; the condition-by-condition audit; a table with one row per
condition and its verdict; recommendations in order of importance; the separate list of
proof obligations.

Every item carries a tag at the head of its row or line: `C1`, `C2`, … for the
conditions, `R1`, … for the recommendations, `O1`, … for the proof
obligations. The tags are what the author quotes back, so they are stable: a
tag is assigned once, stays with its item, and is never reused. A later pass
over the same paper appends a new item with the next free number of its list
instead of renumbering the list, and an item that goes away leaves its number
behind rather than passing it on.

Keep a scratch directory for the LaTeX build and notes, so only the two finished files
land in the repository.

## Two side files

- `references/reductive-groups.md` — facts and precise citations that recur in audits of
  drafts on reductive groups over local fields. Read it when the draft is of that kind;
  it will save re-deriving the same half-dozen lemmas.
- Chat replies follow the `math-in-chat` and `mixed-language-chat` skills. In a Hebrew
  paragraph, no inline math at all — displays only, with a blank line on each side — and a
  passage that is mostly notation belongs in English.
