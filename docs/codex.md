---
layout: page
title: 图鉴检索台
sidebar: false
aside: false
---

<div class="codex-page-wrap">
  <header class="codex-page-header">
    <span class="codex-page-kicker">FUNGAL INFECTION : BLASPHEMY</span>
    <h1 class="codex-page-title">官方实时图鉴检索台</h1>
    <p class="codex-page-sub">
      收录整合包当前版本的诡厄古卷研究树、自定义祭坛仪式、常驻黑市商铺、试炼门扉与任务章节，支持按中英文名与关键词即时筛选。
    </p>
  </header>
  <CodexExplorer :compact="false" :initial-limit="24" />
</div>

<style scoped>
.codex-page-wrap {
  max-width: 1180px;
  margin: 0 auto;
  padding: 46px 24px 80px;
}

.codex-page-header {
  text-align: center;
  margin-bottom: 34px;
}

.codex-page-kicker {
  display: inline-block;
  font-family: 'Cinzel', serif;
  font-size: 0.75rem;
  letter-spacing: 0.28em;
  color: #c83745;
  margin-bottom: 8px;
}

.codex-page-title {
  margin: 0;
  font-family: 'Noto Serif SC', serif;
  font-size: clamp(1.9rem, 3.6vw, 2.6rem);
  font-weight: 900;
  letter-spacing: 0.08em;
  background: linear-gradient(135deg, #f8ebcf 0%, #cfa86b 55%, #d9646d 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
}

.codex-page-sub {
  margin: 12px auto 0;
  max-width: 640px;
  font-size: 0.95rem;
  line-height: 1.8;
  color: #a4978d;
}
</style>
