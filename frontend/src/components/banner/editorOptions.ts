import {
  Download,
  Image as ImageIcon,
  Layout,
  Palette,
  PanelRight,
  Sparkles,
  Type,
} from '@lucide/vue'
import type { Component } from 'vue'

import type { BannerConfig } from '@/types/banner'

export interface EditorTabDefinition {
  title: string
  value: string
  icon: Component
  description: string
}

export interface EditorTabItem extends EditorTabDefinition {
  summary: string
}

export interface BackgroundStyleOption {
  title: string
  value: BannerConfig['background']['style']
}

/** Ordered rail sections used by the right-side editor panel. */
export const tabDefinitions: EditorTabDefinition[] = [
  { title: 'Text', value: 'content', icon: Type, description: 'Title, description, and chips' },
  { title: 'Layout', value: 'layout', icon: Layout, description: 'Canvas, position, and type' },
  { title: 'Colors', value: 'colors', icon: Palette, description: 'Palette, background, and accents' },
  { title: 'Logo', value: 'logo', icon: ImageIcon, description: 'Glyph, SVG, and contrast' },
  { title: 'Patterns', value: 'patterns', icon: Sparkles, description: 'Background, patterns, and effects' },
  { title: 'Widget', value: 'widget', icon: PanelRight, description: 'Right card and data' },
  { title: 'Export', value: 'export', icon: Download, description: 'Current banner as SVG or JSON' },
]

/** Supported content alignment options exposed as Vuetify toggle items. */
export const alignments = [
  { title: 'Left', value: 'left' },
  { title: 'Center', value: 'center' },
] satisfies Array<{ title: string; value: BannerConfig['content']['alignment'] }>

/** Visual background styles supported by the FastAPI SVG renderer. */
export const backgroundStyles = [
  { title: 'Wave', value: 'wave' },
  { title: 'Split', value: 'split' },
  { title: 'Orbit', value: 'orbit' },
  { title: 'Mesh', value: 'mesh' },
  { title: 'Aurora', value: 'aurora' },
  { title: 'Topo', value: 'topo' },
  { title: 'Diagonal', value: 'diagonal' },
  { title: 'Matrix', value: 'matrix' },
  { title: 'Constellation', value: 'constellation' },
  { title: 'Strata', value: 'strata' },
] satisfies BackgroundStyleOption[]
