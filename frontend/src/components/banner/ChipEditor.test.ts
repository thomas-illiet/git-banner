import { shallowMount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import ChipEditor from '@/components/banner/ChipEditor.vue'
import type { ChipConfig } from '@/types/banner'

describe('ChipEditor', () => {
  it('emits immutable chip label and color updates', async () => {
    const chips: ChipConfig[] = [{ label: 'AWS', color: '#FF9900' }]
    const wrapper = shallowMount(ChipEditor, {
      props: {
        modelValue: chips,
      },
      global: {
        stubs: {
          ColorField: true,
          Plus: true,
          Trash2: true,
          VBtn: true,
          VTextField: true,
        },
      },
    })

    wrapper.findComponent({ name: 'VTextField' }).vm.$emit('update:modelValue', 'Cloud')
    expect(wrapper.emitted('update:modelValue')?.[0]).toEqual([[{ label: 'Cloud', color: '#FF9900' }]])

    await wrapper.setProps({ modelValue: [{ label: 'Cloud', color: '#FF9900' }] })
    wrapper.findComponent({ name: 'ColorField' }).vm.$emit('update:modelValue', '#38BDF8')
    expect(wrapper.emitted('update:modelValue')?.[1]).toEqual([[{ label: 'Cloud', color: '#38BDF8' }]])
    expect(chips).toEqual([{ label: 'AWS', color: '#FF9900' }])
  })
})
