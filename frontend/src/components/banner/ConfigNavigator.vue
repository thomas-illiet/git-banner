<script setup lang="ts">
import { ChevronLeft, ChevronRight } from '@lucide/vue'
import { computed } from 'vue'

export interface ConfigNavItem {
  title: string
  value: string
}

const activeValue = defineModel<string>({ required: true })

const props = defineProps<{
  items: ConfigNavItem[]
}>()

const activeIndex = computed(() => {
  const index = props.items.findIndex((item) => item.value === activeValue.value)
  return index >= 0 ? index : 0
})

const progressLabel = computed(() => `${activeIndex.value + 1}/${props.items.length}`)
const hasPrevious = computed(() => activeIndex.value > 0)
const hasNext = computed(() => activeIndex.value < props.items.length - 1)

/** Move the active section by one step when a neighboring section exists. */
function move(step: number): void {
  const nextItem = props.items[activeIndex.value + step]
  if (nextItem) {
    activeValue.value = nextItem.value
  }
}
</script>

<template>
  <div class="config-navigator" aria-label="Configuration navigation">
    <VTooltip text="Previous section">
      <template #activator="{ props: tooltipProps }">
        <VBtn
          v-bind="tooltipProps"
          class="config-navigator__button"
          icon
          size="small"
          variant="tonal"
          :disabled="!hasPrevious"
          @click="move(-1)"
        >
          <ChevronLeft :size="18" aria-hidden="true" />
        </VBtn>
      </template>
    </VTooltip>

    <VSelect
      v-model="activeValue"
      class="config-navigator__select"
      :items="items"
      density="compact"
      hide-details
      item-title="title"
      item-value="value"
      label="Section"
      menu-icon=""
      variant="outlined"
    />

    <span class="config-navigator__progress">{{ progressLabel }}</span>

    <VTooltip text="Next section">
      <template #activator="{ props: tooltipProps }">
        <VBtn
          v-bind="tooltipProps"
          class="config-navigator__button"
          icon
          size="small"
          variant="tonal"
          :disabled="!hasNext"
          @click="move(1)"
        >
          <ChevronRight :size="18" aria-hidden="true" />
        </VBtn>
      </template>
    </VTooltip>
  </div>
</template>

<style scoped>
.config-navigator {
  display: grid;
  grid-template-columns: 34px minmax(0, 1fr) auto 34px;
  align-items: center;
  gap: 8px;
  padding: 8px;
  background: rgba(2, 6, 23, 0.42);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 8px;
}

.config-navigator__button {
  border-radius: 8px;
}

.config-navigator__select {
  min-width: 0;
}

.config-navigator__select :deep(.v-field) {
  border-radius: 8px;
}

.config-navigator__select :deep(.v-field__input) {
  font-size: 0.82rem;
  font-weight: 900;
}

.config-navigator__progress {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 38px;
  height: 28px;
  color: #cbd5e1;
  font-size: 0.72rem;
  font-weight: 900;
  background: rgba(15, 23, 42, 0.78);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 999px;
}
</style>
