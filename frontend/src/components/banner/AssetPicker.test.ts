import { shallowMount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import AssetPicker from '@/components/banner/AssetPicker.vue'
import type { LogoConfig } from '@/types/banner'

const logo: LogoConfig = {
  kind: 'svg',
  label: 'GH',
  glyph: 'package',
  background: '#F9FAFB',
  foreground: '#111827',
  customSvg: '<svg viewBox="0 0 10 10"><circle cx="5" cy="5" r="4"/></svg>',
}

describe('AssetPicker', () => {
  it('emits edited custom SVG code from the textarea', () => {
    const wrapper = shallowMount(AssetPicker, {
      props: {
        modelValue: logo,
      },
      global: {
        stubs: {
          ColorField: true,
          Upload: true,
          VAlert: true,
          VFileInput: true,
          VSelect: true,
          VTextField: true,
          VTextarea: true,
        },
      },
    })

    const nextSvg = '<svg viewBox="0 0 8 8"><rect width="8" height="8"/></svg>'
    wrapper.findComponent({ name: 'VTextarea' }).vm.$emit('update:modelValue', nextSvg)

    expect(wrapper.emitted('update:modelValue')?.[0]).toEqual([
      {
        ...logo,
        customSvg: nextSvg,
      },
    ])
  })
})
