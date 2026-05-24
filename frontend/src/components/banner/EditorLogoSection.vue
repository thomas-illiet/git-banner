<script setup lang="ts">
import type { BannerConfig } from '@/types/banner'
import AssetPicker from './AssetPicker.vue'
import ControlSection from './ControlSection.vue'

const config = defineModel<BannerConfig>({ required: true })
</script>

<template>
  <ControlSection title="Logo">
    <AssetPicker v-model="config.logo" />
  </ControlSection>
</template>
