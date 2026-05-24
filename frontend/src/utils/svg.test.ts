import { describe, expect, it } from 'vitest'

import { createDefaultBannerConfig } from '@/types/banner'
import { fallbackRenderSvg, sanitizeUploadedSvg, svgToDataUri } from '@/utils/svg'

describe('svg utilities', () => {
  it('encodes SVG as an image data URI', () => {
    const uri = svgToDataUri('<svg><text>Hello</text></svg>')

    expect(uri).toContain('data:image/svg+xml')
    expect(uri).toContain('%3Csvg%3E')
  })

  it('escapes fallback SVG text', () => {
    const config = createDefaultBannerConfig()
    config.content.title = '<script>alert(1)</script>'

    const svg = fallbackRenderSvg(config)

    expect(svg).not.toContain('<script>')
    expect(svg).toContain('&lt;script&gt;alert(1)&lt;/script&gt;')
  })

  it('rejects unsafe uploaded SVG content', () => {
    expect(() => sanitizeUploadedSvg('<svg onload="alert(1)"></svg>')).toThrow('Unsafe SVG content')
  })
})

