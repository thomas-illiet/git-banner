<script setup lang="ts">
const model = defineModel<number>({ required: true })

const props = withDefaults(
  defineProps<{
    label: string
    min: number
    max: number
    step?: number
    suffix?: string
  }>(),
  {
    step: 1,
    suffix: '',
  },
)

/** Count decimal places so numeric text input preserves the slider step precision. */
function precisionFor(step: number): number {
  const [, fraction = ''] = String(step).split('.')
  return fraction.length
}

/** Coerce text and slider updates into the configured numeric range. */
function clamp(rawValue: unknown): number {
  const numeric = Number(rawValue)
  if (!Number.isFinite(numeric)) {
    return model.value
  }
  const bounded = Math.min(props.max, Math.max(props.min, numeric))
  return Number(bounded.toFixed(precisionFor(props.step)))
}

/** Commit a sanitized number back to the v-model contract. */
function updateValue(rawValue: unknown): void {
  model.value = clamp(rawValue)
}
</script>

<template>
  <div class="number-slider">
    <div class="number-slider__header">
      <span class="number-slider__label">{{ label }}</span>
      <VTextField
        class="number-slider__input"
        :model-value="model"
        :min="min"
        :max="max"
        :step="step"
        :suffix="suffix"
        density="compact"
        hide-details
        type="number"
        variant="outlined"
        @update:model-value="updateValue"
      />
    </div>

    <VSlider
      class="number-slider__slider"
      :model-value="model"
      :min="min"
      :max="max"
      :step="step"
      color="primary"
      density="compact"
      hide-details
      thumb-label
      track-color="rgba(148, 163, 184, 0.28)"
      @update:model-value="updateValue"
    />
  </div>
</template>

<style scoped>
.number-slider {
  display: grid;
  gap: 4px;
}

.number-slider__header {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 116px;
  align-items: center;
  gap: 10px;
}

.number-slider__label {
  overflow: hidden;
  color: #cbd5e1;
  font-size: 0.78rem;
  font-weight: 800;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.number-slider__input :deep(input) {
  min-width: 54px;
  text-align: right;
}

.number-slider__input :deep(.v-field) {
  border-radius: 8px;
}

.number-slider__slider {
  margin-inline: -8px 0;
}
</style>
