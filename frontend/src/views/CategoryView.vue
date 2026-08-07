<template>
  <section class="section">
    <div class="container">
      <div class="section__head">
        <p style="margin: 0 0 0.35rem; color: var(--ink-soft)">
          <RouterLink to="/">首页</RouterLink> / 分类
        </p>
        <h1 class="section__title" :style="{ color: meta?.color || 'inherit' }">
          {{ meta?.name || '分类' }}
        </h1>
        <p class="section__desc">{{ meta?.description || '正在加载……' }}</p>
      </div>

      <div v-if="loading" class="loading">正在找这一类的故事……</div>
      <div v-else-if="error" class="error">{{ error }}</div>
      <div v-else-if="!stories.length" class="empty">这一类暂时还没有故事。</div>
      <div v-else class="story-list">
        <RouterLink
          v-for="story in stories"
          :key="story.id"
          :to="`/story/${story.id}`"
          class="story-row"
        >
          <div>
            <h3 class="story-row__title">{{ story.title }}</h3>
            <p class="story-row__summary">{{ story.summary }}</p>
            <div class="story-row__tags">
              <span
                class="chip"
                :class="story.source_type === 'original' ? 'chip--original' : 'chip--reprint'"
              >
                {{ story.source_type === 'original' ? '原创' : '转载' }}
              </span>
              <span class="chip">适合 {{ story.age_range }} 岁</span>
              <span v-for="tag in story.tags.slice(0, 3)" :key="tag" class="chip">{{ tag }}</span>
            </div>
          </div>
          <div class="story-row__side">约 {{ story.reading_minutes }} 分钟</div>
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { fetchCategories, fetchStories } from '../api'

const route = useRoute()
const categories = ref([])
const stories = ref([])
const loading = ref(true)
const error = ref('')

const meta = computed(() =>
  categories.value.find((c) => c.id === route.params.id),
)

async function load() {
  loading.value = true
  error.value = ''
  try {
    if (!categories.value.length) {
      categories.value = await fetchCategories()
    }
    stories.value = await fetchStories({ category: route.params.id, limit: 100 })
  } catch (e) {
    error.value = e.message || '加载失败'
  } finally {
    loading.value = false
  }
}

onMounted(load)
watch(() => route.params.id, load)
</script>
