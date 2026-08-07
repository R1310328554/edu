const BASE = import.meta.env.VITE_API_BASE || ''

async function request(path) {
  const res = await fetch(`${BASE}${path}`)
  if (!res.ok) {
    const err = await res.json().catch(() => ({}))
    throw new Error(err.detail || `请求失败 (${res.status})`)
  }
  return res.json()
}

export function fetchCategories() {
  return request('/api/categories')
}

export function fetchStories({ category, source_type, limit = 50 } = {}) {
  const params = new URLSearchParams()
  if (category) params.set('category', category)
  if (source_type) params.set('source_type', source_type)
  params.set('limit', String(limit))
  const qs = params.toString()
  return request(`/api/stories?${qs}`)
}

export function fetchStory(id) {
  return request(`/api/stories/${id}`)
}

export function fetchStats() {
  return request('/api/stats')
}

export async function generateStories(count = 3) {
  const res = await fetch(`${BASE}/api/stories/generate?count=${count}`, {
    method: 'POST',
  })
  if (!res.ok) throw new Error('生成失败')
  return res.json()
}
