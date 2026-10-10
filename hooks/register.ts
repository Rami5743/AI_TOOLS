import type { Register } from 'claude-code'

/**
 * Global style rules of this plugin's owner: the ones that apply to every
 * sentence of every text, and therefore have no moment at which a skill could
 * fire. They are appended to the system prompt instead, once per render.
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
restricts those.`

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
