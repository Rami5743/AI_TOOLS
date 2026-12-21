---
name: fill-references
description: >-
  Replace the `??` placeholders that stand for a reference in a LaTeX paper —
  `\Cref{def:??}`, `\cite[Thm ??]{Key}`, a bare "See ??." — by the reference
  they were waiting for, internal or external, and leave every other `??`
  untouched. Use when the user asks to fill in the missing references, to
  resolve the question marks, to find what a `??` should point to, or to
  complete the citations of a draft. An external reference is cited only after
  the source has been found and read, a placeholder whose target is not certain
  keeps its `??` and gets the guess written beside it, and a hint left next to a
  placeholder is spent and then deleted. The same stage also checks that the
  entries the paper cites are still current — a work "in preparation" that now
  has an arXiv number, an arXiv preprint that has since been published, a
  missing year. Invoked by process-paper as its reference stage.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Filling in the reference placeholders

The deliverable is a paper in which every `??` that stood for a reference is
either a correct reference or still a `??`, and in which nothing else has
changed. A wrong reference is worse than the `??` it replaced, because the `??`
was honest.

## 1. Classify every `??` before editing any of them

Grep them all out with their lines and decide, one by one, which of three kinds
each is.

**A reference placeholder — yours.** It sits inside a cross-reference macro
(`\Cref{def:??}`, `\ref{??}`, `\cite{??}`, `\cite[Thm ??]{AGS}`), or it stands
where a pointer would stand in the sentence: `See ??.`, `by ??`, `(see ??)`,
`proved in ??`, `\cite{??}`.

**Missing content — not yours.** A `??` that is the whole body of a section or
of a proof, or that stands where a definition, a constant, a hypothesis or an
argument is missing. A `\subsection{Ideas of the proof}` whose body is a lone
`??` is a note that the subsection is unwritten. Leave it exactly as it is.

**LaTeX's own `??` in the PDF**, printed by an undefined `\ref`. That is not a
`??` in the source. Report it. Add the missing `\label` only when the intended
target is beyond doubt, and otherwise leave it to the author.

The test between the first two: read the sentence with the `??` deleted. If what
is missing is a pointer, it is the first kind. If what is missing is
mathematics, it is the second. **If both readings are possible it is the second,
and you leave it.**

## 2. Collect the hints, then spend them

A placeholder usually comes with a hint, and the hint is the main evidence:

- the label prefix inside the macro — `\Cref{def:??}` says the target is a
  definition, `\cite[Thm ??]{AGS}` says the work is fixed and only the item
  number is missing;
- the sentence itself — "we introduce in `\Cref{def:??}` the notion of tame
  reductive group" names the target;
- a `%` comment on the line or just above it;
- the project's query macro, `\RamiQ{...}`-style;
- a bracketed note: `?? [Luna slice theorem]`, `??(AGS 2008?)`.

**A hint that was used is deleted in the same edit that uses it** — the comment,
the bracketed note, the query macro. **A hint that was not used stays.** The two
halves of that rule go together: a deleted hint beside a surviving `??` throws
away the only information anyone had about it.

## 3. Internal references

`grep -n '\\label{' ` the paper and match the target by what the sentence says,
not by the prefix alone. A prefix narrows the candidates, it does not pick one.

Use the paper's own conventions: `\Cref` for a statement, `\eqref` for an
equation, `\Cref{<statement>}\eqref{<item>}` for an item inside a statement,
`\S\ref` where that is what the paper uses. A target that carries no label gets
one, named the way its neighbours are named.

**One candidate, or none.** If two statements in the paper could be meant, the
`??` stays and both candidates go in the report.

## 4. External references

This is where a wrong answer does the most damage.

Follow the **find-citation** skill: the user's library (the `bibliography`
repository) first, then the
paper's own bibliography, then the open repositories.

- **The source is read before it is cited.** Open the PDF, find the statement,
  take the number as printed. Never write `\cite[Thm 2.3]{X}` from memory, from
  a search snippet, from an abstract or from a review.
- **The number must come from the version the bib entry names.** An arXiv v1 and
  the journal version number their results differently. If what you read is the
  other version, either fix the bib entry or leave the `??` and say so.
- **Check the hypotheses at the point of use.** A citation whose hypotheses do
  not hold where it is used is a false reference, however real the theorem is.
- **If the source cannot be reached, ask.** Name the exact work, say where you
  looked, and ask the user to upload it. That is a normal outcome of this skill,
  not a failure, and it is better than any substitute.
- A work cited for the first time gets its entry added to the paper's `.bib`,
  with the fields the paper's other entries carry.

## 5. The entries that are already in the bibliography

A reference rots. A preprint acquires an arXiv number, an arXiv paper is
published, a year was never filled in. **Once per pass, every entry the paper
actually cites is checked for freshness**, whether or not the paper has any
`??` left. Collect the cited keys from the source, not the whole `.bib` — an
uncited entry is not this skill's business.

For each cited entry:

- **"In preparation", "preprint", "to appear", or no number at all.** Search
  for the exact title on arXiv — `https://export.arxiv.org/api/query?search_query=all:"<title>"`
  returns the record as XML. If the work is there now, fill in the eprint
  number, the primary class and the year.
- **An arXiv entry.** Read the arXiv record for a `journal_ref` or a `doi`. If
  the work has since appeared, add the journal data and keep the arXiv number.
  Then re-check every item number cited from it: the numbering of the published
  version is not the numbering of the preprint, and §4 governs what to do.
- **No year.** Add it, from the record.
- **The record is the source.** The arXiv number, the year and the author list
  come from the arXiv or publisher record, never from memory.

**An author list that disagrees with the record is reported, not corrected.**
Who the authors of a work are is the author's call, not a bibliographic detail:
an extra name on the record may be the author of an appendix. Say which record
says what, and leave the entry alone.

**A number that does not print is not there.** The field the bibliography style
reads is the one that counts: `alpha.bst` and the other standard styles ignore
`eprint` and `archivePrefix` entirely, so an entry whose arXiv number lives only
in those fields comes out of the build with no number at all. Put it where the
style prints it — `howpublished` for `@misc`, `note`, or the `journal` of an
`@article` — and keep the structured fields beside it for the styles that do use
them. **Verify by reading the generated `.bbl`**, which is what the paper
prints, not the `.bib`, which is what you wrote.

Entries are edited in the paper's `.bib`. If the user keeps a central library
(the `bibliography` repository, see **find-citation**), say which of its
entries are stale too; updating it is a separate, offered change.

## 6. When you are not sure: the guess goes beside the `??`

The `??` stays in the printed text. The guess goes next to it in the source,
where the author will see it — the project's query macro if it has one,
otherwise a `%` comment on the same line — and it also goes in the report.

A guess is written only when there is something to guess from.
"Probably [AGS08, Thm 2.1] or [AG09, Prop 3.4], could not open either" is worth
writing. A plausible-looking citation with no evidence behind it is exactly what
this skill exists to prevent.

## 7. What never happens

- A `??` of the second kind is not touched, not even to tidy it.
- A `??` is never deleted and left empty.
- A reference is never invented, and neither is an item number.
- The sentence around a placeholder is not rewritten. Substituting the reference
  is the whole edit. If the sentence would have to be reworded to take the
  reference, leave the `??` and report it.
- Nothing outside the placeholder sites and their spent hints changes.

## 8. Verify

Compile before and after.

- No new undefined reference and no new undefined citation in the log, and the
  ones that disappeared are the ones you resolved.
- The number of `??` printed in the PDF dropped by exactly the number you
  resolved, and by no more.
- Every new `\cite` key resolves in the `.bib`.
- Read the whole `git diff`. Every hunk is a placeholder site or a spent hint.

## 9. Report

A table: location (`main.tex:124`), the placeholder as it was, what it became or
why it stayed, and for an external one the evidence — which PDF, which page.
Then two lists, which are the only things the user has to act on: the sources
you could not reach and need uploaded, and the placeholders left ambiguous with
their candidates.

Every row of the table carries a tag, `P1`, `P2`, …, in its first column, and
the two lists call their entries back by those tags rather than repeating the
locations. The tags are what the author quotes back, so they are stable: a tag
is assigned once, stays with its item, and is never reused. A later pass over
the same paper appends a new item with the next free number of its list
instead of renumbering the list, and an item that goes away leaves its number
behind rather than passing it on.