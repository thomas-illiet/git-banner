<script setup lang="ts">
defineProps<{
  title: string
}>()
</script>

<template>
  <section class="control-section">
    <div class="control-section__header">
      <span class="control-section__title">{{ title }}</span>
      <div v-if="$slots.actions" class="control-section__actions">
        <slot name="actions" />
      </div>
    </div>

    <div class="control-section__body">
      <slot />
    </div>
  </section>
</template>

<style scoped>
.control-section {
  display: grid;
  gap: 12px;
  padding: 14px;
  background:
    linear-gradient(180deg, rgba(15, 23, 42, 0.78), rgba(15, 23, 42, 0.46)),
    rgba(2, 6, 23, 0.42);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 8px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.03);
}

.control-section__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  min-height: 26px;
}

.control-section__title {
  color: #f8fafc;
  font-size: 0.78rem;
  font-weight: 900;
}

.control-section__actions {
  display: flex;
  align-items: center;
  gap: 6px;
}

.control-section__body {
  display: grid;
  gap: 10px;
}
</style>
