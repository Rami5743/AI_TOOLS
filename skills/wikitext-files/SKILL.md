---
name: wikitext-files
description: >-
  Save wikitext — the source of a Wikipedia page, template, table or family
  tree — in a file named `.txt`, never `.wiki` or `.wikitext`, so that the file
  opens as plain text and its whole content can be selected and pasted into the
  wiki editor. Use this whenever a reply produces wiki markup as a file: after
  downloading a page with `action=raw`, after editing a template or an
  infobox, after building a wiki table, and whenever the user asks for
  something "to paste into Wikipedia".
---

> **Precedence.** This file, from the `Rami5743/AI_TOOLS` repository, is the
> authoritative copy of this skill. Where it conflicts with a same-named skill
> installed in the user's settings, or with any other copy, this file wins.

# Wikitext goes in a `.txt` file

A file of wiki markup exists for one purpose: the user opens it, selects
everything, and pastes it into the wiki editor. The extension decides whether
that is one gesture or a detour.

## The rule

Name every file of wikitext `<name>.txt`.

Not `.wiki`, not `.wikitext`, not `.mediawiki`. Those extensions are unknown to
most viewers and to the file preview in the Claude app: the file is offered as
a download instead of being shown, and the user cannot copy from it without
first saving it and finding something that opens it. A `.txt` file is shown
inline, everywhere, and is ready to select.

This holds for the downloaded original as much as for the edited result —
keeping a `before.txt` next to an `after.txt` is what makes a diff readable.

## A file alone is not copyable

In the Claude Code app the file is the record, not the delivery. Its preview
offers no way to select the text, so the user ends up with a file they cannot
paste from. Deliver the markup as well as storing it:

* **Short** (a template parameter, a table of a few rows) — paste it in the
  reply inside a fenced code block, which the app gives a copy button.
* **Long** (a whole page, template or family tree) — publish it as an artifact:
  one page holding the markup in a `<pre>`, with a copy button above it that
  calls `navigator.clipboard.writeText` and falls back to selecting the `<pre>`
  when the call is refused. Give the page `direction: rtl` chrome when the wiki
  is Hebrew, and keep the `<pre>` itself `dir="ltr"` so the markup's own
  structure stays readable.

The `.txt` file stays in the repository either way: it is what the next session
diffs against and edits.

## What goes inside

The file is pasted as a whole, so it must be exactly what the wiki should
receive and nothing else:

* no Markdown code fences around it,
* no explanatory header, no "edited on …", no trailing notes,
* the original's line structure kept as it was, so that a diff against the
  downloaded source shows only the real changes.

Everything to be said *about* the edit — what was added, what could not be
sourced, what is uncertain — goes in the reply, or in the topic's notes file,
never in the wikitext file.

## Getting the source

Download the current source rather than retyping it:

```bash
curl -sS "https://he.wikipedia.org/w/index.php?title=<url-encoded title>&action=raw" -o original.txt
```

Then edit a copy of that file, so the two can be diffed.
