import { defineConfig } from 'vitepress'

export default defineConfig({
  title: '菌染亵渎 · FIB 典籍',
  description: 'Fungal Infection : Blasphemy 官方整合包典籍、攻略与实时图鉴库',
  lang: 'zh-CN',
  base: process.env.VITEPRESS_BASE || '/',
  appearance: 'force-dark',
  head: [
    ['meta', { name: 'theme-color', content: '#08070a' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    [
      'link',
      {
        rel: 'stylesheet',
        href: 'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;800&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Serif+SC:wght@500;700;900&display=swap'
      }
    ]
  ],
  themeConfig: {
    siteTitle: '菌染亵渎 FIB',
    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '检索典籍',
            buttonAriaLabel: '检索典籍'
          },
          modal: {
            noResultsText: '未在典籍中找到匹配词条',
            resetButtonTitle: '清除条件',
            footer: {
              selectText: '选择',
              navigateText: '切换'
            }
          }
        }
      }
    },
    nav: [
      { text: '首页', link: '/' },
      { text: '图鉴检索', link: '/codex' },
      { text: '玩法典籍', link: '/guides/' },
      {
        text: '数据档案',
        items: [
          { text: '古卷与研究树', link: '/reference/scrolls' },
          { text: '常驻商店与黑市', link: '/reference/shops' },
          { text: '试炼门扉清单', link: '/reference/gateways' }
        ]
      }
    ],
    sidebar: {
      '/guides/': [
        {
          text: '核心玩法典籍',
          items: [
            { text: '典籍总览', link: '/guides/' },
            { text: '开局与生存指引', link: '/guides/getting-started' },
            { text: '诡厄四层古卷与仪式', link: '/guides/goety-scrolls' },
            { text: '黑市经济与商店体系', link: '/guides/economy-blackmarket' },
            { text: '菌染生态与终局进阶', link: '/guides/fungal-survival' }
          ]
        }
      ],
      '/reference/': [
        {
          text: '整合包实时档案',
          items: [
            { text: '交互式图鉴检索台', link: '/codex' },
            { text: '古卷与研究树', link: '/reference/scrolls' },
            { text: '常驻商店与黑市', link: '/reference/shops' },
            { text: '试炼门扉清单', link: '/reference/gateways' }
          ]
        }
      ]
    },
    outline: {
      level: [2, 3],
      label: '本页目录'
    },
    docFooter: {
      prev: '上一篇',
      next: '下一篇'
    },
    darkModeSwitchLabel: '外观',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '返回顶部',
    socialLinks: [
      { icon: 'github', link: 'https://github.com/rumengfangxing/Fungal-Infection-Blasphemy-' }
    ]
  }
})
