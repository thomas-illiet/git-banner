<script setup lang="ts">
import { PanelLeft, SlidersHorizontal } from '@lucide/vue'

const emit = defineEmits<{
  toggleEditor: []
  togglePreset: []
}>()
</script>

<template>
  <div class="mobile-topbar">
    <VBtn variant="tonal" @click="emit('togglePreset')">
      <PanelLeft :size="18" aria-hidden="true" />
      <span>Presets</span>
    </VBtn>
    <VBtn color="primary" variant="flat" @click="emit('toggleEditor')">
      <SlidersHorizontal :size="18" aria-hidden="true" />
      <span>Edit</span>
    </VBtn>
  </div>
</template>

<style scoped>
.mobile-topbar {
  display: none;
}

@media (max-width: 1279px) {
  .mobile-topbar {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px;
  }
}
</style>
