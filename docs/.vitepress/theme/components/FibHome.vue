<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'
import catalogData from '../../../../kb/player/catalog.json'
import CodexExplorer from './CodexExplorer.vue'
import SporeFieldCanvas from './SporeFieldCanvas.vue'

interface CatalogEntry {
  kind: string
}

const entries: CatalogEntry[] = Array.isArray((catalogData as any).entries)
  ? (catalogData as any).entries
  : []

const stats = computed(() => {
  const count = (kind: string) => entries.filter((e) => e.kind === kind).length
  return [
    { value: '271', label: 'MODS', desc: '收录模组' },
    { value: '21', label: 'GUIDES', desc: '系统百科' },
    { value: String(count('shop_item')), label: 'MARKET', desc: '商铺条目' },
    { value: String(count('scroll') + count('gateway')), label: 'ARCHIVE', desc: '古卷与门扉' }
  ]
})

const journeys = [
  {
    num: '01',
    code: 'OVERVIEW',
    title: '初识《菌染亵渎》',
    desc: '没玩过？30 秒看懂核心体验：断电废都、孢子演化压迫、自研身体改造与处决机制。',
    link: '/guides/intro'
  },
  {
    num: '02',
    code: 'SURVIVAL',
    title: '入坑与前十日求生',
    desc: '运行配置、内置光影与联机须知，以及逃离起始安全屋、熬过第 10 天心智苏醒的节奏。',
    link: '/guides/first-10-days'
  },
  {
    num: '03',
    code: 'ENCYCLOPEDIA',
    title: '全站七大专题百科',
    desc: '按系统细化收录全部自研与主流模组：生理改造、孢子强敌、枪械处决、工业血肉、诡厄与城镇。',
    link: '/guides/'
  },
  {
    num: '04',
    code: 'DIAGNOSTICS',
    title: '高频避坑与 FAQ',
    desc: '汇总玩家最常卡关的问题：仪式失败排查、探险家指南针 81 座双语结构名与存储防卡指南。',
    link: '/guides/progression-faq'
  }
]

function handleCardMove(e: MouseEvent) {
  const el = e.currentTarget as HTMLElement
  const rect = el.getBoundingClientRect()
  el.style.setProperty('--mx', `${e.clientX - rect.left}px`)
  el.style.setProperty('--my', `${e.clientY - rect.top}px`)
}
</script>

<template>
  <div class="fib-min-home">
    <!-- Hero Cover Featuring Full Pixel Emblem Logo -->
    <section class="hero-stage">
      <SporeFieldCanvas />
      <div class="hero-radial-fade" aria-hidden="true"></div>

      <div class="hero-inner">
        <div class="status-pill">
          <span class="pulse-dot"></span>
          <span>MC 1.20.1 · FORGE 47.4 · 官方玩家百科</span>
        </div>

        <h1 class="sr-only">菌染亵渎 Fungal Infection : Blasphemy 官方百科</h1>

        <div class="hero-logo-wrap">
          <div class="hero-logo-aura" aria-hidden="true"></div>
          <img
            :src="withBase('/logo-hero.png')"
            alt="Fungal Infection : Blasphemy"
            class="hero-logo-img"
            width="1024"
            height="515"
          />
        </div>

        <p class="hero-cn-tag">菌染亵渎 // 断电废都 · 孢子演化 · 枪火机械 · 禁忌仪式</p>

        <p class="hero-desc">
          面向玩家的完整实测百科与实时图鉴库，覆盖全部 271 个模组与自研系统。
        </p>

        <div class="hero-actions">
          <a :href="withBase('/guides/intro')" class="btn-crimson">
            <span>新人 30 秒初识</span>
            <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" width="15" height="15">
              <path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </a>
          <a :href="withBase('/guides/')" class="btn-outline">浏览七大百科</a>
          <a :href="withBase('/codex')" class="btn-ghost">图鉴检索台</a>
        </div>

        <!-- Crisp Pixel-Border Telemetry Grid -->
        <div class="telemetry-grid">
          <div v-for="s in stats" :key="s.label" class="telemetry-cell">
            <div class="telemetry-code">{{ s.label }}</div>
            <div class="telemetry-num">{{ s.value }}</div>
            <div class="telemetry-desc">{{ s.desc }}</div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4-Step Player Journey Bento Grid -->
    <section class="section-block">
      <div class="section-head">
        <span class="mono-kicker">01 // NAVIGATION</span>
        <h2 class="section-title">按游玩阶段直达</h2>
      </div>

      <div class="bento-grid">
        <a
          v-for="item in journeys"
          :key="item.num"
          :href="withBase(item.link)"
          class="bento-card"
          @mousemove="handleCardMove"
        >
          <div class="bento-top">
            <span class="bento-num">{{ item.num }}</span>
            <span class="bento-code">{{ item.code }}</span>
          </div>
          <h3 class="bento-title">{{ item.title }}</h3>
          <p class="bento-desc">{{ item.desc }}</p>
          <div class="bento-foot">
            <span>进入章节</span>
            <span class="bento-arrow">→</span>
          </div>
        </a>
      </div>
    </section>

    <!-- Live Interactive Codex -->
    <section class="section-block section-codex">
      <div class="section-head">
        <span class="mono-kicker">02 // LIVE CODEX</span>
        <h2 class="section-title">实时图鉴检索台</h2>
      </div>

      <CodexExplorer :compact="true" />

      <div class="section-more">
        <a :href="withBase('/codex')" class="btn-outline">打开完整图鉴页 →</a>
      </div>
    </section>

    <!-- Minimal Footer -->
    <footer class="min-footer">
      <div class="footer-inner">
        <span class="footer-copy">FIB // Fungal Infection : Blasphemy Official Wiki</span>
        <div class="footer-links">
          <a :href="withBase('/guides/')">百科目录</a>
          <a :href="withBase('/reference/scrolls')">古卷档案</a>
          <a :href="withBase('/reference/shops')">黑市商铺</a>
          <a :href="withBase('/reference/gateways')">试炼门扉</a>
          <a :href="withBase('/llms.txt')" target="_blank" rel="noopener">LLMs / Bot 索引</a>
        </div>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.fib-min-home {
  position: relative;
  background: #09080a;
  color: #e8e3da;
  overflow-x: clip;
}

/* Hero Cover */
.hero-stage {
  position: relative;
  min-height: 78vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 72px 24px 64px;
  border-bottom: 1px solid rgba(232, 227, 218, 0.08);
  overflow: hidden;
}

.hero-radial-fade {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background:
    radial-gradient(ellipse 68% 58% at 50% 42%, transparent 0%, rgba(9, 8, 10, 0.72) 74%, #09080a 100%),
    radial-gradient(ellipse 46% 32% at 50% 24%, rgba(184, 50, 62, 0.13), transparent 72%),
    radial-gradient(ellipse 30% 22% at 50% 18%, rgba(154, 184, 38, 0.06), transparent 65%);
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

.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 5px 13px;
  border-radius: 4px;
  border: 1px solid rgba(232, 227, 218, 0.12);
  background: rgba(16, 14, 17, 0.86);
  backdrop-filter: blur(8px);
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.09em;
  color: #a39d94;
  margin-bottom: 18px;
}

.pulse-dot {
  width: 6px;
  height: 6px;
  border-radius: 1px;
  background: #9ab826;
  box-shadow: 0 0 8px rgba(154, 184, 38, 0.85);
  animation: pulseDot 2.4s ease-in-out infinite;
}

@keyframes pulseDot {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.45; transform: scale(0.85); }
}

/* Full Emblem Logo Showcase */
.hero-logo-wrap {
  position: relative;
  width: min(640px, 92vw);
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hero-logo-aura {
  position: absolute;
  inset: 10% 8%;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(184, 50, 62, 0.24) 0%, rgba(154, 184, 38, 0.07) 48%, transparent 74%);
  filter: blur(28px);
  pointer-events: none;
}

.hero-logo-img {
  position: relative;
  z-index: 1;
  width: 100%;
  height: auto;
  display: block;
  user-select: none;
  filter: drop-shadow(0 12px 28px rgba(0, 0, 0, 0.78)) drop-shadow(0 0 18px rgba(184, 50, 62, 0.2));
  animation: logoFloat 6s ease-in-out infinite;
}

@keyframes logoFloat {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-4px); }
}

@media (prefers-reduced-motion: reduce) {
  .hero-logo-img { animation: none; }
}

.hero-cn-tag {
  margin: 18px 0 0;
  font-family: var(--vp-font-family-mono);
  font-size: clamp(0.76rem, 1.35vw, 0.9rem);
  letter-spacing: 0.14em;
  color: #cfc9bf;
}

.hero-desc {
  margin: 10px 0 0;
  max-width: 540px;
  font-size: 0.94rem;
  line-height: 1.72;
  color: #8f8980;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  margin-top: 26px;
}

.btn-crimson {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 22px;
  border-radius: 5px;
  background: #b8323e;
  border: 1px solid rgba(232, 227, 218, 0.16);
  color: #faf7f2 !important;
  font-size: 0.9rem;
  font-weight: 600;
  text-decoration: none !important;
  box-shadow: 0 4px 18px rgba(184, 50, 62, 0.28);
  transition: transform 0.16s ease, background-color 0.16s ease, box-shadow 0.16s ease;
}

.btn-crimson:hover {
  background: #cc3a47;
  box-shadow: 0 6px 22px rgba(212, 66, 78, 0.38);
  transform: translateY(-1px);
}

.btn-outline {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  border-radius: 5px;
  border: 1px solid rgba(232, 227, 218, 0.16);
  background: rgba(16, 14, 17, 0.85);
  color: #e8e3da !important;
  font-size: 0.9rem;
  font-weight: 500;
  text-decoration: none !important;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}

.btn-outline:hover {
  border-color: rgba(154, 184, 38, 0.5);
  background: rgba(154, 184, 38, 0.07);
}

.btn-ghost {
  display: inline-flex;
  align-items: center;
  padding: 10px 16px;
  border-radius: 5px;
  color: #a39d94 !important;
  font-size: 0.88rem;
  text-decoration: none !important;
  transition: color 0.16s ease;
}

.btn-ghost:hover {
  color: #e8e3da !important;
}

/* Telemetry Hairline Grid */
.telemetry-grid {
  margin-top: 42px;
  width: 100%;
  max-width: 720px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1px;
  background: rgba(232, 227, 218, 0.09);
  border: 1px solid rgba(232, 227, 218, 0.09);
  border-radius: 6px;
  overflow: hidden;
}

.telemetry-cell {
  background: rgba(14, 12, 15, 0.92);
  padding: 15px 12px;
  text-align: center;
}

.telemetry-code {
  font-family: var(--vp-font-family-mono);
  font-size: 0.65rem;
  letter-spacing: 0.12em;
  color: #6c665f;
}

.telemetry-num {
  margin-top: 4px;
  font-family: var(--vp-font-family-mono);
  font-size: 1.42rem;
  font-weight: 600;
  color: #e8e3da;
}

.telemetry-desc {
  margin-top: 2px;
  font-size: 0.76rem;
  color: #9e988f;
}

@media (max-width: 640px) {
  .telemetry-grid { grid-template-columns: repeat(2, 1fr); }
}

/* Sections */
.section-block {
  max-width: 1140px;
  margin: 0 auto;
  padding: 68px 24px 12px;
}

.section-head {
  margin-bottom: 22px;
}

.mono-kicker {
  display: block;
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.14em;
  color: #9ab826;
  margin-bottom: 6px;
}

.section-title {
  margin: 0;
  font-size: 1.42rem;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: #e8e3da;
}

/* Sharp Organic Bento Grid */
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1px;
  background: rgba(232, 227, 218, 0.09);
  border: 1px solid rgba(232, 227, 218, 0.09);
  border-radius: 6px;
  overflow: hidden;
}

@media (max-width: 1024px) {
  .bento-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 600px) {
  .bento-grid { grid-template-columns: 1fr; }
}

.bento-card {
  position: relative;
  display: flex;
  flex-direction: column;
  padding: 24px 22px;
  background: #100e11;
  text-decoration: none !important;
  overflow: hidden;
  transition: background-color 0.2s ease;
}

.bento-card::before {
  content: '';
  position: absolute;
  inset: 0;
  opacity: 0;
  pointer-events: none;
  background: radial-gradient(300px circle at var(--mx, 50%) var(--my, 50%), rgba(184, 50, 62, 0.14), transparent 65%);
  transition: opacity 0.22s ease;
}

.bento-card:hover {
  background: #151216;
}

.bento-card:hover::before {
  opacity: 1;
}

.bento-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-family: var(--vp-font-family-mono);
  font-size: 0.7rem;
  letter-spacing: 0.1em;
  margin-bottom: 18px;
}

.bento-num {
  color: #d4424e;
  font-weight: 600;
}

.bento-code {
  color: #6c665f;
}

.bento-title {
  margin: 0 0 10px;
  font-size: 1.06rem;
  font-weight: 600;
  color: #e8e3da;
}

.bento-desc {
  margin: 0;
  flex: 1;
  font-size: 0.86rem;
  line-height: 1.68;
  color: #9e988f;
}

.bento-foot {
  margin-top: 22px;
  padding-top: 12px;
  border-top: 1px solid rgba(232, 227, 218, 0.06);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.82rem;
  color: #cfc9bf;
}

.bento-arrow {
  color: #6c665f;
  transition: transform 0.18s ease, color 0.18s ease;
}

.bento-card:hover .bento-arrow {
  transform: translateX(4px);
  color: #9ab826;
}

.section-codex {
  padding-bottom: 64px;
}

.section-more {
  display: flex;
  justify-content: center;
  margin-top: 24px;
}

/* Minimal Footer */
.min-footer {
  margin-top: 40px;
  border-top: 1px solid rgba(232, 227, 218, 0.08);
}

.footer-inner {
  max-width: 1140px;
  margin: 0 auto;
  padding: 24px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}

.footer-copy {
  font-family: var(--vp-font-family-mono);
  font-size: 0.76rem;
  color: #6c665f;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  font-size: 0.82rem;
}

.footer-links a {
  color: #9e988f;
  text-decoration: none;
  transition: color 0.16s ease;
}

.footer-links a:hover {
  color: #e8e3da;
}
</style>
