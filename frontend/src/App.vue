<template>
  <div class="layout">
    <header class="site-header">
      <div class="container site-header__inner">
        <RouterLink to="/" class="brand" aria-label="晨光故事首页">
          <span class="brand__mark" aria-hidden="true" />
          <span class="brand__name">晨光故事</span>
        </RouterLink>
        <nav class="nav" aria-label="主导航">
          <RouterLink to="/">首页</RouterLink>
          <a href="/#categories">分类</a>
          <RouterLink to="/about">关于</RouterLink>
        </nav>
      </div>
    </header>

    <main>
      <RouterView />
    </main>

    <footer class="site-footer">
      <div class="container site-footer__inner">
        <p>晨光故事 · 积极向上的儿童教育故事</p>
        <p>每天早上 8:00 自动生成新故事 · 原创与转载均标明出处</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
</script>
