<script setup lang="ts">
import { Upload } from '@lucide/vue'
import { computed, shallowRef } from 'vue'

import type { LogoConfig, LogoKind } from '@/types/banner'
import { sanitizeUploadedSvg } from '@/utils/svg'
import ColorField from './ColorField.vue'

const logo = defineModel<LogoConfig>({ required: true })
const importError = shallowRef('')

const logoKinds: Array<{ title: string; value: LogoKind }> = [
  { title: 'Glyph', value: 'glyph' },
  { title: 'Monogram', value: 'monogram' },
  { title: 'Jenkins', value: 'jenkins' },
  { title: 'SVG', value: 'svg' },
]

const glyphs = [
  'package',
  'cloud',
  'database',
  'shield',
  'terminal',
  'docs',
  'mobile',
  'rocket',
  'chart',
  'lock',
  'git',
  'globe',
  'flag',
  'mail',
  'cpu',
  'map',
  'audio',
  'book',
  'robot',
  'coffee',
  'branch',
]

const customSvgCode = computed({
  get: () => logo.value.customSvg ?? '',
  set: (value: string) => {
    importError.value = ''
    const code = value.trim() ? value : null
    if (code) {
      try {
        sanitizeUploadedSvg(code)
      } catch (error) {
        importError.value = error instanceof Error ? error.message : 'Invalid SVG'
        return
      }
    }
    logo.value = {
      ...logo.value,
      kind: 'svg',
      customSvg: code,
    }
  },
})

/** Read, sanitize, and attach an uploaded SVG as the current logo mark. */
async function handleSvgFile(files: File | File[] | null): Promise<void> {
  importError.value = ''
  const file = Array.isArray(files) ? files[0] : files
  if (!file) {
    return
  }

  try {
    const svg = sanitizeUploadedSvg(await file.text())
    logo.value = {
      ...logo.value,
      kind: 'svg',
      customSvg: svg,
    }
  } catch (error) {
    importError.value = error instanceof Error ? error.message : 'Invalid SVG'
  }
}
</script>

<template>
  <div class="asset-picker">
    <VSelect
      v-model="logo.kind"
      :items="logoKinds"
      label="Type"
      density="compact"
      item-title="title"
      item-value="value"
      variant="outlined"
      hide-details="auto"
    />

    <VSelect
      v-if="logo.kind === 'glyph'"
      v-model="logo.glyph"
      :items="glyphs"
      label="Glyph"
      density="compact"
      variant="outlined"
      hide-details="auto"
    />

    <VTextField
      v-if="logo.kind === 'monogram'"
      v-model="logo.label"
      label="Monogram"
      density="compact"
      maxlength="8"
      variant="outlined"
      hide-details="auto"
    />

    <VFileInput
      v-if="logo.kind === 'svg'"
      accept=".svg,image/svg+xml"
      density="compact"
      label="SVG logo"
      prepend-icon=""
      variant="outlined"
      hide-details="auto"
      @update:model-value="handleSvgFile"
    >
      <template #prepend-inner>
        <Upload :size="18" aria-hidden="true" />
      </template>
    </VFileInput>

    <VTextarea
      v-if="logo.kind === 'svg'"
      v-model="customSvgCode"
      class="svg-code-field"
      label="SVG code"
      rows="10"
      auto-grow
      density="compact"
      variant="outlined"
      spellcheck="false"
      :error-messages="importError ? [importError] : []"
      hide-details="auto"
    />

    <div class="color-grid">
      <ColorField v-model="logo.background" label="Background" />
      <ColorField v-model="logo.foreground" label="Foreground" />
    </div>

    <VAlert v-if="importError" type="error" density="compact" variant="tonal">
      {{ importError }}
    </VAlert>
  </div>
</template>

<style scoped>
.asset-picker {
  display: grid;
  gap: 10px;
}

.color-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
}

.svg-code-field {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
}

.svg-code-field :deep(textarea) {
  font-family: inherit;
  line-height: 1.45;
}
</style>
