<script setup lang="ts">
import type { BannerConfig } from '@/types/banner'
import ControlSection from './ControlSection.vue'
import NumberSlider from './NumberSlider.vue'

const config = defineModel<BannerConfig>({ required: true })
</script>

<template>
  <div class="control-stack">
    <ControlSection title="Canvas">
      <NumberSlider v-model="config.canvas.width" label="Width" :min="640" :max="2560" :step="10" suffix="px" />
      <NumberSlider v-model="config.canvas.height" label="Height" :min="180" :max="720" :step="10" suffix="px" />
      <NumberSlider v-model="config.canvas.radius" label="Radius" :min="0" :max="80" suffix="px" />
      <NumberSlider v-model="config.canvas.safeMargin" label="Margin" :min="24" :max="180" :step="2" suffix="px" />
    </ControlSection>

    <ControlSection title="Placement">
      <NumberSlider v-model="config.layout.logoX" label="Logo X" :min="24" :max="520" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.logoY" label="Logo Y" :min="24" :max="360" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.logoSize" label="Logo" :min="72" :max="240" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.contentX" label="Text X" :min="120" :max="720" :step="4" suffix="px" />
      <NumberSlider v-model="config.layout.titleY" label="Title Y" :min="72" :max="360" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.subtitleY" label="Subtitle Y" :min="110" :max="440" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.chipY" label="Chips Y" :min="130" :max="620" :step="2" suffix="px" />
    </ControlSection>

    <ControlSection title="Typography">
      <NumberSlider v-model="config.layout.titleSize" label="Title" :min="30" :max="110" suffix="px" />
      <NumberSlider v-model="config.layout.subtitleSize" label="Subtitle" :min="14" :max="42" suffix="px" />
      <NumberSlider v-model="config.layout.chipSize" label="Chips" :min="11" :max="26" suffix="px" />
    </ControlSection>
  </div>
</template>

<style scoped>
.control-stack {
  display: grid;
  gap: 12px;
}
</style>
