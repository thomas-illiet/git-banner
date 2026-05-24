import { mount } from '@vue/test-utils'
import { nextTick } from 'vue'
import { afterEach, describe, expect, it, vi } from 'vitest'

import SecretPongBreakout from './SecretPongBreakout.vue'

vi.mock('kontra', () => ({
  collides: vi.fn(() => false),
  GameLoop: vi.fn(() => ({
    start: vi.fn(),
    stop: vi.fn(),
  })),
  init: vi.fn(() => ({
    context: {
      clearRect: vi.fn(),
      createLinearGradient: vi.fn(() => ({ addColorStop: vi.fn() })),
      fillRect: vi.fn(),
      beginPath: vi.fn(),
      moveTo: vi.fn(),
      lineTo: vi.fn(),
      stroke: vi.fn(),
      save: vi.fn(),
      restore: vi.fn(),
      fill: vi.fn(),
      fillText: vi.fn(),
      quadraticCurveTo: vi.fn(),
      closePath: vi.fn(),
      arc: vi.fn(),
    },
  })),
}))

const VBtnStub = {
  emits: ['click'],
  template: '<button v-bind="$attrs" type="button" @click="$emit(\'click\', $event)"><slot /></button>',
}

const VTooltipStub = {
  template: '<span><slot name="activator" :props="{}" /></span>',
}

afterEach(() => {
  vi.clearAllMocks()
})

function mountGame(props: { open?: boolean, blockLabels?: string[] } = {}) {
  return mount(SecretPongBreakout, {
    props: {
      blockLabels: ['Text', 'Render', 'SVG'],
      open: false,
      ...props,
    },
    global: {
      stubs: {
        VBtn: VBtnStub,
        VTooltip: VTooltipStub,
      },
    },
  })
}

async function settleGameMount(): Promise<void> {
  await nextTick()
  await nextTick()
}

describe('SecretPongBreakout', () => {
  it('renders the overlay only when open', async () => {
    const wrapper = mountGame()

    expect(wrapper.find('.secret-pong').exists()).toBe(false)

    await wrapper.setProps({ open: true })
    await settleGameMount()

    expect(wrapper.find('.secret-pong').exists()).toBe(true)
  })

  it('emits close from Escape and the close button', async () => {
    const wrapper = mountGame({ open: true })
    await settleGameMount()

    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'Escape' }))
    await wrapper.get('[aria-label="Close Pong mode"]').trigger('click')

    expect(wrapper.emitted('close')).toHaveLength(2)
  })

  it('initializes block metadata from the provided labels', async () => {
    const blockLabels = ['Text', 'Layout', 'Colors', 'Logo']
    const wrapper = mountGame({ blockLabels, open: true })
    await settleGameMount()

    expect(wrapper.get('canvas').attributes('data-block-labels')).toBe(blockLabels.join(','))
    expect(wrapper.text()).toContain('Blocks')
    expect(wrapper.text()).toContain(String(blockLabels.length))
  })
})
