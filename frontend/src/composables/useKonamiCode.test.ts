import { mount } from '@vue/test-utils'
import { defineComponent, shallowRef } from 'vue'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { useKonamiCode } from './useKonamiCode'

const KONAMI_CODES = [
  'ArrowUp',
  'ArrowUp',
  'ArrowDown',
  'ArrowDown',
  'ArrowLeft',
  'ArrowRight',
  'ArrowLeft',
  'ArrowRight',
  'KeyB',
  'KeyA',
]

afterEach(() => {
  document.body.innerHTML = ''
})

function mountHarness(onUnlock: () => void, enabled = shallowRef(true)) {
  return mount(defineComponent({
    setup() {
      useKonamiCode({ enabled, onUnlock })
      return () => null
    },
  }), {
    attachTo: document.body,
  })
}

function dispatchKey(code: string, target: EventTarget = window, key = ''): void {
  target.dispatchEvent(new KeyboardEvent('keydown', { bubbles: true, code, key }))
}

function dispatchKonami(target: EventTarget = window): void {
  KONAMI_CODES.forEach((code) => dispatchKey(code, target))
}

describe('useKonamiCode', () => {
  it('calls onUnlock after the exact Konami sequence', () => {
    const onUnlock = vi.fn()
    const wrapper = mountHarness(onUnlock)

    dispatchKonami()

    expect(onUnlock).toHaveBeenCalledTimes(1)
    wrapper.unmount()
  })

  it('resets the sequence after a wrong key', () => {
    const onUnlock = vi.fn()
    const wrapper = mountHarness(onUnlock)

    dispatchKey('ArrowUp')
    dispatchKey('ArrowUp')
    dispatchKey('KeyX')
    KONAMI_CODES.slice(2).forEach((code) => dispatchKey(code))

    expect(onUnlock).not.toHaveBeenCalled()

    dispatchKonami()

    expect(onUnlock).toHaveBeenCalledTimes(1)
    wrapper.unmount()
  })

  it('accepts letter keys even when the physical key code is localized', () => {
    const onUnlock = vi.fn()
    const wrapper = mountHarness(onUnlock)

    KONAMI_CODES.slice(0, 8).forEach((code) => dispatchKey(code))
    dispatchKey('KeyB', window, 'b')
    dispatchKey('KeyQ', window, 'a')

    expect(onUnlock).toHaveBeenCalledTimes(1)
    wrapper.unmount()
  })

  it('ignores key events from text inputs', () => {
    const onUnlock = vi.fn()
    const wrapper = mountHarness(onUnlock)
    const input = document.createElement('input')
    document.body.append(input)

    dispatchKonami(input)

    expect(onUnlock).not.toHaveBeenCalled()

    dispatchKonami()

    expect(onUnlock).toHaveBeenCalledTimes(1)
    wrapper.unmount()
  })

  it('removes its listener when the owner component unmounts', () => {
    const onUnlock = vi.fn()
    const wrapper = mountHarness(onUnlock)

    wrapper.unmount()
    dispatchKonami()

    expect(onUnlock).not.toHaveBeenCalled()
  })
})
