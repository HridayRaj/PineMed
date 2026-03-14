import logging
from datetime import datetime, timedelta
from typing import Optional

from services import db_service, pinelabs_service
from tools.pharmacy_tool import search_pharmacies
from tools.decision_tool import choose_best_pharmacy

logger = logging.getLogger("subscription_agent")
handler = logging.StreamHandler()
formatter = logging.Formatter("[Agent] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)


def run_once(db=None):
    """Run one pass of the subscription agent.

    If `db` is None, the function will create its own DB session using db_service.get_db().
    """
    logger.info("Checking subscriptions")

    own_session = False
    if db is None:
        gen = db_service.get_db()
        db = next(gen)
        own_session = True

    try:
        today = datetime.utcnow().date()
        due_subs = db_service.get_due_subscriptions(db, today)

        for sub in due_subs:
            logger.info(f"Searching pharmacies for subscription {sub.subscription_id} - {sub.name}")
            pharmacies = search_pharmacies(sub.name)
            logger.info("Selecting best pharmacy")
            best = choose_best_pharmacy(pharmacies, {"covered": False, "discount": 0})

            logger.info(f"Triggering Pine Labs AutoPay for subscription {sub.subscription_id}")
            mandate_id = sub.mandate_id
            amount = sub.amount or best.get("price")

            try:
                resp = pinelabs_service.charge_autopay_mandate(mandate_id=mandate_id, amount=amount)
            except pinelabs_service.PineLabsError as e:
                logger.error(f"Charge failed for subscription {sub.subscription_id}: {e}")
                continue

            transaction_id = resp.get("transaction_id") or resp.get("raw", {}).get("transaction_id")

            # 4. create a new order record
            status = "completed" if transaction_id else "pending"
            order = db_service.create_order(db, name=sub.name, user_id=sub.user_id, status=status, subscription_id=sub.subscription_id, pharmacy=best.get("pharmacy"), price=amount)

            # 5. update next_schedule_date
            try:
                freq = int(sub.frequency_days) if sub.frequency_days else 30
            except Exception:
                freq = 30
            try:
                current_next = datetime.fromisoformat(sub.next_schedule_date).date() if sub.next_schedule_date else today
            except Exception:
                current_next = today
            new_next = current_next + timedelta(days=freq)
            db_service.set_subscription_mandate(db, sub.subscription_id, mandate_id=sub.mandate_id, approval_url=sub.approval_url, status=True)
            # store new next_schedule_date
            s = db_service.get_subscription_by_id(db, sub.subscription_id)
            s.next_schedule_date = new_next.isoformat()
            db.add(s)
            db.commit()
            db.refresh(s)
            logger.info(f"Subscription {sub.subscription_id} charged, order {order.order_id}")

    finally:
        if own_session:
            try:
                gen.close()
            except Exception:
                pass


def start_loop(interval_seconds: int = 60 * 60 * 24):
    """Start a simple loop that runs the agent periodically.

    Use with care in production; prefer a proper scheduler or background worker.
    """
    import time

    while True:
        run_once()
        time.sleep(interval_seconds)


if __name__ == "__main__":
    run_once()
