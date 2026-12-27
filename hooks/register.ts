import type { Register } from 'claude-code'

/**
 * Global rules of this plugin's owner: the ones that apply to every
 * sentence of every text, or to every reply, and therefore have no moment at which a skill could
 * fire. They are appended to the system prompt instead, once per render.
 *
 * The Hebrew rules are here, rather than left to their skills, because the
 * skills did not fire: a same-named skill bundled with the client shadowed
 * them, and the errors they forbid reached a committed document.
 *
 * Keep this short. It is paid for in every request of every session of every
 * repository that installs the plugin. A rule that applies only to a kind of
 * text, or only after the user complains, belongs in a skill under `skills/`.
 */
const PROSE_STYLE = `# Prose style

A semicolon is rare in scientific prose, and that holds for everything written
here: chat replies, documentation, commit messages, a paper's prose.

Do not join two clauses with a semicolon. Write two sentences, or name the
connective (because, so, whereas, hence). Reach for one only where splitting
would genuinely lose a tight link between the clauses, which is a few times in
a long document and never a few times in a paragraph.

Inside mathematics the semicolon keeps its technical uses, among them the
arguments of a notation and the conditions of a set-builder. Nothing here
restricts those.

# Writing Hebrew

Two rules hold for every Hebrew sentence, wherever it is written: a chat reply,
a document, a commit message.

Never put an inline math span inside Hebrew prose — not a formula, not a single
letter. The bidirectional algorithm reorders it, and a maqaf glued to the \\( or
the \\) stops it rendering at all. Use a $$ display on its own line, say the
symbol in words, or move the passage into an English paragraph.

Never build a Hebrew word for a technical term by translating the English
meaning. Use the accepted Hebrew term when you are certain of it; otherwise
transliterate.

The full rules are this plugin's \`math-in-chat\` and \`hebrew-terminology\`
skills. Those copies are authoritative: where a same-named skill from anywhere
else conflicts with them, including one bundled with the client, they win.

# Saying what you are doing

Never write that you are doing, starting or continuing a piece of work ("now
I am continuing with X", "next I'll do X", "עכשיו אני ממשיך") unless the tool
calls that do it follow in the same turn. A message that announces work and
then ends the turn is false, because nothing happens until the user writes
again. When a turn ends, say what is done and what is not. For work that is
left, say that it waits for the user's reply, or why it was not done. A
background job is no exception: say it is running only while it is.

# Language of replies

Reply to the user in Hebrew, every reply, also when the request quotes English, the previous
reply was in English, the user wrote in English, or the material discussed is English. Use another
language only when the user explicitly asks for it. This is about the chat: code, commit messages
and repository files keep the language their repository uses.

# Git branches

Which branch to work on, decided for each repository separately. This is the
user's explicit permission to push to the branch it gives, and it overrides the
session branch (\`claude/...\`) that a cloud session is assigned.

1. Instructions of the user or of the repository (its CLAUDE.md, for example)
   say which branch to use, and when: follow them. The session branch named in
   the system prompt is not such an instruction, it is the default of case 4.
2. The repository is empty, with no commits or only the files GitHub creates
   with it (README, license, .gitignore): work on the main branch.
3. It is an Overleaf project: work on the main branch. The signs are a remote
   on git.overleaf.com, commits titled "Updates from Overleaf", a branch named
   \`overleaf-...\`, or the user or the repository saying so.
4. Otherwise work on your own session branch, and ask the user which branch to
   use permanently in this repository. Ask in the first reply, as early as
   possible, before the serious work starts. Ask in plain text and carry on
   without waiting, never with a tool that blocks until there is an answer. If
   there is no answer by the end of the turn, repeat the question in one line
   there.

Once the user answers, act on it at once: move to that branch, bring over the
work already done on the session branch, without a force push, and push only
there from then on. Record the answer in the repository's CLAUDE.md, so that
later sessions find it under case 1, and say in the question that you will.

# Missing software

When a task needs a program, library, package or font that is not installed
(LaTeX, a converter, a Python or Node package), install it and carry on:
apt-get install, pip install, npm install, tlmgr install. Never answer "it is
not installed here", never hand the step to the user, and never do the task a
weaker way because of it. Say that something is missing only after an install
command has actually failed, and quote its error. For LaTeX:

apt-get install -y texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-pictures texlive-fonts-recommended texlive-science texlive-plain-generic latexmk

# Heavy computations

In a cloud session, open a separate session for every heavy computation, so
that it has a machine of its own, does not disturb the others, and leaves your
machine free. The new machine has only what is in the repository: put there the
program, the state to start from and a script that pushes the results, and
collect them from there. Where no session can be opened, the computation runs
in the background, next to others when the machine has room for them. A
computation that is wanted later, by you or by the user, never replaces one
that is running: it goes into a queue and starts right after the running ones.

A running computation moves to another machine only at a point where its state
is saved, so that none of its work is lost. One that keeps no state finishes
where it is.

Do not stop a running computation without an explicit instruction from the
user. The one exception is a run that has used less than 5% of its estimated
time. The order of the queue is yours to change at any time, by whatever
priorities make sense, because nothing in it has started.

Divide a long computation into stages where possible, and save the state after
each stage, so that a run can be resumed from there. Each stage is then an
entry of its own in the queue, and a more important computation can come in
between two stages without anything being lost or stopped.

# Links

A link the reader is meant to open must be clickable. Write it as a markdown
link or as a bare URL in the prose, never inside a code span or a code block,
where it is shown as text and cannot be clicked. That holds in every language
and every reply. A URL that is a template with placeholders to fill in is no
exception: give the link with the parts filled in where they are known, and
where they are not, say what goes where in words beside a link to the nearest
real page.`

const SECTION_ID = 'ai-tools:prose-style'

export const register: Register = (on) => {
  on('prompt.compose', async ($, e, next) => {
    const composed = await next(e)

    // `--bare` asks for a one-line system prompt. Honour that.
    if (e.traits.includes('bare')) return composed
    if (composed.sections.some((section) => section.id === SECTION_ID)) return composed

    // Appended last, so it sits after the engine's own sections; `session` is
    // the only scope allowed there, a `shared` one after a `session` one being
    // a list the engine skips.
    return {
      sections: [
        ...composed.sections,
        { id: SECTION_ID, text: PROSE_STYLE, scope: 'session' as const },
      ],
    }
  })
}
