import time, os, json, datetime

# Checkpoint file - crash aana kooda inga irundhu thirumba start aagum
CHECKPOINT_FILE = "checkpoint.json"
LOG_FILE = "agent.log"
REPORT_FILE = "morning_report.md"

def log(msg):
    line = f"[{datetime.datetime.now()}] {msg}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

def load_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE) as f:
            return json.load(f)
    return {"tasks_done": []}

def save_checkpoint(data):
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump(data, f)

def do_task(task_name, checkpoint):
    # Idempotency: Mudinja task-a thirumba seiyaadhu
    if task_name in checkpoint["tasks_done"]:
        log(f"SKIPPED (already done): {task_name}")
        return
    log(f"WORKING: {task_name}...")
    time.sleep(2) # Real work inga nadakkum
    checkpoint["tasks_done"].append(task_name)
    save_checkpoint(checkpoint)
    log(f"DONE: {task_name}")

def main():
    log("Night Shift Agent Started - Working Overnight")
    checkpoint = load_checkpoint()
    tasks = ["Collect GitHub Trending", "Collect AI News", "Summarize Updates", "Create Morning Report"]

    for task in tasks:
        do_task(task, checkpoint)
        time.sleep(3) # Overnight loop madhiri

    # Morning Report
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(f"# Morning Report - {datetime.datetime.now()}\n\n")
        f.write(f"Tasks Completed: {len(checkpoint['tasks_done'])}\n")
        for t in checkpoint["tasks_done"]:
            f.write(f"- [DONE] {t}\n")
        f.write("\nAgent worked overnight without human help.\n")
    log("Morning Report Created. Agent Sleeping.")

if __name__ == "__main__":
    main()