<script setup lang="ts">
import { WIDGET_OPTIONS, type BannerConfig } from '@/types/banner'
import ControlSection from './ControlSection.vue'
import NumberSlider from './NumberSlider.vue'
import SectionPill from './SectionPill.vue'

const config = defineModel<BannerConfig>({ required: true })
const lines = defineModel<string>('lines', { required: true })

defineProps<{
  widgetLabel: string
}>()
</script>

<template>
  <div class="control-stack">
    <ControlSection title="Widget">
      <template #actions>
        <SectionPill>{{ widgetLabel }}</SectionPill>
      </template>
      <VSelect
        v-model="config.rightWidget.kind"
        :items="WIDGET_OPTIONS"
        label="Type"
        density="compact"
        item-title="title"
        item-value="value"
        variant="outlined"
        hide-details="auto"
      />
    </ControlSection>

    <ControlSection title="Content">
      <VTextField v-model="config.rightWidget.title" label="Title" density="compact" variant="outlined" hide-details="auto" />
      <VTextarea v-model="lines" label="Lines" rows="5" auto-grow density="compact" variant="outlined" hide-details="auto" />
    </ControlSection>

    <ControlSection title="Size">
      <NumberSlider v-model="config.layout.widgetWidth" label="Width" :min="120" :max="340" :step="2" suffix="px" />
      <NumberSlider v-model="config.layout.widgetHeight" label="Height" :min="100" :max="260" :step="2" suffix="px" />
    </ControlSection>
  </div>
</template>

<style scoped>
.control-stack {
  display: grid;
  gap: 12px;
}
</style>
