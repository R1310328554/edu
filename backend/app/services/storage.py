from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from app.models.story import (
    CATEGORY_META,
    Category,
    CategoryInfo,
    Story,
    StoryListItem,
    StorySourceType,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
STORIES_DIR = DATA_DIR / "stories"
INDEX_FILE = DATA_DIR / "index.json"


def ensure_dirs() -> None:
    STORIES_DIR.mkdir(parents=True, exist_ok=True)
    if not INDEX_FILE.exists():
        INDEX_FILE.write_text(
            json.dumps({"stories": []}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def _load_index() -> dict:
    ensure_dirs()
    return json.loads(INDEX_FILE.read_text(encoding="utf-8"))


def _save_index(index: dict) -> None:
    ensure_dirs()
    INDEX_FILE.write_text(
        json.dumps(index, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _story_path(story_id: str) -> Path:
    return STORIES_DIR / f"{story_id}.json"


def save_story(story: Story) -> Story:
    ensure_dirs()
    path = _story_path(story.id)
    path.write_text(
        story.model_dump_json(indent=2),
        encoding="utf-8",
    )

    index = _load_index()
    entries = index.get("stories", [])
    entries = [e for e in entries if e.get("id") != story.id]
    entries.append(
        {
            "id": story.id,
            "title": story.title,
            "summary": story.summary,
            "category": story.category.value,
            "moral": story.moral,
            "age_range": story.age_range,
            "reading_minutes": story.reading_minutes,
            "source_type": story.source_type.value,
            "tags": story.tags,
            "created_at": story.created_at.isoformat(),
            "generated_date": story.generated_date,
        }
    )
    entries.sort(key=lambda e: e.get("created_at", ""), reverse=True)
    index["stories"] = entries
    _save_index(index)
    return story


def get_story(story_id: str) -> Optional[Story]:
    path = _story_path(story_id)
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    return Story.model_validate(data)


def list_stories(
    category: Optional[Category] = None,
    source_type: Optional[StorySourceType] = None,
    limit: int = 50,
    offset: int = 0,
) -> list[StoryListItem]:
    index = _load_index()
    items: list[StoryListItem] = []
    for entry in index.get("stories", []):
        if category and entry.get("category") != category.value:
            continue
        if source_type and entry.get("source_type") != source_type.value:
            continue
        items.append(StoryListItem.model_validate(entry))
    return items[offset : offset + limit]


def count_stories(category: Optional[Category] = None) -> int:
    index = _load_index()
    if not category:
        return len(index.get("stories", []))
    return sum(
        1
        for e in index.get("stories", [])
        if e.get("category") == category.value
    )


def list_categories() -> list[CategoryInfo]:
    index = _load_index()
    counts: dict[str, int] = {}
    for entry in index.get("stories", []):
        cat = entry.get("category", "")
        counts[cat] = counts.get(cat, 0) + 1

    result: list[CategoryInfo] = []
    for cat, meta in CATEGORY_META.items():
        result.append(
            CategoryInfo(
                id=cat.value,
                name=meta["name"],
                name_en=meta["name_en"],
                description=meta["description"],
                color=meta["color"],
                icon=meta["icon"],
                story_count=counts.get(cat.value, 0),
            )
        )
    return result


def new_story_id() -> str:
    return f"story_{uuid.uuid4().hex[:12]}"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
