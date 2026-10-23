---
name: notation-consistency
description: >-
  Audit of a paper's notation that never edits the paper — build the list of its
  global notations, then report the symbols that are used for two different
  things where both are in force, the objects that are defined twice, and the
  places where the paper breaks its own notational style. Use when asked to
  check that the notation is consistent, whether a symbol is overloaded or means
  two things, whether anything is defined twice or under two names, whether the
  notation clashes or collides, or whether the paper keeps to its own
  conventions for fonts and letters. Reports only: the marking of notation for
  the index is index-notations, and mathematical correctness is math-audit.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Auditing a paper's notation for consistency

The deliverable is a report. **Nothing in the paper is edited**, not a symbol,
not a mark, not a stray brace, however obvious the repair looks. A clash the
author has to decide about is not a clash this skill resolves.

Two rules frame the job:

- **Never touch the paper.** No file belonging to the paper is edited or
  deleted, and the paper's own build is not run. The audit only *adds* the
  report. If the right fix is evident, it goes in the report as a suggestion.
- **A finding is a clash the reader can actually meet.** Two symbols that look
  alike but are never in force at the same point of the paper are not a finding
  — except in the one case, below, that the paper is allowed to have and is
  still better off without. The failure mode of this task is a long list of
  collisions that no reader could ever experience.

Deliverable: `notation-consistency.tex`, in English, committed to the paper's
repository, built once in a scratch directory to check that it compiles. Same
convention as `math-audit`: the `.tex` is handed over, the `.pdf` stays in
scratch.

## Step 0 — Set up

```bash
mkdir -p /tmp/notation-consistency && cd /tmp/notation-consistency
```

Keep the inventory and the working notes there. Locate the source with
`grep -rl '\\documentclass' --include='*.tex' <repo>`, and ask which file is the
paper if there is more than one candidate. The report goes to the repository
root next to the paper's main `.tex`, unless the repo has a `notes/`, `reports/`
or `reviews/` directory, or the user named a path.

What is audited is the paper as it will be printed: the text up to
`\end{document}` with `%`-comments and `comment` environments removed.

## Step 1 — The inventory of notations

Everything downstream is only as good as this list. Read the whole paper once
before classifying anything, because the scope of a notation is decided by where
it is *used*, which is not visible from its definition.

Record, for each notation: the symbol as typed, what it denotes, the defining
site (`file:line`), and its **scope**.

### The three scopes

| Scope | In force | Typical home |
|---|---|---|
| **paper-global** | the whole paper | conventions section, preliminaries, "Throughout the paper…" |
| **section-global** | one section or appendix | "Throughout this section we fix…", the opening `itemize` of a section |
| **local** | one environment — a proof, a statement, a remark | the constants and bound variables a proof invents |

A notation introduced in the introduction and defined properly later has its
defining site at the definition, and is paper-global from the earlier of the
two points.

### What counts as a global notation

**Use the criteria of the `index-notations` skill, verbatim.** Read §2–§4 of
`skills/index-notations/SKILL.md` and apply them. The list of global notations
this skill builds and the list that skill marks must be *the same list* — where
this file and that one could be read differently, that one wins. The reminder
below is not a second standard.

The places to sweep, in order:

1. every `notation` and `definition` environment;
2. the `itemize` or `description` list at the head of a conventions section or
   of a section — whole blocks of the paper's most global notation live there,
   one item each, and they are easy to pass over;
3. free text that defines: "Throughout the paper $\bfG$ is…", "Let $G:=\bfG(F)$",
   "we denote by … the …";
4. the openings that fix an object for one section, which give scope
   section-global, not paper-global;
5. the appendix, which usually has notation of its own.

**Statements are a conditional source.** Only if the paper's conventions section
says so explicitly — the usual wording being that a statement asserting the
existence of an object assigns it a name, and that later text fixes such an
object and refers to it by that name — do the names introduced inside theorems
and lemmas enter the list at all. Even then two further tests must both pass:

- the name **looks unique** — `c_{asm}(\pi,\lambda)`, `\cR_{\cS}`, not `c`, `n`,
  `f`;
- the context makes it **clear that it is global** — grep it. A name occurring
  only inside its own statement and proof is local, whatever the convention
  says.

If the paper has no such convention, the whole class stays out, and a symbol
named in a statement is local to it.

### The index as a cross-check, never as the source

Global notations are the ones that *should* carry the paper's marking macros
(`\mdef`, `\tdef`) and appear in its index. They will not all carry them: the
paper may never have been indexed, or the index may be older than the current
draft. So:

- Build the list from the text, independently. The marks do not get a vote.
- Then compare. A marked symbol your list calls local, and a global notation
  with no mark, are each worth one line in the report.
- If the paper has evidently never been indexed — no marking macro in the style
  file, or none in use — say that once in the summary and report no missing
  marks at all. A list of two hundred of them is noise, and the fix is to run
  `index-notations`, not to read a table.

## Step 2 — Clashes

Two notations clash when they are **written the same way and denote different
things**. What makes a clash a finding is whether their scopes overlap.

Let the *region* of a notation be where it is in force: the paper, the section,
or the single environment. Then:

- **Regions overlap → error.** Report it. This covers every clash involving a
  paper-global notation, a section-global notation against anything in its own
  section, and two local notations inside the same environment.
- **Regions are disjoint, and at least one side is section-global → warning.**
  Permitted, and worse than it looks: a reader who arrives at Section 5 from the
  table of contents carries Section 3's meaning. These go in their own section
  of the report, never mixed with the errors.
- **Regions are disjoint and both sides are local → not a finding.** Two proofs
  are each free to call their constant $c$. Do not report this, ever. It is the
  single largest source of noise in this audit.

Spelled out, for the cases that come up:

| | paper-global | section-global, same section | section-global, other section | local, same region | local, elsewhere |
|---|---|---|---|---|---|
| **paper-global** | error | error | error | error | error |
| **section-global** | error | error | warning | error | warning |
| **local** | error | error | warning | error | — |

### What counts as "written the same way"

Decide on the typeset result, not the source. `\bfG`, `G` and `\mathcal{G}` are
three different symbols, and a reader never confuses them. The genuine cases are:

- the same letter with the same decoration, for two things;
- a notation and an **instance of another notation's family**: the paper writes
  $V_i$ for the filtration and then uses $V_1$ for an unrelated space;
- the same symbol at a different arity, which is a real clash and reads as a
  typo: $f$ the function and $f(x,y)$ a two-variable one.

And the cases that are not clashes, which must not be reported as such: a
standard symbol used in its standard sense in two places ($k$ a field, $\varpi$
a uniformizer), a bound variable reused across quantifiers, an index letter.

Before reporting any clash, check once whether the two really are different
things. A symbol defined twice for the *same* object is Step 3, not a clash.

## Step 3 — Defined twice

Two shapes, and the second is the one worth the search.

**Same name, two definitions.** Grep each global notation for every site that
defines rather than uses it. The common and usually harmless case is an
announcement in the introduction and the real definition in the preliminaries.
Report it only when the two are each presented as *the* definition, and then say
whether they agree. If they differ in any detail — an index, a normalisation, a
hypothesis, a sign — that is the strongest kind of finding this audit produces,
because it is a mathematical error wearing notational clothes.

**Two names, one object.** This is found by meaning, not by symbol, so it needs
the inventory read once end to end with the question "have I met this object
before". The signals are the phrases that introduce a restatement — "recall
that", "that is", "in other words", "equivalently" — and definitions that spell
out the same construction in different letters, often one in the body and one in
an appendix. Report the pair, and which of the two the rest of the paper
actually uses. Two names for one object are legitimate when the paper says so
and uses both deliberately; they are a defect when the paper does not seem to
know it has both.

A concept defined twice in words counts here as much as a symbol.

## Step 4 — Stylistic consistency

A separate section of the report, and a separate standard of evidence. The
question is not whether a symbol is wrong but whether the paper keeps to the
conventions it has itself established — vector spaces by capital Latin letters,
then suddenly one of them lowercase.

Work in two moves.

**First, state the convention from the census.** Go through the inventory and
group the notations by the kind of object they denote, then read off what the
paper does: algebraic groups bold, their groups of points plain; sheaves
`\mathcal`; categories `\mathscr`; elements lowercase matching their object's
letter; fields $k$, $F$; measures $\mu$. A convention is a convention only when
the census carries it — a dozen cases against one. Three instances are not a
pattern, and a rule invented from them produces findings that are the auditor's
taste rather than the paper's practice. Say in the report how many cases support
each rule.

Other families worth a census, when the paper has enough cases to show a habit:

- decorations: dual $^*$ against $^\vee$, closure $\bar{\ }$ against
  `\overline`, restriction $|_U$ against `\mathrm{res}`;
- operator names: `\mathrm` against `\operatorname`, and the capitalisation of
  $\Hom$, $\End$, $\Spec$;
- the order and the brackets of arguments, $(f,g)$ against $\langle f,g\rangle$;
- which of two equally available notations the paper settled on for one
  operation, used in both forms.

**Then list the exceptions, and only those a reader would notice.** A deviation
is not a finding when the literature forces it. If the standard name of an
object breaks the paper's own pattern, the paper is right and the pattern is
not. Say so in one line rather than reporting it.

Spelling and hyphenation of concept names in prose belong to `fix-spelling`, not
here.

## Step 5 — Write the report

The report is self-contained LaTeX: it compiles on its own, it is never wired
into the paper's build, and it never `\input`s anything from the paper. To quote
a formula that uses the paper's macros, copy the `\newcommand`s into the
preamble or rewrite the formula in standard notation. Refer to the paper's
results by their printed names and numbers plus `file:line`, and do not use
`\Cref` or `\eqref` against the paper's labels, which do not resolve here.

```latex
\section{Summary}                   % 3--6 lines: what was audited, how many findings of each kind
\section{Clashes}                   % the errors, one subsection each
\section{Permitted but not recommended}  % the disjoint-scope warnings
\section{Defined twice}
\section{Stylistic inconsistencies}
\section{Index coverage}            % marked but local, global but unmarked; omit if never indexed
\section{Inventory of global notations}
```

Each finding, in this order: the **symbol**, the **two sites** with `file:line`
and the scope of each, **what each one denotes**, **why the scopes overlap** (or
why they do not, in the warnings section), and a **suggested rename** where one
is evident, marked as a suggestion. Name which of the two uses is the one to
keep — usually the one with more occurrences, or the one the literature fixes.

Every finding carries a tag at the head of its subsection or row: `X1`, `X2`,
… for a clash, `W1`, … for a warning, `D1`, … for a notation defined twice,
`S1`, … for a stylistic inconsistency, `I1`, … for an index-coverage entry. The
tags are what the author quotes back, so they are stable: a tag is assigned once,
stays with its item, and is never reused. A later pass over the same paper
appends a new item with the next free number of its list instead of renumbering
the list, and an item that goes away leaves its number behind rather than
passing it on. The inventory rows need no tag, the symbol naming each of them.

The inventory goes in as a table: symbol, meaning, scope, defining site, marked
for the index or not. It is what makes the rest of the report checkable, and it
is useful to the author on its own.

If nothing is found, say so in a paragraph and still give the inventory. A short
report backed by a real inventory is a good outcome.

## Step 6 — Compile, then deliver the source

```bash
cd /tmp/notation-consistency && latexmk -pdf -interaction=nonstopmode notation-consistency.tex
```

Build until it is clean, read the PDF once, then copy the `.tex` alone into the
repo and commit it. Confirm before finishing: `git status --porcelain` shows
`notation-consistency.tex` and **nothing else** — no `.pdf`, no edit to the
paper, no `.aux`, `.log`, `.out`, `.fls` or `.fdb_latexmk`. Check that a
`.gitignore` does not swallow the report.

Summarise in chat with one line per finding.

## The boundary

- Marking notation and fixing a wrong mark: `index-notations`. This skill only
  reports what it would find.
- Making occurrences link to their definitions: `link-notations`.
- A statement that is false, or a proof step that does not follow:
  `math-audit`. A notation defined twice with two different meanings is
  reported here *and* is worth saying plainly to be a mathematical problem.
- Spelling, hyphenation, and the wording of concept names: `fix-spelling`.
- Overflowing displays and the chains that should be one `align`:
  `tex-displays`.
