export type Alignment = 'left' | 'center'
export type LogoKind = 'jenkins' | 'glyph' | 'monogram' | 'svg'
export type BackgroundStyle =
  | 'wave'
  | 'split'
  | 'orbit'
  | 'mesh'
  | 'aurora'
  | 'topo'
  | 'diagonal'
  | 'matrix'
  | 'constellation'
  | 'strata'

export const WIDGET_OPTIONS = [
  { title: 'Code', value: 'code' },
  { title: 'Pipeline', value: 'pipeline' },
  { title: 'Stats', value: 'stats' },
  { title: 'Terminal', value: 'terminal' },
  { title: 'Radar', value: 'radar' },
  { title: 'Checklist', value: 'checklist' },
  { title: 'Timeline', value: 'timeline' },
  { title: 'Sparkline', value: 'sparkline' },
  { title: 'Coverage', value: 'coverage' },
  { title: 'Dependencies', value: 'dependencies' },
  { title: 'Release', value: 'release' },
  { title: 'Deploy', value: 'deploy' },
  { title: 'Activity', value: 'activity' },
  { title: 'SLO', value: 'slo' },
  { title: 'Packages', value: 'packages' },
  { title: 'Scorecard', value: 'scorecard' },
  { title: 'Globe', value: 'globe' },
  { title: 'Queue', value: 'queue' },
  { title: 'Calendar', value: 'calendar' },
  { title: 'Heatmap', value: 'heatmap' },
  { title: 'Flow', value: 'flow' },
  { title: 'Incidents', value: 'incidents' },
  { title: 'Latency', value: 'latency' },
  { title: 'Logs', value: 'logs' },
  { title: 'Traces', value: 'traces' },
  { title: 'Cluster', value: 'cluster' },
  { title: 'Containers', value: 'containers' },
  { title: 'Secrets', value: 'secrets' },
  { title: 'Firewall', value: 'firewall' },
  { title: 'Canary', value: 'canary' },
  { title: 'Rollback', value: 'rollback' },
  { title: 'Migrations', value: 'migrations' },
  { title: 'Backups', value: 'backups' },
  { title: 'Cron', value: 'cron' },
  { title: 'Cache', value: 'cache' },
  { title: 'DNS', value: 'dns' },
  { title: 'Gateway', value: 'gateway' },
  { title: 'Cost', value: 'cost' },
  { title: 'Capacity', value: 'capacity' },
  { title: 'Traffic', value: 'traffic' },
  { title: 'Replicas', value: 'replicas' },
  { title: 'None', value: 'none' },
] as const

export type WidgetKind = (typeof WIDGET_OPTIONS)[number]['value']

const ALIGNMENT_VALUES = ['left', 'center'] as const satisfies readonly Alignment[]
const BACKGROUND_STYLE_VALUES = [
  'wave',
  'split',
  'orbit',
  'mesh',
  'aurora',
  'topo',
  'diagonal',
  'matrix',
  'constellation',
  'strata',
] as const satisfies readonly BackgroundStyle[]
const LOGO_KIND_VALUES = ['jenkins', 'glyph', 'monogram', 'svg'] as const satisfies readonly LogoKind[]
const WIDGET_KIND_VALUES = new Set<string>(WIDGET_OPTIONS.map((option) => option.value))

export interface CanvasConfig {
  width: number
  height: number
  radius: number
  safeMargin: number
}

export interface MetadataConfig {
  title: string
  description: string
}

export interface ContentConfig {
  eyebrow: string
  title: string
  subtitle: string
  alignment: Alignment
}

export interface ThemeConfig {
  backgroundFrom: string
  backgroundMid: string
  backgroundTo: string
  accentPrimary: string
  accentSecondary: string
  accentTertiary: string
  text: string
  muted: string
  panel: string
  panelText: string
  stroke: string
}

export interface BackgroundConfig {
  style: BackgroundStyle
  waveOpacity: number
  gridOpacity: number
  density: number
}

export interface LayoutConfig {
  logoX: number
  logoY: number
  logoSize: number
  contentX: number
  titleY: number
  subtitleY: number
  chipY: number
  titleSize: number
  subtitleSize: number
  chipSize: number
  widgetWidth: number
  widgetHeight: number
}

export interface LogoConfig {
  kind: LogoKind
  label: string
  glyph: string
  background: string
  foreground: string
  customSvg: string | null
}

export interface ChipConfig {
  label: string
  color: string
}

export interface PatternsConfig {
  grid: boolean
  wave: boolean
  dots: boolean
  circuit: boolean
  rings: boolean
  scanlines: boolean
}

export interface EffectsConfig {
  shadow: boolean
  glow: boolean
  glass: boolean
  noise: boolean
}

export interface RightWidgetConfig {
  kind: WidgetKind
  title: string
  lines: string[]
}

export interface BannerConfig {
  canvas: CanvasConfig
  metadata: MetadataConfig
  content: ContentConfig
  theme: ThemeConfig
  background: BackgroundConfig
  layout: LayoutConfig
  logo: LogoConfig
  chips: ChipConfig[]
  patterns: PatternsConfig
  effects: EffectsConfig
  rightWidget: RightWidgetConfig
}

export interface Preset {
  id: string
  name: string
  tags: string[]
  config: BannerConfig
}

export interface SvgAnalysis {
  width: number | null
  height: number | null
  title: string | null
  description: string | null
  colors: string[]
  text: string[]
}

/** Create a complete editable banner config with renderer-safe defaults. */
export function createDefaultBannerConfig(): BannerConfig {
  return {
    canvas: {
      width: 1280,
      height: 360,
      radius: 28,
      safeMargin: 84,
    },
    metadata: {
      title: 'Git Banner',
      description: 'Generated README banner.',
    },
    content: {
      eyebrow: '',
      title: 'Git Banner',
      subtitle: 'Generated SVG banner',
      alignment: 'left',
    },
    theme: {
      backgroundFrom: '#111827',
      backgroundMid: '#1F2937',
      backgroundTo: '#0F172A',
      accentPrimary: '#E11D48',
      accentSecondary: '#F59E0B',
      accentTertiary: '#38BDF8',
      text: '#F9FAFB',
      muted: '#CBD5E1',
      panel: '#0B1120',
      panelText: '#E5E7EB',
      stroke: '#475569',
    },
    background: {
      style: 'wave',
      waveOpacity: 0.16,
      gridOpacity: 0.16,
      density: 5,
    },
    layout: {
      logoX: 94,
      logoY: 86,
      logoSize: 146,
      contentX: 284,
      titleY: 150,
      subtitleY: 203,
      chipY: 244,
      titleSize: 72,
      subtitleSize: 22,
      chipSize: 17,
      widgetWidth: 210,
      widgetHeight: 174,
    },
    logo: {
      kind: 'glyph',
      label: 'GH',
      glyph: 'package',
      background: '#F9FAFB',
      foreground: '#111827',
      customSvg: null,
    },
    chips: [
      { label: 'SVG', color: '#38BDF8' },
      { label: 'Vue', color: '#42B883' },
      { label: 'FastAPI', color: '#10B981' },
    ],
    patterns: {
      grid: true,
      wave: true,
      dots: false,
      circuit: false,
      rings: false,
      scanlines: false,
    },
    effects: {
      shadow: true,
      glow: false,
      glass: false,
      noise: false,
    },
    rightWidget: {
      kind: 'code',
      title: 'preview',
      lines: ['build:', 'svg', 'export'],
    },
  }
}

/** Deep-clone a banner config so preset edits never mutate the source preset. */
export function cloneBannerConfig(config: BannerConfig): BannerConfig {
  return JSON.parse(JSON.stringify(config)) as BannerConfig
}

/** Validate unknown JSON before allowing it into the reactive editor state. */
export function isBannerConfig(value: unknown): value is BannerConfig {
  if (!isRecord(value)) {
    return false
  }
  return (
    isCanvasConfig(value.canvas)
    && isMetadataConfig(value.metadata)
    && isContentConfig(value.content)
    && isThemeConfig(value.theme)
    && isBackgroundConfig(value.background)
    && isLayoutConfig(value.layout)
    && isLogoConfig(value.logo)
    && Array.isArray(value.chips)
    && value.chips.every(isChipConfig)
    && isPatternsConfig(value.patterns)
    && isEffectsConfig(value.effects)
    && isRightWidgetConfig(value.rightWidget)
  )
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function hasNumberFields(value: unknown, fields: readonly string[]): value is Record<string, number> {
  return isRecord(value) && fields.every((field) => typeof value[field] === 'number')
}

function hasStringFields(value: unknown, fields: readonly string[]): value is Record<string, string> {
  return isRecord(value) && fields.every((field) => typeof value[field] === 'string')
}

function hasBooleanFields(value: unknown, fields: readonly string[]): value is Record<string, boolean> {
  return isRecord(value) && fields.every((field) => typeof value[field] === 'boolean')
}

function isOneOf<T extends string>(value: unknown, options: readonly T[]): value is T {
  return typeof value === 'string' && options.includes(value as T)
}

function isStringArray(value: unknown): value is string[] {
  return Array.isArray(value) && value.every((item) => typeof item === 'string')
}

function isCanvasConfig(value: unknown): value is CanvasConfig {
  return hasNumberFields(value, ['width', 'height', 'radius', 'safeMargin'])
}

function isMetadataConfig(value: unknown): value is MetadataConfig {
  return hasStringFields(value, ['title', 'description'])
}

function isContentConfig(value: unknown): value is ContentConfig {
  return (
    hasStringFields(value, ['eyebrow', 'title', 'subtitle'])
    && isOneOf(value.alignment, ALIGNMENT_VALUES)
  )
}

function isThemeConfig(value: unknown): value is ThemeConfig {
  return hasStringFields(value, [
    'backgroundFrom',
    'backgroundMid',
    'backgroundTo',
    'accentPrimary',
    'accentSecondary',
    'accentTertiary',
    'text',
    'muted',
    'panel',
    'panelText',
    'stroke',
  ])
}

function isBackgroundConfig(value: unknown): value is BackgroundConfig {
  return (
    isRecord(value)
    && isOneOf(value.style, BACKGROUND_STYLE_VALUES)
    && typeof value.waveOpacity === 'number'
    && typeof value.gridOpacity === 'number'
    && typeof value.density === 'number'
  )
}

function isLayoutConfig(value: unknown): value is LayoutConfig {
  return hasNumberFields(value, [
    'logoX',
    'logoY',
    'logoSize',
    'contentX',
    'titleY',
    'subtitleY',
    'chipY',
    'titleSize',
    'subtitleSize',
    'chipSize',
    'widgetWidth',
    'widgetHeight',
  ])
}

function isLogoConfig(value: unknown): value is LogoConfig {
  return (
    isRecord(value)
    && isOneOf(value.kind, LOGO_KIND_VALUES)
    && typeof value.label === 'string'
    && typeof value.glyph === 'string'
    && typeof value.background === 'string'
    && typeof value.foreground === 'string'
    && (typeof value.customSvg === 'string' || value.customSvg === null)
  )
}

function isChipConfig(value: unknown): value is ChipConfig {
  return hasStringFields(value, ['label', 'color'])
}

function isPatternsConfig(value: unknown): value is PatternsConfig {
  return hasBooleanFields(value, ['grid', 'wave', 'dots', 'circuit', 'rings', 'scanlines'])
}

function isEffectsConfig(value: unknown): value is EffectsConfig {
  return hasBooleanFields(value, ['shadow', 'glow', 'glass', 'noise'])
}

function isRightWidgetConfig(value: unknown): value is RightWidgetConfig {
  return (
    isRecord(value)
    && typeof value.kind === 'string'
    && WIDGET_KIND_VALUES.has(value.kind)
    && typeof value.title === 'string'
    && isStringArray(value.lines)
  )
}
