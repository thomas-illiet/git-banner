<script setup lang="ts">
import { Code2, FileJson, Upload } from '@lucide/vue'
import { shallowRef } from 'vue'

import type { BannerConfig } from '@/types/banner'
import { isBannerConfig } from '@/types/banner'

defineProps<{
  config: BannerConfig
}>()

const emit = defineEmits<{
  exportSvg: []
  exportJson: []
  importJson: [config: BannerConfig]
}>()

const importError = shallowRef('')

/** Parse an imported banner JSON file and emit it to the workbench. */
async function handleJsonFile(files: File | File[] | null): Promise<void> {
  importError.value = ''
  const file = Array.isArray(files) ? files[0] : files
  if (!file) {
    return
  }

  try {
    const parsed = JSON.parse(await file.text()) as unknown
    if (!isBannerConfig(parsed)) {
      throw new Error('Invalid banner config')
    }
    emit('importJson', parsed)
  } catch {
    importError.value = 'Invalid banner JSON'
  }
}
</script>

<template>
  <div class="export-panel">
    <VBtn color="primary" variant="flat" block @click="emit('exportSvg')">
      <Code2 :size="18" aria-hidden="true" />
      <span>Export SVG</span>
    </VBtn>

    <VBtn variant="tonal" block @click="emit('exportJson')">
      <FileJson :size="18" aria-hidden="true" />
      <span>Export JSON</span>
    </VBtn>

    <VFileInput
      accept=".json,application/json"
      density="compact"
      label="Import JSON"
      prepend-icon=""
      variant="outlined"
      hide-details="auto"
      @update:model-value="handleJsonFile"
    >
      <template #prepend-inner>
        <Upload :size="18" aria-hidden="true" />
      </template>
    </VFileInput>

    <div class="export-meta">
      {{ config.canvas.width }} x {{ config.canvas.height }}
    </div>

    <VAlert v-if="importError" type="error" density="compact" variant="tonal">
      {{ importError }}
    </VAlert>
  </div>
</template>

<style scoped>
.export-panel {
  display: grid;
  gap: 10px;
}

.export-meta {
  color: #9ca3af;
  font-size: 0.78rem;
  font-weight: 700;
  text-align: center;
}
</style>
