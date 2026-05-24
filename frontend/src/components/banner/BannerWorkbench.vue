<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useDisplay } from 'vuetify'

import { listPresets } from '@/api/bannerApi'
import { useExport } from '@/composables/useExport'
import { useKonamiCode } from '@/composables/useKonamiCode'
import { usePaletteSuggestions, type PaletteSuggestion } from '@/composables/usePaletteSuggestions'
import { usePresetPreviews } from '@/composables/usePresetPreviews'
import { usePreviewRender } from '@/composables/usePreviewRender'
import type { BannerConfig, Preset } from '@/types/banner'
import { cloneBannerConfig, createDefaultBannerConfig } from '@/types/banner'
import { createRandomBannerVariant } from '@/utils/bannerVariant'
import BannerPreview from './BannerPreview.vue'
import EditorPanel from './EditorPanel.vue'
import PresetGallery from './PresetGallery.vue'
import SecretPongBreakout from './SecretPongBreakout.vue'
import WorkbenchAppBar from './WorkbenchAppBar.vue'
import WorkbenchMobileTopbar from './WorkbenchMobileTopbar.vue'

const secretGameBlockLabels = [
  'Text',
  'Layout',
  'Colors',
  'Logo',
  'Patterns',
  'Widget',
  'Export',
  'Preset',
  'Canvas',
  'Render',
  'Variant',
  'SVG',
]

const presets = ref<Preset[]>([])
const currentConfig = ref<BannerConfig>(createDefaultBannerConfig())
const selectedPresetId = shallowRef('')
const isLoading = shallowRef(true)
const status = shallowRef('')
const isPresetDrawerOpen = shallowRef(true)
const isEditorDrawerOpen = shallowRef(true)
const isSecretGameOpen = shallowRef(false)

const { svg, error, isRendering, render } = usePreviewRender()
const { previewSvgs, preloadPresetSvgs } = usePresetPreviews({ concurrency: 6 })
const { downloadSvg, downloadConfig } = useExport()
const { suggestionsFor, applyPalette } = usePaletteSuggestions()
const { mdAndDown, lgAndUp } = useDisplay()

let renderTimer: ReturnType<typeof window.setTimeout> | undefined

const paletteSuggestions = computed(() => suggestionsFor(currentConfig.value))
const selectedPreset = computed(() => presets.value.find((preset) => preset.id === selectedPresetId.value) ?? null)
const activePresetLabel = computed(() => selectedPreset.value?.name ?? 'Custom banner')
const presetStatus = computed(() => selectedPreset.value?.tags.join(' / ') || 'Custom')
const widgetLabel = computed(() => currentConfig.value.rightWidget.kind)
const isDrawerTemporary = computed(() => mdAndDown.value)
const editorDrawerWidth = 500
const isKonamiEnabled = computed(() => !isSecretGameOpen.value)
const quickStats = computed(() => [
  { label: 'Preset', value: activePresetLabel.value },
  { label: 'Canvas', value: `${currentConfig.value.canvas.width} x ${currentConfig.value.canvas.height}` },
  { label: 'Widget', value: widgetLabel.value },
])
const isStatusOpen = computed({
  get: () => Boolean(status.value),
  set: (value: boolean) => {
    if (!value) {
      status.value = ''
    }
  },
})

useKonamiCode({
  enabled: isKonamiEnabled,
  onUnlock: unlockSecretGame,
})

watch(
  lgAndUp,
  (isWide) => {
    if (isWide) {
      isPresetDrawerOpen.value = true
      isEditorDrawerOpen.value = true
      return
    }
    isPresetDrawerOpen.value = false
    isEditorDrawerOpen.value = false
  },
  { immediate: true },
)

onMounted(async () => {
  try {
    presets.value = await listPresets()
    if (presets.value[0]) {
      selectPreset(presets.value[0])
    }
    await preloadPresetSvgs(presets.value)
  } catch (loadError) {
    status.value = loadError instanceof Error ? loadError.message : 'Unable to load presets'
    await render(currentConfig.value)
  } finally {
    isLoading.value = false
  }
})

watch(
  currentConfig,
  () => {
    scheduleRender()
  },
  { deep: true },
)

onBeforeUnmount(() => {
  window.clearTimeout(renderTimer)
})

/** Select a preset, clone it into editable state, and refresh the preview. */
function selectPreset(preset: Preset): void {
  selectedPresetId.value = preset.id
  currentConfig.value = cloneBannerConfig(preset.config)
  if (mdAndDown.value) {
    isPresetDrawerOpen.value = false
  }
  void render(currentConfig.value)
}

/** Debounce live rendering so rapid slider edits stay responsive. */
function scheduleRender(): void {
  window.clearTimeout(renderTimer)
  renderTimer = window.setTimeout(() => {
    void render(currentConfig.value)
  }, 80)
}

/** Delegate SVG export for the active banner config. */
async function handleExportSvg(): Promise<void> {
  try {
    await downloadSvg(currentConfig.value)
  } catch (exportError) {
    status.value = readableError(exportError, 'Unable to export SVG')
  }
}

/** Export the active editable config as JSON. */
function handleExportJson(): void {
  downloadConfig(currentConfig.value)
}

/** Import a JSON config and mark the banner as custom. */
function handleImportJson(config: BannerConfig): void {
  currentConfig.value = cloneBannerConfig(config)
  selectedPresetId.value = ''
  isEditorDrawerOpen.value = true
  void render(currentConfig.value)
}

/** Apply one suggested palette to the active config. */
function handlePalette(palette: PaletteSuggestion): void {
  currentConfig.value = applyPalette(currentConfig.value, palette)
}

/** Create a lightweight visual variant from the current banner. */
function createVariant(): void {
  currentConfig.value = createRandomBannerVariant(currentConfig.value, paletteSuggestions.value)
  selectedPresetId.value = ''
}

/** Toggle the preset drawer for compact and desktop layouts. */
function togglePresetDrawer(): void {
  isPresetDrawerOpen.value = !isPresetDrawerOpen.value
}

/** Toggle the editor drawer for compact and desktop layouts. */
function toggleEditorDrawer(): void {
  isEditorDrawerOpen.value = !isEditorDrawerOpen.value
}

/** Reveal the hidden Pong Breakout overlay without touching the banner config. */
function unlockSecretGame(): void {
  isSecretGameOpen.value = true
  status.value = 'Pong mode unlocked'
}

/** Close the hidden game and leave the editor state as-is. */
function closeSecretGame(): void {
  isSecretGameOpen.value = false
}

/** Surface a tiny status when the secret game is cleared. */
function handleSecretGameComplete(): void {
  status.value = 'All studio blocks cleared'
}

/** Normalize unknown thrown values into status text the snackbar can display. */
function readableError(errorValue: unknown, fallback: string): string {
  return errorValue instanceof Error && errorValue.message ? errorValue.message : fallback
}
</script>

<template>
  <WorkbenchAppBar
    :active-preset-label="activePresetLabel"
    :is-rendering="isRendering"
    :preset-status="presetStatus"
    :quick-stats="quickStats"
    @create-variant="createVariant"
    @export-svg="handleExportSvg"
    @render="render(currentConfig)"
    @toggle-editor="toggleEditorDrawer"
    @toggle-preset="togglePresetDrawer"
  />

  <VNavigationDrawer
    v-model="isPresetDrawerOpen"
    class="studio-drawer studio-drawer--presets"
    width="352"
    floating
    :scrim="isDrawerTemporary ? 'rgba(2, 6, 23, 0.72)' : false"
    :temporary="isDrawerTemporary"
  >
    <PresetGallery
      :presets="presets"
      :selected-id="selectedPresetId"
      :preview-svgs="previewSvgs"
      :is-loading="isLoading"
      @select="selectPreset"
    />
  </VNavigationDrawer>

  <VNavigationDrawer
    v-model="isEditorDrawerOpen"
    class="studio-drawer studio-drawer--editor"
    location="end"
    :width="editorDrawerWidth"
    floating
    :scrim="isDrawerTemporary ? 'rgba(2, 6, 23, 0.72)' : false"
    :temporary="isDrawerTemporary"
  >
    <EditorPanel
      v-model="currentConfig"
      :palettes="paletteSuggestions"
      closable
      @apply-palette="handlePalette"
      @export-svg="handleExportSvg"
      @export-json="handleExportJson"
      @import-json="handleImportJson"
      @close="isEditorDrawerOpen = false"
    />
  </VNavigationDrawer>

  <VMain class="studio-main">
    <div class="workbench-shell">
      <WorkbenchMobileTopbar
        @toggle-editor="toggleEditorDrawer"
        @toggle-preset="togglePresetDrawer"
      />

      <BannerPreview
        :config="currentConfig"
        :svg="svg"
        :is-rendering="isRendering || isLoading"
        :error="error"
        @refresh="render(currentConfig)"
        @export-svg="handleExportSvg"
      />
    </div>

    <VSnackbar v-model="isStatusOpen" timeout="4200" color="warning">
      {{ status }}
    </VSnackbar>
  </VMain>

  <SecretPongBreakout
    :block-labels="secretGameBlockLabels"
    :open="isSecretGameOpen"
    @close="closeSecretGame"
    @complete="handleSecretGameComplete"
  />
</template>

<style scoped>
.studio-drawer {
  color: #e5e7eb;
  background:
    linear-gradient(180deg, rgba(15, 23, 42, 0.96), rgba(2, 6, 23, 0.98)),
    #020617;
  border-color: rgba(148, 163, 184, 0.16);
}

.studio-drawer :deep(.v-navigation-drawer__content) {
  display: flex;
  min-height: 0;
  padding: 14px;
}

.studio-drawer--editor :deep(.v-navigation-drawer__content) {
  padding: 0;
}

.studio-main {
  height: 100%;
  min-height: 0;
  overflow: hidden;
  background:
    linear-gradient(135deg, rgba(56, 189, 248, 0.1), transparent 32%),
    linear-gradient(225deg, rgba(34, 197, 94, 0.08), transparent 34%),
    radial-gradient(circle at 50% 0%, rgba(245, 158, 11, 0.12), transparent 34%),
    #0b0f14;
}

.workbench-shell {
  display: grid;
  height: calc(100vh - 64px);
  min-height: 0;
  grid-template-rows: minmax(0, 1fr);
  padding: 18px;
}

@media (max-width: 1279px) {
  .studio-main {
    overflow: auto;
  }

  .workbench-shell {
    height: auto;
    min-height: calc(100vh - 64px);
    grid-template-rows: auto minmax(0, 1fr);
    gap: 12px;
    padding: 14px;
  }
}

@media (max-width: 760px) {
  .workbench-shell {
    padding: 12px;
  }
}
</style>
