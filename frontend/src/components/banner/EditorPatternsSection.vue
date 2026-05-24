<script setup lang="ts">
import type { BannerConfig } from '@/types/banner'
import ControlSection from './ControlSection.vue'
import type { BackgroundStyleOption } from './editorOptions'
import NumberSlider from './NumberSlider.vue'

const config = defineModel<BannerConfig>({ required: true })

defineProps<{
  backgroundStyles: BackgroundStyleOption[]
}>()

function selectBackgroundStyle(style: BackgroundStyleOption['value']) {
  config.value.background.style = style
}
</script>

<template>
  <div class="control-stack">
    <ControlSection title="Background">
      <div class="style-grid" role="radiogroup" aria-label="Background style">
        <button
          v-for="style in backgroundStyles"
          :key="style.value"
          class="style-option"
          :class="{ 'is-active': config.background.style === style.value }"
          type="button"
          role="radio"
          :aria-checked="config.background.style === style.value"
          @click="selectBackgroundStyle(style.value)"
        >
          {{ style.title }}
        </button>
      </div>
      <NumberSlider v-model="config.background.density" label="Density" :min="2" :max="10" />
    </ControlSection>

    <ControlSection title="SVG patterns">
      <div class="switch-grid">
        <VSwitch v-model="config.patterns.grid" label="Grid" color="primary" hide-details />
        <VSwitch v-model="config.patterns.wave" label="Wave" color="primary" hide-details />
        <VSwitch v-model="config.patterns.dots" label="Dots" color="primary" hide-details />
        <VSwitch v-model="config.patterns.circuit" label="Circuits" color="primary" hide-details />
        <VSwitch v-model="config.patterns.rings" label="Rings" color="primary" hide-details />
        <VSwitch v-model="config.patterns.scanlines" label="Scanlines" color="primary" hide-details />
      </div>
    </ControlSection>

    <ControlSection title="Effects">
      <div class="switch-grid">
        <VSwitch v-model="config.effects.shadow" label="Shadow" color="secondary" hide-details />
        <VSwitch v-model="config.effects.glow" label="Glow" color="secondary" hide-details />
        <VSwitch v-model="config.effects.glass" label="Glass" color="secondary" hide-details />
        <VSwitch v-model="config.effects.noise" label="Noise" color="secondary" hide-details />
      </div>
    </ControlSection>

    <ControlSection title="Intensity">
      <NumberSlider v-model="config.background.waveOpacity" label="Wave" :min="0" :max="0.5" :step="0.01" />
      <NumberSlider v-model="config.background.gridOpacity" label="Grid" :min="0" :max="0.5" :step="0.01" />
    </ControlSection>
  </div>
</template>

<style scoped>
.control-stack {
  display: grid;
  gap: 12px;
}

.style-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 6px;
  width: 100%;
  padding: 6px;
  background: rgba(15, 23, 42, 0.68);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 10px;
}

.style-option {
  appearance: none;
  min-width: 0;
  min-height: 40px;
  padding: 0 10px;
  overflow: hidden;
  font: inherit;
  font-size: 0.74rem;
  font-weight: 900;
  line-height: 1.1;
  color: #cbd5e1;
  text-align: center;
  text-overflow: ellipsis;
  white-space: nowrap;
  cursor: pointer;
  background: rgba(30, 41, 59, 0.78);
  border: 1px solid rgba(148, 163, 184, 0.1);
  border-radius: 8px;
  transition:
    background-color 160ms ease,
    border-color 160ms ease,
    box-shadow 160ms ease,
    color 160ms ease;
}

.style-option:hover {
  color: #f8fafc;
  background: rgba(51, 65, 85, 0.88);
  border-color: rgba(125, 211, 252, 0.28);
}

.style-option:focus-visible {
  outline: 2px solid rgba(56, 189, 248, 0.74);
  outline-offset: 2px;
}

.style-option.is-active {
  color: #020617;
  background: #38bdf8;
  border-color: #7dd3fc;
  box-shadow: 0 8px 22px rgba(56, 189, 248, 0.22);
}

.switch-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 2px 10px;
}

@media (max-width: 560px) {
  .style-grid,
  .switch-grid {
    grid-template-columns: 1fr;
  }
}
</style>
