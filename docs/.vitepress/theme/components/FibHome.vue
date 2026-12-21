<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'
import catalogData from '../../../../kb/player/catalog.json'
import CodexExplorer from './CodexExplorer.vue'

interface CatalogEntry {
  kind: string
}

const entries: CatalogEntry[] = Array.isArray((catalogData as any).entries)
  ? (catalogData as any).entries
  : []

const stats = computed(() => {
  const count = (kind: string) => entries.filter((e) => e.kind === kind).length
  return [
    { value: 271, label: '收录模组', unit: '个' },
    { value: 21, label: '系统百科', unit: '篇' },
    { value: count('shop_item'), label: '商铺与黑市', unit: '项' },
    { value: count('scroll') + count('gateway'), label: '古卷与门扉', unit: '条' }
  ]
})

const journeys = [
  {
    num: '01',
    title: '初识《菌染亵渎》',
    subtitle: 'ABOUT THIS MODPACK',
    desc: '没玩过？30 秒看懂这包到底好玩在哪：暗黑废都生存、孢子生态演化、自研身体改造与处决演出。',
    link: '/guides/intro',
    accent: 'crimson',
    icon: 'eye'
  },
  {
    num: '02',
    title: '入坑与前十日求生',
    subtitle: 'INSTALL & FIRST 10 DAYS',
    desc: '版本配置、光影优化、联机须知，以及从起始安全屋逃生到熬过第 10 天心智苏醒的完整节奏。',
    link: '/guides/first-10-days',
    accent: 'gold',
    icon: 'flame'
  },
  {
    num: '03',
    title: '全站七大专题百科',
    subtitle: 'FULL ENCYCLOPEDIA',
    desc: '按系统细化收录全部自研与主流模组：生理改造、孢子强敌、枪械处决、机械血肉、诡厄饰品与城镇同伴。',
    link: '/guides/',
    accent: 'amber',
    icon: 'book'
  },
  {
    num: '04',
    title: '高频避坑与 FAQ',
    subtitle: 'TROUBLESHOOTING & FAQ',
    desc: '汇总玩家最常卡关的问题：仪式为什么失败、探险家指南针怎么搜结构、黑市与门扉在哪找。',
    link: '/guides/progression-faq',
    accent: 'violet',
    icon: 'shield'
  }
]
</script>

<template>
  <div class="fib-home">
    <!-- Cinematic Full-Bleed Hero Stage -->
    <section class="hero-stage">
      <div
        class="hero-backdrop"
        :style="{ backgroundImage: `url(${withBase('/hero-art.jpg')})` }"
      ></div>
      <div class="hero-vignette"></div>

      <!-- Subtle Drifting Spore Embers -->
      <div class="spore-layer" aria-hidden="true">
        <span class="spore s1"></span>
        <span class="spore s2"></span>
        <span class="spore s3"></span>
        <span class="spore s4"></span>
        <span class="spore s5"></span>
        <span class="spore s6"></span>
      </div>

      <div class="hero-inner">
        <div class="hero-eyebrow">
          <span class="eyebrow-dot"></span>
          <span>MINECRAFT 1.20.1 · FORGE 47.4 · 官方玩家百科</span>
        </div>

        <h1 class="hero-title">菌染亵渎</h1>
        <p class="hero-en">FUNGAL INFECTION : BLASPHEMY</p>

        <p class="hero-lead">
          断电废都、赤色菌丝、枪火机械与禁忌仪式的暗黑硬核生存整合包。<br />
          无论你是初次听说的新人，还是正在攻坚终局的老玩家，这里都有完整实测百科与实时图鉴。
        </p>

        <div class="hero-actions">
          <a :href="withBase('/guides/intro')" class="btn-primary">
            <span>新人 30 秒初识</span>
            <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" width="16" height="16">
              <path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </a>
          <a :href="withBase('/guides/')" class="btn-secondary">
            浏览七大百科
          </a>
          <a :href="withBase('/codex')" class="btn-ghost">
            实时图鉴检索
          </a>
        </div>

        <!-- Live Reliquary Telemetry Bar -->
        <div class="telemetry-bar">
          <div v-for="item in stats" :key="item.label" class="telemetry-item">
            <div class="telemetry-val">
              {{ item.value }}<span class="telemetry-unit">{{ item.unit }}</span>
            </div>
            <div class="telemetry-label">{{ item.label }}</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Four Player-Journey Entry Cards -->
    <section class="home-section">
      <div class="section-head">
        <span class="section-kicker">START YOUR JOURNEY</span>
        <h2 class="section-title">从入坑到精通，按需直达</h2>
        <p class="section-desc">告别零碎黑话，按「认识整合包 → 顺利开局 → 查全套系统 → 解决卡关」四步清晰导航。</p>
      </div>

      <div class="chapter-grid">
        <a
          v-for="ch in journeys"
          :key="ch.num"
          :href="withBase(ch.link)"
          class="chapter-card"
          :class="'accent-' + ch.accent"
        >
          <div class="chapter-top">
            <span class="chapter-roman">{{ ch.num }}</span>
            <div class="chapter-icon-box">
              <svg v-if="ch.icon === 'eye'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
                <path d="M2 12s3.8-6.5 10-6.5S22 12 22 12s-3.8 6.5-10 6.5S2 12 2 12Z" />
                <circle cx="12" cy="12" r="2.8" />
              </svg>
              <svg v-else-if="ch.icon === 'flame'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
                <path d="M12 3c.5 4-3 6-3 10a5 5 0 0 0 10 0c0-3.5-2.5-6-3.5-8-.5 2-1.5 3-2.5 3.5.5-2 0-4-1-5.5Z" stroke-linejoin="round" />
              </svg>
              <svg v-else-if="ch.icon === 'book'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
                <path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v17H6.5A2.5 2.5 0 0 0 4 22V5.5Z" />
                <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20" />
              </svg>
              <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
                <path d="M12 3 5 6v6c0 4.5 3 7.8 7 9 4-1.2 7-4.5 7-9V6l-7-3Z" stroke-linejoin="round" />
                <path d="M9.5 12l1.8 1.8 3.6-3.8" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </div>
          </div>

          <div class="chapter-sub">{{ ch.subtitle }}</div>
          <h3 class="chapter-title">{{ ch.title }}</h3>
          <p class="chapter-desc">{{ ch.desc }}</p>

          <div class="chapter-foot">
            <span>立即查看</span>
            <span class="chapter-arrow">→</span>
          </div>
        </a>
      </div>
    </section>

    <!-- Embedded Live Codex Workbench -->
    <section class="home-section codex-preview-section">
      <div class="section-head">
        <span class="section-kicker">LIVE ARCHIVE</span>
        <h2 class="section-title">即时图鉴检索台</h2>
        <p class="section-desc">
          所有古卷前置、常驻黑市售价、自定义祭坛与试炼门扉直接同步自整合包最新仓库，输入关键词即可秒查。
        </p>
      </div>

      <CodexExplorer :compact="true" />

      <div class="codex-full-link">
        <a :href="withBase('/codex')" class="btn-secondary">进入完整图鉴检索页 →</a>
      </div>
    </section>

    <!-- Quiet Atmospheric Footer -->
    <footer class="fib-footer">
      <div class="footer-inner">
        <div class="footer-brand">
          <span class="footer-title">菌染亵渎 · Fungal Infection : Blasphemy</span>
          <span class="footer-note">整合包玩家百科与实时图鉴库 · 同步自官方仓库</span>
        </div>
        <div class="footer-links">
          <a :href="withBase('/guides/')">七大百科</a>
          <a :href="withBase('/reference/scrolls')">古卷列表</a>
          <a :href="withBase('/reference/shops')">商店明细</a>
          <a :href="withBase('/reference/gateways')">门扉清单</a>
          <a :href="withBase('/llms.txt')" target="_blank" rel="noopener">Bot / LLMs 索引</a>
        </div>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.fib-home {
  position: relative;
  color: #ece5da;
  overflow-x: clip;
}

.hero-stage {
  position: relative;
  min-height: 82vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 96px 24px 72px;
  overflow: hidden;
  border-bottom: 1px solid rgba(207, 168, 107, 0.16);
}

.hero-backdrop {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center 32%;
  filter: saturate(1.08) contrast(1.06) brightness(0.62);
  transform: scale(1.03);
}

.hero-vignette {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 65% 58% at 50% 42%, rgba(16, 10, 14, 0.25) 0%, rgba(8, 7, 10, 0.88) 80%),
    linear-gradient(180deg, rgba(8, 7, 10, 0.62) 0%, rgba(8, 7, 10, 0.18) 38%, rgba(8, 7, 10, 0.96) 100%);
}

.spore-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
}

.spore {
  position: absolute;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: radial-gradient(circle, #ff7a84 0%, rgba(200, 55, 69, 0) 75%);
  opacity: 0;
  animation: sporeFloat 11s infinite ease-in-out;
}

.s1 { left: 14%; top: 72%; animation-delay: 0s; width: 5px; height: 5px; }
.s2 { left: 28%; top: 58%; animation-delay: 2.2s; background: radial-gradient(circle, #ebd09e 0%, rgba(207, 168, 107, 0) 75%); }
.s3 { left: 46%; top: 80%; animation-delay: 4.1s; width: 6px; height: 6px; }
.s4 { left: 66%; top: 64%; animation-delay: 1.5s; }
.s5 { left: 78%; top: 75%; animation-delay: 5.4s; background: radial-gradient(circle, #ebd09e 0%, rgba(207, 168, 107, 0) 75%); }
.s6 { left: 88%; top: 52%; animation-delay: 3.3s; width: 5px; height: 5px; }

@keyframes sporeFloat {
  0% { transform: translateY(20px) translateX(0) scale(0.7); opacity: 0; }
  25% { opacity: 0.75; }
  75% { opacity: 0.45; }
  100% { transform: translateY(-140px) translateX(22px) scale(1.25); opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .spore { animation: none; display: none; }
}

.hero-inner {
  position: relative;
  z-index: 2;
  max-width: 860px;
  width: 100%;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.hero-eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  padding: 6px 16px;
  border-radius: 999px;
  border: 1px solid rgba(207, 168, 107, 0.34);
  background: rgba(12, 9, 15, 0.72);
  backdrop-filter: blur(8px);
  font-family: 'Cinzel', 'Noto Sans SC', serif;
  font-size: 0.76rem;
  letter-spacing: 0.16em;
  color: #ebd09e;
  margin-bottom: 22px;
}

.eyebrow-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #e85d68;
  box-shadow: 0 0 10px #e85d68;
}

.hero-title {
  margin: 0;
  font-family: 'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif;
  font-size: clamp(3rem, 7vw, 4.9rem);
  font-weight: 900;
  letter-spacing: 0.14em;
  line-height: 1.12;
  background: linear-gradient(180deg, #fff6e5 0%, #e5c285 52%, #c9515c 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 8px 28px rgba(0, 0, 0, 0.7));
}

.hero-en {
  margin: 10px 0 0;
  font-family: 'Cinzel', Georgia, serif;
  font-size: clamp(0.85rem, 1.8vw, 1.1rem);
  letter-spacing: 0.34em;
  color: rgba(235, 208, 158, 0.78);
  text-transform: uppercase;
}

.hero-lead {
  margin: 24px 0 0;
  max-width: 640px;
  font-size: 1.02rem;
  line-height: 1.85;
  color: #d6cabd;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.85);
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 14px;
  margin-top: 34px;
}

.btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 28px;
  border-radius: 999px;
  background: linear-gradient(135deg, #b82d3b 0%, #8f1d2a 100%);
  border: 1px solid rgba(235, 208, 158, 0.48);
  color: #fff5e6 !important;
  font-weight: 600;
  font-size: 0.95rem;
  letter-spacing: 0.04em;
  text-decoration: none !important;
  box-shadow: 0 8px 28px rgba(184, 45, 59, 0.42), inset 0 1px 0 rgba(255, 232, 198, 0.25);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 34px rgba(200, 55, 69, 0.55), inset 0 1px 0 rgba(255, 232, 198, 0.35);
}

.btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 26px;
  border-radius: 999px;
  background: rgba(16, 12, 20, 0.78);
  border: 1px solid rgba(207, 168, 107, 0.42);
  color: #ebd09e !important;
  font-weight: 500;
  font-size: 0.95rem;
  letter-spacing: 0.04em;
  text-decoration: none !important;
  backdrop-filter: blur(8px);
  transition: all 0.2s ease;
}

.btn-secondary:hover {
  background: rgba(207, 168, 107, 0.14);
  border-color: #ebd09e;
  transform: translateY(-2px);
}

.btn-ghost {
  display: inline-flex;
  align-items: center;
  padding: 12px 22px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(8, 7, 10, 0.45);
  color: #cfc3b6 !important;
  font-size: 0.92rem;
  text-decoration: none !important;
  transition: all 0.2s ease;
}

.btn-ghost:hover {
  border-color: rgba(207, 168, 107, 0.4);
  color: #f4e6ce !important;
}

.telemetry-bar {
  margin-top: 48px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  width: 100%;
  max-width: 720px;
  border-radius: 16px;
  background: rgba(12, 9, 16, 0.76);
  border: 1px solid rgba(207, 168, 107, 0.24);
  backdrop-filter: blur(12px);
  overflow: hidden;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.48);
}

.telemetry-item {
  padding: 18px 14px;
  text-align: center;
  position: relative;
}

.telemetry-item:not(:last-child)::after {
  content: '';
  position: absolute;
  right: 0;
  top: 22%;
  bottom: 22%;
  width: 1px;
  background: linear-gradient(180deg, transparent, rgba(207, 168, 107, 0.28), transparent);
}

.telemetry-val {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 1.65rem;
  font-weight: 700;
  color: #f2dfb9;
  line-height: 1.2;
}

.telemetry-unit {
  font-size: 0.82rem;
  font-family: 'Noto Sans SC', sans-serif;
  color: #cfa86b;
  margin-left: 3px;
}

.telemetry-label {
  margin-top: 4px;
  font-size: 0.78rem;
  color: #9c8f85;
  letter-spacing: 0.04em;
}

@media (max-width: 640px) {
  .telemetry-bar { grid-template-columns: repeat(2, 1fr); }
  .telemetry-item:nth-child(2)::after { display: none; }
  .telemetry-item:nth-child(1),
  .telemetry-item:nth-child(2) { border-bottom: 1px solid rgba(207, 168, 107, 0.14); }
}

.home-section {
  max-width: 1180px;
  margin: 0 auto;
  padding: 78px 24px 20px;
}

.section-head {
  text-align: center;
  margin-bottom: 38px;
}

.section-kicker {
  display: inline-block;
  font-family: 'Cinzel', serif;
  font-size: 0.76rem;
  letter-spacing: 0.28em;
  color: #c83745;
  margin-bottom: 8px;
}

.section-title {
  margin: 0;
  font-family: 'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif;
  font-size: clamp(1.7rem, 3.2vw, 2.25rem);
  font-weight: 700;
  color: #f3e6cf;
  letter-spacing: 0.06em;
}

.section-desc {
  margin: 10px auto 0;
  max-width: 580px;
  font-size: 0.95rem;
  color: #9e9188;
  line-height: 1.75;
}

.chapter-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

@media (max-width: 1024px) {
  .chapter-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 600px) {
  .chapter-grid { grid-template-columns: 1fr; }
}

.chapter-card {
  position: relative;
  display: flex;
  flex-direction: column;
  padding: 24px 22px 22px;
  border-radius: 16px;
  background: linear-gradient(165deg, rgba(23, 18, 29, 0.92), rgba(12, 9, 16, 0.96));
  border: 1px solid rgba(207, 168, 107, 0.16);
  text-decoration: none !important;
  overflow: hidden;
  transition: transform 0.24s ease, border-color 0.24s ease, box-shadow 0.24s ease;
}

.chapter-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, rgba(207, 168, 107, 0.55), transparent);
  opacity: 0.5;
  transition: opacity 0.24s ease;
}

.chapter-card:hover {
  transform: translateY(-5px);
  border-color: rgba(207, 168, 107, 0.45);
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.5), 0 0 28px rgba(200, 55, 69, 0.14);
}

.chapter-card:hover::before { opacity: 1; }

.chapter-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 18px;
}

.chapter-roman {
  font-family: 'Cinzel', serif;
  font-size: 1.25rem;
  font-weight: 700;
  color: rgba(207, 168, 107, 0.52);
  letter-spacing: 0.1em;
}

.chapter-icon-box {
  width: 40px;
  height: 40px;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(207, 168, 107, 0.08);
  border: 1px solid rgba(207, 168, 107, 0.22);
  color: #ebd09e;
}

.chapter-icon-box svg { width: 20px; height: 20px; }

.accent-crimson .chapter-icon-box {
  background: rgba(200, 55, 69, 0.14);
  border-color: rgba(200, 55, 69, 0.36);
  color: #f2838c;
}

.chapter-sub {
  font-family: 'Cinzel', serif;
  font-size: 0.68rem;
  letter-spacing: 0.18em;
  color: #84776e;
  margin-bottom: 6px;
}

.chapter-title {
  margin: 0 0 10px;
  font-family: 'Noto Serif SC', 'Source Han Serif SC', 'Songti SC', 'STSong', serif;
  font-size: 1.18rem;
  font-weight: 700;
  color: #f3e7d3;
}

.chapter-desc {
  margin: 0;
  flex: 1;
  font-size: 0.88rem;
  line-height: 1.72;
  color: #a99d92;
}

.chapter-foot {
  margin-top: 20px;
  padding-top: 14px;
  border-top: 1px solid rgba(207, 168, 107, 0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.84rem;
  color: #cfa86b;
  font-weight: 500;
}

.chapter-arrow { transition: transform 0.2s ease; }
.chapter-card:hover .chapter-arrow { transform: translateX(4px); }

.codex-preview-section { padding-bottom: 64px; }
.codex-full-link { display: flex; justify-content: center; margin-top: 28px; }

.fib-footer {
  margin-top: 44px;
  border-top: 1px solid rgba(207, 168, 107, 0.14);
  background: rgba(7, 6, 9, 0.92);
}

.footer-inner {
  max-width: 1180px;
  margin: 0 auto;
  padding: 28px 24px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.footer-brand { display: flex; flex-direction: column; gap: 3px; }
.footer-title { font-family: 'Noto Serif SC', serif; font-size: 0.94rem; color: #dcc295; }
.footer-note { font-size: 0.78rem; color: #776c64; }
.footer-links { display: flex; flex-wrap: wrap; gap: 18px; font-size: 0.84rem; }
.footer-links a { color: #9e9188; text-decoration: none; transition: color 0.18s ease; }
.footer-links a:hover { color: #ebd09e; }
</style>
