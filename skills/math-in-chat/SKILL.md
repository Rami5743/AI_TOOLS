---
name: math-in-chat
description: >-
  How to write mathematical notation in a chat reply so that it actually renders,
  with rules established by testing against a real client — the delimiters that
  work, why a lone letter silently fails, and what right-to-left text does to a
  formula. Use this whenever a reply will contain mathematical notation of any
  kind — a formula, an equation, a group or space named by a symbol, an index, an
  exponent, a Greek letter. Use it especially when the conversation is in Hebrew,
  Arabic, or any other right-to-left language, where notation placed inside a
  sentence comes out silently scrambled. Also use it when the user says a formula
  "did not render", "came out as code", "is reversed", "the subscript is on the
  wrong side", or quotes raw LaTeX back at you from your own previous reply.
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Writing mathematics in chat so it renders

Notation in a chat reply passes through a markdown renderer before the reader sees
it, and that renderer is fussy in ways that are invisible from the writing side. A
formula you were sure about can arrive as literal text, or with its subscript on the
wrong side of the letter. The reader then has to decode it, which defeats the point
of writing notation at all.

The rules below were established by testing candidate forms against a real client and
asking the reader which ones came out right. Follow them and the reader sees what you
meant. They cost nothing when the renderer happens to be forgiving.

## The five rules

### 1. Delimiters: `$$` for a display, `\(` for inline

A displayed formula goes on a line of its own, between `$$` and `$$`, with a blank
line before and after. Inline notation goes in `\(` and `\)`.

Use exactly these two forms. What else was tested, and the result (eight labelled
variants of one formula, 2026-12-07):

| form | renders? |
|---|---|
| `$$ ... $$`, delimiters on their own lines | yes |
| `$$ ... $$`, all on one line | yes |
| `\[ ... \]`, all on one line | yes |
| `\[` and `\]` on their own lines, formula between | **no** |
| a fenced code block tagged `math` | yes |
| `\( ... \)` inside an English paragraph | yes |
| `$ ... $` inline | **no** |

So `\[ ... \]` is not dead, but it works only when the whole display, both
delimiters included, sits on one line. Split over lines, the block arrives as literal
text, with a bare `[` and `]` where the delimiters were (markdown consumed the
backslash as an escape) and with markdown applied inside it: underscores turn into
emphasis and vanish, `\{` and `\;` lose their backslash. A reader's own stored
preferences may say "display math in `\[ \]` on its own line"; satisfy that with the
one-line form, or use `$$`, which works in both layouts. This file recommended the
multi-line `\[` until 2026-09-30, and the stale copy of this skill installed in the
user's settings still does: that copy is what produced the failures recorded here.

This is the one rule here that is a property of the client rather than of markdown,
so it is the one most likely to change again. If a reader reports that displays have
stopped working, run the test again: the same formula in each form of the table,
each labelled with a number on its own line, plus one minimal display such as
`\alpha+\beta` to tell "this formula fails" from "displays fail". Ask which numbers
render, and record the answer here. Do not guess: on 2026-12-07 three successive
guesses (an asterisk, `\bigl`, a vertical bar) were all wrong, and the cause was the
line layout of the delimiters.

The exception is LaTeX **code you are handing the user to paste** into their own
document. That is source, not rendered output, and should follow whatever their
project uses. Keep the two straight: what you render for reading, and what they copy
for compiling, are different artifacts. And do not reach for a code box as a
fallback when rendering fails: a code box is for something the reader will paste
somewhere, and a formula they are meant to read does not belong in one.

### 2. A math span must contain at least one backslash command

The renderer only treats `\(...\)` as mathematics if it finds a command inside. This
is a sensible heuristic on its part — plain parentheses around a word are ordinary
prose, and it declines to typeset them.

**The test is mechanical: is there a backslash between the delimiters?** Not "does
this look like mathematics" — subscripts, superscripts, operators and digits are all
ordinary characters and none of them counts. So all of these arrive as literal text:

- `\(t\)` → `(t)`
- `$$G_0$$` → `G_0`
- `\(ov_G\)` → `(ov_G)`
- `\(x^2+1\)` → `(x^2+1)`

and `\(\lambda\)` renders, because `\lambda` is a command.

Two cases to watch, because they are the ones that slip through:

- **A bare Latin letter.** Write `\(\mathit{G}\)`, not `\(G\)`.
- **A multi-letter operator name from the paper** — `ov`, `val`, `lev`, `rank`, `supp`.
  In the paper these are macros or `\operatorname`, but written out they are just
  letters. Write `\(\operatorname{ov}_{\mathit{G}}\)`, not `\(ov_G\)`.

Greek letters, `\mathcal`, `\mathbf`, `\leq`, `\to` and anything else already
spelled with a backslash need nothing extra. This applies to displayed formulas
exactly as to inline ones — a display holding nothing but `G_0` fails just as an
inline span would.

`\,` or `\!` before the letter also make it render, but each adds visible space.
`\mathit{...}` is the clean form.

### 3. Leave a space before the opening delimiter

If `\(` is glued to the character before it, the renderer does not see it. This bites
hardest in Hebrew, where one-letter prefixes attach through a maqaf: writing the
equivalent of "in-T" as `ב־\(\mathit{T}\)` fails outright.

Use a whole word and a space instead — "inside the torus", then a space, then the
symbol. The sentence reads better anyway.

### 4. Right-to-left text reorders a formula, so give it its own line

In a paragraph whose direction is right-to-left, the bidirectional algorithm moves
the pieces of an inline formula. A superscript lands on the wrong side of its base —
`G^{ad}` comes out with the `ad` on the left, and `\varpi^{\tilde\lambda}` looks as
though the accent sits on the base rather than the exponent. The formula renders; it
just says something else.

**The operating rule is absolute: no inline math span inside right-to-left prose.**
Not a short one, not a single letter, not "just this once". Everything mathematical in
such a paragraph is either a display block, or written in words, or moved into an
English paragraph.

The rule is stated absolutely on purpose. A permissive version of it — "a lone symbol
is safe, since there is nothing to reorder" — is true as a fact about the renderer and
useless as a rule to write by, because in practice it gets stretched one token at a
time: a letter, then a letter with a subscript, then a short expression, and the
reader gets a scrambled formula. Judging the boundary mid-sentence is exactly what
fails. Do not do it.

- **Everything mathematical goes in a display**, `$$...$$` with a blank line on each
  side. A display is a block, so the paragraph's direction does not reach inside it.
- **A paragraph that begins with Latin script is left-to-right** and carries inline
  formulas freely, even if a right-to-left word appears later in it. So an
  English-language paragraph is a safe place for dense inline notation, and a reply
  that is mostly notation belongs in one.

Note that what decides this is the direction of the **paragraph**, fixed by its first
strong character — not the language of the individual sentence. An English sentence
that follows a Hebrew label on the same line is inside a right-to-left paragraph and
will be reordered.

#### Start a right-to-left paragraph with a right-to-left word

The same mechanism has a second effect, on layout rather than on order, and it is easy
to trigger without noticing. Because the first strong character fixes the direction,
a paragraph of Hebrew that opens with Latin script — a section number, a bolded
English label, a symbol, a citation key —

    **A.2 — ההוכחה.** בעקבות הניסוח החדש, הצעד השני התייתר...

becomes a left-to-right paragraph: it is left-aligned, and its punctuation drifts to
the wrong end. The reader sees a block of Hebrew shoved against the left margin. The
bold markers, a list bullet and leading whitespace are all neutral and do not help —
what counts is the first *letter or digit*.

So open such a paragraph with a Hebrew word and put the label after it, or write the
label in Hebrew:

    **התת־פרק על ההוכחה.** בעקבות הניסוח החדש...
    בתת־פרק A.2, ההוכחה התקצרה...

#### "Its own line" means a display, not a line break

This is the way the rule is misapplied in practice, and it is worth stating on its
own because the mistake is invisible from the writing side. Breaking the line before
a formula and writing it as an inline span —

    ...ולכן מתקיים
    \(\beta_1(x):=\lceil z_0^{-1}\rceil\,\beta_0'(Nx+c_3)\)
    כנדרש.

— does **not** take the formula out of the right-to-left paragraph. A single newline
is not a paragraph break in markdown, and `\(...\)` is an inline span wherever it
sits, so the bidirectional algorithm reorders it exactly as if it had stayed mid
sentence. What the reader sees is the indices detached from their bases and drifting
to the wrong side, or the whole span falling apart into one token per line.

A formula leaves the paragraph only when it is a **block**, which takes all three of:

- the `$$` delimiters, not `\(` and `\)`;
- a blank line before it;
- a blank line after it.

So the passage above must be written:

    ...ולכן מתקיים

    $$\beta_1(x):=\lceil z_0^{-1}\rceil\,\beta_0'(Nx+c_3)$$

    כנדרש.

The cost is that a right-to-left paragraph carrying several indexed symbols becomes a
column of displays. When that happens, take one of the moves under *Writing around
the constraints* below — in particular, switch the paragraph to English. A reply that
is mostly notation belongs in an English paragraph, not in a Hebrew one cut into
fragments by displays.

### 5. Keep an inline span short; display anything else

Inline spans have a failure that resisted diagnosis: a long expression combining
several indexed symbols with brackets and a function value fell through as text,
while each of its ingredients rendered fine on its own. What was ruled out by
testing: a leading bracket, length by itself, the number of subscripts, and
square brackets combined with parentheses — each of those renders. Something about
the full combination crosses a threshold that was not isolated.

Rather than gamble on where the line falls, keep inline for what is reliably safe:

- **Inline**: a single symbol, or a short expression of two or three tokens —
  a group with one index, a short equality, a membership.
- **Display**: everything else, and everything you are unsure about.

A display has never failed, at any length. When a sentence would need a long
expression inline, that is usually a sign the expression deserves its own line
anyway — the reader has an easier time with it there.

## Spacing around an inline span in right-to-left prose

The space between a right-to-left word and an inline formula tends to be swallowed,
so the symbol ends up touching the word. Put the space inside the formula instead,
where it is part of the rendered output and cannot be eaten:

    ...the torus \(\mathit{T}\,\), and therefore...

In right-to-left prose the symbol sits to the *left* of the word preceding it, so the
gap you need is at the formula's right edge — which is its **end** in writing order.
Hence the trailing `\,`. Put one at each end if both sides look tight.

## Writing around the constraints

Rule 4 pushes every indexed expression onto its own line, which can leave a
right-to-left paragraph chopped up. Three moves keep the prose readable:

- **Say the symbol in words.** "The group of level minus n", "the dominant element".
  Prose that names its objects is often clearer than prose studded with letters.
- **Show the statement, not the symbol.** Instead of naming two groups in two tiny
  displays to contrast them, display the one equation in which the contrast lives.
- **Switch the paragraph to English** when the discussion is notation-dense. An
  English paragraph takes inline formulas without complaint, and that is usually
  better than a right-to-left paragraph interrupted every clause by a display.

## Things already tried that do not work

Do not spend the reader's patience rediscovering these. All were tested and all fail:

- Unicode direction controls around the formula — isolates (LRI/PDI) or marks (LRM) —
  do not stop the reordering.
- Putting the formula last on the line does not help.
- A `dir` attribute is not honoured.
- A left-to-right mark at the *start* of the line does render the formula correctly,
  but it flips the whole paragraph to left-to-right and the right-to-left text is
  then left-aligned, which is worse than the problem.
- Unicode sub- and superscript characters typed as text (`G₀`, `G₋ₙ`, `Gᵃᵈ`) render,
  but they are ugly, they do not exist for most symbols, and a sign rather than a
  letter still flips (`T⁺` comes out reversed).
- Symbols in a code span are not mathematics and read as code; the reader will say so.

## The paper's own macros do not exist in the chat renderer

A formula copied out of the source of a paper usually carries macros defined in
that project's style file — `\bfT`, `\cS`, `\fx`, `\Z`, `\C`, `\cB\cT`. The
chat renderer knows none of them, and one unknown command makes the whole span
fail: the reader sees raw LaTeX, exactly as if the delimiters were wrong. This is
the failure mode that looks least like a rendering problem and is easiest to
repeat, because the LaTeX is correct — for the paper.

Expand every project macro into plain LaTeX before sending: `\bfT` becomes
`\mathbf{T}`, `\bfA_\bfT` becomes `\mathbf{A}_{\mathbf{T}}`, `\cS` becomes
`\mathcal{S}`, `\fx` becomes `\mathfrak{x}`, `\Z` becomes `\mathbb{Z}`. If you
are unsure what a macro expands to, look it up in the style file rather than
guessing — a wrong guess is a silent failure, not an error.

**How to spot one without thinking about it.** These macros have a shape: a
backslash followed by one or two letters, the first of which says which alphabet —
`\c` for calligraphic, `\b`/`\bf` for boldface, `\f` for fraktur, `\Z`, `\C`,
`\R`, `\N`, `\F` for the blackboard letters. So `\cA`, `\cS`, `\cI`, `\cZ`,
`\cH`, `\bfG`, `\bfT`, `\fg`, `\Z` are all project macros, while the commands
that do render are words — `\alpha`, `\mathcal`, `\operatorname`, `\leq`,
`\subset`. A one- or two-letter command that is not a standard LaTeX one is a
project macro; expand it.

This bites hardest when the symbol is a name copied out of the paper, such as a
constant `$c_{\cA}$` or an operator `$\cS_\beta$`. The name is exactly what you
want to quote, so it arrives from the source unchanged and unexpanded. Write
`\(c_{\mathcal{A}}\)` and `\(\mathcal{S}_\beta\)`.

The exception is a **code span**, which is literal text and needs no expansion:
`\Cref{lem:stab}`. But a code span is not a rendered formula, so do not use one
where the reader asked to see mathematics. When you need to show the difference
between what the source says and what it should say — a `\lambda` that should be
a `\Lambda` — show both as rendered displays, with the macros expanded, and say
in words which is which. Quoting the raw source back at the reader is what they
were complaining about.

## Markdown gets there first

The reply is parsed as markdown before the math renderer sees it, so a character that
means something to markdown is consumed first and never reaches the formula. Three of
these have been seen in practice, and each destroys the block silently.

- **A vertical bar.** `|x|`, `\|v\|`, `|dx|` — a line carrying bars is a candidate
  table row, and the bars vanish along with the block. Write `\lvert x\rvert` and
  `\lVert v\rVert`.
- **An underscore straight after a closing brace or parenthesis.** In
  `B^{\mathbf{X}_1,k}_{m}` the `_` after `}` can open markdown emphasis and the next
  one closes it; both are deleted and the formula collapses to `B^{\mathbf{X}1,k}{m}`.
  An underscore *inside a word* — `B_m`, `X_1`, `m_1`, `s_X` — is intraword and is
  safe. So put the subscript on the letter itself and write it before the
  superscript, the way the paper does: `B_{m}^{\mathbf{X},k}`, not
  `B^{\mathbf{X},k}_{m}`.
- **A backslash before punctuation.** `\[` and `\]` are markdown escapes producing
  the bare bracket. A one-line `\[ ... \]` is recognised before that happens; a
  multi-line one is not (rule 1). `$$` avoids the question.

A block that fails for one of these looks exactly like a block that failed for any
other reason — literal text. Diagnose by which characters are *missing* from what the
reader quotes back, not by rereading the LaTeX, which is usually correct.

## Checking your own reply

Before sending, scan for these, in rough order of how often they bite:

- A `\(` or `$$` whose content has no backslash in it anywhere.
- A `\(` glued to the preceding character.
- **Any `\(` at all in a right-to-left paragraph.** Search the reply for it: in Hebrew
  or Arabic prose every occurrence is a mistake, whatever it contains and wherever it
  sits on the line. Putting it alone on a line does not make it a display — that needs
  `$$...$$` and a blank line on each side.
- A multi-letter operator name written without a backslash: `ov`, `val`, `lev`.
- A Hebrew paragraph whose first letter or digit is Latin — it will be left-aligned.
- A `\[` whose `\]` is not on the same line: it does not render. Use `$$`, or put the
  whole display on one line.
- A vertical bar inside a formula, or an underscore straight after `}` or `)`.
- A macro from the paper's own style file inside a math span — `\cA`, `\cS`,
  `\bfT`, `\fg`, `\Z` — which fails the whole span. Search the reply for a
  backslash followed by one or two letters; every hit that is not a standard
  LaTeX command is one of these.
- A formula shown in a code span where the reader wanted it rendered.
- A math span sitting immediately against a code span — that breaks the parsing of
  everything after it, so the rest of the reply arrives as raw text. Keep command
  names in a code span of their own, and never write `\backslash` inside math.

If the reader tells you something did not render, do not paper over it by removing the
notation. Work out which of these it was, fix that, and say which one it was — the
reader is debugging their client alongside you, and the diagnosis is worth as much as
the corrected text.
