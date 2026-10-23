---
name: sync-style-file
description: >-
  Bring a paper's copy of the shared style file — `MyCommA.sty`, and the
  LaTeXML bindings and HTML extras that go with it — up to the most advanced
  copy among the owner's other repositories, by merging rather than
  overwriting. Use when the user asks whether MyCommA is up to date, to update
  the style file, to sync the preamble or the macros with the other papers, or
  when the index links land at the top of the page, the HTML build has an empty
  index, `\mdef` and `\tdef` misbehave in the HTML, or the proofs in the HTML
  do not collapse. Invoked by process-paper as its stage 0, before any stage
  that compiles the paper or marks its notation.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Keeping the shared style file up to date

The owner's papers share one style file, `MyCommA.sty`, which is **copied into
each repository rather than installed**. So every repository holds its own
copy, the copies drift, and a fix made while finishing one paper does not reach
the others. This skill brings this repository's copy level with the best one.

## 1. It is a merge, never a copy

Every copy carries two kinds of content: the **infrastructure**, which should
be the same everywhere, and the **local additions** this paper needs — an
operator (`\adj`, `\Res`, `\pr`, `\bfFl`), an underlined letter, a theorem
environment (`\newtheorem{lemma}`, `introcor`). Overwriting this copy with
another repository's file deletes the local additions, and the paper then fails
to compile far away from anything that looks wrong.

So: diff the two copies **in both directions**, and classify every hunk before
editing anything — infrastructure, which is taken, or local, which is kept.
A hunk that is both is split.

## 2. Find the authority

No repository is declared canonical, and the most advanced copy is not the one
with the latest date — a paper can be edited for months without its style file
changing. Collect the copies, diff them against each other, and let the
checklist of §3 decide. The infrastructure arrives in blocks with comments
explaining the converter bug they work around, which makes it easy to see which
way a difference runs.

As of October 2026 the most advanced copy is the one in `Char_orb_int_temp`,
which is also the repository where the HTML build was made to work. Verify that
rather than assume it.

## 3. What the file must contain

Six things, each of which exists because something was broken without it.

1. **Index links that land on the notation, not at the top of its page.**
   `hyperref` loaded with `hyperindex=false`, an `idxanchor` counter,
   `\idxlink` and `\idxlinkbf`, and `\index` redefined to drop an anchor where
   the entry is made and encapsulate the page number in a link to it. Without
   this, hyperref's own `\hyperpage` sends the reader to the top of the page
   and they hunt for the symbol.

2. **`\mdef` and `\tdef` defined with `\@ifnextchar`, not
   `\NewDocumentCommand`.** LaTeXML — which is what the arXiv/ar5iv HTML
   pipeline runs — has no `\NewDocumentCommand`, so under the
   `\NewDocumentCommand` form both macros are left undefined in the HTML build
   and every `\mdef` drops its argument into the surrounding math. The current
   form takes two optional arguments, `\mdef[<name>][<index entry>]{<text>}`,
   and carries `\def@target`, `\defInLink` and `\inhyperHid` behind the link
   targets. See the `index-notations` and `link-notations` skills, which are
   what these macros serve.

3. **The guard on the one-letter control sequences.** The `\mathcal` and
   `\mathfrak` loops must go through `\provideletter`, which skips the letters
   LaTeX reserves for text symbols and accents — `\S \P \L \O \H` and
   `\b \c \d \i \j \k \l \o \r \t \u \v`. Under pdfLaTeX the kernel has already
   defined them and the `\providecommand` is a no-op, but under LaTeXML it is
   not, and then every `\S4` in the paper prints as a script S.

4. **`\MakeLinkTarget` made a no-op when it is absent.** It is a 2023-11 kernel
   command that LaTeXML does not have, and there is one use per `\index`, so a
   paper with marked notation blows past LaTeXML's limit of 100 errors and the
   conversion aborts.

5. **The LaTeXML bindings beside the file**, read from the source directory
   before LaTeXML's own:
   - `imakeidx.sty.ltxml`, which hands `imakeidx` over to LaTeXML's `makeidx`
     binding. Without it the HTML index is a heading with nothing under it,
     because LaTeXML does not recognise `imakeidx`'s `\index` as an index mark.
   - `enumerate.sty.ltxml`, which restores the `internal_vertical` mode that
     LaTeXML's own binding drops. Without it a `$$...$$` inside an `enumerate`
     is read as two inline math shifts, every later formula is off by one, and
     the conversion aborts.

6. **Collapsible proofs in the HTML**: `html-extras/proof-toggle.html`, and the
   step in `.github/workflows/bookml.yaml` that injects it into `html/index.html`
   after the conversion. It is not LaTeX — pdfLaTeX never sees it, the PDF is
   unaffected, and `main.tex` does not change. It works off the `ltx_proof`
   markup LaTeXML already produces.

Beyond the six, take any bug fix and any addition of general use that the
authority has and this copy lacks — `\crefformat{section}` printing `\S`, an
`introcor` environment, a `cases3`. Judge each one: general goes in, this
paper's own stays where it is.

## 4. The hazard: `\mdef`'s optional argument changed meaning

This is the one silent breakage, and it must be checked before the swap.

- Old: `\NewDocumentCommand{\mdef}{o m}` — the optional argument is the **index
  entry**.
- New: two optional arguments — the first is the **name**, the index entry
  moved to the second.

So a call written against the old file, `\mdef[^0G,\,^0H]{^0H}`, means something
else under the new one: it asks for a macro named `\^0G,\,^0H`, which is not a
legal name, and the index entry silently becomes the marked text.

Before swapping the file, `grep -n '\\[mt]def\['` the paper. Every call with one
optional argument is migrated to `\mdef[][<entry>]{<text>}` — an empty first
argument is read and skipped, so the entry override survives and no link target
is declared. A paper with no `\mdef` at all has nothing to migrate, and a paper
whose calls all use the name form is already on the new signature.

## 5. Verify

Compile before and after.

- Same page count, same warnings, no new overfull box. The text must not move:
  the whole point is that the PDF is the same document with better links.
- The index: same number of entries, and a page number in it now jumps to the
  notation. Check two or three by hand.
- `grep -c '\\index' ` the `.idx` before and after — the count does not change.
- If the repository builds HTML, run that build or read its log: no
  `too_many_errors`, an index with entries under it, no script S where a `\S`
  was written, and the proofs collapsing.

## 6. Report

What was taken from the authority and why, what local content was kept, the
`\mdef` call sites migrated, and the files added beside the style file.

If this repository's copy turns out to be **ahead** of the others, say so and
name what the others are missing. Carrying it to them is not done here — it is
a change to papers this pass was not pointed at.
