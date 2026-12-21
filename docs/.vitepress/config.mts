import { defineConfig } from 'vitepress'

const base = process.env.VITEPRESS_BASE || '/'

export default defineConfig({
  title: '菌染亵渎 · FIB Wiki',
  description: 'Fungal Infection : Blasphemy 官方整合包玩家百科与实时图鉴库',
  lang: 'zh-CN',
  base,
  appearance: 'force-dark',
  head: [
    ['meta', { name: 'theme-color', content: '#09080a' }],
    ['link', { rel: 'icon', type: 'image/png', href: `${base}favicon.png` }],
    ['link', { rel: 'preconnect', href: 'https://fonts.loli.net' }],
    ['link', { rel: 'preconnect', href: 'https://gstatic.loli.net', crossorigin: '' }],
    [
      'link',
      {
        rel: 'stylesheet',
        href: 'https://fonts.loli.net/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans+SC:wght@400;500;600;700&display=swap'
      }
    ]
  ],
  themeConfig: {
    logo: '/logo-compact.png',
    siteTitle: false,
    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '搜索百科',
            buttonAriaLabel: '搜索百科'
          },
          modal: {
            noResultsText: '未找到匹配词条',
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
      { text: '全站百科', link: '/guides/' },
      { text: '避坑 FAQ', link: '/guides/progression-faq' },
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
          text: '全站百科总览',
          items: [{ text: '百科目录索引', link: '/guides/' }]
        },
        {
          text: '01 / 入门与进程总览',
          collapsed: false,
          items: [
            { text: '整合包介绍与特色', link: '/guides/intro' },
            { text: '安装配置与联机指南', link: '/guides/install-multiplayer' },
            { text: '前十日求生节奏', link: '/guides/first-10-days' },
            { text: '任务进程、世界事件与避坑 FAQ', link: '/guides/progression-faq' }
          ]
        },
        {
          text: '02 / 生存、生理与饮食',
          collapsed: false,
          items: [
            { text: '体温、部位伤与恢复机制', link: '/guides/lso-survival' },
            { text: '身体改造与菌丝共生', link: '/guides/body-modification' },
            { text: '均衡饮食与多模组烹饪', link: '/guides/diet-cooking' }
          ]
        },
        {
          text: '03 / 菌染生态与强敌图鉴',
          collapsed: false,
          items: [
            { text: '孢子演化与反制法则', link: '/guides/spore-ecology' },
            { text: '异端生物与自研扩展', link: '/guides/fib-heresy-mobs' },
            { text: '永恒之门与强敌 Boss', link: '/guides/gateways-bosses' }
          ]
        },
        {
          text: '04 / 枪械、近战与战术战斗',
          collapsed: false,
          items: [
            { text: 'TACZ 枪械与弹药产线', link: '/guides/tacz-firearms' },
            { text: '近战连击、潜行与处决', link: '/guides/melee-stealth-execution' },
            { text: '护甲分级与附魔属性', link: '/guides/armor-enchanting' }
          ]
        },
        {
          text: '05 / 工业、血肉与物流机动',
          collapsed: false,
          items: [
            { text: '机械动力与弹药/冷链产线', link: '/guides/create-industry' },
            { text: '血肉重铸与生物科技', link: '/guides/biomancy-biotech' },
            { text: '仓储网络与海陆空载具', link: '/guides/storage-mobility' }
          ]
        },
        {
          text: '06 / 禁忌魔法与饰品构筑',
          collapsed: false,
          items: [
            { text: '诡厄四层古卷与自定义仪式', link: '/guides/goety-scrolls' },
            { text: '神秘遗物、奇物与塔罗饰品', link: '/guides/relics-curios' }
          ]
        },
        {
          text: '07 / 经济贸易、聚落与同伴',
          collapsed: false,
          items: [
            { text: '黑市商店与现金流路线', link: '/guides/economy-blackmarket' },
            { text: '敌对城镇、压制器与世界探索', link: '/guides/hostile-towns-exploration' },
            { text: '世界建筑与车万女仆同伴', link: '/guides/companions-world' }
          ]
        }
      ],
      '/reference/': [
        {
          text: '实时档案',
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
