<script setup lang="ts">
import type { BannerConfig } from '@/types/banner'
import ChipEditor from './ChipEditor.vue'
import ControlSection from './ControlSection.vue'
import { alignments } from './editorOptions'
import SectionPill from './SectionPill.vue'

const config = defineModel<BannerConfig>({ required: true })
const title = defineModel<string>('title', { required: true })
const description = defineModel<string>('description', { required: true })

defineProps<{
  chipSummary: string
}>()
</script>

<template>
  <div class="control-stack">
    <ControlSection title="Text">
      <VTextField v-model="config.content.eyebrow" label="Eyebrow" density="compact" variant="outlined" hide-details="auto" />
      <VTextField v-model="title" label="Title" density="compact" maxlength="64" variant="outlined" hide-details="auto" />
      <VTextarea v-model="description" label="Description" rows="3" auto-grow density="compact" maxlength="120" variant="outlined" hide-details="auto" />
      <VBtnToggle
        v-model="config.content.alignment"
        class="choice-toggle"
        mandatory
        variant="tonal"
      >
        <VBtn
          v-for="alignment in alignments"
          :key="alignment.value"
          :value="alignment.value"
        >
          {{ alignment.title }}
        </VBtn>
      </VBtnToggle>
    </ControlSection>

    <ControlSection title="Chips">
      <template #actions>
        <SectionPill>{{ chipSummary }}</SectionPill>
      </template>
      <ChipEditor v-model="config.chips" />
    </ControlSection>
  </div>
</template>

<style scoped>
.control-stack {
  display: grid;
  gap: 12px;
}

.choice-toggle {
  display: grid;
  width: 100%;
  height: auto !important;
  min-height: 48px;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  grid-auto-rows: 40px;
  gap: 4px;
  padding: 4px;
  overflow: hidden;
  background: rgba(15, 23, 42, 0.54);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 10px;
}

.choice-toggle :deep(.v-btn) {
  height: 100% !important;
  min-width: 0;
  min-height: 0;
  color: #cbd5e1;
  font-size: 0.75rem;
  font-weight: 900;
  letter-spacing: 0;
  text-transform: none;
  background: rgba(30, 41, 59, 0.78);
  border-radius: 7px !important;
  box-shadow: none !important;
}

.choice-toggle :deep(.v-btn__overlay),
.choice-toggle :deep(.v-btn__underlay) {
  display: none;
}

.choice-toggle :deep(.v-btn:hover) {
  color: #f8fafc;
  background: rgba(51, 65, 85, 0.9);
}

.choice-toggle :deep(.v-btn--active) {
  color: #02131e;
  background: linear-gradient(135deg, #38bdf8, #0ea5e9);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.28),
    0 8px 18px rgba(14, 165, 233, 0.22) !important;
}

.choice-toggle :deep(.v-btn:focus-visible) {
  outline: 2px solid rgba(125, 211, 252, 0.82);
  outline-offset: -2px;
}
</style>
