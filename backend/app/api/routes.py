from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.models.story import (
    Category,
    CategoryInfo,
    GenerateResponse,
    Story,
    StoryListItem,
    StorySourceType,
)
from app.services import storage
from app.services.generator import generate_daily_stories

router = APIRouter(prefix="/api")


@router.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "晨光故事"}


@router.get("/categories", response_model=list[CategoryInfo])
def get_categories() -> list[CategoryInfo]:
    return storage.list_categories()


@router.get("/stories", response_model=list[StoryListItem])
def get_stories(
    category: Optional[Category] = Query(None, description="分类筛选"),
    source_type: Optional[StorySourceType] = Query(
        None, description="原创/转载筛选"
    ),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> list[StoryListItem]:
    return storage.list_stories(
        category=category,
        source_type=source_type,
        limit=limit,
        offset=offset,
    )


@router.get("/stories/{story_id}", response_model=Story)
def get_story(story_id: str) -> Story:
    story = storage.get_story(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="故事不存在")
    return story


@router.post("/stories/generate", response_model=GenerateResponse)
def trigger_generate(
    count: int = Query(3, ge=1, le=10, description="生成数量"),
) -> GenerateResponse:
    """手动触发故事生成（调试/补生成用）。正式环境由每天 8:00 定时任务执行。"""
    stories = generate_daily_stories(count=count)
    return GenerateResponse(
        ok=True,
        message=f"已生成 {len(stories)} 个故事并写入本地文件",
        stories=stories,
    )


@router.get("/stats")
def stats() -> dict:
    cats = storage.list_categories()
    return {
        "total": storage.count_stories(),
        "categories": {c.id: c.story_count for c in cats},
        "original": len(
            storage.list_stories(source_type=StorySourceType.ORIGINAL, limit=500)
        ),
        "reprint": len(
            storage.list_stories(source_type=StorySourceType.REPRINT, limit=500)
        ),
    }
