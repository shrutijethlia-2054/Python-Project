import schedule # pyright: ignore[reportMissingImports]
import threading
import time
from modules.logger import log_event

scheduler_thread = None
running = False

def run_scheduler():
    global running
    while running:
        schedule.run_pending()
        time.sleep(1)

def start_schedule(interval, job):
    global running, scheduler_thread

    # stop existing first
    stop_schedule()

    # register job
    schedule.every(interval).minutes.do(job)
    log_event(f"Scheduler started - every {interval} minutes")

    # start background thread
    running = True
    scheduler_thread = threading.Thread(target=run_scheduler)
    scheduler_thread.daemon = True   # ← THIS is key for background running!
    scheduler_thread.start()

def stop_schedule():
    global running, scheduler_thread
    running = False
    schedule.jobs.clear()
    scheduler_thread = None
    log_event("Scheduler stopped")

def get_status():
    return running

