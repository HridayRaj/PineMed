from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import logging

from agent.subscription_agent import run_once

logger = logging.getLogger("subscription_agent")

scheduler = BackgroundScheduler(timezone="UTC")


def start_scheduler():
    if not scheduler.running:
        # schedule to run every hour
        scheduler.add_job(run_once, "interval", hours=1, next_run_time=datetime.utcnow())
        scheduler.start()
        logger.info("Scheduler started: subscription agent will run every hour")


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown(wait=False)
        logger.info("Scheduler stopped")


__all__ = ["start_scheduler", "stop_scheduler", "scheduler"]
