---
name: fill-proofs
description: >-
  Go through a mathematics paper and write the proofs that are missing — the
  ones left as `??`, `???`, "Scetch", an empty `\begin{proof}`, or an empty
  section. Use it whenever the user points at a .tex paper or a repository and
  asks to fill in the missing proofs, to write the proofs of the lemmas, to
  complete a section, to "finish the skeleton", or to prove statements that are
  already formulated. The skill fixes the working style: keep going without
  stopping for approval, commit and push after each proof, skip a statement it
  cannot prove, repair a statement that needs a light reformulation, ask
  questions in passing rather than as a gate, and stop only if the structure of
  the paper collapses. It also fixes the writing style: short, dry,
  no intuition, no repetition, no undefined phrases. Before proving anything it
  searches the literature (find-citation skill) and prefers a citation to a
  proof. Not for checking proofs
  that already exist — that is the math-audit skill — and not for layout, which
  is tex-displays. Caps a proof at one page and hands the internal structure to
  proof-by-cases or, as a last resort, proof-by-steps.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Filling in the missing proofs of a paper

## How to work

**Do not stop for approval.** The instruction to fill the proofs is the
approval. Work through the paper to the end.

**If you have a question, ask it and keep going.** Put the question in the
answer, in a report file, or as a `\RamiQ`-style comment next to the place it
concerns if the project has such a macro — then carry on with the most
reasonable reading. A question is never a reason to stop.

**Commit and push after every proof.** Not at the end of a section and not at
the end of the pass: one statement proved, one commit, one push. A run of
one-line lemmas proved together may share a commit. Each commit message says
which statement was proved.

**A statement you cannot prove is skipped, not laboured over.** Leave its gap
exactly as it was, record it in the list of what was not done, and move to the
next one. Do not substitute a weaker statement, do not write a proof with a hole
in it, and do not stop the pass.

**Compile before every commit.** A proof that does not compile is not a proof.
Check that there are no new undefined references and no new undefined
citations, not only that LaTeX exited.

## Search the literature before proving

**Before proving a statement, search for it and for statements close to it in
the literature, and always prefer a citation to a proof.** Follow the
find-citation skill. The order of preference:

1. the statement is published — cite it, with its exact number, and verify its
   hypotheses at the point of use;
2. a close statement is published — cite it and give the deduction;
3. nothing usable is found — write the proof, and list in the report what was
   searched.

This applies equally to a new lemma you introduce: search for it before proving
it. If the source is behind a paywall, put it on the list of papers for the user
to download (find-citation, Step 4), leave a marked placeholder, and keep going.

## What you may change, and what stops you

**A statement that needs a light reformulation is yours to repair.** A missing
hypothesis, an index shifted, a constant renamed, a quantifier reordered — make
the change, provided it either does not affect anything else or affects it in a
way you can repair in the same pass. Say what you changed.

**A new lemma is yours to introduce.** If the proof needs an intermediate
statement that the paper does not contain, formulate it, place it before its
first use, and prove it. This is expected, not a last resort.

**Stop only if the structure collapses.** One statement you cannot prove is not
that — skip it. Stop when a main theorem does not follow from the statements as
arranged, when two statements are incompatible, or when the repair would
restructure the paper, and report.
Do not patch around a structural problem, and do not quietly weaken a main
theorem to make a proof go through.

The line between the two is whether the fix is local. Anything you can fix in
the statement you are proving, plus its immediate uses, is local. Anything that
propagates to a main theorem's statement is not.

## How the proofs must read

**Short, precise, dry.** State each intermediate claim exactly. A trivial step
may be used without proof provided it is *stated* precisely — the economy is in
the justification, never in the statement.

**No intuition, no motivation, no orientation.** Do not write "the point is
that", "morally", "one can think of this as", "we now come to the heart of the
matter". If the paper has `idea of the proof` environments, leave them alone:
they are the author's, and you do not write them.

**Never say the same thing twice.** Restating a step in other words does not
help the reader; it makes them look for a difference that is not there.

**No undefined expressions.** Every symbol you use is defined in the paper or
by you. Do not invent a name for a number because it plays a role — a number is
a number. If a genuinely new object appears, define it in a `notation` or
`definition` environment.

**Justify at the level of the paper, not below it.** Do not justify trivialities
inside a proof; do state them. Match the granularity of the surrounding paper —
if the user names a reference section, read it and copy its granularity rather
than guessing.

**Equality means equality.** No "equal up to a constant" unless the constant is
written. If a coarser relation is needed, it is defined first.

**Rigorous in the statements, economical in the justifications.** Formulate
every statement exactly. Do not prove what is trivial or standard — state it and
move on. The economy is never in the formulation.

**Quantify every new variable, and never out of order.** A variable introduced
inside a proof is quantified where it appears; a variable already quantified in
the statement is used bare. Under *there exists $c$ such that for every $x$ ...*
nothing may be said about all $x$ before $c$ has been fixed.

## How long a proof may be

**One page is the ceiling and half a page is the target.** A proof that runs
longer is carrying a statement that wants to be separate: find it, formulate it
so that it stands on its own, and put it before the proof as a lemma, **outside
the `proof` environment**, with its own proof. Repeat until each piece fits.

When the proof still needs internal structure after that, it has one of two
shapes, in this order of preference:

1. **cases**, when most of the auxiliary statements are special cases of the
   statement being proved — the `proof-by-cases` skill;
2. **steps**, as a last resort — the `proof-by-steps` skill.

Load the corresponding skill before writing the split; both fix a format that
has to be followed exactly.

## The reference papers

The style and the level of detail are those of the owner's own papers. When
anything is in doubt — how much is justified, how a case split is laid out, when
a statement is extracted as a lemma, how dry the prose is — open one of these
and imitate it:

| arXiv | |
|---|---|
| 2602.16389 | On Harish-Chandra's integrability theorem in positive characteristic |
| 2606.14279 | A proof of Harish-Chandra's integrability theorem for cuspidal representations of $\mathrm{GL}_n(\mathbb F_\ell((t)))$ |
| 2205.14695 | Irreducibility of wave-front sets for depth zero cuspidal representations |
| 2304.02287 | Quotients of Nash manifolds by equivalence relations |
| 2202.12217 | Bounds on multiplicities of symmetric pairs of finite groups |

The sources are on arXiv (`https://arxiv.org/e-print/<id>`), which is the useful
form: read the `.tex`, not the PDF. Ignore in them anything editorial rather
than mathematical — the colouring macros that track who wrote what, the
`\begin{comment}` blocks, the commented-out alternatives.

## Local conventions win

Before writing anything, read the project's `CLAUDE.md` and imitate the paper
itself: how it cites (`\Cref`, `\eqref`, `\overset` with a short name above a
relation), how it names constants, whether it marks notation for an index,
whether proofs end with a displayed chain or a sentence. The house style of the
paper outranks every preference in this file.

When the user names a reference for the level of detail — "use sections 3 to 5
of *that* paper" — open it and read those sections before writing. Ignore, in
such a reference, anything that is editorial rather than mathematical: colouring
macros that track who wrote what, `idea of the proof` environments, commented-out
alternatives.

## Order of work

1. Inventory every gap: `??`, `???`, empty `proof` environments, empty sections,
   "sketch". List them and settle the order — a statement used by another is
   proved first.
2. For each gap, search the literature (find-citation). Collect the papers that
   are not openly available into one list for the user, and give it early, so
   that the PDFs arrive while you work on the rest.
3. Prove the statements that stand alone, in file order.
4. Prove the statements that depend on them.
5. Prove the main theorems last, since they are what the rest was for.
6. At the end, re-read the whole file: every reference resolves, no gap is left
   unlisted, nothing is proved twice, nothing is proved that could be cited, every
   citation placeholder is either resolved or listed, and the report of questions and of changes
   you made is complete.
