import { describe, expect, it } from 'vitest'

import { createDefaultBannerConfig, isBannerConfig } from './banner'

describe('isBannerConfig', () => {
  it('accepts the editable default config shape', () => {
    expect(isBannerConfig(createDefaultBannerConfig())).toBe(true)
  })

  it('rejects unknown JSON that would break the editor state', () => {
    expect(isBannerConfig(null)).toBe(false)
    expect(isBannerConfig({ content: { title: 'Missing sections' } })).toBe(false)
    expect(isBannerConfig({
      ...createDefaultBannerConfig(),
      rightWidget: {
        kind: 'zip',
        title: 'invalid',
        lines: [],
      },
    })).toBe(false)
  })
})
