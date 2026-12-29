import { test, expect } from 'claude-code/testing'

const SECTION_ID = 'ai-tools:prose-style'

const FACTS = {
  model: 'claude-opus-5',
  promptModel: 'claude-opus-5',
  surfaces: [],
  tools: [],
  outputStyle: null,
  traits: [],
} as const

/** Stands for the engine's own composition, which the test sits beneath. */
const ENGINE_SECTIONS = [{ id: 'intro', text: 'You are Claude Code.', scope: 'shared' as const }]

test('the prose style rule is the last section of the system prompt', async ($, on) => {
  on('prompt.compose', () => ({ sections: ENGINE_SECTIONS }))

  const { sections } = await $.prompt.compose(FACTS)
  const ours = sections.filter((section) => section.id === SECTION_ID)

  expect(ours).toHaveLength(1)
  expect(ours[0]!.scope).toBe('session')
  expect(ours[0]!.text).toContain('semicolon')
  expect(ours[0]!.text).toContain('Writing Hebrew')
  expect(ours[0]!.text).toContain('inline math span')
  expect(ours[0]!.text).toContain('Saying what you are doing')
  expect(ours[0]!.text).toContain('must be clickable')
  expect(ours[0]!.text).toContain('Reply to the user in Hebrew')
  expect(ours[0]!.text).toContain('Git branches')
  expect(ours[0]!.text).toContain('Models of agents')
  expect(ours[0]!.text).toContain('Missing software')
  expect(ours[0]!.text).toContain('install it and carry on')
  expect(ours[0]!.text).toContain('never stopped in a way that deletes work')
  expect(sections[sections.length - 1]!.id).toBe(SECTION_ID)
})

test('a bare system prompt is left as it is', async ($, on) => {
  on('prompt.compose', () => ({ sections: ENGINE_SECTIONS }))

  const { sections } = await $.prompt.compose({ ...FACTS, traits: ['bare'] })

  expect(sections.some((section) => section.id === SECTION_ID)).toBe(false)
})

test('the rule is not added twice when a section below already carries it', async ($, on) => {
  on('prompt.compose', () => ({
    sections: [
      ...ENGINE_SECTIONS,
      { id: SECTION_ID, text: 'already here', scope: 'session' as const },
    ],
  }))

  const { sections } = await $.prompt.compose(FACTS)

  expect(sections.filter((section) => section.id === SECTION_ID)).toHaveLength(1)
})
