<script setup lang="ts">
import { Download, PanelLeft, PanelRight, RefreshCw, Shuffle } from '@lucide/vue'

interface QuickStat {
  label: string
  value: string
}

defineProps<{
  activePresetLabel: string
  isRendering: boolean
  presetStatus: string
  quickStats: QuickStat[]
}>()

const emit = defineEmits<{
  createVariant: []
  exportSvg: []
  render: []
  toggleEditor: []
  togglePreset: []
}>()
</script>

<template>
  <VAppBar class="studio-appbar" flat height="64">
    <VTooltip text="Presets">
      <template #activator="{ props: tooltipProps }">
        <VBtn
          v-bind="tooltipProps"
          icon
          variant="text"
          @click="emit('togglePreset')"
        >
          <PanelLeft :size="20" aria-hidden="true" />
        </VBtn>
      </template>
    </VTooltip>

    <div class="appbar-title">
      <span class="brand-title">Git Banner SVG Studio</span>
      <span class="brand-subtitle">{{ activePresetLabel }} · {{ presetStatus }}</span>
    </div>

    <VSpacer />

    <div class="appbar-stats">
      <span v-for="stat in quickStats" :key="stat.label" class="stat-pill">
        <span class="stat-pill__label">{{ stat.label }}</span>
        <span class="stat-pill__value">{{ stat.value }}</span>
      </span>
    </div>

    <div class="header-actions">
      <VTooltip text="Generate a variant">
        <template #activator="{ props: tooltipProps }">
          <VBtn v-bind="tooltipProps" variant="tonal" @click="emit('createVariant')">
            <Shuffle :size="18" aria-hidden="true" />
            <span class="action-label">Variant</span>
          </VBtn>
        </template>
      </VTooltip>

      <VTooltip text="Render again">
        <template #activator="{ props: tooltipProps }">
          <VBtn v-bind="tooltipProps" variant="tonal" :loading="isRendering" @click="emit('render')">
            <RefreshCw :size="18" aria-hidden="true" />
            <span class="action-label">Render</span>
          </VBtn>
        </template>
      </VTooltip>

      <VTooltip text="Export SVG">
        <template #activator="{ props: tooltipProps }">
          <VBtn v-bind="tooltipProps" color="primary" variant="flat" @click="emit('exportSvg')">
            <Download :size="18" aria-hidden="true" />
            <span class="action-label">SVG</span>
          </VBtn>
        </template>
      </VTooltip>

      <VTooltip text="Edit">
        <template #activator="{ props: tooltipProps }">
          <VBtn
            v-bind="tooltipProps"
            icon
            variant="text"
            @click="emit('toggleEditor')"
          >
            <PanelRight :size="20" aria-hidden="true" />
          </VBtn>
        </template>
      </VTooltip>
    </div>
  </VAppBar>
</template>

<style scoped>
.studio-appbar {
  color: #f8fafc;
  background:
    linear-gradient(90deg, rgba(14, 165, 233, 0.12), transparent 42%),
    rgba(7, 11, 18, 0.92);
  border-bottom: 1px solid rgba(148, 163, 184, 0.16);
  backdrop-filter: blur(18px);
}

.studio-appbar :deep(.v-toolbar__content) {
  gap: 10px;
  padding-inline: 14px;
}

.appbar-title {
  display: grid;
  min-width: 170px;
  gap: 2px;
}

.brand-title,
.brand-subtitle,
.stat-pill__value {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.brand-title {
  max-width: 310px;
  color: #f8fafc;
  font-size: 0.95rem;
  font-weight: 900;
}

.brand-subtitle {
  max-width: 360px;
  color: #94a3b8;
  font-size: 0.72rem;
  font-weight: 800;
}

.appbar-stats {
  display: flex;
  align-items: center;
  gap: 8px;
  min-width: 0;
}

.stat-pill {
  display: grid;
  min-width: 0;
  max-width: 170px;
  gap: 1px;
  padding: 6px 10px;
  background: rgba(15, 23, 42, 0.62);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 8px;
}

.stat-pill__label {
  color: #7dd3fc;
  font-size: 0.62rem;
  font-weight: 900;
  line-height: 1;
  text-transform: uppercase;
}

.stat-pill__value {
  color: #e5e7eb;
  font-size: 0.73rem;
  font-weight: 850;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

@media (max-width: 1180px) {
  .appbar-stats {
    display: none;
  }

  .brand-title {
    max-width: 230px;
  }

  .brand-subtitle {
    max-width: 260px;
  }
}

@media (max-width: 960px) {
  .action-label {
    display: none;
  }

  .header-actions {
    gap: 2px;
  }
}

@media (max-width: 760px) {
  .studio-appbar :deep(.v-toolbar__content) {
    padding-inline: 8px;
  }

  .brand-title {
    max-width: 170px;
  }

  .brand-subtitle {
    display: none;
  }
}
</style>
