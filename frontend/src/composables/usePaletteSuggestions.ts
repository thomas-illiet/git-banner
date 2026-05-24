import type { BannerConfig, ThemeConfig } from '@/types/banner'

export interface PaletteSuggestion {
  name: string
  theme: Pick<
    ThemeConfig,
    | 'backgroundFrom'
    | 'backgroundMid'
    | 'backgroundTo'
    | 'accentPrimary'
    | 'accentSecondary'
    | 'accentTertiary'
  >
}

const palettes: PaletteSuggestion[] = [
  {
    name: 'Signal',
    theme: {
      backgroundFrom: '#111827',
      backgroundMid: '#1F2937',
      backgroundTo: '#0F172A',
      accentPrimary: '#E11D48',
      accentSecondary: '#F59E0B',
      accentTertiary: '#38BDF8',
    },
  },
  {
    name: 'Circuit',
    theme: {
      backgroundFrom: '#07121F',
      backgroundMid: '#17324A',
      backgroundTo: '#0B1220',
      accentPrimary: '#06B6D4',
      accentSecondary: '#A3E635',
      accentTertiary: '#F97316',
    },
  },
  {
    name: 'Studio',
    theme: {
      backgroundFrom: '#101827',
      backgroundMid: '#2D2A42',
      backgroundTo: '#111827',
      accentPrimary: '#F472B6',
      accentSecondary: '#38BDF8',
      accentTertiary: '#22C55E',
    },
  },
  {
    name: 'Terminal',
    theme: {
      backgroundFrom: '#020617',
      backgroundMid: '#052E16',
      backgroundTo: '#0F172A',
      accentPrimary: '#22C55E',
      accentSecondary: '#A3E635',
      accentTertiary: '#38BDF8',
    },
  },
]

/** Suggest and apply small curated palettes from the current banner content. */
export function usePaletteSuggestions() {
  /** Rank palettes by text hints, then fill the remaining slots with stable defaults. */
  function suggestionsFor(config: BannerConfig): PaletteSuggestion[] {
    const seed = `${config.content.title} ${config.content.subtitle}`.toLowerCase()
    const preferred = palettes.filter((palette) => seed.includes(palette.name.toLowerCase()))
    return [...preferred, ...palettes.filter((palette) => !preferred.includes(palette))].slice(0, 4)
  }

  /** Return a new config with only the theme palette fields replaced. */
  function applyPalette(config: BannerConfig, suggestion: PaletteSuggestion): BannerConfig {
    return {
      ...config,
      theme: {
        ...config.theme,
        ...suggestion.theme,
      },
    }
  }

  return {
    suggestionsFor,
    applyPalette,
  }
}
