import { exportSvg } from '@/api/bannerApi'
import type { BannerConfig } from '@/types/banner'
import { downloadBlob, downloadText, slugify } from '@/utils/svg'

/** Provide SVG and JSON export actions for the active banner config. */
export function useExport() {
  /** Download the rendered SVG from the backend using the banner title as filename. */
  async function downloadSvg(config: BannerConfig): Promise<void> {
    const blob = await exportSvg(config)
    downloadBlob(blob, `${slugify(config.metadata.title || config.content.title)}.svg`)
  }

  /** Download the editable banner config as a JSON preset snapshot. */
  function downloadConfig(config: BannerConfig): void {
    downloadText(JSON.stringify(config, null, 2), `${slugify(config.metadata.title)}.banner.json`)
  }

  return {
    downloadSvg,
    downloadConfig,
  }
}
