<script setup lang="ts">
import { ChevronLeft, ChevronRight, Download } from '@lucide/vue'

import type { EditorTabDefinition } from './editorOptions'

defineProps<{
  nextTab: EditorTabDefinition | null
  previousTab: EditorTabDefinition | null
}>()

const emit = defineEmits<{
  exportSvg: []
  move: [step: number]
}>()
</script>

<template>
  <footer class="editor-commandbar">
    <VBtn
      class="command-button"
      variant="tonal"
      :disabled="!previousTab"
      @click="emit('move', -1)"
    >
      <ChevronLeft :size="17" aria-hidden="true" />
      <span>{{ previousTab?.title ?? 'Start' }}</span>
    </VBtn>

    <VBtn class="command-export" color="primary" variant="flat" @click="emit('exportSvg')">
      <Download :size="17" aria-hidden="true" />
      <span>SVG</span>
    </VBtn>

    <VBtn
      class="command-button"
      variant="tonal"
      :disabled="!nextTab"
      @click="emit('move', 1)"
    >
      <span>{{ nextTab?.title ?? 'End' }}</span>
      <ChevronRight :size="17" aria-hidden="true" />
    </VBtn>
  </footer>
</template>

<style scoped>
.editor-commandbar {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
  gap: 8px;
  padding: 10px 12px;
  background: rgba(2, 6, 23, 0.78);
  border-top: 1px solid rgba(148, 163, 184, 0.14);
}

.command-button,
.command-export {
  min-width: 0;
}

.command-button :deep(.v-btn__content),
.command-export :deep(.v-btn__content) {
  min-width: 0;
  gap: 6px;
}

.command-button span,
.command-export span {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

@media (max-width: 560px) {
  .editor-commandbar {
    grid-template-columns: 38px minmax(78px, auto) 38px;
  }

  .command-button span {
    display: none;
  }
}
</style>
