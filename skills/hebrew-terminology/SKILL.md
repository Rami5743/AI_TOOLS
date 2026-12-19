---
name: hebrew-terminology
description: >-
  What to call a technical concept when the reply is written in Hebrew — a
  mathematical object, a LaTeX or git term, anything whose established name is
  English. The rule: use the accepted Hebrew term only when you are certain of
  it, otherwise transliterate or describe, and never assemble a Hebrew word by
  translating the English meaning. Use it in every Hebrew text you write that
  names a concept — a chat reply, and just as much a document, a LaTeX file, a
  summary or a commit message — and whenever the user asks "what is that supposed
  to be", says a word is not the accepted term, or tells you to transliterate
  instead of translating.
  This is about the choice of words, not about direction or alignment — for those
  see the mixed-language-chat skill, and for formulas the math-in-chat skill.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Naming technical concepts in a Hebrew reply

## It applies to documents, not only to chat

A Hebrew reply is cheap to correct: the user reads the word and says it is
wrong. A Hebrew **document** — a LaTeX file, a report, a summary written into a
repository — is not. The same invented word is repeated across every section,
it compiles, it looks finished, and the user finds it only after the file has
been committed. So the test below is to be applied *harder* when writing a file
than when writing a sentence in chat, not skipped because the work is "a
document task rather than a language task".

Before writing a Hebrew document, list the technical terms it will need and
settle each one against the rules below. Afterwards, grep the finished file for
each Hebrew noun carrying technical weight and check it again.

## Why an invented translation is the worst option

A technical term is a name, not a description. When you translate the English
meaning into a Hebrew word of your own making, the result is usually a real
Hebrew word that already means something else — so it does not read as an
unfamiliar coinage that the reader can decode, it reads as a *different
concept*, and the reader stops to work out what you meant. That is worse than
leaving the English word standing, and far worse than a transliteration.

The failure is not ignorance of Hebrew; it is fluency. The invented word sounds
right. `האופי` for *character* is ordinary Hebrew, it is the dictionary
translation of the everyday sense of the English word, and it is the wrong
concept — the thing meant is a homomorphism to the multiplicative group, whose
name in Hebrew mathematical speech is `קרקטר`.

## The three options, in order

**1. The accepted Hebrew term — only when you are certain.** Certainty means you
have *read* or *heard* the word used for this concept in Hebrew, not that it is a
plausible rendering. `סריג`, `מחלקות כפולות`, `טורוס מפוצל`, `אלגברת חילוק`,
`הרמה` are terms of this kind.

**2. Transliterate.** `קרקטר`, `מונואיד`, `קונוס`, `רקורסיה`, `אוניפורמיזטור`.
A transliteration is always understood, it is never mistaken for another
concept, and — because it is written in Hebrew letters — it also avoids the
direction problem that a Latin-script word inside a Hebrew line creates. There
is no cost to it. Reach for it the moment the certainty test fails.

**3. Describe.** When even the transliteration would be awkward or unheard of,
name the thing by what it is: `איבר שהוולואציה שלו 1`, `תת־חבורה שהמנה בה חסרת
פיטול`. A description is longer but never wrong.

**Never** assemble a Hebrew word from the English meaning, and never present an
invented term as if it were standard.

## The test, applied before the word is written

> Have I read this word, in Hebrew, used for *this* concept — or am I
> translating the English right now?

If the answer is the second, transliterate. Do not upgrade "sounds like it could
be the term" into "is the term"; that is exactly the mistake. And do not mix the
two registers inside one reply: if you transliterated a concept once, keep the
transliteration throughout.

## Follow the user

The user's own words are the best evidence available, and they override
everything in this file. A term the user has used is certain by definition —
adopt it and keep it. Note also *how* they use language: a user who writes
`רפרנס`, `ריפו`, `סקיל`, `פיטול` is telling you that transliteration is the
house style, and translating those same words into invented Hebrew will read as
a mistake.

## Cases seen in practice

Each of these was written in a Hebrew reply about a mathematics paper, and each
was wrong.

| written | concept meant | what it should have been |
| --- | --- | --- |
| `האופי`, `האופי המרכזי` | character, central character | `קרקטר`, `הקרקטר המרכזי` |
| `אופנים` | the summands attached to the roots of a characteristic polynomial | `הרכיב המתאים לשורש` |
| `מדד` | uniformizer | `אוניפורמיזטור`, or `איבר שהוולואציה שלו 1` |
| `הישנות` | recurrence | `רקורסיה`, `יחס רקורסיה` |
| `אלגברת קווטרניונים אי־פריקה` | the quaternion division algebra | `אלגברת החילוק של הקווטרניונים` |
| `ערכה` | valuation | `ולואציה` |
| `רוויה` | saturated (subgroup) | `תת־חבורה שהמנה בה חסרת פיטול` |
| `קורולר` | corollary | `מסקנה` |
| `כארטה` | chart (of an atlas, of a rectification) | `מפה` |
| `טופס`, `טפסים` | a differential form, e.g. the top form of a chart | `תבנית`, `תבניות`. `טופס` is a sheet to fill in |
| `העיתון`, `בעיתון` | the paper under discussion (a research article) | `המאמר`, `במאמר`. `עיתון` is a newspaper |
| `פיצול`, `מפוצל` | resolution (of singularities), resolved | `התרה`, `התרת סינגולריות` — or the transliteration `רזולוציה`. `פיצול` is not admissible |
| `שיכון` | quiver | `קוויבר`. `שיכון` is an embedding, or a housing estate |
| `מרכז־כפול` | cocenter | `קו־מרכז`, on the pattern of `קו־הומולוגיה` |
| `ייצוג`, `תורת הייצוגים` | representation, representation theory | `הצגה`, `תורת ההצגות` |
| `קבוצה` (for a group) | group, e.g. a homology group, a symmetry group | `חבורה`: `חבורת הומולוגיה`, `חבורת הסימטריות`. `קבוצה` is a set — keep it only where a set is meant |
| `כדור`, `ספירה` | sphere (the surface) | `ספרה`, plural `ספרות` (e.g. `ספרות דנדלן`). `כדור` is the solid ball; `ספירה` is counting |

Several patterns run through the table. The first four are ordinary Hebrew words
carrying an unrelated everyday meaning — `אופי` is a personality, `מדד` is an
index or a measure — which is what makes them unrecoverable for the reader. Then
come two cases where the right move was to admit the uncertainty rather than to
pick the more scholarly-sounding option. `קורולר` and `כארטה` are the opposite
failure: a transliteration where the Hebrew term is completely standard, which
reads as not knowing the word.

The last three rows are the most expensive kind, because the invented word is a
*near* miss. A resolution of singularities does, loosely, pull a singular point
apart, so `פיצול` sounds like it could be the word — and it is not; the word is
`התרה`, from `להתיר`, and `רזולוציה` is equally acceptable. Each of these three
was written dozens of times across one Hebrew LaTeX document before anybody saw
it. That is the failure mode the previous section is about.

`ייצוג` for *representation* deserves a line of its own, because it is the most
common word in this subject and the wrong one. The Hebrew is `הצגה`, and the
field is `תורת ההצגות` — not `תורת הייצוגים`. `ייצוג` is ordinary Hebrew for
*representing* in the everyday sense, and it is what the dictionary offers, which
is exactly why it gets written. Every compound follows: `הצגה אי־פריקה`,
`הצגות ממימד סופי`, `הצגת הערכה`, `חוג ההצגות`, `קטגוריית ההצגות`.

## The statement environments have standard Hebrew names

These come up in every sentence of a conversation about a paper, and all of them
are certain — use the Hebrew, never a transliteration:

| environment | Hebrew |
| --- | --- |
| theorem | `משפט` |
| proposition | `טענה` |
| lemma | `למה` |
| corollary | `מסקנה` |
| definition | `הגדרה` |
| notation | `סימון` |
| remark | `הערה` |
| proof | `הוכחה` |
| claim | `טענה` (or `טענת עזר` for a claim inside a proof) |

`למה` is itself a transliteration, but it is the established one — it is what is
said and written — so it belongs in the first option, not the second. `קורולר`
is not: `מסקנה` is the word.

Note that `טענה` serves both *proposition* and *claim*. When a reply has to
distinguish them, say `טענה` for the numbered environment and `טענת עזר` for an
unnumbered claim inside a proof, rather than reaching for a transliteration.

## When the user corrects a term

State the correction, list the other places in the same conversation where you
used the same word or made the same kind of substitution, say what you will
write instead, and continue. Do not defend the choice, do not explain at length
how it happened, and do not apologise more than once. If the corrected term
reached a file — a paper, a report, a commit message — say so explicitly and
fix it there too; if it did not, say that as well, because the user needs to
know whether anything has to be repaired.

## Checking your own reply before sending

Go through the reply and stop at every Hebrew noun that is carrying technical
weight — every word that names an object, an operation or a property rather than
doing ordinary work in the sentence. For each one, apply the test above. Where
the answer is not "I have read this word used for this concept", replace it with
a transliteration or a description before sending.
