# 晨光故事

给儿童讲故事的教育网站：分门别类、积极向上；支持原创与转载标注；每天早上 8:00 自动生成约 3 个故事并写入本地文件。

## 技术栈

- **前端**：Vue 3 + Vue Router + Vite
- **后端**：FastAPI + APScheduler
- **存储**：本地 JSON 文件（`backend/app/data/stories/`）

## 功能

- 10 个教育主题分类（勇气、善良、诚实、友谊、勤奋、自然环保、科学探索、感恩、责任、创造想象）
- 故事详情页展示教育寓意；原创 / 转载标签
- 转载故事标明作者、年份、来源、许可说明
- 每天 08:00（Asia/Shanghai）定时生成 3 个故事
- 首次启动自动预置原创 + 公有领域经典寓言

## 快速开始

### 1. 启动后端

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API 文档：http://127.0.0.1:8000/docs

### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

访问：http://127.0.0.1:5173

### 3. 手动生成故事（可选）

```bash
curl -X POST "http://127.0.0.1:8000/api/stories/generate?count=3"
```

生成的故事会写入：

- `backend/app/data/stories/story_xxxx.json` — 单篇正文
- `backend/app/data/index.json` — 索引列表

## 主要 API

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/categories` | 分类列表 |
| GET | `/api/stories` | 故事列表（可按 category / source_type 筛选） |
| GET | `/api/stories/{id}` | 故事详情 |
| POST | `/api/stories/generate` | 手动触发生成 |
| GET | `/api/stats` | 统计信息 |

## 目录结构

```
backend/
  app/
    api/routes.py          # REST API
    models/story.py        # 数据模型
    services/
      generator.py         # 原创/转载故事生成
      scheduler.py         # 每天 8:00 定时任务
      storage.py           # 本地文件读写
    data/                  # 运行后生成的故事文件
frontend/
  src/
    views/                 # 首页 / 分类 / 阅读 / 关于
```

## 说明

- 原创故事由本站故事模板库生成，面向品格教育。
- 转载示例来自《伊索寓言》等公有领域经典，并附完整出处；如扩展抓取其他站点，请务必遵守对方版权与 robots 规则，并补全作者、年份、来源链接。
