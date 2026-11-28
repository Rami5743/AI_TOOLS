---
name: bilingual-page
description: >-
  Makes a web page Hebrew and American English, with two buttons to switch —
  each a flag beside the language's own name — a direct address for each
  language (the bare address is Hebrew, ?lang=en is English) and Hebrew as the
  default. Use whenever a page is to be
  made bilingual, an English (or Hebrew) version is to be added to a page, a
  language switch or flags are to be added, or a page that shows both languages
  at once is to show one at a time — "make the page bilingual", "add English",
  "דף דו לשוני", "כפתורי שפה", "add a language toggle".
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# A Hebrew and English page

## What the page does

- Two buttons, Hebrew first, switch the language in place: no reload, so
  scroll position and anything the visitor typed survive. Each button is a
  flag and the name of its language written in that language: the Israeli
  flag with `עברית`, the American flag with `English`. The names never
  change with the page's language — a visitor looking for their language
  reads it in their language.
- Every language has its own address. The bare address is Hebrew;
  `?lang=en` is English; `?lang=he` is accepted and means Hebrew. Switching
  rewrites the address with `history.replaceState`, so what is in the bar can
  be copied and sent. `#en` is also read as English, because some older
  pages of the owner switched by hash.
- The address alone decides the language. Nothing is remembered in
  `localStorage`: a link someone sends opens in the language it names, and the
  bare address is always Hebrew.
- The English is American English, because the flag is American: see
  below.
- Each version is in one language, as far as that goes without forcing it:
  see "One language per version" below.
- Only one language is visible at a time. The whole page turns: `lang` and
  `dir` on `<html>`, the title, the alignment, the order of a flex row.
- Without JavaScript the page is Hebrew and complete.

## The recipe

[`assets/lang-switch.html`](assets/lang-switch.html) holds the three pieces,
each labelled with where it goes: a script for `<head>` right after
`<title>`, a block for `<style>`, and the flag switch for `<body>`. Copy them
as they are. The flags are inline SVG, never emoji: Windows draws the flag
emoji as the two letters `IL` and `US`.

Then mark up the content.

**Every text twice.** Each piece of text the visitor reads is written as two
siblings, `data-l="he"` and `data-l="en"`; the stylesheet hides the one that
does not match. Put `lang="en-US"` on the English one as well, for screen
readers, spell checkers and hyphenation; the script sets `<html lang>` to `he`
or `en-US` to match.

```html
<h1><span data-l="he">דף הגיטהב של רמי</span><span data-l="en" lang="en-US">Rami's GitHub page</span></h1>
<p data-l="he">שלום, …</p>
<p data-l="en" lang="en-US">Hello, …</p>
```

Pair at the smallest element that holds the whole sentence: a paragraph pairs
as two paragraphs, a label inside a button as two spans. Never split one
sentence across several pairs, since word order differs between the two
languages.

**What is written once.** Anything that is the same in both languages stays
single: code, file and repository names, numbers, a proper name with no
Hebrew form, an image. Mark each such element `translate="no"`, as described
under "One language per version". An attribute cannot be hidden the way an element is, so
an image's `alt` is written once, in Hebrew.

**The title.** Put both on `<html>`: `data-title-he="…"` and
`data-title-en="…"`; leave the Hebrew one in `<title>` for the no-script case.
The script swaps `document.title`.

**Links to pages that have their own English.** Give such a link
`data-href-en` with the address of its English version (`…/?lang=en`, or
`…/#en` for a page that switches by hash); the script swaps `href` with the
language. Check each target before adding it. A target with no English keeps
one `href`.

**Alternate addresses.** In `<head>`, so search engines pair the two:

```html
<link rel="alternate" hreflang="he" href="https://example.github.io/page/">
<link rel="alternate" hreflang="en-US" href="https://example.github.io/page/?lang=en">
<link rel="alternate" hreflang="x-default" href="https://example.github.io/page/">
```

## Direction

The page flips between right to left and left to right, so the stylesheet must
not assume either.

- Use logical properties: `margin-inline-start`, `padding-inline-end`,
  `inset-inline-start`, `border-inline-start`, `text-align: start`. Search the
  stylesheet for `left` and `right` and replace each one that is about reading
  direction.
- Remove every `direction: ltr` and every `text-align: left/right` that was
  there to make English text sit right inside a Hebrew page. Those were
  patches for showing both languages at once; with `dir` on `<html>` they now
  push the text the wrong way in one of the two languages.
- A Latin token inside Hebrew text (a file name, a command) goes in `<bdi>`,
  or a `<code>` with `unicode-bidi: isolate`, so its neutral characters do not
  take the paragraph's direction.
- Arrows and chevrons that point "forward" must flip:
  `html[dir="rtl"] .forward { transform: scaleX(-1); }`.
- Put the flag switch in a top bar with `justify-content: flex-end`. It then
  sits at the left in Hebrew and at the right in English, the inline end of
  each.

## One language per version

The guiding rule: **each version of the page is monolingual as far as
possible, and nothing is translated by force.**

- In the Hebrew version every name, heading, label and caption is Hebrew
  wherever Hebrew has a natural way to say it: a page called "Prince of
  Persia, Reconstructed" is `הנסיך הפרסי, משוחזר`, "Stack Machine" is
  `מכונת מחסנית`, "GitHub page" is `דף הגיטהב`.
- What has no natural Hebrew form stays as it is: the name of a program or a
  library (`Manim`), a product or game known only by its English name, code,
  file names, repository names, commands. Do not coin a Hebrew word for it,
  and do not transliterate a name nobody writes in Hebrew letters (the
  `hebrew-terminology` skill decides the borderline cases).
- The same holds the other way: no Hebrew in the English version except the
  `עברית` on its own button.
- Every Latin-script run left in the Hebrew version, and every Hebrew run
  left in the English one, sits in an element marked `translate="no"`. That
  attribute is the record that the word was kept on purpose; the check below
  fails on any foreign-script text that is not so marked. Code elements
  (`code`, `kbd`, `samp`) and the language switch count as marked.
- Mark each foreign word separately, not a run of them: in "ק, ו, פ and ט"
  each letter is its own element, so the English `and` is not tagged as
  Hebrew. The stylesheet isolates every `translate="no"` element, which keeps
  the commas between them in reading order; without it the list comes out
  reversed.

```html
<span class="name"><span data-l="he">סקיל ליצירת סרטוני הסבר עם <span translate="no">Manim</span></span><span data-l="en" lang="en-US">A skill for making explainer videos with Manim</span></span>
<span class="repo" translate="no">AI_MANIM</span>
```

## Writing the two texts

Each text is written in its own language, not translated word for word.

The English is **American English**, everywhere on the page, to match the
flag:

- spelling: `color`, `center`, `organize`, `analyze`, `program`, `catalog`,
  `gray`, `license` (noun and verb), `traveled`, `modeling`;
- vocabulary: `math`, `apartment`, `cell phone`, `fall` (the season);
- punctuation: double quotation marks, with a period or comma inside them;
- dates: `November 28, 2026`; numbers with a period for the decimal point.

Before publishing, search the English for the British forms
(`colour`, `centre`, `-ise`, `-yse`, `-ogue`, `grey`, `travelled`, `maths`)
and replace each one. For
technical terms in Hebrew follow the `hebrew-terminology` skill: the accepted
term only when certain of it, otherwise transliterate. The English is no
longer than the Hebrew and says the same; a sentence that exists in only one of
them is a bug the check below will not find, so read the two side by side once.

## Check

Run [`scripts/check_bilingual.js`](scripts/check_bilingual.js) against the
file or the published address:

```bash
node skills/bilingual-page/scripts/check_bilingual.js path/to/index.html
```

It loads the page bare, with `?lang=en` and with `#en`, clicks both flags, and
checks: the language and direction of each address, and that English is
marked `en-US`; that each button shows the name of its language; that every
Hebrew text has an English twin; that no Latin-script text shows in the
Hebrew version, and no Hebrew in the English one, outside `translate="no"`; that nothing of the other language is visible; that the
title changes; that the flags switch in place and rewrite the address; that
`aria-pressed` follows; that neither language scrolls sideways at phone width;
and that no script error was thrown. Then take one screenshot of each language
in light and in dark mode and look at them.
