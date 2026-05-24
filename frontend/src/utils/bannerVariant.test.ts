import { describe, expect, it } from 'vitest'

import { usePaletteSuggestions } from '@/composables/usePaletteSuggestions'
import { createDefaultBannerConfig, isBannerConfig } from '@/types/banner'
import { createRandomBannerVariant } from './bannerVariant'

describe('createRandomBannerVariant', () => {
  it('creates a valid visible variant without mutating the source config', () => {
    const config = createDefaultBannerConfig()
    const { suggestionsFor } = usePaletteSuggestions()
    const variant = createRandomBannerVariant(
      config,
      suggestionsFor(config),
      sequenceRandom([0.26, 0.1, 0.4, 0.5, 0.6, 0.2, 0.8, 0.3, 0.7, 0.4, 0.9, 0.1, 0.2, 0.6]),
    )

    expect(isBannerConfig(variant)).toBe(true)
    expect(variant).not.toBe(config)
    expect(variant.background.style).not.toBe(config.background.style)
    expect(variant.background.density).not.toBe(config.background.density)
    expect(variant.metadata.title).toBe('Git Banner variant')
    expect(config.background.style).toBe('wave')
    expect(config.background.density).toBe(5)
  })

  it('uses the random source so repeated clicks can produce different SVG inputs', () => {
    const config = createDefaultBannerConfig()
    const { suggestionsFor } = usePaletteSuggestions()
    const first = createRandomBannerVariant(config, suggestionsFor(config), () => 0.1)
    const second = createRandomBannerVariant(config, suggestionsFor(config), () => 0.8)

    expect(first.background.style).not.toBe(second.background.style)
    expect(first.background.density).not.toBe(second.background.density)
    expect(JSON.stringify(first)).not.toBe(JSON.stringify(second))
  })

  it('still creates a variant when no palette suggestion is available', () => {
    const config = createDefaultBannerConfig()
    const variant = createRandomBannerVariant(config, [], () => 0.99)

    expect(isBannerConfig(variant)).toBe(true)
    expect(variant.background.style).not.toBe(config.background.style)
  })
})

function sequenceRandom(values: number[]) {
  let index = 0
  return () => values[index++ % values.length]
}
