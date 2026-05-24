import { shallowRef } from 'vue'

import { renderSvg } from '@/api/bannerApi'
import type { Preset } from '@/types/banner'

interface UsePresetPreviewsOptions {
  concurrency?: number
}

/** Pre-render preset thumbnails without flooding the API with all presets at once. */
export function usePresetPreviews(options: UsePresetPreviewsOptions = {}) {
  const previewSvgs = shallowRef<Record<string, string>>({})
  const concurrency = Math.max(1, options.concurrency ?? 6)

  /** Render preset SVG previews with bounded concurrency and preserve failures as placeholders. */
  async function preloadPresetSvgs(presets: Preset[]): Promise<void> {
    const nextPreviews: Record<string, string> = {}
    let cursor = 0

    async function renderNextPreset(): Promise<void> {
      while (cursor < presets.length) {
        const preset = presets[cursor]
        cursor += 1
        try {
          nextPreviews[preset.id] = await renderSvg(preset.config)
        } catch {
          nextPreviews[preset.id] = ''
        }
      }
    }

    await Promise.all(
      Array.from({ length: Math.min(concurrency, presets.length) }, () => renderNextPreset()),
    )
    previewSvgs.value = nextPreviews
  }

  return {
    previewSvgs,
    preloadPresetSvgs,
  }
}
