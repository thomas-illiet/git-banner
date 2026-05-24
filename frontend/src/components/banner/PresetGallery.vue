<script setup lang="ts">
import { Check, Search, Sparkles } from '@lucide/vue'
import { computed, shallowRef } from 'vue'

import type { Preset } from '@/types/banner'
import { svgToDataUri } from '@/utils/svg'

const props = withDefaults(defineProps<{
  presets: Preset[]
  selectedId: string
  previewSvgs: Record<string, string>
  isLoading?: boolean
}>(), {
  isLoading: false,
})

const emit = defineEmits<{
  select: [preset: Preset]
}>()

const query = shallowRef('')
const skeletonRows = [1, 2, 3, 4]

const presetItems = computed(() =>
  props.presets.map((preset) => ({
    preset,
    src: props.previewSvgs[preset.id] ? svgToDataUri(props.previewSvgs[preset.id]) : '',
    searchable: `${preset.name} ${preset.tags.join(' ')}`.toLowerCase(),
  })),
)

const filteredPresetItems = computed(() => {
  const needle = query.value.trim().toLowerCase()
  if (!needle) {
    return presetItems.value
  }
  return presetItems.value.filter((item) => item.searchable.includes(needle))
})

/** Normalize Vuetify search updates so clearing never removes the input itself. */
function updateQuery(value: unknown): void {
  query.value = typeof value === 'string' ? value : ''
}
</script>

<template>
  <section class="preset-gallery" aria-label="Presets">
    <div class="gallery-header">
      <div class="gallery-title">
        <span class="section-title">Presets</span>
        <span class="section-subtitle">{{ presets.length }} SVG templates</span>
      </div>

      <VChip class="count" size="small" variant="tonal">
        {{ filteredPresetItems.length }}
      </VChip>
    </div>

    <VTextField
      :model-value="query"
      class="preset-search"
      clearable
      density="compact"
      hide-details
      placeholder="Search presets"
      variant="solo-filled"
      @update:model-value="updateQuery"
    >
      <template #prepend-inner>
        <Search :size="17" aria-hidden="true" />
      </template>
    </VTextField>

    <div v-if="isLoading" class="preset-list" aria-busy="true">
      <div v-for="row in skeletonRows" :key="row" class="preset-skeleton">
        <VSkeletonLoader type="image" />
        <div class="preset-skeleton__copy">
          <VSkeletonLoader type="text" />
          <VSkeletonLoader type="text" />
        </div>
      </div>
    </div>

    <div v-else-if="filteredPresetItems.length" class="preset-list">
      <button
        v-for="{ preset, src } in filteredPresetItems"
        :key="preset.id"
        class="preset-item"
        :class="{ 'is-selected': preset.id === selectedId }"
        type="button"
        @click="emit('select', preset)"
      >
        <span class="preview-box">
          <img v-if="src" :src="src" :alt="preset.name" />
          <span v-else class="preview-placeholder">
            <Sparkles :size="18" aria-hidden="true" />
          </span>
        </span>

        <span class="preset-meta">
          <span class="preset-name">{{ preset.name }}</span>
          <span class="preset-tags">
            <VChip
              v-for="tag in preset.tags"
              :key="`${preset.id}-${tag}`"
              class="preset-tag"
              size="x-small"
              variant="tonal"
            >
              {{ tag }}
            </VChip>
          </span>
        </span>

        <span v-if="preset.id === selectedId" class="selected-badge">
          <Check :size="15" aria-hidden="true" />
        </span>
      </button>
    </div>

    <div v-else class="preset-empty" role="status">
      <Search :size="22" aria-hidden="true" />
      <span class="preset-empty__title">No preset</span>
      <span class="preset-empty__text">Try another filter.</span>
    </div>
  </section>
</template>

<style scoped>
.preset-gallery {
  display: flex;
  width: 100%;
  min-height: 0;
  flex-direction: column;
  gap: 12px;
}

.gallery-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 2px 2px 0;
}

.gallery-title {
  display: grid;
  min-width: 0;
  gap: 2px;
}

.section-title,
.section-subtitle {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.section-title {
  color: #f9fafb;
  font-size: 0.92rem;
  font-weight: 900;
}

.section-subtitle {
  color: #94a3b8;
  font-size: 0.72rem;
  font-weight: 800;
}

.count {
  flex: 0 0 auto;
  font-weight: 900;
}

.preset-search {
  flex: 0 0 auto;
}

.preset-search :deep(.v-field) {
  min-height: 44px;
  color: #e5e7eb;
  background: rgba(15, 23, 42, 0.76);
  border: 1px solid rgba(148, 163, 184, 0.15);
  border-radius: 8px;
  box-shadow: none;
}

.preset-search :deep(.v-field__input) {
  min-height: 42px;
  padding-top: 0;
  padding-bottom: 0;
}

.preset-search :deep(.v-field__prepend-inner),
.preset-search :deep(.v-field__clearable) {
  align-items: center;
  padding-top: 0;
}

.preset-list {
  display: grid;
  flex: 1 1 auto;
  min-height: 0;
  align-content: start;
  gap: 10px;
  overflow: auto;
  padding: 2px 4px 12px 0;
  scrollbar-gutter: stable;
}

.preset-item {
  position: relative;
  display: grid;
  grid-template-columns: 104px minmax(0, 1fr);
  gap: 8px;
  width: 100%;
  min-height: 78px;
  padding: 8px;
  color: inherit;
  text-align: left;
  background: rgba(15, 23, 42, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 8px;
  cursor: pointer;
  transition:
    border-color 160ms ease,
    background-color 160ms ease,
    transform 160ms ease;
}

.preset-item:hover {
  background: rgba(15, 23, 42, 0.96);
  border-color: rgba(125, 211, 252, 0.54);
  transform: translateY(-1px);
}

.preset-item.is-selected {
  background:
    linear-gradient(135deg, rgba(14, 165, 233, 0.18), rgba(34, 197, 94, 0.08)),
    rgba(15, 23, 42, 0.92);
  border-color: rgba(56, 189, 248, 0.88);
}

.preview-box {
  display: block;
  width: 104px;
  aspect-ratio: 1280 / 360;
  overflow: hidden;
  background: #0b1120;
  border-radius: 6px;
}

.preview-box img,
.preview-placeholder {
  display: block;
  width: 100%;
  height: 100%;
}

.preview-placeholder {
  display: grid;
  place-items: center;
  color: #7dd3fc;
  background:
    linear-gradient(135deg, rgba(14, 165, 233, 0.18), transparent 48%),
    #111827;
}

.preset-meta {
  display: grid;
  min-width: 0;
  align-content: center;
  gap: 8px;
}

.preset-name {
  overflow: hidden;
  color: #f8fafc;
  font-size: 0.86rem;
  font-weight: 900;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.preset-tags {
  display: flex;
  min-width: 0;
  flex-wrap: nowrap;
  gap: 4px;
  overflow: hidden;
}

.preset-tag {
  flex: 0 1 auto;
  min-width: 0;
  max-width: 96px;
  font-weight: 800;
}

.preset-tag :deep(.v-chip__content) {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.selected-badge {
  position: absolute;
  right: 8px;
  top: 8px;
  display: inline-grid;
  width: 24px;
  height: 24px;
  place-items: center;
  color: #04111f;
  background: #7dd3fc;
  border-radius: 999px;
}

.preset-skeleton {
  display: grid;
  grid-template-columns: 104px minmax(0, 1fr);
  gap: 8px;
  min-height: 78px;
  padding: 8px;
  background: rgba(15, 23, 42, 0.54);
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 8px;
}

.preset-skeleton :deep(.v-skeleton-loader) {
  background: transparent;
}

.preset-skeleton__copy {
  display: grid;
  align-content: center;
}

.preset-empty {
  display: grid;
  flex: 1 1 auto;
  min-height: 240px;
  align-content: center;
  justify-items: center;
  gap: 8px;
  padding: 28px 16px;
  color: #cbd5e1;
  text-align: center;
}

.preset-empty svg {
  color: #7dd3fc;
}

.preset-empty__title {
  color: #e5e7eb;
  font-size: 1.15rem;
  font-weight: 900;
}

.preset-empty__text {
  color: #94a3b8;
  font-size: 0.82rem;
  font-weight: 700;
}

.preset-list::-webkit-scrollbar {
  width: 10px;
}

.preset-list::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.45);
  border: 2px solid transparent;
  border-radius: 999px;
  background-clip: padding-box;
}
</style>
