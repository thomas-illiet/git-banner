<script setup lang="ts">
import type { EditorTabItem } from './editorOptions'

const activeTab = defineModel<string>({ required: true })

defineProps<{
  tabs: EditorTabItem[]
}>()
</script>

<template>
  <nav class="editor-rail" aria-label="Configuration sections">
    <button
      v-for="tab in tabs"
      :key="tab.value"
      class="rail-item"
      :class="{ 'is-active': tab.value === activeTab }"
      type="button"
      @click="activeTab = tab.value"
    >
      <span class="rail-icon">
        <component :is="tab.icon" :size="17" aria-hidden="true" />
      </span>
      <span class="rail-copy">
        <span class="rail-title">{{ tab.title }}</span>
        <span class="rail-summary">{{ tab.summary }}</span>
      </span>
    </button>
  </nav>
</template>

<style scoped>
.editor-rail {
  display: flex;
  min-width: 0;
  flex-direction: column;
  gap: 8px;
  overflow-x: hidden;
  overflow-y: auto;
  padding: 12px 8px 12px 12px;
  background: rgba(2, 6, 23, 0.34);
  border-right: 1px solid rgba(148, 163, 184, 0.12);
  scrollbar-width: thin;
}

.rail-item {
  appearance: none;
  display: grid;
  width: 100%;
  min-height: 88px;
  grid-template-rows: 30px auto;
  align-content: start;
  justify-items: center;
  gap: 8px;
  padding: 10px 8px;
  color: #94a3b8;
  font: inherit;
  text-align: center;
  background: rgba(15, 23, 42, 0.48);
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 8px;
  cursor: pointer;
  transition:
    background-color 160ms ease,
    border-color 160ms ease,
    color 160ms ease,
    transform 160ms ease;
}

.rail-item:hover {
  color: #e5e7eb;
  background: rgba(15, 23, 42, 0.82);
  border-color: rgba(125, 211, 252, 0.34);
  transform: translateY(-1px);
}

.rail-item.is-active {
  color: #f8fafc;
  background:
    linear-gradient(135deg, rgba(56, 189, 248, 0.22), rgba(34, 197, 94, 0.08)),
    rgba(15, 23, 42, 0.96);
  border-color: rgba(56, 189, 248, 0.72);
  box-shadow:
    inset 0 -3px 0 #38bdf8,
    0 0 0 1px rgba(56, 189, 248, 0.16);
}

.rail-icon {
  display: inline-grid;
  width: 30px;
  height: 30px;
  place-items: center;
  color: currentColor;
  background: rgba(2, 6, 23, 0.38);
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 8px;
}

.rail-copy {
  display: grid;
  min-width: 0;
  align-content: start;
  justify-items: center;
  gap: 4px;
}

.rail-title,
.rail-summary {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.rail-title {
  font-size: 0.74rem;
  font-weight: 950;
  line-height: 1.12;
}

.rail-summary {
  color: #94a3b8;
  font-size: 0.63rem;
  font-weight: 800;
  line-height: 1.18;
}

.rail-item.is-active .rail-summary {
  color: #bfdbfe;
}

.editor-rail::-webkit-scrollbar {
  width: 10px;
}

.editor-rail::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.45);
  border: 2px solid transparent;
  border-radius: 999px;
  background-clip: padding-box;
}

@media (max-width: 560px) {
  .editor-rail {
    padding: 10px 6px 10px 10px;
  }

  .rail-item {
    min-height: 84px;
    padding: 9px 7px;
  }

  .rail-title {
    font-size: 0.68rem;
  }

  .rail-summary {
    font-size: 0.6rem;
  }
}
</style>
