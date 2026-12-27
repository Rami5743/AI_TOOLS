# AI_TOOLS

A [Claude Code](https://claude.ai/code) marketplace containing one plugin,
`ai-tools`, whose content is a set of skills: mainly for working on
mathematical papers written in LaTeX and for writing about them in chat, and
also for explainer videos, Hebrew narration, web pages and wikis.

**This repository is the authoritative copy of these skills.** A skill of the
same name installed in the user's own settings, or loaded from anywhere else,
is superseded by the copy here: where the two conflict, the file in this
repository is the one to follow. Each `SKILL.md` says so at the top, so the
rule travels with the file.

## Using the skills in Claude Code on the web

[This page](https://rami5743.github.io/AI_TOOLS/) has a prompt that adds the skills to your default cloud environment, so that every new session has them.

## Skills

Every skill in `skills/` has exactly one row here.
`.github/scripts/check_readme_skills.py` fails when one is missing or a row
names a skill that does not exist.

### Papers in LaTeX

| Skill | What it does |
| --- | --- |
| `process-paper` | Runs the whole finishing pass over a paper, stage by stage: correctness, notation, spelling, index and links, displays, references, and the structure subsection. |
| `strategy-audit` | Reviews the plan of a draft whose proofs are still missing: whether it can work, which conditions are redundant, what is genuinely missing. |
| `math-audit` | Audits a paper's mathematics without editing it: hunts for false statements and proof steps that do not follow, and adds a LaTeX report to the repository. |
| `clean-room-audit` | Runs the correctness audit from a stripped copy of the paper, by a fresh agent that has seen none of the author's notes or earlier reports. |
| `notation-consistency` | Audits the notation without editing the paper: symbols used for two things at once, objects defined twice, breaks of the paper's own conventions. |
| `fill-proofs` | Writes the proofs a paper leaves missing, one at a time, committing after each and skipping what it cannot prove. |
| `proof-by-cases` | Writes or restructures a proof as a split into cases, in the house format. |
| `proof-by-steps` | Writes or restructures a proof as a sequence of steps, in the house format, when a case split does not fit. |
| `find-citation` | Finds a published source for a statement and gets its text, open repositories first, so the statement can be cited instead of proved. |
| `fill-references` | Replaces the `??` placeholders that stand for a reference by the reference they were waiting for, and leaves every other `??` alone. |
| `fix-spelling` | Corrects spelling, typos and grammar where the correction is certain, and reports everything uncertain instead of guessing. |
| `tex-displays` | Audits and repairs display formulas in place: re-breaks overflowing displays, merges chains into a single `align`, adds `\overset` justifications. |
| `index-notations` | Marks every global notation and concept with the project's index macros (`\mdef` / `\tdef`) so the index covers exactly what the paper defines. |
| `link-notations` | Makes every occurrence of a marked notation an invisible link to where it is defined. |
| `structure-of-the-paper` | Writes, or brings into agreement, the "Structure of the paper" subsection of the introduction. |
| `sync-style-file` | Brings a paper's copy of the shared style file `MyCommA.sty` up to the most advanced copy among the other repositories, by merging. |

### Writing in chat and prose

| Skill | What it does |
| --- | --- |
| `math-in-chat` | How to write mathematical notation in a chat reply so that it actually renders — including inside right-to-left text. |
| `mixed-language-chat` | How to write a chat reply that mixes Hebrew with Latin-script file names, commands and terms, so that the direction and alignment come out right. |
| `hebrew-terminology` | What to call a technical concept in Hebrew: the accepted term only when certain of it, otherwise transliterate or describe — never invent a translation. |
| `no-process-talk` | Keeps the making of a thing out of the thing: no sentence in reader-facing text that answers a question only the makers asked. |

### Video and audio

| Skill | What it does |
| --- | --- |
| `manim-video` | Turns a narration script into an animated explainer video rendered with Manim, from cutting it into scenes to joining the rendered scenes. |
| `hebrew-tts` | Makes a speech engine read Hebrew right: IPA with stress for Azure's Hebrew voices, timed to the subtitles, fixed word by word by ear. |
| `recorded-narration` | Puts the user's own recorded narration into such a video: sorts the recordings into scenes, re-times each scene to the speech, shows the user in the first and last scene, and builds the whole video in their voice. |

### Web pages and wikis

| Skill | What it does |
| --- | --- |
| `bilingual-page` | Makes a web page Hebrew and American English, with buttons that show each language's flag and own name, a direct address for each language, and Hebrew as the default. |
| `wiki-family-tree` | Builds or restyles a Hebrew-Wikipedia family tree with the `{{תרשים}}` templates: toolbar parts with rounded junctions, background colours by field, a legend subpage, years, and a compact layout. |
| `wikitext-files` | Saves wikitext — a Wikipedia page, template or table source — in a `.txt` file, with nothing in it but the markup, so it can be pasted straight into the wiki editor. |
| `heavy-computations` | How to run a long computation: in a session of its own, built so that it can be stopped every few minutes without losing work, and never stopped in a way that deletes work unless you say so. |

## Using it from another repository

Add the marketplace and enable the plugin in the consuming repo's
`.claude/settings.json`, and every session in that repo gets these skills
automatically:

```json
{
  "extraKnownMarketplaces": {
    "ai-tools": {
      "source": {
        "source": "github",
        "repo": "Rami5743/AI_TOOLS"
      }
    }
  },
  "enabledPlugins": {
    "ai-tools@ai-tools": true
  }
}
```

Commit that file and the skills load for anyone who opens a session in that
repository — no per-machine install step.

To use it interactively instead, from any directory:

```bash
claude plugin marketplace add Rami5743/AI_TOOLS
claude plugin install ai-tools@ai-tools
```

## Contributing

See [CLAUDE.md](CLAUDE.md) for the procedure for adding a skill.
