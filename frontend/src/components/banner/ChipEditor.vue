<script setup lang="ts">
import { Plus, Trash2 } from '@lucide/vue'

import type { ChipConfig } from '@/types/banner'
import ColorField from './ColorField.vue'

const chips = defineModel<ChipConfig[]>({ required: true })

/** Append a new chip while respecting the renderer's eight-chip limit. */
function addChip(): void {
  chips.value = [...chips.value, { label: 'New', color: '#38BDF8' }].slice(0, 8)
}

/** Remove a chip by index using immutable replacement for predictable updates. */
function removeChip(index: number): void {
  chips.value = chips.value.filter((_, chipIndex) => chipIndex !== index)
}

/** Update a chip label without mutating the existing chip array in place. */
function updateChipLabel(index: number, label: string): void {
  chips.value = chips.value.map((chip, chipIndex) =>
    chipIndex === index ? { ...chip, label } : chip,
  )
}

/** Update a chip color without mutating the existing chip array in place. */
function updateChipColor(index: number, color: string): void {
  chips.value = chips.value.map((chip, chipIndex) =>
    chipIndex === index ? { ...chip, color } : chip,
  )
}
</script>

<template>
  <div class="chip-editor">
    <div class="row-header">
      <VBtn aria-label="Add chip" icon size="small" variant="text" :disabled="chips.length >= 8" @click="addChip">
        <Plus :size="18" aria-hidden="true" />
      </VBtn>
    </div>

    <div class="chip-rows">
      <div v-for="(chip, index) in chips" :key="index" class="chip-row">
        <VTextField
          class="chip-label-field"
          :model-value="chip.label"
          label="Label"
          density="compact"
          hide-details="auto"
          maxlength="26"
          variant="outlined"
          @update:model-value="updateChipLabel(index, String($event))"
        />
        <ColorField
          class="chip-color-field"
          :model-value="chip.color"
          label="Color"
          @update:model-value="updateChipColor(index, $event)"
        />
        <VBtn class="chip-remove-button" :aria-label="`Remove ${chip.label}`" icon size="small" variant="text" @click="removeChip(index)">
          <Trash2 :size="17" aria-hidden="true" />
        </VBtn>
      </div>
    </div>
  </div>
</template>

<style scoped>
.chip-editor {
  display: grid;
  gap: 10px;
}

.row-header,
.chip-row {
  display: flex;
  align-items: center;
}

.row-header {
  justify-content: end;
  color: #e5e7eb;
  font-size: 0.86rem;
  font-weight: 800;
}

.chip-rows {
  display: grid;
  gap: 8px;
}

.chip-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(112px, 0.8fr) auto;
  gap: 8px;
}

.chip-label-field,
.chip-color-field {
  min-width: 0;
}

.chip-remove-button {
  align-self: center;
}

@media (max-width: 560px) {
  .chip-row {
    grid-template-columns: minmax(0, 1fr) 36px;
  }

  .chip-label-field {
    grid-column: 1 / -1;
  }

  .chip-color-field {
    grid-column: 1 / 2;
  }

  .chip-remove-button {
    grid-column: 2 / 3;
  }
}
</style>
