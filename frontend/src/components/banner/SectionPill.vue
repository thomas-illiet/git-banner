<template>
  <span class="section-pill">
    <slot />
  </span>
</template>

<style scoped>
.section-pill {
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
</style>
