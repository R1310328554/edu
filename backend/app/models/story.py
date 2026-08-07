from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class StorySourceType(str, Enum):
    ORIGINAL = "original"
    REPRINT = "reprint"


class Category(str, Enum):
    COURAGE = "courage"
    KINDNESS = "kindness"
    HONESTY = "honesty"
    FRIENDSHIP = "friendship"
    DILIGENCE = "diligence"
    NATURE = "nature"
    SCIENCE = "science"
    GRATITUDE = "gratitude"
    RESPONSIBILITY = "responsibility"
    CREATIVITY = "creativity"


CATEGORY_META: dict[Category, dict[str, str]] = {
    Category.COURAGE: {
        "name": "勇气",
        "name_en": "Courage",
        "description": "勇敢面对困难，心中有光就不怕黑暗",
        "color": "#E07A3D",
        "icon": "shield",
    },
    Category.KINDNESS: {
        "name": "善良",
        "name_en": "Kindness",
        "description": "小小善举，能温暖整个世界",
        "color": "#E85D75",
        "icon": "heart",
    },
    Category.HONESTY: {
        "name": "诚实",
        "name_en": "Honesty",
        "description": "说实话的孩子，最值得信任",
        "color": "#3D8B7A",
        "icon": "star",
    },
    Category.FRIENDSHIP: {
        "name": "友谊",
        "name_en": "Friendship",
        "description": "好朋友一起成长，一起发光",
        "color": "#4A7FB5",
        "icon": "users",
    },
    Category.DILIGENCE: {
        "name": "勤奋",
        "name_en": "Diligence",
        "description": "每天进步一点点，梦想就会靠近",
        "color": "#C4A035",
        "icon": "book",
    },
    Category.NATURE: {
        "name": "自然与环保",
        "name_en": "Nature",
        "description": "爱护地球，和大自然做朋友",
        "color": "#5B9A4A",
        "icon": "leaf",
    },
    Category.SCIENCE: {
        "name": "科学探索",
        "name_en": "Science",
        "description": "好奇提问，动手发现世界的秘密",
        "color": "#5B6BC0",
        "icon": "flask",
    },
    Category.GRATITUDE: {
        "name": "感恩",
        "name_en": "Gratitude",
        "description": "感谢身边的爱，生活就会更明亮",
        "color": "#D4783A",
        "icon": "sun",
    },
    Category.RESPONSIBILITY: {
        "name": "责任",
        "name_en": "Responsibility",
        "description": "说到做到，做自己的小主人",
        "color": "#6B5B8C",
        "icon": "flag",
    },
    Category.CREATIVITY: {
        "name": "创造与想象",
        "name_en": "Creativity",
        "description": "想象力是通往奇妙世界的钥匙",
        "color": "#C45B8C",
        "icon": "sparkles",
    },
}


class StoryAttribution(BaseModel):
    """转载故事的出处信息"""

    author: str = Field(..., description="作者")
    year: Optional[int] = Field(None, description="年份")
    source_name: Optional[str] = Field(None, description="来源网站或书名")
    source_url: Optional[str] = Field(None, description="原文链接")
    license_note: Optional[str] = Field(
        None, description="版权/许可说明，如公有领域"
    )


class Story(BaseModel):
    id: str
    title: str
    summary: str
    content: str
    category: Category
    moral: str = Field(..., description="教育寓意")
    age_range: str = Field(default="4-10", description="适合年龄")
    reading_minutes: int = Field(default=5, ge=1, le=30)
    source_type: StorySourceType
    attribution: Optional[StoryAttribution] = None
    tags: list[str] = Field(default_factory=list)
    created_at: datetime
    generated_date: Optional[str] = Field(
        None, description="定时生成日期 YYYY-MM-DD"
    )


class StoryListItem(BaseModel):
    id: str
    title: str
    summary: str
    category: Category
    moral: str
    age_range: str
    reading_minutes: int
    source_type: StorySourceType
    tags: list[str] = Field(default_factory=list)
    created_at: datetime
    generated_date: Optional[str] = None


class CategoryInfo(BaseModel):
    id: str
    name: str
    name_en: str
    description: str
    color: str
    icon: str
    story_count: int = 0


class GenerateResponse(BaseModel):
    ok: bool
    message: str
    stories: list[Story] = Field(default_factory=list)
