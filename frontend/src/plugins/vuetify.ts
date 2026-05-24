import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'

import { createVuetify } from 'vuetify'
import {
  VAlert,
  VApp,
  VAppBar,
  VBtn,
  VBtnToggle,
  VChip,
  VColorPicker,
  VFileInput,
  VForm,
  VMain,
  VMenu,
  VNavigationDrawer,
  VProgressCircular,
  VProgressLinear,
  VSelect,
  VSheet,
  VSkeletonLoader,
  VSlider,
  VSnackbar,
  VSpacer,
  VSwitch,
  VTextField,
  VTextarea,
  VTooltip,
  VWindow,
  VWindowItem,
} from 'vuetify/components'
import { Ripple } from 'vuetify/directives'
import { aliases, mdi } from 'vuetify/iconsets/mdi'

export const vuetify = createVuetify({
  components: {
    VAlert,
    VApp,
    VAppBar,
    VBtn,
    VBtnToggle,
    VChip,
    VColorPicker,
    VFileInput,
    VForm,
    VMain,
    VMenu,
    VNavigationDrawer,
    VProgressCircular,
    VProgressLinear,
    VSelect,
    VSheet,
    VSkeletonLoader,
    VSlider,
    VSnackbar,
    VSpacer,
    VSwitch,
    VTextField,
    VTextarea,
    VTooltip,
    VWindow,
    VWindowItem,
  },
  directives: {
    Ripple,
  },
  defaults: {
    VBtn: {
      rounded: 'lg',
      style: 'letter-spacing: 0; text-transform: none; font-weight: 800;',
    },
    VField: {
      color: 'primary',
    },
    VSlider: {
      color: 'primary',
    },
    VTooltip: {
      location: 'bottom',
    },
  },
  icons: {
    defaultSet: 'mdi',
    aliases,
    sets: {
      mdi,
    },
  },
  theme: {
    defaultTheme: 'bannerStudio',
    themes: {
      bannerStudio: {
        dark: true,
        colors: {
          background: '#0B0F14',
          surface: '#111827',
          'surface-bright': '#1F2937',
          'surface-variant': '#334155',
          primary: '#38BDF8',
          secondary: '#F59E0B',
          accent: '#22C55E',
          success: '#22C55E',
          warning: '#F59E0B',
          error: '#FB7185',
          info: '#7DD3FC',
        },
      },
    },
  },
})
