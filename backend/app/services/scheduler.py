"""每日早上 8:00 定时生成故事。"""

from __future__ import annotations

import logging
from zoneinfo import ZoneInfo

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from app.services.generator import generate_daily_stories

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler(timezone=ZoneInfo("Asia/Shanghai"))


def _job_generate_stories() -> None:
    try:
        stories = generate_daily_stories(count=3)
        titles = ", ".join(s.title for s in stories)
        logger.info("每日故事已生成（%d 篇）: %s", len(stories), titles)
    except Exception:
        logger.exception("每日故事生成失败")


def start_scheduler() -> None:
    if scheduler.running:
        return
    scheduler.add_job(
        _job_generate_stories,
        CronTrigger(hour=8, minute=0, timezone=ZoneInfo("Asia/Shanghai")),
        id="daily_story_generation",
        replace_existing=True,
        misfire_grace_time=3600,
    )
    scheduler.start()
    logger.info("定时任务已启动：每天 08:00（Asia/Shanghai）生成 3 个故事")


def stop_scheduler() -> None:
    if scheduler.running:
        scheduler.shutdown(wait=False)
