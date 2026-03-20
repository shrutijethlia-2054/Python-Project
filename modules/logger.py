import time
logfile = "Log.log"
def log_event(text):
    with open(logfile,"a", encoding = "utf-8") as f:
        f.write(f"{time.ctime()}-{text}\n")

log_event("CyberToolKit started")

