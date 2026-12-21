<script setup lang="ts">
import { ref, computed } from 'vue'
import catalogData from '../../../../kb/player/catalog.json'

interface CatalogEntry {
  kind: string
  id: string
  name: string
  aliases?: string[]
  summary: string
}

const props = withDefaults(
  defineProps<{
    compact?: boolean
    initialLimit?: number
  }>(),
  {
    compact: false,
    initialLimit: 18
  }
)

const rawEntries: CatalogEntry[] = Array.isArray((catalogData as any).entries)
  ? (catalogData as any).entries
  : []

const searchQuery = ref('')
const activeKind = ref('all')
const displayLimit = ref(props.compact ? 9 : props.initialLimit)

const kindMeta: Record<string, { label: string; tag: string; colorClass: string }> = {
  scroll: { label: '古卷研究', tag: '诡厄古卷', colorClass: 'badge-gold' },
  ritual_type: { label: '仪式祭坛', tag: '自定义仪式', colorClass: 'badge-crimson' },
  shop_item: { label: '商店黑市', tag: '常驻交易', colorClass: 'badge-amber' },
  gateway: { label: '试炼门扉', tag: '门扉试炼', colorClass: 'badge-violet' },
  quest_chapter: { label: '任务脉络', tag: '任务章节', colorClass: 'badge-emerald' }
}

const countsByKind = computed(() => {
  const counts: Record<string, number> = { all: rawEntries.length }
  for (const e of rawEntries) {
    counts[e.kind] = (counts[e.kind] || 0) + 1
  }
  return counts
})

const tabs = computed(() => [
  { key: 'all', label: '全部词条', count: countsByKind.value.all || 0 },
  { key: 'scroll', label: '古卷研究', count: countsByKind.value.scroll || 0 },
  { key: 'ritual_type', label: '仪式祭坛', count: countsByKind.value.ritual_type || 0 },
  { key: 'shop_item', label: '商店黑市', count: countsByKind.value.shop_item || 0 },
  { key: 'gateway', label: '试炼门扉', count: countsByKind.value.gateway || 0 },
  { key: 'quest_chapter', label: '任务脉络', count: countsByKind.value.quest_chapter || 0 }
])

const filteredEntries = computed(() => {
  const q = searchQuery.value.trim().toLowerCase()
  return rawEntries.filter((entry) => {
    if (activeKind.value !== 'all' && entry.kind !== activeKind.value) return false
    if (!q) return true
    const haystack = [
      entry.name,
      entry.id,
      entry.summary,
      ...(entry.aliases || [])
    ]
      .join(' ')
      .toLowerCase()
    return haystack.includes(q)
  })
})

const visibleEntries = computed(() => filteredEntries.value.slice(0, displayLimit.value))
const hasMore = computed(() => filteredEntries.value.length > visibleEntries.value.length)

function setKind(key: string) {
  activeKind.value = key
  displayLimit.value = props.compact ? 9 : props.initialLimit
}

function loadMore() {
  displayLimit.value += props.compact ? 9 : 24
}

function cleanDisplayName(entry: CatalogEntry): string {
  if (entry.name.includes(':') && !entry.name.includes('：')) {
    const parts = entry.name.split(':')
    return parts[parts.length - 1].replace(/_/g, ' ')
  }
  return entry.name
}

function quickSearch(term: string) {
  searchQuery.value = term
  activeKind.value = 'all'
}
</script>

<template>
  <div class="codex-shell" :class="{ 'codex-compact': compact }">
    <div class="codex-controls">
      <div class="codex-search-wrap">
        <svg class="codex-search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <circle cx="11" cy="11" r="7.5" />
          <path d="M20 20l-4.2-4.2" stroke-linecap="round" />
        </svg>
        <input
          v-model="searchQuery"
          type="text"
          class="codex-search-input"
          placeholder="搜索古卷、黑市商铺、试炼门扉、仪式或物品名（如：灵魂、黑市、恶魔、infect）..."
        />
        <button v-if="searchQuery" class="codex-clear-btn" @click="searchQuery = ''" aria-label="清除搜索">
          ✕
        </button>
      </div>

      <div class="codex-quick-tags">
        <span class="quick-label">热门检索：</span>
        <button class="quick-chip" @click="quickSearch('古卷')">古卷</button>
        <button class="quick-chip" @click="quickSearch('黑市')">黑市</button>
        <button class="quick-chip" @click="quickSearch('门扉')">门扉</button>
        <button class="quick-chip" @click="quickSearch('灵魂')">灵魂</button>
        <button class="quick-chip" @click="quickSearch('该隐')">该隐</button>
      </div>

      <div class="codex-tabs" role="tablist">
        <button
          v-for="tab in tabs"
          :key="tab.key"
          role="tab"
          :aria-selected="activeKind === tab.key"
          class="codex-tab"
          :class="{ active: activeKind === tab.key }"
          @click="setKind(tab.key)"
        >
          <span>{{ tab.label }}</span>
          <span class="codex-tab-count">{{ tab.count }}</span>
        </button>
      </div>
    </div>

    <div class="codex-status-row">
      <span>
        已匹配 <strong>{{ filteredEntries.length }}</strong> 条记录
        <template v-if="searchQuery">（关键词：{{ searchQuery }}）</template>
      </span>
      <span class="codex-sync-note">数据源自整合包自动同步档案</span>
    </div>

    <div v-if="visibleEntries.length === 0" class="codex-empty">
      <p class="empty-title">未在当前典籍中检索到相关条目</p>
      <p class="empty-sub">尝试缩短关键词，或切换至「全部词条」重新查询。</p>
    </div>

    <div v-else class="codex-grid">
      <article v-for="entry in visibleEntries" :key="entry.kind + ':' + entry.id" class="codex-card">
        <header class="codex-card-head">
          <span class="codex-badge" :class="kindMeta[entry.kind]?.colorClass || 'badge-gold'">
            {{ kindMeta[entry.kind]?.tag || entry.kind }}
          </span>
          <span class="codex-id-pill" :title="entry.id">{{ entry.id }}</span>
        </header>

        <h3 class="codex-card-title">{{ cleanDisplayName(entry) }}</h3>
        <p class="codex-card-summary">{{ entry.summary }}</p>
      </article>
    </div>

    <div v-if="hasMore" class="codex-more-wrap">
      <button class="codex-more-btn" @click="loadMore">
        展开更多词条（剩余 {{ filteredEntries.length - visibleEntries.length }} 条）
      </button>
    </div>
  </div>
</template>

<style scoped>
.codex-shell {
  width: 100%;
  margin: 0 auto;
}

.codex-controls {
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding: 22px;
  background: linear-gradient(160deg, rgba(24, 18, 30, 0.92), rgba(13, 10, 17, 0.96));
  border: 1px solid rgba(207, 168, 107, 0.22);
  border-radius: 16px;
  box-shadow: 0 18px 46px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(235, 208, 158, 0.08);
}

.codex-search-wrap {
  position: relative;
  display: flex;
  align-items: center;
}

.codex-search-icon {
  position: absolute;
  left: 16px;
  width: 18px;
  height: 18px;
  color: #cfa86b;
  pointer-events: none;
}

.codex-search-input {
  width: 100%;
  padding: 13px 42px 13px 46px;
  border-radius: 12px;
  border: 1px solid rgba(207, 168, 107, 0.26);
  background: rgba(8, 7, 11, 0.88);
  color: #f0e8dc;
  font-size: 0.96rem;
  outline: none;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.codex-search-input::placeholder {
  color: #7c7068;
}

.codex-search-input:focus {
  border-color: #cfa86b;
  box-shadow: 0 0 0 3px rgba(200, 55, 69, 0.18), 0 0 24px rgba(207, 168, 107, 0.14);
}

.codex-clear-btn {
  position: absolute;
  right: 12px;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  border: none;
  background: rgba(207, 168, 107, 0.14);
  color: #ebd09e;
  cursor: pointer;
  font-size: 0.78rem;
  transition: background 0.2s ease;
}

.codex-clear-btn:hover {
  background: rgba(200, 55, 69, 0.45);
}

.codex-quick-tags {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 0.82rem;
}

.quick-label {
  color: #8b7e75;
}

.quick-chip {
  padding: 3px 11px;
  border-radius: 999px;
  border: 1px solid rgba(207, 168, 107, 0.18);
  background: rgba(207, 168, 107, 0.06);
  color: #d7c3a3;
  cursor: pointer;
  transition: all 0.18s ease;
}

.quick-chip:hover {
  border-color: rgba(200, 55, 69, 0.65);
  background: rgba(200, 55, 69, 0.18);
  color: #f6e7cf;
}

.codex-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  padding-top: 4px;
}

.codex-tab {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 14px;
  border-radius: 10px;
  border: 1px solid rgba(207, 168, 107, 0.14);
  background: rgba(14, 11, 18, 0.7);
  color: #b7aaa0;
  font-size: 0.86rem;
  cursor: pointer;
  transition: all 0.2s ease;
}

.codex-tab:hover {
  border-color: rgba(207, 168, 107, 0.36);
  color: #efe5d5;
}

.codex-tab.active {
  background: linear-gradient(135deg, rgba(200, 55, 69, 0.28), rgba(207, 168, 107, 0.18));
  border-color: rgba(207, 168, 107, 0.55);
  color: #f7e9d0;
  font-weight: 600;
  box-shadow: 0 4px 16px rgba(200, 55, 69, 0.18);
}

.codex-tab-count {
  font-size: 0.74rem;
  padding: 1px 7px;
  border-radius: 999px;
  background: rgba(0, 0, 0, 0.35);
  color: #cfa86b;
}

.codex-status-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin: 18px 2px 14px;
  font-size: 0.85rem;
  color: #9e9188;
}

.codex-status-row strong {
  color: #ebd09e;
}

.codex-sync-note {
  font-size: 0.78rem;
  color: #746860;
}

.codex-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}

@media (max-width: 960px) {
  .codex-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  .codex-grid {
    grid-template-columns: 1fr;
  }
}

.codex-card {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 18px 18px 20px;
  border-radius: 14px;
  background: linear-gradient(165deg, rgba(22, 17, 27, 0.9), rgba(12, 9, 15, 0.94));
  border: 1px solid rgba(207, 168, 107, 0.15);
  transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
}

.codex-card:hover {
  transform: translateY(-3px);
  border-color: rgba(207, 168, 107, 0.42);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45), 0 0 22px rgba(200, 55, 69, 0.12);
}

.codex-card-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.codex-badge {
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  padding: 3px 9px;
  border-radius: 999px;
  white-space: nowrap;
}

.badge-gold {
  background: rgba(207, 168, 107, 0.16);
  color: #ebd09e;
  border: 1px solid rgba(207, 168, 107, 0.34);
}

.badge-crimson {
  background: rgba(200, 55, 69, 0.2);
  color: #f38891;
  border: 1px solid rgba(200, 55, 69, 0.45);
}

.badge-amber {
  background: rgba(217, 140, 62, 0.16);
  color: #f1be83;
  border: 1px solid rgba(217, 140, 62, 0.35);
}

.badge-violet {
  background: rgba(154, 98, 214, 0.18);
  color: #d4b4f7;
  border: 1px solid rgba(154, 98, 214, 0.38);
}

.badge-emerald {
  background: rgba(74, 168, 126, 0.16);
  color: #9ae0be;
  border: 1px solid rgba(74, 168, 126, 0.35);
}

.codex-id-pill {
  font-family: var(--vp-font-family-mono);
  font-size: 0.7rem;
  color: #7c7068;
  max-width: 155px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.codex-card-title {
  margin: 0 !important;
  padding: 0 !important;
  border: none !important;
  font-family: 'Noto Serif SC', serif;
  font-size: 1.05rem !important;
  font-weight: 700;
  color: #f3e8d6 !important;
  line-height: 1.38;
}

.codex-card-summary {
  margin: 0 !important;
  font-size: 0.86rem;
  line-height: 1.66;
  color: #b7aba0 !important;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.codex-empty {
  text-align: center;
  padding: 46px 20px;
  border-radius: 14px;
  border: 1px dashed rgba(207, 168, 107, 0.22);
  background: rgba(15, 11, 19, 0.6);
}

.empty-title {
  font-family: 'Noto Serif SC', serif;
  font-size: 1.05rem;
  color: #e6d5bc;
  margin-bottom: 6px;
}

.empty-sub {
  font-size: 0.86rem;
  color: #887c74;
}

.codex-more-wrap {
  display: flex;
  justify-content: center;
  margin-top: 24px;
}

.codex-more-btn {
  padding: 10px 26px;
  border-radius: 999px;
  border: 1px solid rgba(207, 168, 107, 0.36);
  background: linear-gradient(135deg, rgba(24, 18, 30, 0.95), rgba(38, 18, 25, 0.9));
  color: #ebd09e;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
}

.codex-more-btn:hover {
  border-color: rgba(200, 55, 69, 0.7);
  box-shadow: 0 6px 24px rgba(200, 55, 69, 0.24);
  transform: translateY(-1px);
}
</style>
