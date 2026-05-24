import type { PaletteSuggestion } from '@/composables/usePaletteSuggestions'
import {
  cloneBannerConfig,
  type BackgroundStyle,
  type BannerConfig,
} from '@/types/banner'

type RandomSource = () => number

const BACKGROUND_STYLES = [
  'wave',
  'split',
  'orbit',
  'mesh',
  'aurora',
  'topo',
  'diagonal',
  'matrix',
  'constellation',
  'strata',
] as const satisfies readonly BackgroundStyle[]

const DENSITIES = [3, 4, 5, 6, 7, 8, 9, 10] as const

/** Create a visibly different banner variant without mutating the source config. */
export function createRandomBannerVariant(
  config: BannerConfig,
  paletteSuggestions: readonly PaletteSuggestion[],
  random: RandomSource = Math.random,
): BannerConfig {
  const next = cloneBannerConfig(config)
  const suggestion = pickOne(paletteSuggestions, random)

  if (suggestion) {
    next.theme = {
      ...next.theme,
      ...suggestion.theme,
    }
  }

  next.background.style = pickDifferent(BACKGROUND_STYLES, config.background.style, random)
  next.background.density = pickDifferent(DENSITIES, config.background.density, random)
  next.background.waveOpacity = randomDecimal(0.08, 0.32, random)
  next.background.gridOpacity = randomDecimal(0.06, 0.28, random)
  next.patterns = createRandomPatterns(random)
  next.effects = {
    shadow: randomBool(0.85, random),
    glow: randomBool(0.58, random),
    glass: randomBool(0.5, random),
    noise: randomBool(0.36, random),
  }
  next.metadata.title = `${next.content.title} variant`

  return next
}

function createRandomPatterns(random: RandomSource): BannerConfig['patterns'] {
  const patterns = {
    grid: randomBool(0.74, random),
    wave: randomBool(0.68, random),
    dots: randomBool(0.48, random),
    circuit: randomBool(0.46, random),
    rings: randomBool(0.42, random),
    scanlines: randomBool(0.36, random),
  }

  if (!Object.values(patterns).some(Boolean)) {
    patterns.wave = true
  }

  return patterns
}

function pickDifferent<T>(items: readonly T[], current: T, random: RandomSource): T {
  const candidates = items.filter((item) => item !== current)
  const picked = pickOne(candidates.length ? candidates : items, random)
  if (picked === undefined) {
    return current
  }
  return picked
}

function pickOne<T>(items: readonly T[], random: RandomSource): T | undefined {
  if (!items.length) {
    return undefined
  }
  return items[Math.floor(clampedRandom(random) * items.length)]
}

function randomBool(probability: number, random: RandomSource): boolean {
  return clampedRandom(random) < probability
}

function randomDecimal(min: number, max: number, random: RandomSource): number {
  return Number((min + clampedRandom(random) * (max - min)).toFixed(2))
}

function clampedRandom(random: RandomSource): number {
  const value = random()
  if (!Number.isFinite(value)) {
    return 0
  }
  return Math.min(0.999_999, Math.max(0, value))
}
