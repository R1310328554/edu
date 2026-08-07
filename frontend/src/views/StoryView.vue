<template>
  <article class="reader">
    <p style="margin: 0 0 0.75rem; color: var(--ink-soft)">
      <RouterLink to="/">首页</RouterLink>
      <template v-if="story">
        /
        <RouterLink :to="`/category/${story.category}`">
          {{ categoryLabel }}
        </RouterLink>
      </template>
    </p>

    <div v-if="loading" class="loading">故事正在打开……</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <template v-else-if="story">
      <h1 class="reader__title">{{ story.title }}</h1>
      <div class="reader__meta">
        <span
          class="chip"
          :class="story.source_type === 'original' ? 'chip--original' : 'chip--reprint'"
        >
          {{ story.source_type === 'original' ? '原创' : '转载' }}
        </span>
        <span class="chip">{{ categoryLabel }}</span>
        <span class="chip">适合 {{ story.age_range }} 岁</span>
        <span class="chip">约 {{ story.reading_minutes }} 分钟</span>
        <span v-for="tag in story.tags" :key="tag" class="chip">{{ tag }}</span>
      </div>

      <div class="reader__content">{{ story.content }}</div>

      <div class="moral-box">
        <h3>今天的收获</h3>
        <p>{{ story.moral }}</p>
      </div>

      <div v-if="story.source_type === 'reprint' && story.attribution" class="attribution">
        <p style="margin: 0 0 0.35rem">
          <strong>转载说明</strong>
        </p>
        <p style="margin: 0">
          作者：{{ story.attribution.author }}
          <template v-if="story.attribution.year"> · 年份：{{ story.attribution.year }}</template>
          <template v-if="story.attribution.source_name">
            · 来源：{{ story.attribution.source_name }}
          </template>
        </p>
        <p v-if="story.attribution.license_note" style="margin: 0.35rem 0 0">
          {{ story.attribution.license_note }}
        </p>
        <p v-if="story.attribution.source_url" style="margin: 0.35rem 0 0">
          <a :href="story.attribution.source_url" target="_blank" rel="noopener noreferrer">
            查看来源资料
          </a>
        </p>
      </div>
      <div v-else class="attribution">
        <p style="margin: 0">
          <strong>原创说明</strong>：本故事由「晨光故事」创作，面向儿童品格教育，欢迎亲子共读。
        </p>
      </div>
    </template>
  </article>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { fetchCategories, fetchStory } from '../api'

const route = useRoute()
const story = ref(null)
const categories = ref([])
const loading = ref(true)
const error = ref('')

const categoryLabel = computed(() => {
  if (!story.value) return ''
  const found = categories.value.find((c) => c.id === story.value.category)
  return found ? found.name : story.value.category
})

async function load() {
  loading.value = true
  error.value = ''
  story.value = null
  try {
    if (!categories.value.length) {
      categories.value = await fetchCategories()
    }
    story.value = await fetchStory(route.params.id)
  } catch (e) {
    error.value = e.message || '故事加载失败'
  } finally {
    loading.value = false
  }
}

onMounted(load)
watch(() => route.params.id, load)
</script>
