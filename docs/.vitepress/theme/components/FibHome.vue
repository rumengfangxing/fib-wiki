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
    <!-- Minimalist Tactical Hero with Real-Time Procedural Canvas -->
    <section class="hero-stage">
      <SporeFieldCanvas />
      <div class="hero-radial-fade" aria-hidden="true"></div>

      <div class="hero-inner">
        <div class="status-pill">
          <span class="pulse-dot"></span>
          <span>ONLINE // MC 1.20.1 · FORGE 47.4</span>
        </div>

        <h1 class="hero-title">菌染亵渎</h1>
        <p class="hero-subtitle">FUNGAL INFECTION : BLASPHEMY</p>

        <p class="hero-desc">
          暗黑硬核生存、孢子生态演化、枪火机械与禁忌仪式的官方百科与实时图鉴库。<br />
          无冗余黑话，覆盖全部 271 个模组与自研系统。
        </p>

        <div class="hero-actions">
          <a :href="withBase('/guides/intro')" class="btn-solid">
            <span>新人 30 秒初识</span>
            <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" width="15" height="15">
              <path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </a>
          <a :href="withBase('/guides/')" class="btn-outline">浏览七大百科</a>
          <a :href="withBase('/codex')" class="btn-ghost">图鉴检索台</a>
        </div>

        <!-- Razor-Sharp Hairline Telemetry Grid -->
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
.fib-min-home {
  position: relative;
  background: #09090b;
  color: #fafafa;
  overflow-x: clip;
}

/* Hero */
.hero-stage {
  position: relative;
  min-height: 76vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 96px 24px 68px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
  overflow: hidden;
}

.hero-radial-fade {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background:
    radial-gradient(ellipse 62% 52% at 50% 42%, transparent 0%, rgba(9, 9, 11, 0.72) 72%, #09090b 100%),
    radial-gradient(ellipse 40% 30% at 50% 0%, rgba(225, 29, 72, 0.09), transparent 70%);
}

.hero-inner {
  position: relative;
  z-index: 2;
  max-width: 820px;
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
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  background: rgba(14, 14, 17, 0.82);
  backdrop-filter: blur(8px);
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  color: #a1a1aa;
  margin-bottom: 24px;
}

.pulse-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #f43f5e;
  box-shadow: 0 0 8px rgba(244, 63, 94, 0.85);
  animation: pulseDot 2.4s ease-in-out infinite;
}

@keyframes pulseDot {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.45; transform: scale(0.85); }
}

.hero-title {
  margin: 0;
  font-size: clamp(2.8rem, 6.5vw, 4.4rem);
  font-weight: 700;
  letter-spacing: -0.03em;
  line-height: 1.1;
  color: #fafafa;
}

.hero-subtitle {
  margin: 12px 0 0;
  font-family: var(--vp-font-family-mono);
  font-size: clamp(0.76rem, 1.4vw, 0.9rem);
  letter-spacing: 0.28em;
  color: #71717a;
}

.hero-desc {
  margin: 22px 0 0;
  max-width: 560px;
  font-size: 0.98rem;
  line-height: 1.78;
  color: #a1a1aa;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  margin-top: 32px;
}

.btn-solid {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 22px;
  border-radius: 8px;
  background: #fafafa;
  color: #09090b !important;
  font-size: 0.9rem;
  font-weight: 600;
  text-decoration: none !important;
  transition: transform 0.16s ease, background-color 0.16s ease;
}

.btn-solid:hover {
  background: #e4e4e7;
  transform: translateY(-1px);
}

.btn-outline {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  background: rgba(14, 14, 17, 0.8);
  color: #e4e4e7 !important;
  font-size: 0.9rem;
  font-weight: 500;
  text-decoration: none !important;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}

.btn-outline:hover {
  border-color: rgba(255, 255, 255, 0.32);
  background: rgba(255, 255, 255, 0.05);
}

.btn-ghost {
  display: inline-flex;
  align-items: center;
  padding: 10px 16px;
  border-radius: 8px;
  color: #a1a1aa !important;
  font-size: 0.88rem;
  text-decoration: none !important;
  transition: color 0.16s ease;
}

.btn-ghost:hover {
  color: #fafafa !important;
}

/* Telemetry Hairline Grid */
.telemetry-grid {
  margin-top: 52px;
  width: 100%;
  max-width: 720px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 10px;
  overflow: hidden;
}

.telemetry-cell {
  background: rgba(12, 12, 15, 0.9);
  padding: 16px 12px;
  text-align: center;
}

.telemetry-code {
  font-family: var(--vp-font-family-mono);
  font-size: 0.65rem;
  letter-spacing: 0.12em;
  color: #52525b;
}

.telemetry-num {
  margin-top: 4px;
  font-family: var(--vp-font-family-mono);
  font-size: 1.45rem;
  font-weight: 600;
  color: #fafafa;
}

.telemetry-desc {
  margin-top: 2px;
  font-size: 0.76rem;
  color: #a1a1aa;
}

@media (max-width: 640px) {
  .telemetry-grid { grid-template-columns: repeat(2, 1fr); }
}

/* Sections */
.section-block {
  max-width: 1140px;
  margin: 0 auto;
  padding: 72px 24px 12px;
}

.section-head {
  margin-bottom: 24px;
}

.mono-kicker {
  display: block;
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.14em;
  color: #f43f5e;
  margin-bottom: 6px;
}

.section-title {
  margin: 0;
  font-size: 1.45rem;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: #fafafa;
}

/* Swiss Hairline Bento Grid */
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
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
  background: #0e0e11;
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
  background: radial-gradient(320px circle at var(--mx, 50%) var(--my, 50%), rgba(244, 63, 94, 0.1), transparent 65%);
  transition: opacity 0.22s ease;
}

.bento-card:hover {
  background: #121216;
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
  color: #f43f5e;
  font-weight: 600;
}

.bento-code {
  color: #52525b;
}

.bento-title {
  margin: 0 0 10px;
  font-size: 1.08rem;
  font-weight: 600;
  color: #fafafa;
}

.bento-desc {
  margin: 0;
  flex: 1;
  font-size: 0.86rem;
  line-height: 1.68;
  color: #a1a1aa;
}

.bento-foot {
  margin-top: 22px;
  padding-top: 12px;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.82rem;
  color: #d4d4d8;
}

.bento-arrow {
  color: #71717a;
  transition: transform 0.18s ease, color 0.18s ease;
}

.bento-card:hover .bento-arrow {
  transform: translateX(4px);
  color: #f43f5e;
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
  border-top: 1px solid rgba(255, 255, 255, 0.07);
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
  color: #71717a;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  font-size: 0.82rem;
}

.footer-links a {
  color: #a1a1aa;
  text-decoration: none;
  transition: color 0.16s ease;
}

.footer-links a:hover {
  color: #fafafa;
}
</style>
