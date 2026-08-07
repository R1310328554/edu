<template>
  <section class="section">
    <div class="container" style="max-width: 720px">
      <h1 class="section__title">关于晨光故事</h1>
      <p class="section__desc" style="margin-bottom: 1.5rem">
        一个给孩子讲故事的小站：故事分门别类，内容积极向上，强调教育意义。
      </p>

      <div class="reader__content" style="margin-bottom: 1.25rem">
        <p><strong>我们做什么</strong></p>
        <p>
          按勇气、善良、诚实、友谊、勤奋、自然环保、科学探索、感恩、责任、创造想象等主题整理故事，
          方便家长和老师按需挑选。
        </p>
        <p><strong>故事从哪来</strong></p>
        <p>
          既有本站原创故事，也有公有领域经典寓言的教育改写。每一篇都会标明
          <em>原创</em> 或 <em>转载</em>；转载会写明作者、年份、来源与许可说明。
        </p>
        <p><strong>每天早上 8 点</strong></p>
        <p>
          后端使用定时任务（Asia/Shanghai）在每天 08:00 自动生成约 3 个新故事，并写入本地 JSON 文件，
          无需人工干预。也可以通过 API 手动触发补生成。
        </p>
        <p><strong>技术栈</strong></p>
        <p>前端 Vue 3 · 后端 FastAPI · 本地文件存储 · APScheduler 定时任务</p>
      </div>

      <div v-if="stats" class="moral-box">
        <h3>当前书库</h3>
        <p>
          共 {{ stats.total }} 个故事 · 原创 {{ stats.original }} · 转载 {{ stats.reprint }}
        </p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { fetchStats } from '../api'

const stats = ref(null)

onMounted(async () => {
  try {
    stats.value = await fetchStats()
  } catch {
    stats.value = null
  }
})
</script>
