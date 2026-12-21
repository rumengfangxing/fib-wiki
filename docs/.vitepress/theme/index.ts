import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import FibHome from './components/FibHome.vue'
import CodexExplorer from './components/CodexExplorer.vue'
import SporeFieldCanvas from './components/SporeFieldCanvas.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('FibHome', FibHome)
    app.component('CodexExplorer', CodexExplorer)
    app.component('SporeFieldCanvas', SporeFieldCanvas)
  }
} satisfies Theme
