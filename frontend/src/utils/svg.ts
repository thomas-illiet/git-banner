import type { BannerConfig } from '@/types/banner'

const dangerousSvgPattern = /(<\s*script|<\s*foreignObject|javascript:|data:text\/html|on[a-z]+\s*=)/i

/** Convert raw SVG markup into a browser-safe data URI for previews. */
export function svgToDataUri(svg: string): string {
  return `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}`
}

/** Trigger a browser download for a generated blob and revoke the temporary object URL. */
export function downloadBlob(blob: Blob, filename: string): void {
  const url = URL.createObjectURL(blob)
  const anchor = document.createElement('a')
  anchor.href = url
  anchor.download = filename
  document.body.append(anchor)
  anchor.click()
  anchor.remove()
  URL.revokeObjectURL(url)
}

/** Download plain text content with a caller-provided MIME type. */
export function downloadText(text: string, filename: string, type = 'application/json'): void {
  downloadBlob(new Blob([text], { type }), filename)
}

/** Convert a banner title into a short download-safe slug. */
export function slugify(value: string): string {
  return value
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 64) || 'git-banner'
}

/** Reject SVG uploads containing executable or browser-escape content. */
export function sanitizeUploadedSvg(svg: string): string {
  if (dangerousSvgPattern.test(svg)) {
    throw new Error('Unsafe SVG content')
  }
  return svg
}

/** Render a minimal local SVG when the API preview endpoint cannot respond. */
export function fallbackRenderSvg(config: BannerConfig): string {
  const title = escapeText(config.content.title)
  const subtitle = escapeText(config.content.subtitle)
  const { width, height, radius } = config.canvas
  return `<svg width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc">
<title id="title">${escapeText(config.metadata.title)}</title>
<desc id="desc">${escapeText(config.metadata.description)}</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="${width}" y2="${height}" gradientUnits="userSpaceOnUse">
    <stop stop-color="${config.theme.backgroundFrom}"/>
    <stop offset="0.55" stop-color="${config.theme.backgroundMid}"/>
    <stop offset="1" stop-color="${config.theme.backgroundTo}"/>
  </linearGradient>
</defs>
<rect width="${width}" height="${height}" rx="${radius}" fill="url(#bg)"/>
<path d="M0 ${height * 0.78}C${width * 0.22} ${height * 0.53} ${width * 0.42} ${height * 0.73} ${width * 0.58} ${height * 0.38}C${width * 0.73} ${height * 0.04} ${width * 0.83} ${height * 0.77} ${width} ${height * 0.38}" stroke="${config.theme.accentTertiary}" stroke-width="4" stroke-linecap="round"/>
<rect x="${config.layout.logoX}" y="${config.layout.logoY}" width="${config.layout.logoSize}" height="${config.layout.logoSize}" rx="24" fill="${config.logo.background}"/>
<text x="${config.layout.logoX + config.layout.logoSize / 2}" y="${config.layout.logoY + config.layout.logoSize / 2 + 18}" fill="${config.logo.foreground}" font-family="Inter, ui-sans-serif, system-ui" font-size="48" font-weight="900" text-anchor="middle">${escapeText(config.logo.label)}</text>
<text x="${config.layout.contentX}" y="${config.layout.titleY}" fill="${config.theme.text}" font-family="Inter, ui-sans-serif, system-ui" font-size="${config.layout.titleSize}" font-weight="800">${title}</text>
<text x="${config.layout.contentX + 4}" y="${config.layout.subtitleY}" fill="${config.theme.muted}" font-family="Inter, ui-sans-serif, system-ui" font-size="${config.layout.subtitleSize}" font-weight="500">${subtitle}</text>
</svg>`
}

/** Escape text before injecting it into fallback SVG markup. */
function escapeText(value: string): string {
  return value.replace(/[&<>"']/g, (char) => {
    const entities: Record<string, string> = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;',
    }
    return entities[char]
  })
}
