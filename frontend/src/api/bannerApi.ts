import type { BannerConfig, Preset, SvgAnalysis } from '@/types/banner'

const API_BASE = import.meta.env.VITE_API_BASE ?? ''

interface RequestOptions {
  signal?: AbortSignal
}

/** Execute a JSON API request and normalize non-2xx responses into thrown errors. */
async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...init?.headers,
    },
    ...init,
  })
  if (!response.ok) {
    const message = await response.text()
    throw new Error(message || `Request failed: ${response.status}`)
  }
  return response.json() as Promise<T>
}

/** Fetch the curated preset catalog from the backend. */
export async function listPresets(): Promise<Preset[]> {
  return request<Preset[]>('/api/presets')
}

/** Render a banner config to raw SVG text for live preview. */
export async function renderSvg(config: BannerConfig, options: RequestOptions = {}): Promise<string> {
  const response = await fetch(`${API_BASE}/api/render/svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    signal: options.signal,
    body: JSON.stringify({ config }),
  })
  if (!response.ok) {
    throw new Error(await response.text())
  }
  return response.text()
}

/** Render a banner config to an SVG blob for browser download. */
export async function exportSvg(config: BannerConfig): Promise<Blob> {
  const response = await fetch(`${API_BASE}/api/export/svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ config }),
  })
  if (!response.ok) {
    throw new Error(await response.text())
  }
  return response.blob()
}

/** Ask the backend to validate and summarize an uploaded SVG asset. */
export async function analyzeSvg(svg: string): Promise<SvgAnalysis> {
  return request<SvgAnalysis>('/api/analyze/svg', {
    method: 'POST',
    body: JSON.stringify({ svg }),
  })
}
