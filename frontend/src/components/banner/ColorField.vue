<script setup lang="ts">
import { Palette } from '@lucide/vue'

const color = defineModel<string>({ required: true })

defineProps<{
  label: string
}>()
</script>

<template>
  <VMenu :close-on-content-click="false" location="bottom" transition="scale-transition">
    <template #activator="{ props: activatorProps }">
      <VTextField
        v-bind="activatorProps"
        v-model="color"
        :label="label"
        density="compact"
        hide-details="auto"
        variant="outlined"
      >
        <template #prepend-inner>
          <span class="color-swatch" :style="{ backgroundColor: color }" />
        </template>
        <template #append-inner>
          <Palette :size="17" aria-hidden="true" />
        </template>
      </VTextField>
    </template>

    <VSheet class="color-picker-sheet" elevation="8">
      <VColorPicker
        v-model="color"
        mode="hex"
        show-swatches
        hide-inputs
        width="300"
      />
    </VSheet>
  </VMenu>
</template>

<style scoped>
.color-swatch {
  width: 18px;
  height: 18px;
  border: 1px solid rgba(255, 255, 255, 0.35);
  border-radius: 50%;
}

.color-picker-sheet {
  overflow: hidden;
  background: #0f172a;
  border: 1px solid rgba(148, 163, 184, 0.2);
  border-radius: 8px;
}
</style>
