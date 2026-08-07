<template>
  <section class="hero">
    <div class="hero__bg" aria-hidden="true" />
    <div class="hero__sun" aria-hidden="true" />
    <div class="container hero__content">
      <h1 class="hero__brand">晨光故事</h1>
      <p class="hero__headline">每天一缕晨光，陪孩子读懂善良与勇气</p>
      <p class="hero__lead">
        分门别类的教育故事，积极向上；原创与转载清楚标注，适合亲子共读。
      </p>
      <div class="cta-row">
        <a class="btn btn--primary" href="#categories">开始选分类</a>
        <a class="btn btn--ghost" href="#today">看看最新故事</a>
      </div>
    </div>
  </section>

  <section id="categories" class="section">
    <div class="container">
      <div class="section__head">
        <h2 class="section__title">故事分类</h2>
        <p class="section__desc">按品格与主题挑选，每一类都有明确的教育方向。</p>
      </div>
      <div v-if="loading" class="loading">正在点亮分类……</div>
      <div v-else-if="error" class="error">{{ error }}</div>
      <div v-else class="category-grid">
        <RouterLink
          v-for="(cat, i) in categories"
          :key="cat.id"
          :to="`/category/${cat.id}`"
          class="category-item"
          :style="{ '--cat-color': cat.color, animationDelay: `${i * 0.05}s` }"
        >
          <h3 class="category-item__name">{{ cat.name }}</h3>
          <p class="category-item__desc">{{ cat.description }}</p>
          <span class="category-item__meta">{{ cat.story_count }} 个故事</span>
        </RouterLink>
      </div>
    </div>
  </section>

  <section id="today" class="section" style="padding-top: 0">
    <div class="container">
      <div class="section__head">
        <h2 class="section__title">最新故事</h2>
        <p class="section__desc">每天早上 8 点写入本地的新故事会出现在这里。</p>
      </div>
      <div v-if="storiesLoading" class="loading">正在翻开故事书……</div>
      <div v-else-if="storiesError" class="error">{{ storiesError }}</div>
      <div v-else-if="!stories.length" class="empty">还没有故事，稍后再来看看。</div>
      <div v-else class="story-list">
        <RouterLink
          v-for="(story, i) in stories"
          :key="story.id"
          :to="`/story/${story.id}`"
          class="story-row"
          :style="{ animationDelay: `${i * 0.04}s` }"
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
              <span class="chip">{{ categoryName(story.category) }}</span>
              <span class="chip">{{ story.age_range }} 岁</span>
            </div>
          </div>
          <div class="story-row__side">约 {{ story.reading_minutes }} 分钟</div>
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { fetchCategories, fetchStories } from '../api'

const categories = ref([])
const stories = ref([])
const loading = ref(true)
const storiesLoading = ref(true)
const error = ref('')
const storiesError = ref('')

const categoryName = (id) => {
  const found = categories.value.find((c) => c.id === id)
  return found ? found.name : id
}

onMounted(async () => {
  try {
    categories.value = await fetchCategories()
  } catch (e) {
    error.value = e.message || '加载分类失败'
  } finally {
    loading.value = false
  }

  try {
    stories.value = await fetchStories({ limit: 12 })
  } catch (e) {
    storiesError.value = e.message || '加载故事失败'
  } finally {
    storiesLoading.value = false
  }
})
</script>
