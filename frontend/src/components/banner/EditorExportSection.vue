<script setup lang="ts">
import type { BannerConfig } from '@/types/banner'
import ControlSection from './ControlSection.vue'
import ExportPanel from './ExportPanel.vue'

defineProps<{
  config: BannerConfig
}>()

const emit = defineEmits<{
  exportJson: []
  exportSvg: []
  importJson: [config: BannerConfig]
}>()
</script>

<template>
  <ControlSection title="Export">
    <ExportPanel
      :config="config"
      @export-svg="emit('exportSvg')"
      @export-json="emit('exportJson')"
      @import-json="emit('importJson', $event)"
    />
  </ControlSection>
</template>
