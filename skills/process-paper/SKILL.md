---
name: process-paper
description: >-
  Run the full finishing pass over a mathematical paper, stage by stage: the
  correctness audit, the notation audit, the spelling pass, the notation index
  and its links, the display formulas, the `??` reference placeholders together
  with the freshness of the bibliography, and the
  "Structure of the paper" subsection. Use when the user points at a paper or a repository and
  asks to process it, to run everything on it, to go over it end to end, to do
  the usual pass, or to get it ready for submission. The user also calls this
  pass by its Hebrew name, מיבצוע — also written מבצוע, and as ביצוע מאמר. A
  message asking for מיבצוע of a paper is a request for this skill and for
  nothing else. Each stage is delegated to
  the skill that owns it — this one only fixes the order, the commit per stage,
  and the boundary: it never changes the mathematics and never rewrites prose.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# The finishing pass over a paper

The user's name for this pass is **מיבצוע**. Use that word for it in Hebrew
replies — "the finishing pass" is the English name of the same thing, and the
skill is the same skill whichever name it was asked for.

This skill runs other skills. It holds no mathematics and no LaTeX rules of its
own. **Every stage is delegated, and the delegated skill is the authority on how
its stage is done** — where this file and a stage's skill disagree about that
stage, the stage's skill wins.

## The stages, in order

| # | Stage | Skill | Touches the paper |
|---|---|---|---|
| 0 | The shared style file | `sync-style-file` | `MyCommA.sty` and the files beside it, not the paper |
| 1 | Correctness | `math-audit` | no — adds `math-audit.tex` only |
| 2 | Notation | `notation-consistency` | no — adds `notation-consistency.tex` only |
| 3 | Proofreading | `fix-spelling` | words, and slips of the pen in formulas, where certain — adds `fix-spelling.tex` |
| 4 | Index of notation | `index-notations`, which ends by invoking `link-notations` | marks and links |
| 5 | Display formulas | `tex-displays` | layout of displays |
| 6 | References | `fill-references` | the `??` that stand for references, and bibliography entries that have gone stale |
| 7 | Structure of the paper | `structure-of-the-paper` | the roadmap subsection |

Stage 0 comes before everything because every later stage compiles against the
style file, and stage 4 cannot work at all against an old `\mdef`. It does not
touch `main.tex`, so stages 1 and 2 still read the paper as the user handed it
over. Those two come next because they are read-only, so their reports describe
that paper rather than the one this pass produced. Stage 7 comes last and
usually has nothing to do, which is its normal outcome.

Stage 2 is deliberately before stage 4 and not after it. Both decide what a
*global* notation is by the same criteria — `index-notations` owns them, and
`notation-consistency` applies them — so stage 2's inventory is the list stage 4
is about to mark, handed to the author before anything is marked. The price is
that the index-coverage part of its report is written against whatever marking
the paper arrived with. For a paper that has never been indexed that part is
empty, and that is the normal outcome here, not a failure. If stage 4 ends up
marking a different list, the difference is worth a line in the final report.

The user may name a subset, reorder the stages or drop one. Then do that, and
say in the report which stages did not run.

## How to run them

- **One stage at a time, to completion, in order.** No interleaving, and no
  starting a stage because an earlier one made it look easy.
- **The pass starts from a clean working tree and a paper that compiles.** If
  the paper does not compile before stage 1, say so and stop. Nothing below can
  be verified against a paper that does not build.
- **Compile and commit at the end of each stage**, with the stage named in the
  commit message. Stage 0's commit is the style file and what came with it,
  never mixed with a change to the paper. One commit per stage, never one for two: a stage that turns
  out wrong has to be revertible on its own.
- **A stage that leaves the paper not compiling is reverted**, not patched.
  `git checkout -- <files>`, record what happened, and go on to the next stage.
- **Do not stop for approval between stages.** Questions are recorded and
  carried to the final report. The two that a delegated skill must ask — a
  source it could not reach in stage 6, a section it could not summarise in
  stage 7 — are asked at the end of the pass, together, not mid-pass.

## The boundary

- **The mathematics does not change.** No proof is written, no statement is
  strengthened or weakened, and **no finding of stage 1 or of stage 2 is fixed
  here**. The audits report, the author decides. A clashing symbol is renamed by
  the author, never by this pass: which of the two uses survives is a
  mathematical choice. The same goes for what stage 3 notices about the
  mathematics while reading: it is recorded, not repaired. Writing proofs is
  `fill-proofs`, and it is not part of this pass.
- **Nothing changes beyond a correction that is certain.** Stage 3 fixes
  spelling, typos and grammar where there is one correction, and a slip of the
  pen inside a formula — a variable called by the wrong name — on the same
  terms. It names the rest in its own report. It is not a copy-edit, it does
  not touch style, and it changes no claim.
- Work on the branch the session is on, and do not open a pull request unless
  asked.

## The one coupling to watch

Stage 4 wraps occurrences of a notation in a link macro, and stage 5 re-breaks
and merges displays. A display that stage 5 rewrites can lose the macros stage 4
put in it. After stage 5, diff the set of link macros in the rewritten displays
against what stage 4 left there, and restore any that were dropped. Running 5
before 4 avoids the problem altogether, and is worth suggesting for a paper
whose displays need heavy surgery.

## Resuming

The commits are the record. `git log --oneline` says which stages have run, and
a re-run starts at the first stage with no commit of its own. Say in the report
where the pass stopped, so an interrupted run is picked up rather than repeated.

## The final report

One line per stage: done, nothing to do, skipped and why, or reverted and why.
Then the things the user has to act on — the questions collected along the way,
and the three reports whose contents are still open, `math-audit.tex`,
`notation-consistency.tex` and `fix-spelling.tex`.

Every open item is named by the tag its own report gave it (`Q3`, `U1`, `P2`),
so that the user can answer by quoting the tag and a later run of the same stage
still has the item under that name.
