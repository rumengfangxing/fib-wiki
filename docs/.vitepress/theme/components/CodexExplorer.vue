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

const kindMeta: Record<string, { label: string; tag: string; dotClass: string }> = {
  scroll: { label: '古卷研究', tag: 'SCROLL', dotClass: 'dot-white' },
  ritual_type: { label: '仪式祭坛', tag: 'RITUAL', dotClass: 'dot-crimson' },
  shop_item: { label: '商店黑市', tag: 'MARKET', dotClass: 'dot-amber' },
  gateway: { label: '试炼门扉', tag: 'GATEWAY', dotClass: 'dot-crimson' },
  quest_chapter: { label: '任务脉络', tag: 'QUEST', dotClass: 'dot-zinc' }
}

const countsByKind = computed(() => {
  const counts: Record<string, number> = { all: rawEntries.length }
  for (const e of rawEntries) {
    counts[e.kind] = (counts[e.kind] || 0) + 1
  }
  return counts
})

const tabs = computed(() => [
  { key: 'all', label: '全部', count: countsByKind.value.all || 0 },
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
    const haystack = [entry.name, entry.id, entry.summary, ...(entry.aliases || [])]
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

function handleCardMove(e: MouseEvent) {
  const el = e.currentTarget as HTMLElement
  const rect = el.getBoundingClientRect()
  el.style.setProperty('--mx', `${e.clientX - rect.left}px`)
  el.style.setProperty('--my', `${e.clientY - rect.top}px`)
}
</script>

<template>
  <div class="codex-shell">
    <div class="codex-bar">
      <div class="codex-search-wrap">
        <svg class="codex-search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">
          <circle cx="11" cy="11" r="7.5" />
          <path d="M20 20l-4.2-4.2" stroke-linecap="round" />
        </svg>
        <input
          v-model="searchQuery"
          type="text"
          class="codex-search-input"
          placeholder="输入关键词即时检索（如：灵魂、黑市、门扉、恶魔、infect）..."
        />
        <button v-if="searchQuery" class="codex-clear-btn" @click="searchQuery = ''" aria-label="清除搜索">
          ESC
        </button>
      </div>

      <div class="codex-meta-row">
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

        <div class="codex-quick-tags">
          <button class="quick-chip" @click="quickSearch('古卷')">#古卷</button>
          <button class="quick-chip" @click="quickSearch('黑市')">#黑市</button>
          <button class="quick-chip" @click="quickSearch('门扉')">#门扉</button>
          <button class="quick-chip" @click="quickSearch('灵魂')">#灵魂</button>
        </div>
      </div>
    </div>

    <div class="codex-status-row">
      <span class="mono-stat">MATCHED // <strong>{{ filteredEntries.length }}</strong> ENTRIES</span>
      <span class="mono-muted">SYNCED FROM PACK ARCHIVE</span>
    </div>

    <div v-if="visibleEntries.length === 0" class="codex-empty">
      <p class="empty-title">未检索到匹配词条</p>
      <p class="empty-sub">可尝试缩短关键词，或切换至「全部」分类。</p>
    </div>

    <div v-else class="codex-grid">
      <article
        v-for="entry in visibleEntries"
        :key="entry.kind + ':' + entry.id"
        class="codex-card"
        @mousemove="handleCardMove"
      >
        <header class="codex-card-head">
          <span class="codex-tag">
            <span class="tag-dot" :class="kindMeta[entry.kind]?.dotClass || 'dot-zinc'"></span>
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
        加载更多词条（剩余 {{ filteredEntries.length - visibleEntries.length }}）
      </button>
    </div>
  </div>
</template>

<style scoped>
.codex-shell {
  width: 100%;
}

.codex-bar {
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding: 18px;
  background: #0e0e11;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
}

.codex-search-wrap {
  position: relative;
  display: flex;
  align-items: center;
}

.codex-search-icon {
  position: absolute;
  left: 14px;
  width: 16px;
  height: 16px;
  color: #71717a;
  pointer-events: none;
}

.codex-search-input {
  width: 100%;
  padding: 11px 52px 11px 40px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.09);
  background: #09090b;
  color: #fafafa;
  font-size: 0.92rem;
  outline: none;
  transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

.codex-search-input::placeholder {
  color: #52525b;
}

.codex-search-input:focus {
  border-color: rgba(255, 255, 255, 0.28);
  box-shadow: 0 0 0 3px rgba(225, 29, 72, 0.12);
}

.codex-clear-btn {
  position: absolute;
  right: 10px;
  padding: 2px 7px;
  border-radius: 5px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: #141418;
  color: #a1a1aa;
  font-family: var(--vp-font-family-mono);
  font-size: 0.68rem;
  cursor: pointer;
}

.codex-clear-btn:hover {
  color: #fafafa;
  border-color: rgba(255, 255, 255, 0.28);
}

.codex-meta-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.codex-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.codex-tab {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 11px;
  border-radius: 7px;
  border: 1px solid transparent;
  background: transparent;
  color: #a1a1aa;
  font-size: 0.82rem;
  cursor: pointer;
  transition: all 0.15s ease;
}

.codex-tab:hover {
  color: #fafafa;
  background: rgba(255, 255, 255, 0.04);
}

.codex-tab.active {
  background: rgba(255, 255, 255, 0.08);
  border-color: rgba(255, 255, 255, 0.14);
  color: #fafafa;
  font-weight: 500;
}

.codex-tab-count {
  font-family: var(--vp-font-family-mono);
  font-size: 0.7rem;
  color: #71717a;
}

.codex-tab.active .codex-tab-count {
  color: #f43f5e;
}

.codex-quick-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.quick-chip {
  padding: 3px 8px;
  border-radius: 6px;
  border: 1px solid rgba(255, 255, 255, 0.07);
  background: transparent;
  color: #71717a;
  font-family: var(--vp-font-family-mono);
  font-size: 0.74rem;
  cursor: pointer;
  transition: all 0.15s ease;
}

.quick-chip:hover {
  color: #fafafa;
  border-color: rgba(255, 255, 255, 0.2);
}

.codex-status-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin: 16px 2px 12px;
  font-family: var(--vp-font-family-mono);
  font-size: 0.72rem;
  letter-spacing: 0.06em;
  color: #71717a;
}

.codex-status-row strong {
  color: #fafafa;
}

.mono-muted {
  color: #52525b;
}

.codex-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}

@media (max-width: 960px) {
  .codex-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 640px) {
  .codex-grid { grid-template-columns: 1fr; }
}

.codex-card {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 9px;
  padding: 16px 17px 18px;
  border-radius: 10px;
  background: #0e0e11;
  border: 1px solid rgba(255, 255, 255, 0.07);
  overflow: hidden;
  transition: border-color 0.2s ease, transform 0.2s ease;
}

.codex-card::before {
  content: '';
  position: absolute;
  inset: 0;
  opacity: 0;
  pointer-events: none;
  background: radial-gradient(280px circle at var(--mx, 50%) var(--my, 50%), rgba(255, 255, 255, 0.06), transparent 65%);
  transition: opacity 0.22s ease;
}

.codex-card:hover {
  border-color: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.codex-card:hover::before {
  opacity: 1;
}

.codex-card-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.codex-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--vp-font-family-mono);
  font-size: 0.68rem;
  letter-spacing: 0.08em;
  color: #a1a1aa;
}

.tag-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}

.dot-crimson { background: #f43f5e; }
.dot-white { background: #e4e4e7; }
.dot-amber { background: #f59e0b; }
.dot-zinc { background: #71717a; }

.codex-id-pill {
  font-family: var(--vp-font-family-mono);
  font-size: 0.68rem;
  color: #52525b;
  max-width: 150px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.codex-card-title {
  margin: 0 !important;
  padding: 0 !important;
  border: none !important;
  font-size: 0.98rem !important;
  font-weight: 600;
  color: #fafafa !important;
  line-height: 1.4;
}

.codex-card-summary {
  margin: 0 !important;
  font-size: 0.84rem;
  line-height: 1.65;
  color: #a1a1aa !important;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.codex-empty {
  text-align: center;
  padding: 44px 20px;
  border-radius: 10px;
  border: 1px dashed rgba(255, 255, 255, 0.1);
  background: #0e0e11;
}

.empty-title {
  font-size: 0.98rem;
  color: #e4e4e7;
  margin-bottom: 4px;
}

.empty-sub {
  font-size: 0.84rem;
  color: #71717a;
}

.codex-more-wrap {
  display: flex;
  justify-content: center;
  margin-top: 22px;
}

.codex-more-btn {
  padding: 9px 22px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: #121216;
  color: #e4e4e7;
  font-size: 0.86rem;
  cursor: pointer;
  transition: all 0.18s ease;
}

.codex-more-btn:hover {
  border-color: rgba(255, 255, 255, 0.3);
  background: #18181d;
}
</style>
