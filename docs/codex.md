---
layout: page
title: 图鉴检索台
sidebar: false
aside: false
---

<div class="codex-page-wrap">
  <header class="codex-page-header">
    <span class="codex-page-kicker">LIVE ARCHIVE // 214+ ENTRIES</span>
    <h1 class="codex-page-title">实时图鉴检索台</h1>
    <p class="codex-page-sub">
      直接同步整合包最新版本的诡厄古卷、自定义仪式祭坛、常驻黑市商铺、试炼门扉与任务脉络，支持中英文关键词即时过滤。
    </p>
  </header>
  <CodexExplorer :compact="false" :initial-limit="24" />
</div>

<style scoped>
.codex-page-wrap {
  max-width: 1140px;
  margin: 0 auto;
  padding: 48px 24px 80px;
}

.codex-page-header {
  margin-bottom: 28px;
}

.codex-page-kicker {
  display: block;
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.14em;
  color: #f43f5e;
  margin-bottom: 8px;
}

.codex-page-title {
  margin: 0;
  font-size: clamp(1.75rem, 3.2vw, 2.3rem);
  font-weight: 700;
  letter-spacing: -0.025em;
  color: #fafafa;
}

.codex-page-sub {
  margin: 10px 0 0;
  max-width: 620px;
  font-size: 0.92rem;
  line-height: 1.75;
  color: #a1a1aa;
}
</style>
