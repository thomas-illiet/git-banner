<script setup lang="ts">
import { X } from '@lucide/vue'

defineProps<{
  closable: boolean
  description: string
  pills: string[]
  title: string
}>()

const emit = defineEmits<{
  close: []
}>()
</script>

<template>
  <header class="editor-hero">
    <div class="hero-copy">
      <span class="hero-kicker">Editing</span>
      <span class="hero-title">{{ title }}</span>
      <span class="hero-description">{{ description }}</span>
    </div>

    <VTooltip v-if="closable" text="Close">
      <template #activator="{ props: tooltipProps }">
        <VBtn
          v-bind="tooltipProps"
          aria-label="Close editor panel"
          class="hero-close"
          icon
          size="small"
          variant="text"
          @click="emit('close')"
        >
          <X :size="18" aria-hidden="true" />
        </VBtn>
      </template>
    </VTooltip>

    <div class="hero-pills">
      <span v-for="pill in pills" :key="pill" class="panel-pill">{{ pill }}</span>
    </div>
  </header>
</template>

<style scoped>
.editor-hero {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 12px;
  padding: 16px 16px 14px;
  background:
    linear-gradient(135deg, rgba(56, 189, 248, 0.16), transparent 46%),
    linear-gradient(225deg, rgba(245, 158, 11, 0.12), transparent 52%),
    rgba(2, 6, 23, 0.48);
  border-bottom: 1px solid rgba(148, 163, 184, 0.14);
}

.hero-copy {
  display: grid;
  align-content: center;
  min-width: 0;
  gap: 3px;
}

.hero-kicker {
  color: #7dd3fc;
  font-size: 0.66rem;
  font-weight: 950;
  line-height: 1;
  text-transform: uppercase;
}

.hero-title,
.hero-description {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.hero-title {
  color: #f8fafc;
  font-size: 1.12rem;
  font-weight: 950;
  line-height: 1.15;
}

.hero-description {
  color: #94a3b8;
  font-size: 0.74rem;
  font-weight: 800;
}

.hero-close {
  align-self: start;
}

.hero-pills {
  display: flex;
  grid-column: 1 / -1;
  min-width: 0;
  flex-wrap: wrap;
  gap: 6px;
}

.panel-pill {
  display: inline-flex;
  align-items: center;
  min-height: 24px;
  max-width: 100%;
  padding: 0 9px;
  overflow: hidden;
  color: #dbeafe;
  font-size: 0.68rem;
  font-weight: 900;
  line-height: 1;
  text-overflow: ellipsis;
  background: rgba(15, 23, 42, 0.76);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 999px;
  white-space: nowrap;
}

@media (max-width: 560px) {
  .editor-hero {
    padding: 14px 12px 12px;
  }
}
</style>
