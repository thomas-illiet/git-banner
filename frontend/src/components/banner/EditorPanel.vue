<script setup lang="ts">
import { useTemplateRef, watch } from 'vue'

import type { BannerConfig } from '@/types/banner'
import type { PaletteSuggestion } from '@/composables/usePaletteSuggestions'
import EditorColorsSection from './EditorColorsSection.vue'
import EditorCommandBar from './EditorCommandBar.vue'
import EditorContentSection from './EditorContentSection.vue'
import EditorExportSection from './EditorExportSection.vue'
import EditorHero from './EditorHero.vue'
import EditorLayoutSection from './EditorLayoutSection.vue'
import EditorLogoSection from './EditorLogoSection.vue'
import EditorPatternsSection from './EditorPatternsSection.vue'
import EditorRail from './EditorRail.vue'
import EditorWidgetSection from './EditorWidgetSection.vue'
import { backgroundStyles } from './editorOptions'
import { useEditorPanelState } from './useEditorPanelState'

const config = defineModel<BannerConfig>({ required: true })

const props = withDefaults(defineProps<{
  palettes: PaletteSuggestion[]
  closable?: boolean
}>(), {
  closable: false,
})

const emit = defineEmits<{
  exportSvg: []
  exportJson: []
  importJson: [config: BannerConfig]
  applyPalette: [palette: PaletteSuggestion]
  close: []
}>()

const editorScroller = useTemplateRef<HTMLElement>('editorScroller')

const {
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
} = useEditorPanelState(config)

watch(activeTab, () => {
  void scrollEditorToTop(editorScroller.value)
})
</script>

<template>
  <aside class="editor-panel" aria-label="Editor">
    <EditorHero
      :closable="props.closable"
      :description="activeTabMeta.description"
      :pills="activePills"
      :title="activeTabTitle"
      @close="emit('close')"
    />

    <div class="editor-workspace">
      <EditorRail v-model="activeTab" :tabs="tabs" />

      <div ref="editorScroller" class="editor-scroller">
        <VForm class="editor-form">
          <VWindow v-model="activeTab" class="editor-window">
            <VWindowItem value="content">
              <EditorContentSection
                v-model="config"
                v-model:description="bannerDescription"
                v-model:title="bannerTitle"
                :chip-summary="chipSummary"
              />
            </VWindowItem>

            <VWindowItem value="layout">
              <EditorLayoutSection v-model="config" />
            </VWindowItem>

            <VWindowItem value="colors">
              <EditorColorsSection v-model="config" :palettes="palettes" @apply-palette="emit('applyPalette', $event)" />
            </VWindowItem>

            <VWindowItem value="logo">
              <EditorLogoSection v-model="config" />
            </VWindowItem>

            <VWindowItem value="patterns">
              <EditorPatternsSection v-model="config" :background-styles="backgroundStyles" />
            </VWindowItem>

            <VWindowItem value="widget">
              <EditorWidgetSection v-model="config" v-model:lines="widgetLines" :widget-label="widgetLabel" />
            </VWindowItem>

            <VWindowItem value="export">
              <EditorExportSection
                :config="config"
                @export-json="emit('exportJson')"
                @export-svg="emit('exportSvg')"
                @import-json="emit('importJson', $event)"
              />
            </VWindowItem>
          </VWindow>
        </VForm>
      </div>
    </div>

    <EditorCommandBar
      :next-tab="nextTab"
      :previous-tab="previousTab"
      @export-svg="emit('exportSvg')"
      @move="moveTab"
    />
  </aside>
</template>

<style scoped>
.editor-panel {
  display: grid;
  width: 100%;
  height: 100%;
  min-height: 0;
  grid-template-rows: auto minmax(0, 1fr) auto;
  background:
    linear-gradient(180deg, rgba(15, 23, 42, 0.9), rgba(2, 6, 23, 0.98)),
    #020617;
}

.editor-workspace {
  display: grid;
  min-height: 0;
  grid-template-columns: 112px minmax(0, 1fr);
}

.editor-scroller {
  min-height: 0;
  overflow-x: hidden;
  overflow-y: auto;
  padding: 12px 10px 14px 12px;
  scrollbar-gutter: stable;
}

.editor-form {
  min-height: 0;
  padding-bottom: 4px;
}

.editor-window {
  min-height: 0;
  overflow: visible;
}

.editor-panel :deep(.v-field) {
  color: #e5e7eb;
  background: rgba(15, 23, 42, 0.5);
  border-radius: 8px;
}

.editor-panel :deep(.v-field--focused) {
  background: rgba(15, 23, 42, 0.82);
}

.editor-panel :deep(.v-label) {
  font-weight: 800;
}

.editor-panel :deep(.v-switch .v-label) {
  color: #d1d5db;
  font-size: 0.78rem;
  font-weight: 850;
}

.editor-scroller::-webkit-scrollbar {
  width: 10px;
}

.editor-scroller::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.45);
  border: 2px solid transparent;
  border-radius: 999px;
  background-clip: padding-box;
}

@media (max-width: 560px) {
  .editor-workspace {
    grid-template-columns: 96px minmax(0, 1fr);
  }

  .editor-scroller {
    padding: 10px 8px;
  }
}
</style>
