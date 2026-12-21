import { defineConfig } from 'vitepress'

export default defineConfig({
  title: '菌染亵渎 FIB Wiki',
  description: 'Fungal Infection : Blasphemy 整合包官方攻略站与资料检索库',
  lang: 'zh-CN',
  base: process.env.VITEPRESS_BASE || '/',
  appearance: 'dark',
  themeConfig: {
    search: {
      provider: 'local'
    },
    nav: [
      { text: '首页', link: '/' },
      { text: '玩法攻略', link: '/guides/' },
      { text: '实时数据检索', link: '/reference/scrolls' }
    ],
    sidebar: {
      '/guides/': [
        {
          text: '核心玩法攻略（DeepResearch 维护）',
          items: [
            { text: '总览', link: '/guides/' },
            { text: '开局与生存生存指引', link: '/guides/getting-started' },
            { text: '诡厄四层古卷与仪式', link: '/guides/goety-scrolls' },
            { text: '黑市经济与商店体系', link: '/guides/economy-blackmarket' }
          ]
        }
      ],
      '/reference/': [
        {
          text: '自动同步数据参考',
          items: [
            { text: '古卷与研究树', link: '/reference/scrolls' },
            { text: '常驻商店与黑市', link: '/reference/shops' },
            { text: '试炼门扉清单', link: '/reference/gateways' }
          ]
        }
      ]
    }
  }
})
