import { onMounted, onUnmounted, toValue } from 'vue'
import type { MaybeRefOrGetter } from 'vue'

interface UseKonamiCodeOptions {
  onUnlock: () => void
  enabled?: MaybeRefOrGetter<boolean>
}

const KONAMI_SEQUENCE = [
  { codes: ['ArrowUp'], keys: ['ArrowUp'] },
  { codes: ['ArrowUp'], keys: ['ArrowUp'] },
  { codes: ['ArrowDown'], keys: ['ArrowDown'] },
  { codes: ['ArrowDown'], keys: ['ArrowDown'] },
  { codes: ['ArrowLeft'], keys: ['ArrowLeft'] },
  { codes: ['ArrowRight'], keys: ['ArrowRight'] },
  { codes: ['ArrowLeft'], keys: ['ArrowLeft'] },
  { codes: ['ArrowRight'], keys: ['ArrowRight'] },
  { codes: ['KeyB'], keys: ['b'] },
  { codes: ['KeyA'], keys: ['a'] },
] as const

const EDITABLE_SELECTOR = 'input, textarea, select, [contenteditable="true"]'

/** Listen for the Konami code while staying out of normal text entry. */
export function useKonamiCode({ enabled = true, onUnlock }: UseKonamiCodeOptions) {
  let sequenceIndex = 0

  function reset(): void {
    sequenceIndex = 0
  }

  function handleKeydown(event: KeyboardEvent): void {
    if (!toValue(enabled) || isEditableTarget(event.target)) {
      return
    }

    const expectedStep = KONAMI_SEQUENCE[sequenceIndex]

    if (matchesStep(event, expectedStep)) {
      sequenceIndex += 1
      if (sequenceIndex === KONAMI_SEQUENCE.length) {
        reset()
        onUnlock()
      }
      return
    }

    sequenceIndex = matchesStep(event, KONAMI_SEQUENCE[0]) ? 1 : 0
  }

  onMounted(() => {
    window.addEventListener('keydown', handleKeydown)
  })

  onUnmounted(() => {
    window.removeEventListener('keydown', handleKeydown)
  })

  return {
    reset,
  }
}

function matchesStep(event: KeyboardEvent, step: (typeof KONAMI_SEQUENCE)[number]): boolean {
  const key = event.key.toLowerCase()
  return step.codes.some((code) => code === event.code) || step.keys.some((expectedKey) => expectedKey === key)
}

function isEditableTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) {
    return false
  }

  return Boolean(target.closest(EDITABLE_SELECTOR) || target.isContentEditable)
}
