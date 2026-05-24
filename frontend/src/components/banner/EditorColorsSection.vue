<script setup lang="ts">
import type { PaletteSuggestion } from '@/composables/usePaletteSuggestions'
import type { BannerConfig } from '@/types/banner'
import ColorField from './ColorField.vue'
import ControlSection from './ControlSection.vue'

const config = defineModel<BannerConfig>({ required: true })

defineProps<{
  palettes: PaletteSuggestion[]
}>()

const emit = defineEmits<{
  applyPalette: [palette: PaletteSuggestion]
}>()

/** Return palette colors in the same order as the UI swatches. */
function paletteColors(palette: PaletteSuggestion): string[] {
  return [
    palette.theme.backgroundFrom,
    palette.theme.backgroundMid,
    palette.theme.backgroundTo,
    palette.theme.accentPrimary,
    palette.theme.accentSecondary,
    palette.theme.accentTertiary,
  ]
}
</script>

<template>
  <div class="control-stack">
    <ControlSection title="Palettes">
      <div class="palette-grid">
        <VBtn
          v-for="palette in palettes"
          :key="palette.name"
          class="palette-button"
          variant="tonal"
          @click="emit('applyPalette', palette)"
        >
          <span class="palette-label">{{ palette.name }}</span>
          <span class="palette-swatches">
            <span
              v-for="color in paletteColors(palette)"
              :key="`${palette.name}-${color}`"
              class="palette-swatch"
              :style="{ backgroundColor: color }"
            />
          </span>
        </VBtn>
      </div>
    </ControlSection>

    <ControlSection title="Background">
      <ColorField v-model="config.theme.backgroundFrom" label="Background A" />
      <ColorField v-model="config.theme.backgroundMid" label="Background B" />
      <ColorField v-model="config.theme.backgroundTo" label="Background C" />
    </ControlSection>

    <ControlSection title="Accents">
      <ColorField v-model="config.theme.accentPrimary" label="Accent A" />
      <ColorField v-model="config.theme.accentSecondary" label="Accent B" />
      <ColorField v-model="config.theme.accentTertiary" label="Accent C" />
    </ControlSection>

    <ControlSection title="Text and surfaces">
      <ColorField v-model="config.theme.text" label="Text" />
      <ColorField v-model="config.theme.muted" label="Muted text" />
      <ColorField v-model="config.theme.panel" label="Panel" />
      <ColorField v-model="config.theme.panelText" label="Panel text" />
      <ColorField v-model="config.theme.stroke" label="Stroke" />
    </ControlSection>
  </div>
</template>

<style scoped>
.control-stack {
  display: grid;
  gap: 12px;
}

.palette-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
}

.palette-button {
  min-width: 0;
  height: auto;
  min-height: 58px;
  padding: 9px;
  border: 1px solid rgba(148, 163, 184, 0.14);
  border-radius: 8px;
}

.palette-button :deep(.v-btn__content) {
  display: grid;
  justify-items: start;
  width: 100%;
  gap: 8px;
}

.palette-label {
  overflow: hidden;
  max-width: 100%;
  color: #f8fafc;
  font-size: 0.75rem;
  font-weight: 900;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.palette-swatches {
  display: grid;
  width: 100%;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: 3px;
}

.palette-swatch {
  height: 10px;
  border-radius: 999px;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.18);
}

@media (max-width: 560px) {
  .palette-grid {
    grid-template-columns: 1fr;
  }
}
</style>
