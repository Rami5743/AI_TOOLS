# AI_TOOLS

This repository is a **Claude Code marketplace** whose entire content is a
single **plugin** made of **skills**, plus one small hooks module. There is no
application code here — a change to this repo is almost always adding, editing
or removing a skill.

## Loading these skills into a cloud session

The owner's standing instruction is that a cloud session uses the skills and
the always-on rules (`hooks/`) of this repository.

**The normal way.** The owner's default cloud environment has a setup script
that runs before Claude starts, in every session, whatever its repositories:

1. It takes the session's checkout of this repository if there is one, and
   otherwise clones the public repository into `/opt/ai_tools`.
2. It installs that copy as a plugin at user scope
   (`claude plugin marketplace add <dir> && claude plugin install ai-tools@ai-tools`),
   which brings the skills.
3. It copies the text of `PROSE_STYLE` in `hooks/register.ts` into
   `~/.claude/CLAUDE.md`, between the markers `<!-- ai-tools rules -->` and
   `<!-- /ai-tools rules -->`. This is needed because a cloud session, where
   the organization manages Claude Code, skips the `prompt.compose` hook of a
   plugin the user installed: the plugin's skills load there, its always-on
   rules do not.

So every session has everything from its first turn. Check with
`claude plugin list` (it shows `ai-tools@ai-tools` at user scope) and with
`~/.claude/CLAUDE.md` (it holds the rules).

Anyone else uses `setup/cloud-setup.sh`, installed through the prompt on the
Pages page `index.html` (https://rami5743.github.io/AI_TOOLS/). It does the
same with the public repository, and leaves out the sections "Language of
replies", "Git branches" and "Models of agents", which are the owner's own.

Both scripts find the rules by the literal `` const PROSE_STYLE = ` `` and the
closing backtick at the end of a line, and `cloud-setup.sh` also by the headings
`# Language of replies`, `# Git branches` and `# Models of agents`. Keep that constant's name and
shape and those headings, or change both scripts in the same step. The page is bilingual and follows the
`bilingual-page` skill: run its check after changing the page.

**When it did not run** (another environment, or `claude plugin list` shows no
`ai-tools`): read the skills you need from `skills/` of a checkout (attach
`Rami5743/AI_TOOLS` with `add_repo` and `access: "read"` if the session has
none), read the rules in `hooks/register.ts` and follow them, and tell the user
in one line that they were not loaded automatically.

## Layout

```
.claude-plugin/
  marketplace.json   # marketplace manifest: lists the one plugin, source "./"
  plugin.json        # plugin manifest: name, version, "skills": ["./skills"]
hooks/
  hooks.json         # names the one hooks module
  register.ts        # function hooks: the owner's always-on style rules
  register.test.ts   # run by `claude plugin test .`
skills/
  <skill-name>/
    SKILL.md         # required: YAML frontmatter + body
    ...              # optional: references/, scripts/, assets/
.github/
  scripts/sync_manim.py   # keeps skills/manim-video, hebrew-tts and recorded-narration identical with AI_MANIM
  scripts/check_readme_skills.py   # README.md lists every skill exactly once
  workflows/readme-skills.yml      # runs that check on every push
README.md            # for people browsing the repo: one row per skill
index.html           # GitHub Pages: how anyone adds these skills to Claude Code on the web
.nojekyll            # serve the repository as is, without Jekyll
setup/cloud-setup.sh # the general setup script that page installs
```

The owner's library of references (`sources.bib`, the PDFs and their catalog),
which `find-citation` reads first, is not here: it is the private repository
`Rami5743/bibliography`, because its PDFs are copyrighted. Never add a PDF of
a book or a paper to this repository, so that it can stay public.

The repo is both the marketplace and the plugin: `marketplace.json` points at
`"source": "./"`, so the plugin is the repository root, `plugin.json` picks up
every directory under `skills/`, and `hooks/hooks.json` is found by its path
alone — no manifest field names it.

## Adding a new skill

1. Create `skills/<skill-name>/SKILL.md`. The directory name is the skill name:
   lowercase, words separated by hyphens, and it must equal the `name` in the
   frontmatter.

2. Write the frontmatter. Only `name` and `description` are required:

   ```markdown
   ---
   name: my-skill
   description: What the skill does, and — most importantly — WHEN Claude should
     use it. Include the phrasings a user would actually say. This string is the
     only part of the skill Claude sees before deciding to invoke it, so it is
     the whole trigger.
   ---

   # My skill

   The instructions Claude should follow once the skill fires.
   ```

3. Put anything long in side files next to `SKILL.md` (`references/`,
   `scripts/`, `assets/`) and link to them from the body. Only the body of
   `SKILL.md` is loaded when the skill fires; the frontmatter `description` is
   loaded in *every* session, so keep it to what is needed to trigger.

4. Add the skill's row to the Skills table in `README.md`, in the group it
   belongs to: the name in backticks, then one sentence saying what it does.
   The table is the only catalog a person browsing the repository sees, and a
   partial one misleads, because it reads as complete.

5. Bump `version` in `.claude-plugin/plugin.json` (and the mirrored
   `metadata.version` in `.claude-plugin/marketplace.json`). Consumers pull by
   git ref, so an unbumped version makes updates invisible.

6. Validate — all three of these must pass:

   ```bash
   claude plugin validate .                            # marketplace manifest
   claude plugin validate skills --strict              # every SKILL.md
   claude plugin validate .claude-plugin/plugin.json   # plugin manifest
   ```

   The first and the third are deliberately not `--strict`. Both of them reach
   the plugin root, and both warn that this repo's `CLAUDE.md` "is not loaded as
   project context" — true for a repo that *consumes* the plugin, but this
   `CLAUDE.md` is for whoever works *in this* repo, so the warning is expected.
   `--strict` turns it into a failure. That is the only warning about this
   repository any of the three may produce. The first and the third also read
   `hooks/hooks.json` and report which events the module hooks.

   The first and the third additionally print a block of **plugin directory
   checks**. Those are about submitting the plugin to the public catalog, not
   about this repository: they do not change the result, they fail the command
   only under `--profile directory`, and this plugin is not submitted anywhere
   — consumers pull it by git ref. Two of them are expected and are to be left alone:
   `LICENSE_MISSING` and `ICON_MISSING`. Anything else in that block is new
   and worth reading once.

   When the change touched `hooks/`, also run the tests:

   ```bash
   claude plugin test .
   ```

   Then check the README table; this must print that `README.md` lists every
   skill:

   ```bash
   python3 .github/scripts/check_readme_skills.py
   ```

7. Check the inventory and the token cost the new skill adds to every session:

   ```bash
   claude plugin marketplace add ./
   claude plugin install ai-tools@ai-tools
   claude plugin details ai-tools@ai-tools     # lists skills + always-on tokens
   claude plugin uninstall ai-tools@ai-tools   # clean up afterwards
   claude plugin marketplace remove ai-tools
   ```

8. Commit and push to `main`. Consuming repos pick the skill up on their next
   session; nothing else has to be released.

   Work directly on `main`, also when the session was started with a feature
   branch assigned to it: the owner of this repo has asked for all work to go
   to `main`. Do not open a feature branch or a pull request unless asked.

## The hooks module

`hooks/register.ts` carries the rules that apply to **every sentence of every
text** — today, how rarely a semicolon may appear in prose. Such a rule has no
moment at which it could fire, so a skill is the wrong shape for it: a skill's
body is loaded only once it is invoked, and by then the sentence is written.
The module appends the rules to the system prompt as one section, on the
`prompt.compose` event, once per request.

A rule belongs here only if **all** of these hold:

- it applies to every kind of text, not to a genre (a paper, a commit message)
  and not only after the user complains
- it is short. The section is paid for in every request of every session of
  everyone who installs the plugin
- it cannot be stated as a trigger. Anything with a trigger is a skill

Everything else is a skill under `skills/`. When in doubt, write the skill.

The one exception is a rule of conduct the owner has asked to hold in every
session, because a skill carrying it was not invoked at the moment it was
needed: saying what you are doing, installing missing software instead of
reporting it missing, choosing the git branch to work on, and choosing the
model an agent runs on. Such a rule also goes here, short.

Edit the section text in `hooks/register.ts`, keep `hooks/register.test.ts`
passing, and bump the version as for a skill.

## The mirrored skills: manim-video, hebrew-tts and recorded-narration

`skills/manim-video/`, `skills/hebrew-tts/` (the spoken Hebrew narration of
such a video) and `skills/recorded-narration/` (the user's own recorded
narration put into such a video) exist, identical, in two repositories: this
one and `Rami5743/AI_MANIM`, a plugin holding those three skills, with a page
about manim-video. Either copy may be edited, from any session.

**Rule: every change to `skills/manim-video/`, `skills/hebrew-tts/` or
`skills/recorded-narration/` is synced to the other repository in the same
session, before the work is reported done.** Nothing
does it automatically. Do steps 1–8 above as for any skill, then:

```bash
python3 .github/scripts/sync_manim.py             # sync, and push both
python3 .github/scripts/sync_manim.py --check     # must print "in sync"
```

The script uses the session's own git access. If this session cannot push to
`Rami5743/AI_MANIM`, attach it (in a cloud session, with the `add_repo`
tool); if that is refused, tell the user the copies now differ, and why.

What the script does:

- if only one copy changed since they last agreed, it is copied to the other;
- if both changed, their edits are merged three ways, and the merge goes to
  both;
- if both changed the same lines, nothing changes and it exits with an error.
  Show the conflict to the user; merge by hand in either copy, push, and run
  it again.

Each commit it makes bumps the patch version of the plugin it commits to, as
step 5 above requires. Never edit the other repository's copy by hand to help
the sync, and never copy a whole directory over the other one: that drops
whatever was edited there since the last sync.

`sync_manim.py` is the same file in both repositories but is **not** carried
by the sync: a change to it is made by hand in both.

`Rami5743/AI_MANIM` also holds the skill's public page (`index.html`, in
Hebrew and English): what the skill does and needs, how to write a script, and
a ready prompt. A change to the skill that changes any of those (the script
format, where it runs, how to get it) is a change to that page too, in the
same session.

## Changing what a skill does

When an edit changes what a skill is for (its `description`, not just its
wording), rewrite its row in `README.md` to match, in the same commit.

## Removing or renaming a skill

Delete or rename the directory, the `name` in its frontmatter *and* its row in
`README.md` together — the three must stay equal. Bump the version, re-run the
three validations and the README check.

## Rules

- No skill directory without a `SKILL.md`.
- `name` in the frontmatter == the directory name, always.
- Never add a second plugin manifest. This repo is one plugin; new capability
  is a new skill under `skills/`, not a new plugin.
- Every skill has exactly one row in the Skills table of `README.md`, and
  every row there names a skill. `.github/scripts/check_readme_skills.py`
  checks it; run it before every commit that touches `skills/`. The workflow
  `.github/workflows/readme-skills.yml` runs it again on every push, so a
  missed row shows as a failed check on GitHub.
- Do not commit anything that is not part of a skill, the hooks module, a
  manifest, the general setup script (`setup/cloud-setup.sh`), the Pages page
  (`index.html`, `.nojekyll`), the manim-video sync
  (`.github/scripts/sync_manim.py`), the README check
  (`.github/scripts/check_readme_skills.py` and
  `.github/workflows/readme-skills.yml`), `README.md`, or `.gitignore`.
- One hooks module, named by `hooks/hooks.json`. New always-on behaviour is a
  hook added inside `register.ts`, not a second module.
