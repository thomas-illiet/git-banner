import { describe, expect, it } from 'vitest'

import { usePaletteSuggestions } from '@/composables/usePaletteSuggestions'
import { createDefaultBannerConfig } from '@/types/banner'

describe('usePaletteSuggestions', () => {
  it('returns deterministic palette suggestions and applies one immutably', () => {
    const config = createDefaultBannerConfig()
    config.content.title = 'Terminal Matrix'
    const { suggestionsFor, applyPalette } = usePaletteSuggestions()

    const suggestions = suggestionsFor(config)
    const updated = applyPalette(config, suggestions[0])

    expect(suggestions).toHaveLength(4)
    expect(updated).not.toBe(config)
    expect(updated.theme.backgroundFrom).toBe(suggestions[0].theme.backgroundFrom)
    expect(config.theme.backgroundFrom).toBe('#111827')
  })
})

