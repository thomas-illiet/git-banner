<script setup lang="ts">
import { Download, RefreshCw } from '@lucide/vue'
import { computed, shallowRef } from 'vue'

import type { BannerConfig } from '@/types/banner'
import { svgToDataUri } from '@/utils/svg'

const props = defineProps<{
  config: BannerConfig
  svg: string
  isRendering: boolean
  error: string
}>()

const emit = defineEmits<{
  refresh: []
  exportSvg: []
}>()

const previewMode = shallowRef<'fit' | 'actual'>('fit')
const src = computed(() => (props.svg ? svgToDataUri(props.svg) : ''))
const sizeLabel = computed(() => `${props.config.canvas.width} x ${props.config.canvas.height}`)
const titleLabel = computed(() => props.config.content.title || props.config.metadata.title || 'Banner')
</script>

<template>
  <section class="preview-shell" aria-label="Preview">
    <div class="preview-toolbar">
      <div class="preview-title">
        <span class="preview-kicker">Live preview</span>
        <span class="preview-heading">{{ titleLabel }}</span>
      </div>

      <div class="preview-actions">
        <div class="preview-action-group">
          <VChip class="size-label" size="small" variant="tonal">
            {{ sizeLabel }}
          </VChip>

          <VBtnToggle
            v-model="previewMode"
            class="preview-mode"
            mandatory
            density="compact"
            variant="tonal"
          >
            <VBtn value="fit" size="small">Fit</VBtn>
            <VBtn value="actual" size="small">1:1</VBtn>
          </VBtnToggle>
        </div>

        <div class="preview-action-group">
          <VTooltip text="Refresh SVG">
            <template #activator="{ props: tooltipProps }">
              <VBtn
                v-bind="tooltipProps"
                icon
                size="small"
                variant="text"
                :loading="isRendering"
                @click="emit('refresh')"
              >
                <RefreshCw :size="18" aria-hidden="true" />
              </VBtn>
            </template>
          </VTooltip>

          <VBtn color="primary" variant="flat" @click="emit('exportSvg')">
            <Download :size="18" aria-hidden="true" />
            <span>SVG</span>
          </VBtn>
        </div>
      </div>
    </div>

    <div class="preview-stage" :class="{ 'is-actual': previewMode === 'actual' }">
      <VProgressLinear
        v-if="isRendering"
        class="render-progress"
        color="primary"
        height="3"
        indeterminate
      />

      <img
        v-if="src"
        class="banner-image"
        :class="{ 'is-actual': previewMode === 'actual' }"
        :src="src"
        :alt="config.metadata.title"
      />

      <div v-else class="preview-loading">
        <VProgressCircular indeterminate color="primary" size="34" />
        <span>Rendering</span>
      </div>
    </div>

    <VAlert v-if="error" class="preview-alert" type="warning" density="compact" variant="tonal">
      Backend unavailable, temporary local render.
    </VAlert>
  </section>
</template>

<style scoped>
.preview-shell {
  display: grid;
  min-height: 0;
  grid-template-rows: auto minmax(0, 1fr) auto;
  gap: 14px;
}

.preview-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  min-width: 0;
}

.preview-title {
  display: grid;
  min-width: 0;
  gap: 3px;
}

.preview-kicker {
  color: #7dd3fc;
  font-size: 0.68rem;
  font-weight: 900;
  letter-spacing: 0;
  line-height: 1;
  text-transform: uppercase;
}

.preview-heading {
  overflow: hidden;
  color: #f8fafc;
  font-size: 1.35rem;
  font-weight: 950;
  line-height: 1.12;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.preview-actions {
  display: flex;
  align-items: center;
  gap: 14px;
  min-width: 0;
}

.preview-action-group {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.size-label {
  flex: 0 0 auto;
  font-weight: 900;
}

.preview-mode {
  display: inline-flex;
  flex: 0 0 auto;
  gap: 6px;
  padding: 2px;
  background: rgba(15, 23, 42, 0.42);
  border: 1px solid rgba(148, 163, 184, 0.14);
  border-radius: 8px;
}

.preview-mode :deep(.v-btn) {
  min-width: 44px;
  border-radius: 6px;
  font-weight: 900;
  letter-spacing: 0;
  text-transform: none;
}

.preview-stage {
  position: relative;
  display: grid;
  min-height: 460px;
  place-items: center;
  padding: clamp(14px, 3vw, 36px);
  overflow: auto;
  background:
    linear-gradient(90deg, rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(135deg, rgba(15, 23, 42, 0.68), rgba(2, 6, 23, 0.92));
  background-size: 24px 24px, 24px 24px, auto;
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 8px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
}

.preview-stage.is-actual {
  align-items: start;
  justify-items: start;
}

.render-progress {
  position: absolute;
  left: 0;
  right: 0;
  top: 0;
  z-index: 1;
  border-radius: 8px 8px 0 0;
}

.banner-image {
  display: block;
  width: min(100%, 1280px);
  height: auto;
  border-radius: 8px;
  box-shadow:
    0 28px 70px rgba(0, 0, 0, 0.4),
    0 0 0 1px rgba(255, 255, 255, 0.08);
}

.banner-image.is-actual {
  width: auto;
  max-width: none;
}

.preview-loading {
  display: grid;
  justify-items: center;
  gap: 12px;
  color: #cbd5e1;
  font-size: 0.82rem;
  font-weight: 900;
}

.preview-alert {
  max-width: 520px;
}

@media (max-width: 760px) {
  .preview-toolbar {
    display: grid;
    align-items: stretch;
  }

  .preview-actions {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    gap: 12px;
  }

  .preview-action-group {
    gap: 10px;
  }

  .preview-heading {
    font-size: 1.08rem;
    white-space: normal;
  }

  .preview-stage {
    min-height: 360px;
  }
}
</style>
