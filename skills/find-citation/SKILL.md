---
name: find-citation
description: >-
  Find a published source for a mathematical statement and get its text, so
  that the statement can be cited instead of proved. Searches the literature
  for the statement and for statements close to it, looks for the paper in open
  repositories (arXiv, HAL, author pages, open-access journals), and only if no
  open copy exists, looks it up in closed ones (publisher, MathSciNet, JSTOR)
  and hands the user a link to download and upload. Use it before proving any
  statement in a paper, whenever the user asks to find a reference, a citation,
  "where is this proved", "is this known", "find the paper that", "get me the
  bibtex", or asks to replace a proof by a citation. Always looks first in the
  user's own library, the private repository `Rami5743/bibliography`. Also invoked by fill-proofs
  and math-audit before a proof is written or a gap is reported.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Finding a citation and getting the paper

## The rule this skill serves

**Before proving a statement, search for it — and for statements close to it —
in the literature. A citation is always preferred to a proof.** A statement
that is in the literature is cited, not reproved. A statement that follows from
a published one in a few lines is proved by citing that one and giving the few
lines. A full proof is written only when the search found nothing usable, and
the search must have actually been made.

"Close" means any of: the same statement with other notation or in another
language; a more general statement that specializes to it; a special case from
which it follows by a standard reduction; an equivalent formulation (dual,
contrapositive, a different but equivalent definition); the statement for a
related class of objects when the proof is known to carry over, in which case
the citation says so explicitly ("the proof of [X, Thm 2.3] applies verbatim").

## Step 1 — Formulate what to search for

Write down, before searching:

1. the statement in its most standard form — standard names of the objects, not
   the paper's local notation;
2. its likely names: "X's lemma", "the X–Y theorem", the name of the property;
3. two or three variants from the list of close statements above;
4. the likely area (MSC class, arXiv category) and, if known, likely authors.

## Step 2 — Find candidate sources

**First, the user's library.** The private repository `Rami5743/bibliography`
holds every reference the user's projects use: `sources.bib` (one BibTeX file,
one entry per work), `pdf/` (the PDFs, one copy each, named `<key>_...`), and
`README.md` (the catalog: key, reference, file, and the known caveats — an
edition or a draft that differs from the bib entry). Use a checkout of it
(e.g. `/home/user/bibliography/`). If the session has none, attach it
(`add_repo`, owner `Rami5743`, repo `bibliography`) and clone it; if that is
refused, say so in one line and go on to the other sources. Then:

- `grep -i` in `sources.bib` for the names, the key words of the statement, and
  the likely authors;
- for each PDF in `pdf/` that could contain the statement, extract its text
  (`pdftotext`, or PyMuPDF: `pip install pymupdf`) and search it for the key
  words and for the names of the objects. A PDF without a text layer (a scan)
  is read page by page as images.

A hit in the library is a candidate like any other: it still goes through
Steps 3 and 5 — read the statement in the PDF, check the hypotheses. If the
library has the PDF, Step 3 is already done.

Then, in this order, until there are candidates; the tested endpoints are in
[references/sources.md](references/sources.md):

1. **The paper's own bibliography.** The source is often already cited there.
2. **The web search tool** (`WebSearch`, loaded through `ToolSearch`), with the
   standard formulation, the names, and quoted key phrases. Add `site:arxiv.org`,
   `site:mathoverflow.net`, `site:math.stackexchange.com` for a second round:
   a MathOverflow answer often names exactly the reference.
3. **Bibliographic databases**: arXiv search, zbMATH Open, Semantic Scholar,
   Crossref, OpenAlex (see the reference file for which work from this container
   and what to do when one is rate-limited).
4. **Standard monographs of the area.** Name them, and search their tables of
   contents and indices.

Record every candidate: authors, title, year, venue, DOI, arXiv id.

## Step 3 — Get the text: open sources first

A statement is cited only after it has been **read in the source**. Never cite
from memory, and never cite from an abstract, a review, a MathOverflow answer or
a search snippet — they locate the source, they do not replace it.

Look for an open copy, in this order:

1. arXiv — the abstract page, the PDF, or better the LaTeX source (`e-print`),
   which gives the exact statement and its label;
2. Unpaywall and Semantic Scholar's `openAccessPdf` field, by DOI;
3. HAL, EuDML, NUMDAM, Project Euclid, the journal itself if open access;
4. the authors' home pages (search `"<title>" filetype:pdf`).

**If no open copy is found, go to Step 4. Do not guess the content.**

When the open copy is an arXiv version and the citation is to the published
version, check that the numbering agrees; if it cannot be checked, cite the
arXiv version by its number and version (`arXiv:0709.4215v3`), or state in the
report that numbering was taken from the arXiv version.

## Step 4 — Closed sources: give the user a link

Find the paper in a closed source — the publisher's page through the DOI
(`https://doi.org/<DOI>`), MathSciNet, JSTOR, SpringerLink, ScienceDirect,
Wiley, AMS — and give the user:

- the full reference (authors, title, journal, year, DOI);
- one **direct link** to the page where the PDF is downloaded, preferring the
  DOI link, and the MathSciNet or JSTOR link as a second option;
- what is needed from it: which statement, and why ("Theorem 3.1, needed for
  Lemma 4.2, main.tex:318");
- the request: download it and upload it here.

Collect all the missing papers of a run into **one list** and give it once,
rather than asking for them one at a time.

Meanwhile, do not stop. If the calling task can go on (as in fill-proofs), leave
at the place of use a marked placeholder in the project's comment style — e.g.
`\RamiQ{citation pending: <ref>, Thm 3.1, awaiting PDF}` if such a macro exists,
otherwise a `% TODO citation pending` comment — and continue. When the file
arrives, read the statement and replace the placeholder.

Uploaded papers go into the library: add the PDF to `pdf/` and its entry to
`sources.bib` in the `bibliography` repository, following "Adding to the
library" in its `README.md` (check for duplicates by MD5, title and DOI first),
and commit there. Before pushing a PDF, check that the `bibliography`
repository is private (`list_repos` shows its visibility); if it is public,
keep the PDF out and tell the user. Never put a PDF in AI_TOOLS. Never commit an uploaded paper to the repository of the
paper being written.

## Step 5 — Check the statement, then cite

Before writing the citation:

- **Quote the statement exactly** as it is in the source, with its number, and
  compare it with what is needed: every hypothesis must hold at the point of use,
  and the conclusion must give what is needed. Check the source's standing
  assumptions and definitions — they differ from the paper's more often than the
  statements do.
- If a hypothesis is not literally satisfied, either verify it in the proof
  ("the hypothesis of [X, Thm 3.1] holds by \Cref{lem:foo}") or treat the source
  as a close statement and write the deduction.

Write the citation in the paper's house style — typically
`\cite[Theorem~3.1]{key}` — with the precise item, never a bare `\cite{key}`
for a specific statement.

Add the entry to the project's `.bib`, matching the style of the existing
entries and their key convention. If the work is in the library's
`sources.bib`, copy that entry and its key; otherwise take the BibTeX from
Crossref (by DOI), from MathSciNet or zbMATH, or from arXiv — never write it
from memory — and add it to the library's `sources.bib` as well. Check that the key is not already there under
another name.

## Report

At the end, list for each statement searched for: what was searched, what was
found, and the outcome — cited (with the source and item), cited with a
deduction, proved because nothing was found, or pending a PDF from the user.
A "nothing found" line must say what was searched, so that the user can judge
whether the search was enough.
