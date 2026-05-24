import { shallowRef } from 'vue'

import { renderSvg } from '@/api/bannerApi'
import type { BannerConfig } from '@/types/banner'
import { fallbackRenderSvg } from '@/utils/svg'

/** Manage live preview rendering while ignoring stale async responses. */
export function usePreviewRender() {
  const svg = shallowRef('')
  const error = shallowRef('')
  const isRendering = shallowRef(false)
  let latestRenderId = 0
  let activeController: AbortController | null = null

  /** Render the current config through the API and fall back locally if the backend is unavailable. */
  async function render(config: BannerConfig): Promise<string> {
    const renderId = latestRenderId + 1
    latestRenderId = renderId
    activeController?.abort()
    const controller = new AbortController()
    activeController = controller
    isRendering.value = true
    error.value = ''
    try {
      const rendered = await renderSvg(config, { signal: controller.signal })
      if (renderId === latestRenderId) {
        svg.value = rendered
      }
      return rendered
    } catch (renderError) {
      if (controller.signal.aborted && renderId !== latestRenderId) {
        return svg.value
      }
      const rendered = fallbackRenderSvg(config)
      if (renderId === latestRenderId) {
        svg.value = rendered
        error.value = renderError instanceof Error ? renderError.message : 'Render failed'
      }
      return rendered
    } finally {
      if (renderId === latestRenderId) {
        isRendering.value = false
        activeController = null
      }
    }
  }

  return {
    svg,
    error,
    isRendering,
    render,
  }
}
