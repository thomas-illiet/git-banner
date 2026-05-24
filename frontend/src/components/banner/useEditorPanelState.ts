import { computed, nextTick, shallowRef, type Ref } from 'vue'

import { WIDGET_OPTIONS, type BannerConfig } from '@/types/banner'
import { tabDefinitions } from './editorOptions'

/** Derive editor navigation, summaries, and writable form adapters from the banner config. */
export function useEditorPanelState(config: Ref<BannerConfig>) {
  const activeTab = shallowRef('content')

  const activeTabMeta = computed(() => tabDefinitions.find((tab) => tab.value === activeTab.value) ?? tabDefinitions[0])
  const activeTabTitle = computed(() => activeTabMeta.value.title)
  const activeIndex = computed(() => {
    const index = tabDefinitions.findIndex((tab) => tab.value === activeTab.value)
    return index >= 0 ? index : 0
  })
  const canvasSummary = computed(() => `${config.value.canvas.width} x ${config.value.canvas.height}`)
  const chipSummary = computed(() => `${config.value.chips.length}/8 chips`)
  const widgetLabel = computed(
    () => WIDGET_OPTIONS.find((option) => option.value === config.value.rightWidget.kind)?.title ?? 'Widget',
  )
  const patternCount = computed(
    () => Object.values(config.value.patterns).filter(Boolean).length + Object.values(config.value.effects).filter(Boolean).length,
  )
  const tabSummaries = computed<Record<string, string>>(() => ({
    content: `${config.value.chips.length} chips`,
    layout: canvasSummary.value,
    colors: config.value.theme.accentPrimary,
    logo: config.value.logo.kind.toUpperCase(),
    patterns: `${patternCount.value} active`,
    widget: widgetLabel.value,
    export: '1 SVG',
  }))
  const tabs = computed(() =>
    tabDefinitions.map((tab) => ({
      ...tab,
      summary: tabSummaries.value[tab.value] ?? '',
    })),
  )
  const activePills = computed(() => {
    if (activeTab.value === 'content') {
      return [config.value.content.alignment, chipSummary.value, `${config.value.content.title.length}/64`]
    }
    if (activeTab.value === 'layout') {
      return [canvasSummary.value, `${config.value.layout.logoSize}px logo`, `${config.value.canvas.safeMargin}px margin`]
    }
    if (activeTab.value === 'colors') {
      return [config.value.theme.accentPrimary, config.value.theme.accentSecondary, config.value.theme.accentTertiary]
    }
    if (activeTab.value === 'logo') {
      return [config.value.logo.kind, config.value.logo.glyph, config.value.logo.label]
    }
    if (activeTab.value === 'patterns') {
      return [`${patternCount.value} active`, config.value.background.style, `${config.value.background.density}/10`]
    }
    if (activeTab.value === 'widget') {
      return [widgetLabel.value, `${config.value.rightWidget.lines.length} lines`, `${config.value.layout.widgetWidth}px`]
    }
    return ['1 SVG', 'JSON', 'Import']
  })
  const previousTab = computed(() => tabDefinitions[activeIndex.value - 1] ?? null)
  const nextTab = computed(() => tabDefinitions[activeIndex.value + 1] ?? null)

  const bannerTitle = computed({
    get: () => config.value.content.title,
    set: (value: string) => {
      config.value.content.title = value
      config.value.metadata.title = value
    },
  })
  const bannerDescription = computed({
    get: () => config.value.content.subtitle,
    set: (value: string) => {
      config.value.content.subtitle = value
      config.value.metadata.description = value
    },
  })
  const widgetLines = computed({
    get: () => config.value.rightWidget.lines.join('\n'),
    set: (value: string) => {
      config.value.rightWidget.lines = value
        .split('\n')
        .map((line) => line.trim())
        .filter(Boolean)
        .slice(0, 5)
    },
  })

  /** Move focus to the previous or next editor tab when it exists. */
  function moveTab(step: number): void {
    const next = tabDefinitions[activeIndex.value + step]
    if (next) {
      activeTab.value = next.value
    }
  }

  /** Keep the editor content scrolled to the top after a tab transition. */
  async function scrollEditorToTop(scroller: HTMLElement | null): Promise<void> {
    await nextTick()
    scroller?.scrollTo({ top: 0 })
  }

  return {
    activePills,
    activeTab,
    activeTabMeta,
    activeTabTitle,
    bannerDescription,
    bannerTitle,
    chipSummary,
    moveTab,
    nextTab,
    previousTab,
    scrollEditorToTop,
    tabs,
    widgetLabel,
    widgetLines,
  }
}
