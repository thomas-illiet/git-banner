import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [vue()],
  root: 'frontend',
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./frontend/src', import.meta.url)),
    },
  },
  server: {
    port: 5173,
    proxy: {
      '/api': 'http://127.0.0.1:8001',
    },
  },
  build: {
    outDir: '../dist',
    emptyOutDir: true,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/@lucide/vue')) {
            return 'icons'
          }
          if (id.includes('node_modules/vuetify')) {
            return 'vuetify'
          }
          if (id.includes('node_modules/vue/') || id.includes('node_modules/@vue/')) {
            return 'vue'
          }
          if (
            id.includes('/frontend/src/components/banner/Editor')
            || id.includes('/frontend/src/components/banner/AssetPicker')
            || id.includes('/frontend/src/components/banner/ChipEditor')
            || id.includes('/frontend/src/components/banner/ColorField')
            || id.includes('/frontend/src/components/banner/ControlSection')
            || id.includes('/frontend/src/components/banner/ExportPanel')
            || id.includes('/frontend/src/components/banner/NumberSlider')
            || id.includes('/frontend/src/components/banner/SectionPill')
            || id.includes('/frontend/src/components/banner/editorOptions')
            || id.includes('/frontend/src/components/banner/useEditorPanelState')
          ) {
            return 'banner-editor'
          }
          if (
            id.includes('/frontend/src/components/banner/PresetGallery')
            || id.includes('/frontend/src/composables/usePresetPreviews')
            || id.includes('/frontend/src/components/banner/BannerPreview')
            || id.includes('/frontend/src/composables/usePreviewRender')
            || id.includes('/frontend/src/utils/svg')
          ) {
            return 'banner-surfaces'
          }
        },
      },
    },
  },
})
