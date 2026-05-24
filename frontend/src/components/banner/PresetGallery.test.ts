import { shallowMount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import PresetGallery from '@/components/banner/PresetGallery.vue'
import { createDefaultBannerConfig, type Preset } from '@/types/banner'

const preset: Preset = {
  id: 'demo',
  name: 'Demo',
  tags: ['test', 'svg'],
  config: createDefaultBannerConfig(),
}

const secondPreset: Preset = {
  ...preset,
  id: 'api-ops',
  name: 'API Ops',
  tags: ['infra', 'api'],
}

function mountPresetGallery(presets: Preset[] = [preset]) {
  return shallowMount(PresetGallery, {
    props: {
      presets,
      selectedId: '',
      previewSvgs: {
        demo: '<svg width="1280" height="360"></svg>',
      },
    },
    global: {
      stubs: {
        Check: true,
        Search: true,
        Sparkles: true,
        VChip: true,
        VEmptyState: true,
        VSkeletonLoader: true,
        VTextField: true,
      },
    },
  })
}

describe('PresetGallery', () => {
  it('emits selected preset from the SVG preset list', async () => {
    const wrapper = mountPresetGallery()

    await wrapper.get('button').trigger('click')

    expect(wrapper.emitted('select')?.[0]).toEqual([preset])
    expect(wrapper.text()).toContain('Demo')
  })

  it('keeps the search input mounted when clear emits null', async () => {
    const wrapper = mountPresetGallery([preset, secondPreset])
    const searchField = wrapper.findComponent({ name: 'VTextField' })

    searchField.vm.$emit('update:modelValue', 'zzzz')
    await wrapper.vm.$nextTick()

    expect(wrapper.text()).toContain('No preset')

    searchField.vm.$emit('update:modelValue', null)
    await wrapper.vm.$nextTick()

    expect(wrapper.findComponent({ name: 'VTextField' }).exists()).toBe(true)
    expect(wrapper.text()).toContain('Demo')
    expect(wrapper.text()).toContain('API Ops')
  })
})
